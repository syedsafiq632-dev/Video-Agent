# Potong helaian gambar AI (s01..s22.png) -> gambar/*.jpg. Guna: python3 -I potong.py <folder helaian> <muka-depan.png> <folder output>
import sys,pathlib
from PIL import Image,ImageChops
A,cov,O=sys.argv[1],sys.argv[2],pathlib.Path(sys.argv[3])
def cell(s,c):
    im=Image.open(f'{A}/s{s:02d}.png').convert('RGB'); x,y=(c-1)%4*256,(c-1)//4*256
    im=im.crop((x+2,y+2,x+254,y+254))
    box=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255*(v>12)).getbbox()
    im=im.crop(box); n=max(im.size)+8; q=Image.new('RGB',(n,n),'white'); q.paste(im,((n-im.width)//2,(n-im.height)//2)); return q
def r(s,a,b): return [(s,c) for c in range(a,b+1)]
CH={2:r(1,1,16)+r(2,1,3), 3:r(2,4,15), 4:r(2,16,16)+r(3,1,16)+r(4,1,1), 5:r(4,2,16)+r(5,1,5), 6:r(5,6,16)+r(6,1,9),
 7:r(6,10,16)+r(7,1,16), 8:r(8,1,14), 9:r(8,15,16)+r(9,1,16)+r(10,1,5), 10:r(10,6,16)+r(11,1,12), 11:r(11,13,16)+r(12,1,14),
 12:r(12,15,16)+r(13,1,16)+r(14,1,8), 13:r(14,9,15)+r(15,1,16)+r(16,1,16)+r(17,1,5),
 15:r(17,6,14)+[(13,11),(17,16),(18,1)], 16:r(18,2,13),
 'n':[(13,3),(2,16),(2,10),(4,7),(17,10),(8,1),(3,8),(5,4),(2,7),(4,4)]}
for k,L in CH.items():
    for j,(s,c) in enumerate(L): cell(s,c).save(O/f'{k}-{j}.jpg',quality=90)
for i in range(16):
    im=Image.open(f'{A}/s{19+i//4:02d}.png').convert('RGB'); x,y=i%4%2*512,i%4//2*512
    im.crop((x+8,y+8,x+504,y+504)).save(O/f'op-{i}.jpg',quality=90)
c=Image.open(cov).convert('RGB'); c.save(O/'cover.jpg',quality=92)
for n,b in {'kiki':(425,875,715,1165),'ali':(235,610,515,890),'maryam':(540,645,840,945)}.items(): c.crop(b).save(O/f'{n}.jpg',quality=92)
print(len(list(O.glob('*.jpg'))),'gambar')
