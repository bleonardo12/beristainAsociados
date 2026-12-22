# Impresos — indicaciones para la imprenta

## Folletos penales — `folleto-imprenta.pdf`
- Son **3 versiones**, cada una con una pregunta distinta en el frente:
  1. "¿Necesitás un abogado penalista?"
  2. "¿Detuvieron a un familiar?"
  3. "¿Te llegó una citación penal?"
- El PDF trae 6 páginas en pares: frente 1 + dorso 1, frente 2 + dorso 2,
  frente 3 + dorso 3. Los dorsos se ven iguales, pero cada uno tiene su QR
  chico: **no mezclar frentes y dorsos de versiones distintas**.
- **Doble faz** para entregar en mano. Para pegar se puede imprimir solo el
  frente (páginas 1, 3 y 5).
- Medida final (corte): **A5, 148 x 210 mm**. El PDF mide 154 x 216 mm:
  incluye **3 mm de sangrado** por lado. Cortar a A5.
- Papel sugerido: ilustración mate 150 g (el dorso oscuro no se transparenta).
- Colores: fondo crema (#F4F1EA) y dorso gris oscuro (#1F2428), a sangre.
  Si la imprenta pide CMYK, que conviertan ellos y prueben un ejemplar.
- Primera tirada sugerida: unos 300 de cada versión.

## Tarjeta de guardia "Si te detienen" — `derechos-imprenta.pdf`
- Tarjeta de bolsillo para entregar en mano y que la guarden en la billetera.
- Medida final (corte): **90 x 50 mm**. Frente oscuro y dorso claro.
- El PDF mide 96 x 56 mm: incluye **3 mm de sangrado** por lado.
- Papel sugerido: 300–350 g mate.

## Tarjeta personal — `tarjeta-imprenta.pdf`
- Medida final (corte): **90 x 50 mm**. Frente oscuro y dorso claro.
- El PDF mide 96 x 56 mm: incluye **3 mm de sangrado** por lado.
- Papel sugerido: 350 g mate, con laminado mate opcional.

## Antes de imprimir
Probar **todos** los QR con un celular, sobre la prueba impresa:
- QR grande del frente de cada folleto y QR de la tarjeta de guardia: abren
  WhatsApp con el mensaje ya escrito.
- QR chico del dorso de cada folleto y QR de la tarjeta personal: abren la web.

## Medición
- Los mensajes que llegan por el QR de WhatsApp terminan en
  "Tengo su folleto." o "Tengo su tarjeta de guardia.", y el comienzo dice qué
  versión fue ("detuvieron a un familiar", "me llegó una citación penal"...).
- Los QR de la web llevan `utm_source=folleto` (con `utm_content` distinto en
  cada versión) y `utm_source=tarjeta`. Quien entra a la web y escribe desde
  ahí manda "Tengo su folleto." o "Tengo su tarjeta.".
- A quien llame directo, preguntarle cómo conoció el estudio.

## Editar
Los diseños se generan desde `fuente/folleto.html`, `fuente/derechos.html` y
`fuente/tarjeta.html` (mismos colores que la web; tipografías EB Garamond y
Albert Sans, incluidas en `fuente/fonts` y `frontend/fonts`). Los QR se
regeneran con `fuente/generar-qr.py`. Para regenerar los PDF hace falta
Playwright con Chromium.
