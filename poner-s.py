# Pone la S del logo en las fotos, tal como Esther la dejó en Canva (página de 1080 x 1440).
# Posición, opacidad, color y halo están en logo/posicion-s.json.
# Parte de fotos/NOMBRE.jpg, sin logo, y crea las que usa la web:
# fotos/NOMBRE-s.jpg y mini/NOMBRE-s.jpg (ficha) y mini/NOMBRE-l.jpg (listado).
# En el listado la foto va algo recortada ("recorte": izquierda, arriba y tamaño) y la S se pone después, para que quede entera y en el mismo sitio en todas.
import json,os
import numpy as np
from PIL import Image
R=os.path.dirname(os.path.abspath(__file__))+'/'
P=json.load(open(R+'logo/posicion-s.json'));S=Image.open(R+'logo/simbolo.png').convert('RGBA')
rgb=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
def halo(i,h):  # degradado circular de Canva: "radio" llega a la esquina del cuadro y "borde" es donde acaba el círculo
    k=i.width/1080;a=np.asarray(i).astype(float);y,x=np.mgrid[:i.height,:i.width]
    r=np.hypot(x+.5-h['x']*k,y+.5-h['y']*k)/k;d=r/h['radio'];p=[q[0] for q in h['puntos']]
    al=(np.interp(d,p,[q[2] for q in h['puntos']])*(r<=h['borde']))[...,None]
    c=np.stack([np.interp(d,p,[rgb(q[1])[j] for q in h['puntos']]) for j in range(3)],-1)
    return Image.fromarray((a*(1-al)+c*al).round().clip(0,255).astype('uint8'))
def poner(i,v):
    k=i.width/1080
    if v.get('halo'):i=halo(i,P['halo'])
    s=np.array(S)
    if 'color' in v:m=s[...,0]<0x60;s[m,:3]=rgb(v['color'])
    s[...,3]=(s[...,3]*P['opacidad']).round();s=Image.fromarray(s).resize((round(P['ancho']*k),round(P['alto']*k)),Image.LANCZOS)
    i.paste(s,(round(v['x']*k),round(v['y']*k)),s);return i
for n,v in P['fotos'].items():
    o=Image.open(R+'fotos/'+n+'.jpg').convert('RGB');x,y,l=v['recorte'];w,h=o.size
    i=poner(o.copy(),v);i.save(R+'fotos/'+n+'-s.jpg',quality=86,progressive=True)
    i.resize((900,1200),Image.LANCZOS).save(R+'mini/'+n+'-s.jpg',quality=87,progressive=True)
    i=poner(o.crop((round(x*w),round(y*h),round((x+l)*w),round((y+l)*h))).resize((1800,2400),Image.LANCZOS),v)
    i.resize((900,1200),Image.LANCZOS).save(R+'mini/'+n+'-l.jpg',quality=87,progressive=True)
