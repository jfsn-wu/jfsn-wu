#!/usr/bin/env python3
# 用法：python3 tools/sheet.py ch04 [tutor|student] [dpi=80] [first] [last]
# 把 PDF 每兩頁併成一張圖，存到 chNN/view/pair-XX.png，再用 Read 工具逐張看
import sys,subprocess,glob,os
from PIL import Image
d='/home/claude/elx/'+sys.argv[1]; ed=sys.argv[2] if len(sys.argv)>2 else 'tutor'; dpi=sys.argv[3] if len(sys.argv)>3 else '80'
os.makedirs(d+'/view',exist_ok=True)
for f in glob.glob(d+'/view/*.png'): os.remove(f)
cmd=['pdftoppm','-png','-r',dpi]
if len(sys.argv)>5: cmd+=['-f',sys.argv[4],'-l',sys.argv[5]]
subprocess.run(cmd+[d+'/main-'+ed+'.pdf',d+'/view/p'],check=True)
fs=sorted(glob.glob(d+'/view/p-*.png'))
for k in range(0,len(fs),2):
    a=Image.open(fs[k]); b=Image.open(fs[k+1]) if k+1<len(fs) else Image.new('RGB',a.size,'white')
    S=Image.new('RGB',(a.width*2,a.height),'white'); S.paste(a,(0,0)); S.paste(b,(a.width,0))
    name=d+'/view/pair-%s.png'%os.path.basename(fs[k])[2:-4]; S.save(name); print(name)
for f in fs: os.remove(f)
