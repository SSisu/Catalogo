# Pone la S del logo en las fotos. La posición (izquierda y borde inferior, en partes de la foto) está en logo/posicion-s.json.
# Las posiciones, el color y la transparencia son los que Esther dejó en Canva.
# Parte de fotos/NOMBRE.jpg, sin logo, y crea fotos/NOMBRE-s.jpg y mini/NOMBRE-s.jpg, que son las que usa la web.
import json,os
from PIL import Image
R=os.path.dirname(os.path.abspath(__file__))+'/'
P=json.load(open(R+'logo/posicion-s.json'));s=Image.open(R+'logo/simbolo.png').convert('RGBA')
OPACIDAD=.58
s.putalpha(s.getchannel('A').point(lambda v:round(v*OPACIDAD)))
for n,(x,y) in P.items():
    i=Image.open(R+'fotos/'+n+'.jpg').convert('RGB');i.paste(s,(round(x*i.width),round(y*i.height)-s.height),s)
    i.save(R+'fotos/'+n+'-s.jpg',quality=86,progressive=True)
    i.resize((900,1200),Image.LANCZOS).save(R+'mini/'+n+'-s.jpg',quality=87,progressive=True)
