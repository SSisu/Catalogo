"""Dibuja el estampado de hojas y la sombra de la portada: logo/estampado.svg y logo/sombra.svg."""
import math, os
AQUI = os.path.dirname(os.path.abspath(__file__))
VERDE, ARCILLA, ROSA, TEJA, LUZ = '#788356', '#c57e58', '#d78791', '#a9603f', '#f9e9db'
NERVIO = {VERDE: '#5d6740', ARCILLA: '#a5623f', ROSA: '#b9616e', TEJA: '#84452b'}

def punto(p, t):
    u = 1 - t
    return [u**3*p[0][i] + 3*u*u*t*p[1][i] + 3*u*t*t*p[2][i] + t**3*p[3][i] for i in (0, 1)]

def suave(pts):
    """Curva cerrada que pasa por los puntos, con las dos puntas marcadas."""
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for a, b in zip(pts[1:], pts[2:]):
        d += f'Q{a[0]:.1f} {a[1]:.1f} {(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2:.1f}'
    return d + 'Z'

def hoja(base, c1, c2, punta, ancho, color, nervio=True):
    p, n, izq, der = (base, c1, c2, punta), 16, [], []
    for k in range(n + 1):
        t = k / n
        x, y = punto(p, t)
        a, b = punto(p, max(0, t - .01)), punto(p, min(1, t + .01))
        L = math.hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = -(b[1]-a[1]) / L, (b[0]-a[0]) / L
        w = ancho * math.sin(math.pi * t**.85) ** 1.15
        izq.append((x + nx*w, y + ny*w)); der.append((x - nx*w, y - ny*w))
    s = f'<path fill="{color}" d="{suave(izq + der[::-1][1:] + [izq[0]])}"/>'
    if nervio:
        m = [punto(p, t / 40) for t in range(4, 33)]
        s += f'<path fill="none" stroke="{NERVIO[color]}" stroke-width="2.5" stroke-linecap="round" d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in m) + '"/>'
    return s

def tallo(d, color=ARCILLA, w=5):
    return f'<path fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" d="{d}"/>'

def boton(x, y, r, color):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'

dib = [
    tallo('M300 800C306 660 288 540 300 400C306 320 300 240 304 190'),
    # eje central, de abajo arriba
    hoja((300, 745), (270, 600), (130, 660), (22, 505), 74, VERDE),
    hoja((302, 790), (345, 640), (470, 705), (585, 560), 72, ARCILLA),
    hoja((297, 560), (262, 425), (140, 460), (50, 312), 68, ROSA),
    hoja((298, 612), (330, 470), (470, 510), (556, 372), 64, VERDE),
    hoja((299, 385), (262, 250), (150, 290), (82, 148), 60, ARCILLA),
    hoja((301, 432), (335, 300), (450, 335), (528, 188), 60, ROSA),
    hoja((303, 225), (225, 170), (235, 60), (165, -20), 48, VERDE),
    hoja((302, 268), (395, 220), (365, 90), (438, -5), 54, TEJA),
    # hojas que entran por los bordes
    hoja((-30, 470), (20, 420), (-10, 330), (40, 262), 30, TEJA),
    hoja((632, 480), (580, 430), (610, 340), (572, 268), 30, ARCILLA),
    hoja((-40, 190), (30, 170), (20, 70), (90, -10), 40, ROSA),
    hoja((640, 190), (570, 160), (590, 70), (520, -20), 40, VERDE),
    hoja((-20, 800), (60, 790), (70, 720), (165, 735), 26, ROSA),
    hoja((620, 800), (550, 800), (530, 730), (432, 742), 26, TEJA),
    boton(190, 548, 11, TEJA), boton(40, 640, 12, ARCILLA), boton(572, 660, 12, ROSA),
    boton(190, 362, 11, VERDE), boton(212, 196, 10, ROSA), boton(452, 212, 10, VERDE),
    boton(505, 84, 9, ARCILLA), boton(118, 88, 9, TEJA), boton(300, 90, 11, ROSA),
]
with open(f'{AQUI}/logo/estampado.svg', 'w') as f:
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 760" preserveAspectRatio="xMidYMid slice"><rect x="-900" y="-900" width="2400" height="2600" fill="{LUZ}"/>{"".join(dib)}</svg>')

h = lambda *a: hoja(*a, VERDE, False)
som = [tallo('M-20 60C70 130 130 190 170 330', VERDE, 6),
       h((40, 105), (90, 60), (170, 90), (250, 30), 32), h((95, 155), (150, 130), (220, 190), (300, 170), 32),
       h((60, 125), (20, 190), (60, 270), (30, 350), 32), h((140, 225), (200, 230), (230, 300), (310, 320), 28),
       h((165, 300), (150, 370), (200, 420), (180, 500), 28)]
with open(f'{AQUI}/logo/sombra.svg', 'w') as f:
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 520"><filter id="b" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/></filter><g filter="url(#b)" opacity=".5">{"".join(som)}</g></svg>')
