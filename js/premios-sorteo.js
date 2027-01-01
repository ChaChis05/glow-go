/* ==========================================================
   Glow & Go - Premios del sorteo trimestral
   Solo se guardan SKU + nombre: la página toma imagen, descripción
   y precio del catálogo (con los precios del Panel Administrador).
   tipo "combo" = el ganador se lleva todos los productos.
   tipo "uno"   = el ganador escoge UNO de los productos.
   sorpresa: true = se muestra "+ Regalo sorpresa".
   ========================================================== */
window.GLOW_PREMIOS_SECCIONES = [
    { id: "tecnologia", nombre: "Tecnología", icono: "fa-headphones" },
    { id: "perfumeria", nombre: "Perfumería", icono: "fa-spray-can-sparkles" },
    { id: "relojeria", nombre: "Relojería", icono: "fa-clock" },
    { id: "belleza", nombre: "Belleza y cuidado personal", icono: "fa-wand-magic-sparkles" },
    { id: "hogar", nombre: "Hogar", icono: "fa-house" },
    { id: "papeleria", nombre: "Papelería y arte", icono: "fa-pencil" },
    { id: "dulceria", nombre: "Dulcería", icono: "fa-candy-cane" },
    { id: "moda", nombre: "Moda, deporte y calzado", icono: "fa-shirt" },
    { id: "streaming", nombre: "Streaming", icono: "fa-tv" }
];

window.GLOW_PREMIOS = [
    {
        "id": "p15",
        "seccion": "tecnologia",
        "titulo": "Tecnología a tu elección",
        "tipo": "uno",
        "productos": [
            {
                "sku": "TG-00001N",
                "nombre": "MOUSE GAMER 3200 DPI",
                "sorpresa": true
            },
            {
                "sku": "TG-00022N",
                "nombre": "BAFLE KOLEER ORIGINAL",
                "sorpresa": true
            },
            {
                "sku": "ER-1013",
                "nombre": "AUDÍFONOS DEPORTIVOS BLUETOOTH MOVISUN S20"
            },
            {
                "sku": "REF-2033",
                "nombre": "AIRPODS ORIGINAL ES48"
            },
            {
                "sku": "REF-2036",
                "nombre": "CARGADOR INALAMBRICO KI90",
                "sorpresa": true
            },
            {
                "sku": "REF-2047",
                "nombre": "BAFLE SMART SPEAKER APP"
            },
            {
                "sku": "REF-2052",
                "nombre": "COMBO AIRPODS TWS-K30"
            },
            {
                "sku": "REF-74605gg",
                "nombre": "LOCALIZADOR INTELIGENTE LOSHALL F15",
                "sorpresa": true
            },
            {
                "sku": "REF-2084",
                "nombre": "AIRPODS ORIGINALES ES57",
                "sorpresa": true
            },
            {
                "sku": "REF-2085",
                "nombre": "AIRPODS ORIGINALES ES56"
            },
            {
                "sku": "REF-2090",
                "nombre": "TECLADO GAMER"
            },
            {
                "sku": "REF-2108",
                "nombre": "SMART WATCH ACE-180",
                "sorpresa": true
            },
            {
                "sku": "A-0004",
                "nombre": "ANC AIRPODS PANTALLA TACTIL",
                "sorpresa": true
            },
            {
                "sku": "YOKI-ES33",
                "nombre": "ORIGINAL AIRPODS ES53",
                "sorpresa": true
            },
            {
                "sku": "REF-2055",
                "nombre": "AIRPODS ORIGINALES ES60"
            },
            {
                "sku": "REF-2062",
                "nombre": "SMART WATCH BIG 3",
                "sorpresa": true
            },
            {
                "sku": "ER-2192",
                "nombre": "AUDIFONOS INALAMBRICOS CLIP-ON OKEY - YXG-30"
            },
            {
                "sku": "REF-2043",
                "nombre": "TRIPODE ESTABILIZADOR CELULAR AY49T"
            },
            {
                "sku": "REF-74602gg",
                "nombre": "CAMARA GO PRO HD 1080 SPORTS",
                "sorpresa": true
            }
        ]
    },
    {
        "id": "p12",
        "seccion": "perfumeria",
        "titulo": "Perfume a tu elección",
        "tipo": "uno",
        "productos": [
            {
                "sku": "FIRMA-03",
                "nombre": "HUGO BOSS 1.1 BOTTLED"
            },
            {
                "sku": "ERIK-10",
                "nombre": "AAA DAMA LACOSTE HC14",
                "sorpresa": true
            },
            {
                "sku": "2333256",
                "nombre": "AAA DAMA LACOSTE HC20",
                "sorpresa": true
            },
            {
                "sku": "ERIKA-27",
                "nombre": "1.1 DAMA PARIS HILTON"
            },
            {
                "sku": "ERIKA-28",
                "nombre": "1.1 HOMBRE PARIS HILTON"
            }
        ]
    },
    {
        "id": "p13",
        "seccion": "relojeria",
        "titulo": "Reloj Kairos original",
        "tipo": "uno",
        "productos": [
            {
                "sku": "DM1851N",
                "nombre": "KAIROS ORIGINAL HOMBRE DM1851 NEGRO",
                "sorpresa": true
            }
        ]
    },
    {
        "id": "p14",
        "seccion": "relojeria",
        "titulo": "Reloj a tu elección",
        "tipo": "uno",
        "productos": [
            {
                "sku": "REF-474S",
                "nombre": "CASIO TORNAZOL HOMBRE 474S"
            }
        ]
    },
    {
        "id": "p01",
        "seccion": "belleza",
        "titulo": "Máquina de afeitar",
        "tipo": "combo",
        "productos": [
            {
                "sku": "REF-BARB-12",
                "nombre": "MAQUINA DE AFEITAR ORIGINAL CH1"
            }
        ],
        "sorpresa": true
    },
    {
        "id": "p02",
        "seccion": "belleza",
        "titulo": "Kit facial a tu elección",
        "tipo": "uno",
        "productos": [
            {
                "sku": "REF-GG5GG1F",
                "nombre": "KIT FACIAL ORANGE X6 VITAMINA C"
            },
            {
                "sku": "REF-BEL-53",
                "nombre": "KIT FACIAL HIDRATANTE ANTI OXIDANTE VITAMINA C 6",
                "sorpresa": true
            },
            {
                "sku": "BELL_CON_BIO",
                "nombre": "KIT FACIAL CONTROL LINEAS DE EXPRESION RETINOL BIOAQ",
                "sorpresa": true
            }
        ]
    },
    {
        "id": "p05",
        "seccion": "belleza",
        "titulo": "Combo cuidado capilar y sonrisa",
        "tipo": "combo",
        "productos": [
            {
                "sku": "REF-BEL-90",
                "nombre": "ACONDICIONADOR CRECIMIENTO ROMERO"
            },
            {
                "sku": "A509",
                "nombre": "COLGATE LUMINOUS WHITE CARBON"
            }
        ],
        "sorpresa": true
    },
    {
        "id": "p06",
        "seccion": "hogar",
        "titulo": "Dispensador de pasta dental",
        "tipo": "combo",
        "productos": [
            {
                "sku": "DIS-PASTA",
                "nombre": "DISPENSADOR PASTA DENTAL + PORTA CEPILLOS"
            }
        ],
        "sorpresa": true
    },
    {
        "id": "p09",
        "seccion": "hogar",
        "titulo": "Hogar a tu elección",
        "tipo": "uno",
        "productos": [
            {
                "sku": "REF-VENT360",
                "nombre": "VENTILADOR TRIPLE PARA CARRO"
            },
            {
                "sku": "SET-CUCHILLOS-X13",
                "nombre": "SET CUCHILLOS X13 UND",
                "sorpresa": true
            },
            {
                "sku": "54187851",
                "nombre": "SECADOR DE ROPA PORTATIL"
            },
            {
                "sku": "REF-MP19",
                "nombre": "MEGAFONO MP-19"
            },
            {
                "sku": "ER-2156",
                "nombre": "CORRAL PORTATIL PARA MASCOTAS"
            }
        ]
    },
    {
        "id": "p10",
        "seccion": "hogar",
        "titulo": "Combo relax en casa",
        "tipo": "combo",
        "productos": [
            {
                "sku": "Ref: REF-8574",
                "nombre": "LAMPARA DE ESCRITORIO ASTRONAUTA Y-598"
            },
            {
                "sku": "REF-54CBB",
                "nombre": "MASAJEADOR ELECTRICO"
            }
        ],
        "sorpresa": false
    },
    {
        "id": "p03",
        "seccion": "papeleria",
        "titulo": "Marcadores + libro para colorear",
        "tipo": "combo",
        "productos": [
            {
                "sku": "BOG-1",
                "nombre": "X80 MARCADORES DOBLE PUNTA"
            },
            {
                "sku": "REF-S21",
                "nombre": "LIBRO COLOREAR"
            }
        ],
        "sorpresa": true
    },
    {
        "id": "p08",
        "seccion": "dulceria",
        "titulo": "Combo dulcería importada",
        "tipo": "combo",
        "productos": [
            {
                "sku": "GOM-ACID",
                "nombre": "GOMITAS ACIDAS X92 UND"
            },
            {
                "sku": "NACH-HOT",
                "nombre": "NACHOS HOT-CHILLI X12 UND"
            },
            {
                "sku": "MORA-YOG",
                "nombre": "MORA YOGURT X100 UND"
            },
            {
                "sku": "COOL-MIEL",
                "nombre": "COOL FRESH MIEL X12 UND (sobre de 4 UND)"
            }
        ],
        "sorpresa": false
    },
    {
        "id": "p04",
        "seccion": "moda",
        "titulo": "Conjunto deportivo de fútbol",
        "tipo": "uno",
        "productos": [
            {
                "sku": "REF-FUT-01",
                "nombre": "ASTON VILLA CONJUNTO DEPORTIVO 2026"
            },
            {
                "sku": "REF-FUT-03",
                "nombre": "ARSENAL CONJUNTO DEPORTIVO"
            }
        ]
    },
    {
        "id": "p07",
        "seccion": "moda",
        "titulo": "Combo motero",
        "tipo": "combo",
        "productos": [
            {
                "sku": "REF-74802gg",
                "nombre": "BALACLAVA / PASAMONTAÑAS PROTECCION FACIAL"
            },
            {
                "sku": "REF-CHALECOMALETA",
                "nombre": "CHALECO MALETA"
            }
        ],
        "sorpresa": false
    },
    {
        "id": "p16",
        "seccion": "moda",
        "titulo": "Combo calzado",
        "tipo": "combo",
        "productos": [
            {
                "sku": "REF-SD3P",
                "nombre": "SANDALIA DAMA TIPO TRES PUNTADAS"
            },
            {
                "sku": "REF-74708gg",
                "nombre": "ZAPATOS ACUATICOS PARA HOMBRE FINOS"
            }
        ],
        "sorpresa": true
    },
    {
        "id": "p18",
        "seccion": "moda",
        "titulo": "Gorra Fox",
        "tipo": "combo",
        "productos": [
            {
                "sku": "GOR_FOX",
                "nombre": "GORRA FOX HOMBRE"
            }
        ],
        "sorpresa": true
    },
    {
        "id": "p17",
        "seccion": "streaming",
        "titulo": "Claude IA Pro",
        "tipo": "combo",
        "productos": [
            {
                "sku": "REF-CLAUDE1D",
                "nombre": "CLAUDE IA PRO X1 DISPOSITIVO"
            }
        ],
        "sorpresa": true
    }
];
