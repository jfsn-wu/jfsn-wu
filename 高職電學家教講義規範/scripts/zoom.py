#!/usr/bin/env python3
# 用法：python3 tools/zoom.py ch10 tutor out.png  page:x0:y0:x1:y1 [page:x0:y0:x1:y1 ...]   （座標是頁面比例 0~1）
# 把幾個區塊放大（170 dpi）後直排成一張圖，用來檢查標註圖有沒有互相壓到
import sys,subprocess,os,tempfile
from PIL import Image
ch,ed,out=sys.argv[1:4]; pdf='/home/claude/elx/%s/main-%s.pdf'%(ch,ed)
crops=[]
for spec in sys.argv[4:]:
    p,x0,y0,x1,y1=spec.split(':'); d=tempfile.mkdtemp()
    subprocess.run(['pdftoppm','-png','-r','170','-f',p,'-l',p,pdf,d+'/p'],check=True)
    im=Image.open(d+'/'+sorted(os.listdir(d))[0]); w,h=im.size
    crops.append(im.crop((int(w*float(x0)),int(h*float(y0)),int(w*float(x1)),int(h*float(y1)))))
cols=2 if len(crops)>1 else 1
cw=max(c.size[0] for c in crops); rows=(len(crops)+cols-1)//cols
hs=[max(c.size[1] for c in crops[r*cols:(r+1)*cols]) for r in range(rows)]
o=Image.new('RGB',(cw*cols,sum(hs)),'white'); y=0
for r in range(rows):
    for k,c in enumerate(crops[r*cols:(r+1)*cols]): o.paste(c,(k*cw,y))
    y+=hs[r]
o.save(out); print(out,o.size)
