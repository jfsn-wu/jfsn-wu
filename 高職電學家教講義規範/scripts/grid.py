#!/usr/bin/env python3
# 用法：python3 tools/grid.py ch11 out.png figQlA figQoA ...   （可加 x0,y0,x1,y1 範圍：figQsA:-3,-3,7,3）
# 把電路圖疊上座標格線（每 0.5 一格、整數標數字），用來決定圖標詳解的標註位置
import sys,subprocess,os
ch=sys.argv[1]; out=sys.argv[2]; d='/home/claude/elx/'+ch
body=[]
for spec in sys.argv[3:]:
    name,_,rng=spec.partition(':'); x0,y0,x1,y1=[float(v) for v in (rng or '-4,-4,3,3').split(',')]
    g=r'\draw[gray!35,opacity=0.5,line width=0.2pt,step=0.5] (%g,%g) grid (%g,%g);'%(x0,y0,x1,y1)
    g+=r'\draw[blue!45,opacity=0.5,line width=0.3pt,step=1] (%g,%g) grid (%g,%g);'%(x0,y0,x1,y1)
    g+=''.join(r'\node[blue,font=\tiny,below] at (%d,%g){%d};'%(x,y0,x) for x in range(int(x0),int(x1)+1))
    g+=''.join(r'\node[blue,font=\tiny,left] at (%g,%d){%d};'%(x0,y,y) for y in range(int(y0),int(y1)+1))
    body.append(r'\noindent\fbox{\%s[{%s}]}\ {\tiny %s}\par\medskip'%(name,g,name))
pre=open(d+'/main-tutor.tex').read().split(r'\begin{document}')[0]
open(d+'/grid.tex','w').write(pre+'\\begin{document}\\pagestyle{empty}\n'+'\n'.join(body)+'\n\\end{document}\n')
r=subprocess.run(['xelatex','-interaction=nonstopmode','grid.tex'],cwd=d,capture_output=True,text=True)
if 'Output written' not in r.stdout: print(r.stdout[-1500:]); sys.exit(1)
subprocess.run(['pdftoppm','-png','-r','100',d+'/grid.pdf',out[:-4]],check=True)
print([f for f in sorted(os.listdir(os.path.dirname(out))) if os.path.basename(out[:-4]) in f])
