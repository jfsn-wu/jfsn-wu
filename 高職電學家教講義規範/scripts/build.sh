#!/bin/bash
# 用法：tools/build.sh ch04      （在 /home/claude/elx 底下執行）
# 編譯教用版與學生版各兩次，並回報頁數、錯誤、Overfull、缺字、學生版洩漏檢查
cd /home/claude/elx/$1 || exit 1
ok=1
for f in main-tutor main-student; do
  for i in 1 2; do xelatex -interaction=nonstopmode -halt-on-error $f.tex >/dev/null 2>&1; rc=$?; done
  if [ $rc -ne 0 ]; then ok=0; echo "[$f] 編譯失敗："; grep -n "^!" -A8 $f.log | head -30; fi
done
[ $ok -eq 1 ] || exit 1
T=$(pdfinfo main-tutor.pdf | awk '/Pages/{print $2}'); S=$(pdfinfo main-student.pdf | awk '/Pages/{print $2}')
echo "頁數：教用版 $T、學生版 $S（教用版應該剛好多出前置頁的頁數）"
echo "Overfull（教用版）：$(grep -c 'Overfull \\hbox' main-tutor.log)"; grep 'Overfull \\hbox' main-tutor.log | head -8
echo "缺字："; grep -h -i "missing char" main-tutor.log main-student.log | sort -u | head -8
echo "學生版洩漏檢查（應為 0，或只有重點敘述裡本來就有的字）："; pdftotext main-student.pdf - | grep -n -E "上課提醒|（註）|Step ?[0-9]|照課綱補" | head -8
# 兩版逐頁對照：正文頁碼必須一致（比對每頁第一行文字）
python3 - <<'PY'
import subprocess,re
def sig(pdf):
    n=int(subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout.split('Pages:')[1].split()[0]); out=[]
    for i in range(1,n+1):
        t=subprocess.run(['pdftotext','-f',str(i),'-l',str(i),pdf,'-'],capture_output=True,text=True).stdout
        out.append(tuple(re.findall(r'例 ?\d+\.|類題\.|重點[一二三四五六七八]、|問題解析|綜合練習',t)))
    return out
a=sig('main-tutor.pdf'); b=sig('main-student.pdf'); k=len(a)-len(b)
bad=[(i+1,a[i+k],b[i]) for i in range(len(b)) if a[i+k]!=b[i]]
print('兩版分頁一致（每頁的重點／例題／類題位置相同）' if not bad else '兩版分頁不一致（學生版頁碼, 教用版該頁內容, 學生版該頁內容）：'+str(bad[:4]))
PY
