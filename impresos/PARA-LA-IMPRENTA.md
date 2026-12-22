# Impresos — indicaciones para la imprenta

## Folleto penal — `folleto-imprenta.pdf`
- Medida final (corte): **A5, 148 x 210 mm**. Frente y dorso.
- El PDF mide 154 x 216 mm: incluye **3 mm de sangrado** por lado. Cortar a A5.
- Papel sugerido: ilustración mate 150 g (o 115 g si es para repartir mucho).
- Colores: fondo crema (#F4F1EA) a sangre, texto gris oscuro (#1F2428).
  Si la imprenta pide CMYK, que conviertan ellos y prueben un ejemplar antes
  del tiraje.
- El QR lleva a defensa-penal.html. Probarlo con un celular en la prueba.

## Tarjeta personal — `tarjeta-imprenta.pdf`
- Medida final (corte): **90 x 50 mm**. Frente oscuro y dorso claro.
- El PDF mide 96 x 56 mm: incluye **3 mm de sangrado** por lado.
- Papel sugerido: 350 g mate, con laminado mate opcional.
- El QR lleva a la página de inicio.

## Medición
Los QR llevan `utm_source=folleto` y `utm_source=tarjeta`. Quien escanea y
escribe por WhatsApp desde la web manda el mensaje con "Tengo su folleto." o
"Tengo su tarjeta." al final. Así se sabe qué consultas vienen de cada impreso.

## Editar
Los diseños se generan desde `fuente/folleto.html` y `fuente/tarjeta.html`
(mismos colores y tipografías que la web). Para regenerar los PDF hace falta
Playwright con Chromium.
