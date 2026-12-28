from pathlib import Path
import subprocess,json,re,math
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parents[1]
raw=(ROOT/'school/mosaic-generator.html').read_text();js=raw.split('<script>',1)[1].split('</script>',1)[0]
code=js+"\nconsole.log(JSON.stringify(TOPICS.flatMap(t=>['A','B','C'].flatMap(l=>Array.from({length:10},(_,i)=>build(t[0],l,1000+i))))));"
sets=json.loads(subprocess.check_output(['node','-e',code],text=True));n=0
for tasks in sets:
 assert len(tasks)==20 and len(set(t['a'] for t in tasks))==20 and sorted(t['pos'] for t in tasks)==list(range(20))
 for t in tasks:
  for lang in ['ua','pl']:
   q=t[lang];k=t['kind'];nums=[F(s.replace(',','.')) for s in re.findall(r'\d+(?:[.,]\d+)?',q)]
   if k in ('arith','frac','powers','logs','quadratic','linear'):
    def calc(s,x=0):
     s=s.replace('−','-').replace('÷','/').replace('·','*').replace('²','**2')
     s=re.sub(r'√(\d+)',lambda m:str(math.isqrt(int(m[1]))),s)
     s=re.sub(r'log([₂₃]) (\d+)',lambda m:str(round(math.log(int(m[2]),2 if m[1]=='₂' else 3))),s)
     s=re.sub(r'(\d)(?=x|\()',r'\1*',s).replace('x',f'({x})')
     assert re.fullmatch(r'[\d+\-*/(). ]+',s),s
     return eval(s,{'__builtins__':{}},{})
    if k=='linear':
     a,b=q.split('='); assert abs(calc(a,t['a'])-calc(b,t['a']))<1e-8 and calc(a,t['a']+1)!=calc(b,t['a']+1);v=t['a']
    elif k=='quadratic':
     a,b=q.split(';');v=calc(a.split('=')[1],int(re.search(r'f\((\d+)\)',b)[1]))
    else:v=calc(q)
   elif k=='percentA':v=nums[0]*nums[1]/100
   elif k=='percentB':v=nums[1]/nums[0]*100
   elif k=='percentC':v=nums[1]*100/nums[0]
   elif k=='geoA':v=sum(nums)
   elif k=='geoB':v=nums[0]*nums[1]
   elif k=='geoC':v=nums[0]*nums[1]/2
   else:raise AssertionError(k)
   assert abs(v-t['a'])<1e-8,(q,v,t['a']);n+=1
assert len(sets)==240
print(f'PASS {len(sets)} generated sets; {n} independently evaluated language-specific questions; unique answers and positions')
