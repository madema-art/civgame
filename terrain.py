import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image,ImageDraw
rng=np.random.default_rng(37)
H,W=1460,2720
y,x=np.indices((H,W),dtype=np.float32)
def noise(s):
 a=gaussian_filter(rng.standard_normal(x.shape,dtype=np.float32),s)
 return a/a.std()
n=noise(13)
fine=noise(2)
river=1310+85*np.sin(y/151)+11*np.sin(y/23)+6*np.sin(y/9)
d=abs(x-river)
sea=280-y*.13+65*np.sin(y/270)+n*4-x
lake=1-((x-1340)/118)**2-((y-1440)/360)**2
water=np.maximum.reduce([sea, lake*100,7-d])
hills=np.exp(-((d-415)/225)**2)
z=(noise(55)*33+n*9+fine*1.4+noise(.6)*.33+98)*hills+fine*.42+n*2+np.minimum(d/10,30)
z=np.where(water>0,0,z)
dy,dx=np.gradient(z)
shade=np.clip(.95+.24*dx+.32*dy,.46,1.45)
green=np.clip(1-d/305+.15*n+.055*fine,0,1)
green=np.maximum(green,np.clip((940-x)/700+.17*n+.055*fine,0,.85))
c=np.array([207,170,107])+np.clip((z-60)/120,0,1)[:,:,None]*[4,13,41]+green[:,:,None]*[-128,-38,-51]
c*=shade[:,:,None]
c=np.where((water>0)[:,:,None],[45,124,136]+np.exp(-np.maximum(water,0)/21)[:,:,None]*[80,64,39]+fine[:,:,None]*3,c)
im=Image.fromarray(c.clip(0,255).astype('uint8'))
p=ImageDraw.Draw(im,'RGBA')
for j,i in sorted(zip(rng.integers(12,H-8,115000),rng.integers(8,W-10,115000))):
 if water[j,i]>-3 or green[j,i]<rng.uniform(.23,1.28):continue
 r=int(rng.integers(2,6))
 p.ellipse((i-r,j-2,i+r+5,j+3),(43,35,22,98))
 p.ellipse((i-r,j-2*r,i+r,j),(39,62,43,238))
 p.ellipse((i-r,j-2*r,i+1,j-r+1),(115,138,62,215))
im.save('valley.webp',quality=84)
