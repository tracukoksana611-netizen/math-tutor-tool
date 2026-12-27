"""Independent exact calculations from visible questions, not solution/check fields."""
import json,sys,re,math,collections
from fractions import Fraction as F
rows=json.load(open(sys.argv[1]));counts=collections.Counter();errors=[]
for t in rows:
 key=t['template'];section,u=key.split(':');lv=t['level'];q=t['q'];ns=list(map(F,re.findall(r'\d+(?:\.\d+)?',q)));v=None
 try:
  if section=='pythagoras8':
   a,b=ns[:2]
   if u=='3':
    c=ns[2];assert max(a,b,c)<a+b+c-max(a,b,c);delta=c*c-a*a-b*b;assert c>=a and c>=b
    v=int(delta==0) if lv=='A' else int(delta>0) if lv=='C' else delta
   elif u=='4':
    if lv=='A':v=math.isqrt(int(a*a+b*b));assert v*v==a*a+b*b
    elif lv=='B':v=ns[3]/5
    elif lv=='C':v=ns[3]*5/12
    else:v=5*ns[2]
   elif u=='5':
    if lv=='B':z=a*a-b*b;v=math.isqrt(int(z));assert v*v==z
    else:z=a*a+b*b;c=math.isqrt(int(z));assert c*c==z;v=a+b-c if lv=='C' else c
   elif u=='2':
    z=a*a-b*b;c=math.isqrt(int(z));assert c*c==z;v=z if lv=='B' else b*c/2 if lv=='C' else c
   else:
    z=a*a+b*b;c=math.isqrt(int(z));assert c*c==z;v=c if lv=='A' else z if lv=='B' else a+b+c if lv=='C' else a+b-c
  elif section=='areas8':
   a,b,c,d=ns[:4]
   if lv=='A':assert c<a and d<b;v=a*b-c*d
   elif lv=='B':v=(a*b-c)/d;assert 0<v<b
   elif lv=='C':assert c<a and d<b;v=(a*b-c*d)*ns[4]
   else:assert a<c and b<d;v=2*a*b
  elif section=='geometry7':
   if lv=='A':v=ns[0]
   elif lv=='C':v=180-ns[1]-ns[2];assert v>0
   else:assert max(ns)<sum(ns)-max(ns);v=sum(ns) if lv=='B' else ns[0]+ns[1]
  elif section=='similarity8':
   if u=='1':
    a,b,c=ns;ratio=b/a;v=c*ratio if lv in 'ACD' else c/ratio
    if lv=='C':assert c==4*a
   elif u=='2':
    a,b,c,d=ns[:4];ratio=b/a;assert ratio==d/c
    if lv=='A':v=ratio
    elif lv=='C':assert ns[4]==a*c/2;v=ns[4]*ratio**2
    else:assert ns[4]**2==a*a+c*c;v=ns[4]*ratio
   else:
    a,b,c,d,e,f=ns;ratio=d/a;assert ratio==e/b==f/c;assert a*a+b*b==c*c
    v=ratio if lv=='A' else d+e+f if lv=='B' else d*e/2 if lv=='C' else ratio**2
  elif section=='polygons9':
   if u=='0':
    a=ns[0];v=a*ns[1] if lv=='A' else ns[1]/a if lv=='B' else (a/ns[1])*(a/ns[1]-3)/2 if lv=='C' else a*(a-3)/2
   elif u=='1':
    if lv=='A':v=180*(ns[0]-2)
    elif lv=='B':v=ns[0]/180+2
    elif lv=='C':v=180-360/ns[0]
    else:v=360/ns[1]
   elif u=='4':
    a=ns[0];v=2*a if lv=='A' else a*a-ns[1]**2 if lv=='C' else (a/2)**2
   else:
    r,a=ns[-2:];v=r*a/180 if lv=='A' else r*r*(360-a)/360 if lv=='C' else r*r*a/360
  else:raise AssertionError(key)
  assert F(str(t['a']))==v,(v,t['a']);counts[key]+=1
 except Exception as e:errors.append((key,lv,q,t['a'],str(e)))
print(json.dumps({'checked':sum(counts.values()),'per_template':dict(counts),'errors':errors[:15],'error_count':len(errors)},ensure_ascii=False,indent=2));assert not errors
