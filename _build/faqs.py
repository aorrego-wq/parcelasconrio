"""Preguntas frecuentes por proyecto (solo datos ya publicados en el sitio).
Se muestran al final de cada ficha y se marcan con datos estructurados FAQPage."""

CREDITO_ES = "Sí. Inmobiliaria El Roble ofrece crédito directo, sin pasar por el banco. También puedes pagar al contado o con crédito bancario."
CREDITO_EN = "Yes. Inmobiliaria El Roble offers direct financing, without going through a bank. You can also pay cash or with a bank loan."
VISITA_ES = "Sí. Coordinamos visitas al terreno. Escríbenos por WhatsApp al +56 9 7889 3044 y agendamos día y hora."
VISITA_EN = "Yes. We arrange site visits. Message us on WhatsApp at +56 9 7889 3044 to schedule a day and time."
LEGAL_ES = "Sí. Nuestro equipo de abogados te guía y asesora legalmente durante toda la compra."
LEGAL_EN = "Yes. Our team of lawyers guides you and provides legal advice throughout the purchase."

FAQS = {
    "horizontes-de-manihuales": {
        "es": [
            ("¿Dónde está Horizontes de Mañihuales?", "En la Región de Aysén, frente al río Mañihuales. Está a 1 hora y 10 minutos al norte de Coyhaique y a 10 minutos de Villa Mañihuales, con acceso por camino público."),
            ("¿Cuánto cuestan las parcelas?", "Solo durante diciembre, las parcelas 1 y 2 (0,50 ha útiles) cuestan $24.900.000 (antes $28.000.000). La parcela 4 (1 ha) cuesta $38.000.000 y la parcela 3 está reservada."),
            ("¿De qué tamaño son las parcelas?", "Son cuatro parcelas de entre 0,53 y 1 hectárea, frente al río Mañihuales y con árboles nativos."),
            ("¿Hay crédito directo?", "Sí. Puedes pagar con 50% de pie y el saldo en 24 cuotas expresadas en UF, sin intereses. También aceptamos contado y crédito bancario."),
            ("¿El proyecto tiene aprobación del SAG?", "El proyecto está en venta en verde mientras se obtiene la aprobación del SAG. Comprar en esta etapa permite acceder a los precios actuales."),
            ("¿Puedo visitar el terreno?", VISITA_ES),
            ("¿Tienen asesoría legal para la compra?", LEGAL_ES),
        ],
        "en": [
            ("Where is Horizontes de Mañihuales?", "In the Aysén Region, facing the Mañihuales River. It is 1 hour 10 minutes north of Coyhaique and 10 minutes from Villa Mañihuales, accessed by a public road."),
            ("How much do the plots cost?", "During December only, plots 1 and 2 (0.50 ha usable) cost CLP 24,900,000 (previously CLP 28,000,000). Plot 4 (1 ha) costs CLP 38,000,000 and plot 3 is reserved."),
            ("How big are the plots?", "Four plots between 0.53 and 1 hectare, facing the Mañihuales River, with native trees."),
            ("Is direct financing available?", "Yes. You can pay 50% down and the balance in 24 instalments set in UF, with no interest. Cash and bank loans are also accepted."),
            ("Does the project have SAG approval?", "The project is being sold off-plan while SAG approval is obtained. Buying at this stage gives access to current prices."),
            ("Can I visit the land?", VISITA_EN),
            ("Do you provide legal support?", LEGAL_EN),
        ],
    },
    "dona-cecilia": {
        "es": [
            ("¿Dónde está la Parcelación Doña Cecilia?", "En San Clemente, Región del Maule, con acceso por la ruta asfaltada K-455 que une San Clemente con Pelarco. Está a unos 35 minutos de Talca, 30 minutos del lago Colbún y cerca de tres horas de Santiago."),
            ("¿Cuánto cuestan las parcelas?", "$19.500.000 al contado (precio lista $21.000.000). Quedan 6 parcelas disponibles de 18."),
            ("¿De qué tamaño son las parcelas?", "Cada parcela disponible tiene 5.000 m² (0,5 ha). Las disponibles son la 6, 8, 14, 15, 16 y 17."),
            ("¿Tiene aprobación del SAG y rol propio?", "Sí. La subdivisión cuenta con aprobación del Servicio Agrícola y Ganadero (SAG) y cada parcela tiene rol propio."),
            ("¿Las parcelas tienen luz?", "El proyecto contempla un empalme eléctrico para cada parcela."),
            ("¿Hay crédito directo?", "Sí. 50% de pie y el saldo en 24 cuotas en UF, sin intereses; la cuota referencial equivale a $437.500 mensuales. Su valor en pesos varía según la UF."),
            ("¿Qué hay cerca?", "Las termas de Panimávida y Quinamávida, el lago Colbún y, a cerca de una hora, el Parque Nacional Radal Siete Tazas. El paso Pehuenche, el lago Vichuquén y la costa de Constitución quedan a unas dos horas."),
            ("¿Puedo visitar el terreno?", VISITA_ES),
        ],
        "en": [
            ("Where is Parcelación Doña Cecilia?", "In San Clemente, Maule Region, accessed by the paved K-455 road between San Clemente and Pelarco. It is about 35 minutes from Talca, 30 minutes from Lake Colbún and around three hours from Santiago."),
            ("How much do the plots cost?", "CLP 19,500,000 cash (list price CLP 21,000,000). 6 of 18 plots are still available."),
            ("How big are the plots?", "Each available plot is 5,000 m² (0.5 ha). Plots 6, 8, 14, 15, 16 and 17 are available."),
            ("Does it have SAG approval and individual title (rol)?", "Yes. The subdivision is approved by the Agricultural and Livestock Service (SAG) and each plot has its own rol."),
            ("Do the plots have electricity?", "The project includes an electrical connection for each plot."),
            ("Is direct financing available?", "Yes. 50% down and the balance in 24 instalments set in UF, with no interest; the reference instalment is CLP 437,500 per month and varies with the UF."),
            ("What is nearby?", "Panimávida and Quinamávida hot springs, Lake Colbún and, about an hour away, Radal Siete Tazas National Park. The Pehuenche pass, Lake Vichuquén and the coast at Constitución are about two hours away."),
            ("Can I visit the land?", VISITA_EN),
        ],
    },
    "rofuco-bajo": {
        "es": [
            ("¿Dónde está Rofuco Bajo?", "En la Región de Los Ríos, con acceso desde la Ruta 5 Sur, cerca de Río Bueno y La Unión. Lago Ranco y Futrono quedan a menos de 40 minutos, y hay conexión con los aeropuertos de Osorno y Valdivia."),
            ("¿Cuánto cuestan las parcelas?", "Entre $24.500.000 y $28.000.000. Escríbenos por WhatsApp para conocer el precio de cada parcela disponible."),
            ("¿Cuántas parcelas quedan?", "Quedan 22 parcelas disponibles de 60; cerca del 63% del proyecto ya está vendido."),
            ("¿Tiene aprobación del SAG y rol propio?", "Sí. La subdivisión cuenta con aprobación del SAG y cada parcela tiene rol propio."),
            ("¿Hay crédito directo?", CREDITO_ES),
            ("¿Puedo visitar el terreno?", VISITA_ES),
            ("¿Tienen asesoría legal para la compra?", LEGAL_ES),
        ],
        "en": [
            ("Where is Rofuco Bajo?", "In the Los Ríos Region, accessed from Route 5 South, near Río Bueno and La Unión. Lake Ranco and Futrono are less than 40 minutes away, with connections to Osorno and Valdivia airports."),
            ("How much do the plots cost?", "Between CLP 24,500,000 and CLP 28,000,000. Message us on WhatsApp for the price of each available plot."),
            ("How many plots are left?", "22 of 60 plots are available; about 63% of the project is already sold."),
            ("Does it have SAG approval and individual title (rol)?", "Yes. The subdivision is approved by SAG and each plot has its own rol."),
            ("Is direct financing available?", CREDITO_EN),
            ("Can I visit the land?", VISITA_EN),
            ("Do you provide legal support?", LEGAL_EN),
        ],
    },
    "don-guillermo": {
        "es": [
            ("¿Dónde está Parcelas Don Guillermo?", "En la Región de Aysén, junto al río Emperador Guillermo, en plena Carretera Austral."),
            ("¿Quedan parcelas disponibles?", "Queda solo una: la parcela B11, de 9.500 m²."),
            ("¿Cuánto cuesta la parcela B11?", "Escríbenos por WhatsApp al +56 9 7889 3044 y te enviamos su precio y formas de pago."),
            ("¿Hay crédito directo?", CREDITO_ES),
            ("¿Puedo visitar el terreno?", VISITA_ES),
        ],
        "en": [
            ("Where is Parcelas Don Guillermo?", "In the Aysén Region, next to the Emperador Guillermo River, right on the Carretera Austral."),
            ("Are there plots available?", "Only one is left: plot B11, 9,500 m²."),
            ("How much does plot B11 cost?", "Message us on WhatsApp at +56 9 7889 3044 and we will send you its price and payment options."),
            ("Is direct financing available?", CREDITO_EN),
            ("Can I visit the land?", VISITA_EN),
        ],
    },
}
