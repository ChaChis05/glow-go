#!/usr/bin/env python3
"""
Glow & Go - Generador del catálogo para Meta (Facebook / Instagram / WhatsApp)

Crea:
  - catalogo-meta.csv   -> el archivo que Meta lee en Commerce Manager
                           (https://glowgo.site/catalogo-meta.csv)
  - meta-img/*.jpg      -> copias JPG cuadradas de las fotos (Meta no acepta .webp)

Toma los datos de:
  - catalogo.csv                    (productos)
  - Firestore config/agotados       (precios editados en el panel y agotados marcados a mano)
  - agotados-distribuidor.json      (agotados / disponibles en Emprendered)

Deja FUERA lo que las políticas de comercio de Meta no permiten (ver EXCLUIR_*),
para que no rechacen el catálogo ni bloqueen la cuenta. En la página web todo sigue igual.

Uso:  python3 herramientas/catalogo_meta.py [--estricto]
      --estricto: falla si no se pueden leer los precios de Firestore
                  (lo usa la actualización automática para no publicar precios viejos)
"""
import csv
import hashlib
import json
import os
import re
import sys
import unicodedata
import urllib.parse
import urllib.request

from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITIO = "https://glowgo.site"
MARCA = "Glow&Go"
CARPETAS_IMG = ["IMAGENES PRODUCTOS", "IMAGENES PRODUCTOS 2"]
CARPETA_META = "meta-img"
LADO_IMG = 800           # Meta pide mínimo 500x500; 800 mantiene liviano el repositorio
MAX_FOTOS = 4            # foto principal + 3 adicionales

FIRESTORE = ("https://firestore.googleapis.com/v1/projects/glow-and-go-ef2d2/databases/(default)"
             "/documents/config/agotados?mask.fieldPaths=precios&mask.fieldPaths=skus"
             "&key=AIzaSyD9s7G1e7TOrPabANqttwITtsD_9oHTc5c")

# ---------- Lo que NO va a Meta ----------
# Categorías completas (se comparan sin tildes ni mayúsculas)
EXCLUIR_CATEGORIAS = {
    "VAPES",              # tabaco / vapeadores: prohibido
    "SEX SHOP",           # productos para adultos: prohibido
    "RELOJERIA REPLICA",  # réplicas: prohibido
    "FUTBOL 1.1",         # camisetas 1.1 (réplicas): prohibido
    "STREAMING",          # cuentas / suscripciones digitales: prohibido
}
# Palabras en el nombre del producto
EXCLUIR_NOMBRES = [
    r"\b1\.1\b",                 # réplicas 1.1 (perfumes, gorras, cargadores, etc.)
    r"(?<!PILAS )\bAAA\b",       # réplicas AAA (pero no "PILAS AAA")
    r"REPLICA",
    r"AIRPODS", r"\bAPPLE\b",    # usar la marca Apple en productos que no son Apple
    r"SAMSUNG",
    # perfumes de marcas de lujo (Meta los toma como posibles réplicas)
    r"LOUIS VUITTON", r"\bDIOR\b", r"LACOSTE", r"VALENTINO", r"LE LABO", r"ARMANI", r"CHANEL",
    r"LABUBU", r"STITCH",        # personajes con licencia
    r"GAS PIMIENTA",             # armas / defensa personal
    r"\bUZI\b", r"ARMA 911",     # dijes con forma de arma
    r"ACETAMINOF",               # medicamentos
]
# ------------------------------------------


def normalizar(t):
    t = unicodedata.normalize("NFD", str(t or ""))
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^A-Z0-9]", "", t.upper())


def sin_tildes(t):
    t = unicodedata.normalize("NFD", str(t or ""))
    return "".join(c for c in t if unicodedata.category(c) != "Mn").upper().strip()


def clave_producto(sku, nombre):
    """Igual que glowClavePrecio() en js/precios.js: SKU|NOMBRE"""
    return str(sku or "").strip().upper() + "|" + normalizar(nombre)


def digitos(t):
    d = re.sub(r"[^0-9]", "", str(t or ""))
    return int(d) if d else 0


def leer_csv():
    with open(os.path.join(RAIZ, "catalogo.csv"), "rb") as f:
        crudo = f.read()
    try:
        texto = crudo.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = crudo.decode("windows-1252")
    filas = list(csv.reader(texto.splitlines(), delimiter=";"))
    cab = [h.strip().strip('"').lstrip("﻿") for h in filas[0]]
    salida = []
    for f in filas[1:]:
        if not any(c.strip() for c in f):
            continue
        salida.append({cab[i]: (f[i].strip().strip('"') if i < len(f) else "") for i in range(len(cab))})
    return salida


def leer_firestore(estricto):
    try:
        with urllib.request.urlopen(FIRESTORE, timeout=30) as r:
            d = json.load(r)
    except Exception as e:  # noqa: BLE001
        if estricto:
            sys.exit("No se pudieron leer los precios de Firestore: %s" % e)
        print("AVISO: no se pudo leer Firestore (%s); se usan los precios del CSV." % e)
        return {}, set()
    campos = d.get("fields", {})
    precios = {}
    for k, v in campos.get("precios", {}).get("mapValue", {}).get("fields", {}).items():
        n = v.get("integerValue", v.get("doubleValue"))
        try:
            precios[k] = round(float(n))
        except (TypeError, ValueError):
            pass
    manuales = {str(v.get("stringValue", "")).strip().upper()
                for v in campos.get("skus", {}).get("arrayValue", {}).get("values", [])}
    return precios, manuales


def leer_distribuidor():
    ruta = os.path.join(RAIZ, "agotados-distribuidor.json")
    if not os.path.exists(ruta):
        return set(), set()
    with open(ruta, encoding="utf-8") as f:
        d = json.load(f)
    return set(map(str, d.get("agotados", []))), set(map(str, d.get("disponibles", [])))


def buscar_imagen(nombre):
    """Misma lógica de js/app.js: .webp por defecto y busca en las dos carpetas"""
    nombre = nombre.strip()
    if not nombre:
        return None
    if nombre.startswith("http"):
        return None
    if not nombre.lower().endswith((".webp", ".jpg", ".jpeg", ".png")):
        nombre += ".webp"
    base = os.path.basename(nombre)
    for carpeta in CARPETAS_IMG:
        ruta = os.path.join(RAIZ, carpeta, base)
        if os.path.exists(ruta):
            return ruta
    return None


def jpg_para_meta(ruta):
    """Crea (si no existe) una copia JPG cuadrada con fondo blanco y devuelve su URL"""
    base = os.path.splitext(os.path.basename(ruta))[0]
    base = re.sub(r"[^A-Za-z0-9_-]+", "-", base).strip("-")
    destino_rel = CARPETA_META + "/" + base + ".jpg"
    destino = os.path.join(RAIZ, destino_rel)
    if not os.path.exists(destino) or os.path.getmtime(destino) < os.path.getmtime(ruta):
        try:
            im = Image.open(ruta)
            im.load()
        except Exception as e:  # noqa: BLE001
            print("AVISO: no se pudo abrir %s (%s)" % (ruta, e))
            return None
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            fondo = Image.new("RGB", im.size, "white")
            fondo.paste(im, mask=im.split()[-1])
            im = fondo
        else:
            im = im.convert("RGB")
        im.thumbnail((LADO_IMG, LADO_IMG), Image.LANCZOS)
        lado = max(500, im.width, im.height)
        lienzo = Image.new("RGB", (lado, lado), "white")
        lienzo.paste(im, ((lado - im.width) // 2, (lado - im.height) // 2))
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        lienzo.save(destino, "JPEG", quality=78, optimize=True, progressive=True)
    return SITIO + "/" + destino_rel


def limpiar_texto(t, maximo):
    t = re.sub(r"\s+", " ", str(t or "")).strip()
    return t[:maximo]


def titulo_bonito(t):
    """'ACEITE PARA BARBA' -> 'Aceite Para Barba' (Meta penaliza títulos en mayúsculas sostenidas)"""
    if t.upper() != t:
        return t
    pequenas = {"DE", "DEL", "EN", "LA", "EL", "LOS", "LAS", "Y", "CON", "PARA", "POR", "SIN", "A"}
    palabras = []
    for i, p in enumerate(t.split(" ")):
        if re.search(r"\d", p):
            palabras.append(p)          # referencias como X6, 3W, A1, GM-595 se dejan igual
        elif i > 0 and p in pequenas:
            palabras.append(p.lower())
        else:
            palabras.append(p.capitalize())
    return " ".join(palabras)


def main():
    estricto = "--estricto" in sys.argv
    productos = leer_csv()
    precios, agotados_manual = leer_firestore(estricto)
    agotados_dist, disponibles_dist = leer_distribuidor()

    cat_fuera = {sin_tildes(c) for c in EXCLUIR_CATEGORIAS}
    patrones = [re.compile(p, re.I) for p in EXCLUIR_NOMBRES]

    vistos = {}
    resumen = {"excluido_politica": 0, "sin_precio": 0, "sin_imagen": 0, "repetido": 0}
    for p in productos:
        cat = sin_tildes(p.get("Categoría", ""))
        nombre = p.get("Nombre del Producto", "").strip()
        sku = p.get("Referencia / SKU", "").strip()
        clave = clave_producto(sku, nombre)
        if cat in cat_fuera or any(rx.search(nombre) for rx in patrones):
            resumen["excluido_politica"] += 1
            continue
        if clave in vistos:                       # mismo producto en varias categorías
            resumen["repetido"] += 1
            continue
        precio = precios.get(clave, digitos(p.get("Precio")))
        if not precio:
            resumen["sin_precio"] += 1
            continue
        rutas = [buscar_imagen(n) for n in p.get("Imagen (Nombre o URL)", "").split(",")]
        rutas = [r for r in rutas if r][:MAX_FOTOS]
        urls = [u for u in (jpg_para_meta(r) for r in rutas) if u]
        if not urls:
            resumen["sin_imagen"] += 1
            continue

        if clave in disponibles_dist:
            agotado = False
        elif clave in agotados_dist:
            agotado = True
        else:
            agotado = sku.upper() in agotados_manual

        h = hashlib.md5(clave.encode("utf-8")).hexdigest()[:6]
        ident = re.sub(r"[^A-Za-z0-9_-]", "", sku.upper())[:60] + "-" + h
        titulo = limpiar_texto(titulo_bonito(nombre), 150)
        desc = limpiar_texto(p.get("Especificaciones", ""), 5000)
        if not desc or desc.lower().startswith("sin especificaciones"):
            desc = titulo
        desc += " | Envíos a toda Colombia. Pedidos por WhatsApp 24 h: 313 423 7663."
        vistos[clave] = {
            "id": ident,
            "title": titulo,
            "description": desc,
            "availability": "out of stock" if agotado else "in stock",
            "condition": "new",
            "price": "%d COP" % precio,
            "link": SITIO + "/catalogo.html?producto=" + urllib.parse.quote(clave, safe=""),
            "image_link": urls[0],
            "additional_image_link": ",".join(urls[1:]),
            "brand": MARCA,
            "product_type": limpiar_texto(p.get("Categoría", ""), 100).title(),
            "custom_label_0": limpiar_texto(p.get("Categoría", ""), 100).title(),
        }

    columnas = ["id", "title", "description", "availability", "condition", "price", "link",
                "image_link", "additional_image_link", "brand", "product_type", "custom_label_0"]
    filas = sorted(vistos.values(), key=lambda x: (x["product_type"], x["title"]))
    with open(os.path.join(RAIZ, "catalogo-meta.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columnas)
        w.writeheader()
        w.writerows(filas)

    # Borra JPG que ya no se usan (productos eliminados o excluidos)
    usados = {os.path.basename(u) for fila in filas
              for u in [fila["image_link"]] + [x for x in fila["additional_image_link"].split(",") if x]}
    carpeta = os.path.join(RAIZ, CARPETA_META)
    if os.path.isdir(carpeta):
        for archivo in os.listdir(carpeta):
            if archivo.endswith(".jpg") and archivo not in usados:
                os.remove(os.path.join(carpeta, archivo))

    disponibles = sum(1 for f in filas if f["availability"] == "in stock")
    print("Catálogo Meta: %d productos (%d disponibles, %d agotados)"
          % (len(filas), disponibles, len(filas) - disponibles))
    print("Fuera del catálogo -> por políticas de Meta: %(excluido_politica)d, sin precio: %(sin_precio)d, "
          "sin foto: %(sin_imagen)d, repetidos en otra categoría: %(repetido)d" % resumen)


if __name__ == "__main__":
    main()
