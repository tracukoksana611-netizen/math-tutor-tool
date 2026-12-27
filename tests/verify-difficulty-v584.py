"""Independent exact calculation from visible questions, never from solutions/check fields."""
import sys,json,re,math,collections
from fractions import Fraction as F
rows=json.load(open(sys.argv[1]));counts=collections.Counter();errors=[]
def rt(x):
 assert x>=0 and x.denominator==1
 r=math.isqrt(int(x));assert r*r==x
 return F(r)
# Count roots by enumerating exact rational multiples of pi in the transformed argument interval.
def count(a,upper,phases,period):
 return sum(0<=p+j*period<a*upper for p in set(map(F,phases)) for j in range(int(a*upper/period)+1))
for t in rows:
 key=t['template'];lv=t['level'];q=t['q'];ns=list(map(F,re.findall(r'(?<!\w)-?\d+(?:\.\d+)?',q)));v=None
 try:
  if key=='trigcircle10:0':
   if lv=='A':a,lo,hi=ns;assert lo==0 and hi==360;v=a%360
   elif lv=='B':a,=ns;v=a//360
   elif lv=='C':a,b,lo,hi=ns;assert lo==0 and hi==360;v=(a+b)%360
   else:a,=ns;assert a%90;v=a%360//90+1
  elif key=='trigfunctions10:0':
   if lv=='A':a,b=ns;v=F(180)*a/b
   elif lv=='B':a,=ns;v=a/180
   elif lv=='C':a,b=ns;v=(a+b)/180
   else:wrong,a,b=ns;assert wrong==360;v=180*a/b
  elif key=='trigfunctions10:1':
   a,b=ns;assert abs(a)<b
   if lv=='A':v=1-(a/b)**2
   elif lv=='B':v=-rt(b*b-a*a)/b
   elif lv=='C':assert a<0;v=-rt(b*b-a*a)/a
   else:v=-rt(b*b-a*a)/a
  elif key=='trigfunctions10:2':
   if lv=='A':a,=ns;v=2/a
   elif lv=='B':a,b=ns;v=1/abs(a)
   elif lv=='C':a,b=ns;v=2/F(math.gcd(int(a),int(b)))
   else:a,=ns;v=1/a
  elif key=='trigeq10:0':
   a=ns[0];upper=ns[-1]
   if lv=='A':v=count(a,upper,[0],1)
   elif lv=='B':assert ns[1:3]==[1,2];v=count(a,upper,[F(1,3),F(5,3)],2)
   elif lv=='C':v=count(a,upper,[F(1,2)],2)
   else:v=count(a,upper,[0],1)
  elif key=='trigeq10:1':
   a=ns[0];upper=ns[-1];assert upper==2
   if lv=='A':assert ns[1]==a and abs(ns[2])>1;v=count(a,upper,[0,1],2)
   elif lv=='B':assert ns[1:3]==[1,4];v=count(a,upper,[F(1,3),F(2,3),F(4,3),F(5,3)],2)
   elif lv=='C':assert ns[1]==a;v=count(a,upper,[0,F(1,2),1],2)
   else:v=count(a,upper,[0,1],2)
  elif key in ('spacevectors10:0','distances:0'):
   if lv=='C':a,b,c,x,y,dist=ns;v=c+rt(dist**2-(x-a)**2-(y-b)**2)
   else:
    a,b,c,x,y,z=ns;d=(x-a)**2+(y-b)**2+(z-c)**2
    v=rt(d) if lv=='A' else (rt(d)/2 if key=='distances:0' else (c+z)/2) if lv=='B' else d
  elif key=='spacevectors10:1':
   if lv=='B':a,b,c,y,z=ns;assert a!=0 and (y!=0 or z!=0);v=-(b*y+c*z)/a
   else:
    a,b,c,d,e,f=ns;v=(a+d)**2+(b+e)**2+(c+f)**2 if lv=='C' else a*d+b*e+c*f
  assert v is not None and F(v)==F(t['a']),(v,t['a'])
  counts[key]+=1
 except Exception as e:errors.append((key,lv,q,repr(e),ns))
print('Independent exact calculations from question text:',sum(counts.values()),'/',len(rows));print(dict(counts));print('Errors:',len(errors));print(*errors[:10],sep='\n');assert not errors
