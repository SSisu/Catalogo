# Amplia x4 las fotos pequenas de originales/ con RealESRNet_x4plus (github.com/xinntao/Real-ESRGAN) en ncnn. Se ejecuta antes que igualar-fotos.py.
# net.bin son los pesos de RealESRNet_x4plus.pth en formato ncnn (float16), con el .param de realesrgan-x4plus. Adaptar las rutas.
import sys,numpy as np,ncnn
from multiprocessing import Pool
from PIL import Image
T,P=128,12
net=None
def ini():
    global net
    net=ncnn.Net();o=net.opt;o.num_threads=1;o.use_fp16_storage=o.use_fp16_packed=o.use_fp16_arithmetic=o.use_bf16_storage=False
    net.load_param('/tmp/esr/x/models/realesrgan-x4plus.param');net.load_model('/tmp/w/net.bin')
def run(j):
    k,a=j;src=np.ascontiguousarray(a.transpose(2,0,1),np.float32)/255;m=ncnn.Mat(src);ex=net.create_extractor();ex.input('data',m)
    r=np.array(ex.extract('output')[1]).transpose(1,2,0);h,w=a.shape[:2]
    return k,(r[P*4:(h-P)*4,P*4:(w-P)*4].clip(0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    N=['mini-flores','girasoles','colgantes-de-color','naranja-y-oro','corazones','mini-botones','blanco-y-fucsia'];O={};J=[];L={}
    for n in N:
        a=np.asarray(Image.open('/root/catalogo/originales/'+n+'.jpg').convert('RGB'));H,W=a.shape[:2];O[n]=np.zeros((H*4,W*4,3),np.uint8)
        b=np.pad(a,((P,P),(P,P),(0,0)),'reflect')
        for y in range(0,H,T):
            for x in range(0,W,T):J.append(((n,y,x),b[y:y+min(T,H-y)+2*P,x:x+min(T,W-x)+2*P]));L[n]=L.get(n,0)+1
    print(len(J),flush=True)
    with Pool(4,ini) as p:
        for (n,y,x),r in p.imap(run,J):
            O[n][y*4:y*4+r.shape[0],x*4:x*4+r.shape[1]]=r;L[n]-=1
            if not L[n]:Image.fromarray(O.pop(n)).save('/tmp/w/up-'+n+'.png');print(n,flush=True)
