import json,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'work');sys.dont_write_bytecode=True
from meta import S
ids={l.split()[0]:l.split()[1:] for l in open('work/ids.txt')}
T={l.split()[0]:l.split()[1:] for l in open('work/times.txt') if l.strip()}  # 歌號 歌曲起點秒數 播放長度
out=[]
for m in S:
    k=m['k'];st,ln=map(float,T[k]);o={x:m[x] for x in ('t','l','g','s','f','fh','y','d','c','sc','q','lb')}
    o.update(ts=m['st'],id=ids[k][0],tr=ids[k][1],st=round(max(0,st-.6),1),ln=ln);out.append(o)
h=open('src.html').read().replace('__DATA__',json.dumps(out,ensure_ascii=False).replace('</','<\\/'))
open('index.html','w').write(h);print('ok',len(out))
