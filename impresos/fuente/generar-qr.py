"""Genera los QR de los impresos (SVG, color de la marca).

Uso: python3 generar-qr.py   (requiere: pip install qrcode)

QR grande -> WhatsApp con el mensaje ya escrito y la marca del impreso.
QR chico  -> la web, con utm para saber de qué pieza vino la visita.
"""
from urllib.parse import quote
import qrcode

WA = 'https://wa.me/5491135913161?text='
WEB = 'https://www.beristainyasociados.com.ar/'

QRS = {
    # Folletos: WhatsApp directo
    'qr-wa-penalista.svg': WA + quote('Hola, necesito un abogado penalista. Tengo su folleto.'),
    'qr-wa-detenido.svg': WA + quote('Hola, detuvieron a un familiar y necesito un abogado. Tengo su folleto.'),
    'qr-wa-citacion.svg': WA + quote('Hola, me llegó una citación penal y necesito un abogado. Tengo su folleto.'),
    # Folletos: web
    'qr-f-penalista.svg': WEB + 'defensa-penal.html?utm_source=folleto&utm_content=penalista',
    'qr-f-detenido.svg': WEB + 'detenidos.html?utm_source=folleto&utm_content=detenido',
    'qr-f-citacion.svg': WEB + 'indagatoria.html?utm_source=folleto&utm_content=citacion',
    # Tarjetita de derechos: WhatsApp directo
    'qr-wa-derechos.svg': WA + quote('Hola, necesito un abogado penalista. Tengo su tarjeta de guardia.'),
    # Tarjeta personal: web
    'qr-tarjeta.svg': WEB + '?utm_source=tarjeta&utm_medium=impreso',
}


def svg(url, nombre, color='#1F2428'):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0)
    q.add_data(url)
    q.make(fit=True)
    m = q.get_matrix()
    n = len(m)
    rects = ''.join(f'<rect x="{x}" y="{y}" width="1.02" height="1.02"/>'
                    for y, fila in enumerate(m) for x, v in enumerate(fila) if v)
    with open(nombre, 'w') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" '
                f'shape-rendering="crispEdges"><g fill="{color}">{rects}</g></svg>')
    print(f'{nombre}: {n} módulos')


if __name__ == '__main__':
    for nombre, url in QRS.items():
        svg(url, nombre)
