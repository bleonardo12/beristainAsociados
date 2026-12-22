# Impresos — indicaciones para la imprenta

## Folletos penales — `folleto-imprenta.pdf`
- Son **3 versiones** de frente, cada una con un disparador, y **el mismo
  dorso oscuro** para las tres. El PDF trae 6 páginas en pares:
  frente 1 + dorso, frente 2 + dorso, frente 3 + dorso.
  1. "¿Necesitás un abogado penalista?"
  2. "¿Detuvieron a un familiar?"
  3. "¿Te citaron a declarar en una causa penal?"
- **Doble faz** para entregar en mano. Para pegar se puede imprimir solo el
  frente (páginas 1, 3 y 5).
- Medida final (corte): **A5, 148 x 210 mm**. El PDF mide 154 x 216 mm:
  incluye **3 mm de sangrado** por lado. Cortar a A5.
- Papel sugerido: obra 90 g para pegar, ilustración 115 g para entregar.
- Colores: fondo crema (#F4F1EA) a sangre, texto gris oscuro (#1F2428).
  Si la imprenta pide CMYK, que conviertan ellos y prueben un ejemplar.
- Cada versión tiene su propio QR: probar los tres con un celular.

## Tarjeta personal — `tarjeta-imprenta.pdf`
- Medida final (corte): **90 x 50 mm**. Frente oscuro y dorso claro.
- El PDF mide 96 x 56 mm: incluye **3 mm de sangrado** por lado.
- Papel sugerido: 350 g mate, con laminado mate opcional.
- El QR lleva a la página de inicio.

## Medición
Los QR llevan `utm_source=folleto` (con `utm_content` distinto en cada versión) y `utm_source=tarjeta`. Quien escanea y
escribe por WhatsApp desde la web manda el mensaje con "Tengo su folleto." o
"Tengo su tarjeta." al final. Así se sabe qué consultas vienen de cada impreso.

## Editar
Los diseños se generan desde `fuente/folleto.html` y `fuente/tarjeta.html`
(mismos colores que la web; tipografía EB Garamond y Albert Sans, incluidas en `fuente/fonts` y `frontend/fonts`). Para regenerar los PDF hace falta
Playwright con Chromium.
