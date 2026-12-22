# Pasa las piezas de acuarela de Diana & Marco a azul porcelana y saca el papel repujado del sobre propio.
from PIL import Image, ImageFilter
import numpy as np, colorsys, sys
B='../boda-diana-laura-y-marco-antonio/assets/'
STOPS=[(0,(28,56,76)),(.3,(44,80,104)),(.55,(95,148,180)),(.78,(177,202,211)),(1,(250,248,243))]
def grad(l):
    xs=[s[0] for s in STOPS]; return np.stack([np.interp(l,xs,[s[1][c] for s in STOPS]) for c in range(3)],-1)
def azul(src,dst,oro=False,w=None):
    im=Image.open(B+src).convert('RGBA'); a=np.asarray(im).astype(float); rgb=a[...,:3]
    l=(rgb@[.3,.59,.11])/255; sat=(rgb.max(-1)-rgb.min(-1))/255
    l2=np.clip(l-sat*.55*(l>.45),0,1); out=grad(l2)
    if oro: # los anillos conservan su dorado
        r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]; k=np.clip((r-g*1.05)/18,0,1)*np.clip((r-b-30)/30,0,1); out=out*(1-k[...,None])+rgb*k[...,None]
    im=Image.fromarray(np.dstack([out,a[...,3]]).clip(0,255).astype('uint8'),'RGBA')
    if w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save('arte/'+dst,quality=88)
azul('it-civil.webp','registro-civil.webp',oro=True)
azul('it-comida.webp','comida.webp')
azul('ramo-rosas.webp','ramo-rosas.webp'); azul('ramo-peonias.webp','ramo-peonias.webp'); azul('rama-eucalipto.webp','rama.webp')
s=Image.open('sobre.jpg').convert('RGB'); W,H=s.size
ivory=Image.new('RGB',(W,H),(251,248,243)); s=Image.blend(s,ivory,.32)
s.crop((0,0,W,round(H*.33))).save('arte/relieve-a.webp',quality=84)
s.crop((0,round(H*.62),W,H)).save('arte/relieve-b.webp',quality=84)
