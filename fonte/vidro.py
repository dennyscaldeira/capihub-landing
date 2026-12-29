# Gera img/vidro1..4.webp: luz desfocada vista através de vidro canelado.
import pathlib
import numpy as np
RAIZ=str(pathlib.Path(__file__).resolve().parent.parent)
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
rng=np.random.default_rng(3)
def lin(h):
    c=np.array([int(h[i:i+2],16)/255 for i in(1,3,5)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
W,H,FL=1680,1080,56           # 2x: cada canelura mede 28px na página
M=320                         # sobra lateral para a refração
y,x=np.mgrid[0:H,-M:W+M].astype(float);X=x/W;Y=y/H
g=lambda d,s:np.exp(-(d/s)**2)
def elip(cx,cy,rx,ry): return (np.hypot((X-cx)/rx,(Y-cy)/ry)-1)
def poe(img,cor,a): return img+lin(cor)*a[...,None]
def some(img,cor,a): return img*(1-a[...,None])+lin(cor)*a[...,None]
pe=lambda a,b:np.clip((Y-a)/(b-a),0,1)**2*(3-2*np.clip((Y-a)/(b-a),0,1))
def cena(n):
    im=np.zeros(X.shape+(3,))+lin('#04060f')
    if n==1:   # arco
        d=elip(.56,.86,.36,.62);esq=1/(1+np.exp((X-.6)/.05))
        im=poe(im,'#1a2bff',g(d,.42)*.9); im=poe(im,'#1fb6ff',g(d+.02,.2)*.9*(1-.4*esq))
        im=some(im,'#12d8c0',g(d+.02,.17)*g(X-.66,.12)*.8); im=some(im,'#b9ff2b',np.clip(g(d,.15)*g(X-.80,.12)*1.3,0,1)*np.clip(1.5-1.5*Y,0,1)**.5)
        im=poe(im,'#eaf6ff',g(d+.01,.06)*g(X-.50,.12)*.45)
        im=some(im,'#02040c',np.clip(g(elip(.52,.86,.2,.34)+1,1.0),0,1)*.9)
    if n==2:   # onda em S
        c=.60+.17*np.sin(Y*5.2+.5);d=X-c
        im=poe(im,'#2230ff',g(d+.14,.17)*1.1); im=poe(im,'#14a8f0',g(d,.085)*1.0)
        im=some(im,'#b9ff2b',np.clip(g(d-.12,.075)*g(Y-.20,.32)*1.2,0,1)); im=poe(im,'#dff3ff',g(d-.02,.03)*g(Y-.42,.2)*.55)
        im=poe(im,'#1420a0',g(X-1.0,.12)*.9);im=poe(im,'#2b3dff',g(X-.08,.1)*g(Y-.1,.35)*.7)
    if n==3:   # dois feixes que se cruzam
        a=X-(.30+.42*Y);b=X-(.92-.48*Y)
        im=poe(im,'#2b3dff',g(a,.15)*1.2); im=poe(im,'#2b3dff',g(b,.13)*.8); im=poe(im,'#17c2e6',g(b,.065)*1.05)
        im=poe(im,'#c9d6ff',g(a-.01,.035)*g(Y-.42,.22)*.45); im=some(im,'#b9ff2b',np.clip(g(b-.04,.06)*g(Y-.05,.3)*1.15,0,1))
        im=some(im,'#03040d',g(X-.55,.07)*g(Y-.05,.24)*.9)
    if n==4:   # AutoPrime: azul e menta
        d=elip(.40,.10,.40,.66)
        im=poe(im,'#2388ff',g(d,.32)*.85); im=poe(im,'#4a3aff',g(d+.05,.3)*g(X-.12,.22)*.8)
        im=some(im,'#00e6b0',np.clip(g(d,.2)*g(X-.80,.17)*1.1,0,1)); im=poe(im,'#e2fff7',g(d,.06)*g(X-.62,.12)*.4)
        im=poe(im,'#00b8cf',g(X-.98,.10)*g(Y-.25,.4)*.6)
        im=some(im,'#000511',np.clip(g(elip(.36,.12,.22,.36)+1,1.05),0,1)*.88)
    return gf(im,(26,10,0))
def vidro(n):
    im=cena(n);yy,xx=np.mgrid[0:H,0:W].astype(float)
    u=((xx+.5)%FL)/FL-.5;cx=xx-u*FL
    # lente: cada canelura enxerga uma fatia mais larga da cena, com curva nas bordas
    sx=cx+FL*(3.1*u+5.2*u**3)+M; sy=yy+14*np.sin(np.pi*u)
    o=np.stack([mc(im[...,k],[sy,sx],order=1,mode='nearest') for k in range(3)],-1)
    v=u+.5
    som=1-.62*np.exp(-v/.13)-.26*np.exp(-(1-v)/.05)          # sombra no vinco
    som*=.88+.3*np.exp(-((v-.66)/.24)**2)
    o=o*som[...,None]
    lum=o.mean(2,keepdims=True)
    o+=(np.exp(-((v-.955)/.022)**2))[...,None]*(o*.75+lin('#5f7cff')*.012)   # fio de luz
    o*=(1-.86*np.clip((yy/H-.44)/.42,0,1)**1.1)[...,None]                   # base escura para o texto
    o+=lin('#070c22')*.5*(yy/H)[...,None]
    o=o/(1+np.maximum(o-.75,0));s=np.where(o<=.0031308,12.92*o,1.055*np.clip(o,0,1)**(1/2.4)-.055)
    r=gf(rng.normal(size=(H,W)),.6);r/=r.std();s+=r[...,None]*.014*(.35+s.mean(2,keepdims=True))
    p=Image.fromarray((np.clip(s,0,1)*255+.5).astype('uint8'));p.save(RAIZ+f'/img/vidro{n}.webp',quality=80,method=6);return p
if __name__=='__main__':
    ps=[vidro(n).resize((840,540)) for n in(1,2,3,4)];c=Image.new('RGB',(1690,1090))
    for i,p in enumerate(ps): c.paste(p,((i%2)*850,(i//2)*550))
    c.save(RAIZ+'/previa-vidro.png')
