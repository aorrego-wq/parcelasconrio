"""Configuración pública del tablero: landings y catálogo de eventos del sitio.
Las notas internas (píxeles, públicos, errores, mejoras, historial) NO están aquí: llegan en la
variable privada MKT_NOTAS de Cloudflare (o en _mkt/notas.json, que no se sube a GitHub)."""

true, false, null = True, False, None  # el bloque de abajo está en formato JSON

BRANDS = {
    'parcelasconrio': {
        "name": "Parcelas con Río",
        "owner": "Inmobiliaria El Roble",
        "domain": "www.parcelasconrio.cl",
        "dashboard": "mkt.parcelasconrio.cl",
        "accent": "#c8772e",
        "meta_account": "608410704425880",
        "campaign_regex": "(?i)ma[ñn]ihuales|san clemente|coyhaique|avm",
        "currency": "CLP",
        "landings": [
            {
                "url": "/lp/horizontes-de-manihuales",
                "purpose": "Landing de campaña Mañihuales (formulario arriba)",
                "index": false
            },
            {
                "url": "/lp/san-clemente",
                "purpose": "Landing de campaña San Clemente · Doña Cecilia",
                "index": false
            },
            {
                "url": "/proyectos/horizontes-de-manihuales",
                "purpose": "Ficha del proyecto",
                "index": true
            },
            {
                "url": "/proyectos/dona-cecilia",
                "purpose": "Ficha del proyecto San Clemente",
                "index": true
            },
            {
                "url": "/proyectos/rofuco-bajo",
                "purpose": "Ficha del proyecto",
                "index": true
            },
            {
                "url": "/proyectos/don-guillermo",
                "purpose": "Ficha del proyecto",
                "index": true
            },
            {
                "url": "/simulador-credito-directo",
                "purpose": "Simulador de crédito directo",
                "index": true
            },
            {
                "url": "/contacto",
                "purpose": "Contacto",
                "index": true
            }
        ],
        "events": [
            [
                "Visitas",
                [
                    [
                        "PageView ★",
                        "Cada página.",
                        "Público 'todos los visitantes'."
                    ],
                    [
                        "ViewContent ★",
                        "Ficha de proyecto, landing o artículo.",
                        "Interesados por proyecto; optimizar tráfico."
                    ],
                    [
                        "VerInicio · VerListadoProyectos · VerNosotros · VerContacto · VerPatagonia · VerVideosPatagonia · VerSimulador · VerGuia · VerLanding",
                        "Al abrir cada página.",
                        "Qué secciones interesan; públicos por interés."
                    ]
                ]
            ],
            [
                "Intención y contacto",
                [
                    [
                        "Contact ★",
                        "Clic en WhatsApp, correo o teléfono.",
                        "Evento clave para optimizar y remarketing caliente."
                    ],
                    [
                        "ClicWhatsApp · ClicCorreo · ClicTelefono",
                        "Canal elegido.",
                        "Preferencia de contacto."
                    ],
                    [
                        "Schedule ★ · AgendarVisita",
                        "Clic en 'Agendar visita'.",
                        "Intención muy alta."
                    ],
                    [
                        "FindLocation ★ · ComoLlegar",
                        "Clic en 'Cómo llegar'.",
                        "Evalúa visitar el terreno."
                    ],
                    [
                        "ClicProyecto · VerPlano · VerMasterplan",
                        "Clic en proyecto, plano o masterplan.",
                        "Interés concreto por proyecto."
                    ],
                    [
                        "Search ★ · FiltroProyectos",
                        "Filtro de proyectos por región.",
                        "Regiones que buscan."
                    ]
                ]
            ],
            [
                "Simulador",
                [
                    [
                        "CustomizeProduct ★",
                        "Cambia valores del simulador.",
                        "Interés financiero real."
                    ],
                    [
                        "InitiateCheckout ★ · SimulacionWhatsApp",
                        "Envía la simulación por WhatsApp.",
                        "El público de mayor valor."
                    ]
                ]
            ],
            [
                "Formularios",
                [
                    [
                        "FormularioIniciado",
                        "Empieza a llenar el formulario.",
                        "Público 'empezó y no envió'."
                    ],
                    [
                        "Lead ★ · FormularioEnviado",
                        "Formulario enviado con éxito.",
                        "Conversión principal; excluir de captación."
                    ],
                    [
                        "SubmitApplication ★ · LeadConSimulacion",
                        "Formulario con simulación adjunta.",
                        "Lead de mayor calidad."
                    ],
                    [
                        "AceptaPromociones",
                        "Marcó la casilla de publicidad.",
                        "Base para campañas por correo."
                    ],
                    [
                        "CompleteRegistration ★ · PaginaGracias",
                        "Llega a la página de gracias.",
                        "Confirmación de conversión."
                    ],
                    [
                        "FormularioError",
                        "Falló el envío.",
                        "Alerta técnica."
                    ]
                ]
            ],
            [
                "Interés y lectura",
                [
                    [
                        "VerPrecios · VerMasterplan · VerMapa · VerGaleria · VerFormulario",
                        "La sección aparece en pantalla.",
                        "Públicos por interés."
                    ],
                    [
                        "Scroll25 · Scroll50 · Scroll75 · Scroll90",
                        "Recorrió ese % de la página.",
                        "Separar visitas reales de rebotes."
                    ],
                    [
                        "Tiempo30s · Tiempo90s · Tiempo3min",
                        "Permaneció ese tiempo en la página.",
                        "Calidad del tráfico de cada campaña."
                    ],
                    [
                        "VisitanteComprometido",
                        "Más de 90 segundos en la página.",
                        "Público tibio para remarketing y similares."
                    ],
                    [
                        "VideoReproducido · Video50 · VideoCompleto",
                        "Avance en videos.",
                        "Público de quienes vieron videos."
                    ]
                ]
            ]
        ]
    },
}
