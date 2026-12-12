#!/usr/bin/env python3
# 用法：python3 tools/mkA.py ch08 [figs.tex figs2.tex ...]
# 把手畫的 \newcommand{\figX}{\begin{circuitikz}…\end{circuitikz}} 自動做出寬鬆版 \figXA[標註]，寫到 chNN/figsA.tex：
# 座標放大 1.25 倍（[x=1.25cm,y=1.25cm]）、電晶體／OPA 節點 scale=1.25，元件和字的大小不變；標註用原圖的座標。
import sys,re,os,glob
ch=sys.argv[1]; d='/home/claude/elx/'+ch
K='1.25'
if len(sys.argv)>2 and re.fullmatch(r'[0-9.]+',sys.argv[2]): K=sys.argv.pop(2)   # 第二個參數可以給放大倍率（預設 1.25；圖本來就大的章節用 1.0）
files=sys.argv[2:] or [os.path.basename(f) for f in sorted(glob.glob(d+'/figs*.tex')) if not f.endswith('figsA.tex')]
TRI=r'(npn|pnp|nmos|pmos|nfet|pfet|nigfete|pigfete|nigfetd|pigfetd|nigfetebulk|pigfetebulk|njfet|pjfet|op amp)'
out=['% ====== 寬鬆版電路圖（tools/mkA.py 自動產生，圖標詳解用；不要手改） ======']; n=0
for fn in files:
    s=open(d+'/'+fn,encoding='utf8').read()
    for m in re.finditer(r'\\newcommand\{\\(fig[A-Za-z]+)\}(\[1\]\[\])?\{',s):
        name=m.group(1); i=m.end(); dep=1; j=i
        while dep:
            c=s[j]
            if c=='\\': j+=2; continue
            if c=='{': dep+=1
            elif c=='}': dep-=1
            j+=1
        body=s[i:j-1].strip()
        mm=re.match(r'\\scalebox\{[^}]*\}\{(.*)\}\s*$',body,re.S)
        if mm: body=mm.group(1).strip()
        if not body.startswith(r'\begin{circuitikz}') or not body.endswith(r'\end{circuitikz}') or body.count(r'\begin{circuitikz}')!=1: continue
        inner=body[len(r'\begin{circuitikz}'):-len(r'\end{circuitikz}')]
        opt=''
        mo=re.match(r'\s*\[([^\]]*)\]',inner)
        if mo: opt=','+mo.group(1); inner=inner[mo.end():]
        inner=inner.replace('#1','')
        inner=re.sub(r'(node\s*\[\s*)'+TRI+r'(?![A-Za-z])',lambda k:k.group(1)+k.group(2)+(',scale='+K if K!='1' else ''),inner)
        out.append('\\newcommand{\\%sA}[1][]{\\begin{circuitikz}[x=%scm,y=%scm%s]%s#1\\end{circuitikz}}'%(name,K,K,opt,inner)); n+=1
open(d+'/figsA.tex','w',encoding='utf8').write('\n'.join(out)+'\n'); print(ch,'figsA.tex',n,'figures')
