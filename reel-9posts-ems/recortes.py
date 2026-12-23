import numpy as np
from PIL import Image
from scipy import ndimage as nd
im=np.asarray(Image.open('img/cereja-foto.png').convert('RGB')).astype(float)
h,w,_=im.shape
bg=np.median(np.concatenate([im[:40].reshape(-1,3),im[-40:].reshape(-1,3)]),0);print(im.shape,bg)
# fundo cinza: distancia de croma + luminancia
d=np.abs(im-bg).max(2); sat=im.max(2)-im.min(2)
lb=nd.gaussian_filter(np.where(sat<10,im.mean(2),221),40)
m=np.maximum(sat*1.2,np.abs(im.mean(2)-lb)); a=np.clip((m-22)/50,0,1)
solid=nd.binary_fill_holes(nd.binary_opening(a>.6,iterations=2)|(a>.9))
lab,n=nd.label(solid); sz=nd.sum(solid,lab,range(1,n+1)); solid=lab==(np.argmax(sz)+1)
# furos: so preenche os pequenos (reflexos), nao o vao entre os cabinhos
base=nd.binary_dilation(solid,iterations=3)
raw=(a>.6)&base
holes=nd.binary_fill_holes(raw)&~raw
l,n=nd.label(holes)
s=nd.sum(holes,l,range(1,n+1)); print(sorted(s)[-5:])
for i,v in enumerate(s,1):
    if v<60000: raw[l==i]=True
A=np.where(nd.binary_erosion(raw,iterations=2),1,a*nd.binary_dilation(raw,iterations=2))
A=nd.gaussian_filter(A,.8)
F=(im-bg*(1-A[...,None]))/np.maximum(A[...,None],.05); F=np.clip(F,0,255)
o=Image.fromarray(np.dstack([F,A*255]).astype('uint8')); bb=Image.fromarray((A*255).astype('uint8')).point(lambda v:255 if v>20 else 0).getbbox(); print(bb)
o=o.crop(bb); o.save('img/par.png'); print(o.size)
t=Image.new('RGB',(o.width*2,o.height),'#6225d8'); t.paste('#fffbde',(o.width,0,o.width*2,o.height)); t.paste(o,(0,0),o); t.paste(o,(o.width,0),o); t.crop((0,700,2078,1280)).save('chk.png')
r=np.asarray(Image.open('img/rembg.png'))[...,3]/255.
yy=np.arange(h)[:,None]
stem=np.clip((r-.35)/.4,0,1)*(yy<1165)
A2=np.maximum(A,stem)
F=(im-bg*(1-A2[...,None]))/np.maximum(A2[...,None],.05); F=np.clip(F,0,255)
rgba=np.dstack([F,A2*255]).astype('uint8')
P='/home/user/Dornizon-/reel-9posts-ems/assets/'
par=Image.fromarray(rgba).crop((495,325,1560,1622)); par.save(P+'par.png')
# uma cereja so: metade direita (divisa no ponto de contato)
X=1024
s1=rgba.copy(); s1[:,:X,3]=0; s1[:462,:,3]=0
Image.fromarray(s1).crop((X-2,455,1560,1622)).save(P+'uma.png')
fr=s1.copy(); fr[:1160,:,3]=np.where(True,fr[:1160,:,3],0)
Image.open('img/cereja-foto.png').convert('RGB').resize((1200,1200),3).save(P+'foto.jpg',quality=90)
# reticula de pontos em cor chapada a partir do recorte
def ret(crop,size,cell,cor,out):
    c=Image.fromarray(s1).crop(crop).resize(size,3); q=np.asarray(c).astype(float)
    al=q[...,3]/255; lum=q[...,:3].mean(2)/255
    v=np.clip((lum-.07)/.6,0,1)**1.15*al+0.10*al*(al>.5)
    v=nd.gaussian_filter(v,cell/3)
    H,W=v.shape; S=2; Y,Xx=np.mgrid[0:H*S,0:W*S]/S
    th=np.pi/4; u=(Xx*np.cos(th)+Y*np.sin(th))/cell; w=(-Xx*np.sin(th)+Y*np.cos(th))/cell
    du=u-np.round(u); dw=w-np.round(w)
    cx=(np.round(u)*np.cos(th)-np.round(w)*np.sin(th))*cell; cy=(np.round(u)*np.sin(th)+np.round(w)*np.cos(th))*cell
    val=v[np.clip(cy,0,H-1).astype(int),np.clip(cx,0,W-1).astype(int)]*((cx>=0)&(cx<W)&(cy>=0)&(cy<H))
    rad=.72*np.sqrt(np.clip(val,0,1)); m=np.clip((rad-np.hypot(du,dw))*cell*S,0,1)*(val>.03)
    o=np.zeros((H*S,W*S,4),'uint8'); o[...,:3]=cor; o[...,3]=m*255
    Image.fromarray(o).resize((W,H),3).save(P+out)
ret((990,1010,1580,1650),(1240,1345),22,(221,52,168),'reticula.png')
t=Image.new('RGB',(2200,1300),'#6225d8'); x=0
for f in('par.png','uma.png','reticula.png'):
    i=Image.open(P+f); i.thumbnail((1000,1300)); t.paste(i,(x,0),i); x+=i.width
t.thumbnail((1500,1500)); t.save('chk.png')

# fundo: foto da Emi ancorada embaixo, parede estendida pra cima
e=Image.open('img/emi.png').convert('RGB'); k=1250/880; e=e.resize((1250,int(1166*k)),3)
W0,H0=1160,2060; ox=70; e=e.crop((ox,0,ox+W0,e.height)); top=H0-e.height
row=np.asarray(e)[2:26].astype(float).mean(0); row=nd.gaussian_filter1d(row,60,axis=0)
g=np.repeat(row[None],top+60,0); g*=np.linspace(.90,1,top+60)[:,None,None]; g+=np.random.default_rng(1).normal(0,1.6,g.shape[:2])[...,None]
can=np.zeros((H0,W0,3)); can[top:]=np.asarray(e); m=np.linspace(1,0,60)[:,None,None]
can[:top]=g[:top]; can[top:top+60]=g[top:]*m+can[top:top+60]*(1-m)
Image.fromarray(np.clip(can,0,255).astype('uint8')).save(P+'fundo.jpg',quality=92)
n=np.random.default_rng(2).normal(128,60,(512,512)); Image.fromarray(np.clip(n,0,255).astype('uint8')).save(P+'grao.png')
