import pathlib
import numpy as np
RAIZ=str(pathlib.Path(__file__).resolve().parent.parent)
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
rng=np.random.default_rng(7)
def lin(h):
    c=np.array([int(h[i:i+2],16)/255 for i in(1,3,5)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
BG,DEEP,AZ,CI,VE,BR=map(lin,('#05060c','#0b1470','#2b3dff','#12b4e0','#b9ff2b','#f2ffe0'))
def salvar(img,nome,grao,q=86):
    img=1-np.exp(-img*1.15)*(1-0) if False else np.clip(img,0,None); img=img/(1+np.maximum(img-.8,0)) 
    s=np.where(img<=.0031308,12.92*img,1.055*np.clip(img,0,1)**(1/2.4)-.055)
    lum=s.mean(2,keepdims=True)
    n=gf(rng.normal(size=s.shape[:2]),.55);n/=n.std()
    s=s+n[...,None]*grao*(.18+np.minimum(lum*1.9,1))
    Image.fromarray((np.clip(s,0,1)*255+.5).astype('uint8')).save(RAIZ+f'/img/{nome}.webp',quality=q,method=6)
def ramp(t,stops):
    xs=[a for a,_ in stops];return np.stack([np.interp(t,xs,[c[k] for _,c in stops]) for k in range(3)],-1)
def arco(W=2400,H=1200):
    y,x=np.mgrid[0:H,0:W].astype(float);top=560;R=1380;dx=x-W/2;d=np.hypot(dx,y-(top+R))-R;u=dx/(W/2)
    cor=ramp(u,[(-.8,DEEP),(-.42,AZ),(-.14,CI*.75+AZ*.4),(.1,CI*.6+VE*.55),(.2,VE*.8+CI*.2),(.42,CI*.5+AZ*.6),(.62,AZ),(.9,DEEP)])
    cor=gf(cor,(0,95,0));
    cor2=ramp(u,[(-.7,DEEP),(-.2,AZ),(.12,AZ*.7+CI*.5),(.5,AZ),(.8,DEEP)])
    f=np.exp(-(np.abs(u-.03)/.50)**2.6); pico=np.exp(-((u-.07)/.24)**2)
    T=132;ins=1/(1+np.exp(d/1.3)); faixa=ins/(1+np.exp(-(d+T)/5))*(.10+1.25*np.clip((d+T)/T,0,1)**2.2)
    out=np.maximum(d,0)
    img=np.zeros((H,W,3))+BG
    img+=cor*(faixa*f*1.05)[...,None]
    img+=BR*(np.exp(-(d/4.2)**2)*(f*.18+pico*.95)*f)[...,None]
    img+=cor*(np.exp(-out/15)*(1-ins)*(f*.35+pico*.55)*f)[...,None]
    img+=cor2*((np.exp(-out/60)*.42+np.exp(-out/150)*.10)*(1-ins)*f**1.6)[...,None]
    # raios verticais
    raio=np.zeros(W)
    for c,w,a in[(560,2,.5),(735,60,.35),(860,3,.6),(985,34,.5),(1130,2,.7),(1190,70,.4),(1330,3,.8),(1475,46,.5),(1580,2,.6),(1700,60,.3),(1850,2,.5)]:
        raio+=a*np.exp(-np.abs((np.arange(W)-c)/w)**2)
    img+=cor2*(raio[None]*np.exp(-out/150)*(1-ins)*f**1.6*.10)[...,None]
    topo=np.clip(y/260,0,1);topo=topo*topo*(3-2*topo);img=BG+(img-BG)*topo[...,None]
    # arco interno
    R2=R-290;d2=np.hypot(dx,y-(top+R))-R2;f2=np.exp(-(np.abs(u)/.34)**2.4);i2=1/(1+np.exp(d2/1.2))
    img+=AZ*(np.exp(-(d2/1.6)**2)*.35*f2+i2*np.exp(d2/170)*.07*f2)[...,None]
    fim=np.clip((H-y)/320,0,1);fim=fim*fim*(3-2*fim);img=BG+(img-BG)*fim[...,None]
    salvar(img,'arco',.026)
def aurora(W=2400,H=1500):
    y,x=np.mgrid[0:H:2,0:W:2].astype(float);x=x/W;y=y/H
    # fluxo diagonal com dobras
    c=.86-.30*(x-.5)-.62*np.maximum(x-.62,0)**1.25*1.6+.085*np.sin(x*6.4+.6)+.16*np.exp(-((x-.40)/.17)**2)
    lar=.10+.17*x+.05*np.sin(x*5+1.2)
    t=(y-c)/lar
    dobra=np.exp(-(((x-.72)*.9+(y-.86)*.8)/.085)**2)*1.15*np.clip((y-.55)*3,0,1)
    t=t-dobra
    t=t+.12*np.sin(x*13+y*6)
    g=ramp(t,[(-1.7,BG*0),(-1.1,DEEP*.55),(-.5,AZ*.62),(-.05,AZ*.95),(.32,CI*.85+AZ*.15),(.62,CI*.35+BR*.45),(.86,VE*.72+BR*.08),(1.15,VE*.35+CI*.15),(1.5,AZ*.55),(2.1,DEEP*.5),(2.9,BG*0)])
    forca=(.30+.70*np.clip((x-.08)/.75,0,1)**1.2)*np.clip((x+.10)/.35,0,1)
    g=g*forca[...,None]
    g=np.stack([gf(g[...,k],(13,17)) for k in range(3)],-1)
    g=np.stack([np.asarray(Image.fromarray(g[...,k].astype('float32')).resize((W,H),Image.BICUBIC)) for k in range(3)],-1)
    salvar(BG+np.clip(g,0,None),'aurora',.05,80)
arco();aurora()
