import numpy as np
from PIL import Image
P='/mnt/project-files/catalogo/';U='/mnt/user-data/uploads/'
N=['grandes-formatos','corazones','flores-y-ovalos','dorados','girasoles','naranja-y-oro','colgantes-de-color','mini-flores','mini-botones','blanco-y-fucsia']
HI={'grandes-formatos':'9e1d2e64','flores-y-ovalos':'705c7cd9','dorados':'740eb030'}
BOX={'dorados':(.145,.165,.778,.798),'grandes-formatos':(.06,.108,.952,1)}
MINI={'grandes-formatos':(.05,.29,.9),'corazones':(0,.25,1),'flores-y-ovalos':(.05,.3,.9),'dorados':(.07,.18,.86),'girasoles':(.06,.3,.91),'naranja-y-oro':(.12,.34,.807),'colgantes-de-color':(.255,.32,.52),'mini-flores':(.04,.64,.43),'mini-botones':(0,.372,.567),'blanco-y-fucsia':(.16,.08,.63)}  # x, y, ancho de la miniatura cuadrada
lin=lambda x:np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.maximum(x,1e-9)**(1/2.4)-.055)
def med(i):
    i=i.resize((384,512));h=np.asarray(i.convert('HSV')).astype(int);a=np.asarray(i)
    H=h[...,0]*360/255;s=h[...,1]/255;v=h[...,2]/255
    c=(H>12)&(H<30)&(s>.33)&(s<.62)&(v>.38);w=(H>12)&(H<45)&(s>.06)&(s<.3)&(v>.42);w[:200]=False
    return np.median(a[c],0),np.median(a[w],0)
TC,TW=np.array([188,150,119.]),np.array([213,201,188.])
def curva(i):
    c,w=med(i);g=(lin(TC/255)/lin(c/255))**.65*(lin(TW/255)/lin(w/255))**.35
    x=lin(np.arange(256)/255)[:,None]*g
    k=.5;t=np.maximum(x-k,0)/(1-k);tw=np.maximum(1,(g-k)/(1-k));y=np.where(x>k,k+(1-k)*t*(1+t/tw**2)/(1+t),x)  # hombro suave: conserva detalle en los blancos
    return np.clip(srgb(y)*255+.5,0,255).astype(np.uint8),g
ap=lambda i,L:Image.merge('RGB',[ch.point(L[:,k].tolist()) for k,ch in enumerate(i.split())])
S=Image.new('RGB',(2000,1340),'white');V=Image.new('RGB',(2000,1340),'white')
for k,n in enumerate(N):
    o=Image.open(P+'originales/'+n+'.jpg').convert('RGB');L,g=curva(o)
    b=Image.open(U+HI[n]+'-image.jpg').convert('RGB') if n in HI else o
    if n=='dorados':   # portada para ordenador y para movil
        u=b.width/1659
        for f,c,w in(('portada',(0,1010,1659,1840),2400),('portada-movil',(330,1000,1130,2200),1200)):
            h=ap(b.crop([int(v*u) for v in c]),L);h.resize((w,int(w*h.height/h.width)),Image.LANCZOS).save(P+'fotos/'+f+'.jpg',quality=86)
    if n in BOX:
        W,H=b.size;b=b.crop([int(v*(W,H)[j%2]) for j,v in enumerate(BOX[n])])
    if b.width>1500:b=b.resize((1500,2000),Image.LANCZOS)
    r=ap(b,L);r.save(P+'fotos/'+n+'.jpg',quality=91)
    x,y,w=MINI[n];W,H=r.size;m=r.crop((int(x*W),int(y*H),int((x+w)*W),int(y*H+w*W)));m.thumbnail((1000,1000),Image.LANCZOS);m.save(P+'mini/'+n+'.jpg',quality=90)
    a=med(r);print(n,r.size,'gan',g.round(2),'carton',a[0],'madera',a[1],'quemado%',round((np.asarray(r).min(2)>=253).mean()*100,2))
    S.paste(r.resize((390,520)),(400*(k%5),670*(k//5)));V.paste(o.resize((390,520)),(400*(k%5),670*(k//5)))
S.save('/tmp/t/desp.png');V.save('/tmp/t/antes.png')
