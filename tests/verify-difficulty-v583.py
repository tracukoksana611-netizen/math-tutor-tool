"""Independent exact calculations from visible questions (no check/solution fields)."""
import json,sys,re,math,collections
from fractions import Fraction as F
rows=json.load(open(sys.argv[1]));counts=collections.Counter();errors=[]
def rt(x):
 assert x>=0 and x.denominator==1
 r=math.isqrt(int(x));assert r*r==x
 return F(r)
for t in rows:
 key=t['template'];section,u=key.split(':');lv=t['level'];q=t['q'];ns=list(map(F,re.findall(r'(?<!\w)-?\d+(?:\.\d+)?',q)));v=None
 # coordinate constants immediately before u, and negative coordinates after punctuation are parsed explicitly
 try:
  if section in ('trig8','plgeo2'):
   if section=='plgeo2' or u in '012':
    if lv=='B':a,b,c=ns;v=c*b/a
    else:
     if u=='2' and lv=='C':h,b=ns;a=rt(h*h-b*b)
     else:
      a,b=ns[:2];h=rt(a*a+b*b)
      if lv!='C':assert h==ns[2]
     v=b/h if u=='1' else (b/a if lv=='D' else a/b) if u=='2' else a/h
   elif u=='3':
    if lv=='A':v=ns[0]/2
    elif lv=='B':v=2*ns[1]
    elif lv=='C':v=2*ns[1]**2
    else:v=ns[2]/2
   elif u=='4':
    a,b=ns[-2:];assert 0<a<b
    d=1-(a/b)**2
    v=d if lv in 'AD' else rt(b*b-a*a)/b if lv=='B' else a/rt(b*b-a*a)
   elif u=='5':
    a,b,c=ns
    if lv=='B':v=a*c/b
    else:
     opp=a*b/c;adj=rt(a*a-opp*opp);v=opp if lv=='A' else a+opp+adj if lv=='C' else adj
   elif u=='6':v=ns[0]/2 if lv=='A' else ns[1]*2 if lv=='B' else ns[0]*ns[1]/ns[2] if lv=='C' else ns[2]/2
  elif section=='vectors9':
   if u=='0':a,b,c,d=ns;v=c-a if lv=='A' else d-b if lv=='B' else a+b+c+d if lv=='C' else c-a+d-b
   elif u=='1':
    if lv=='C':a,b,c,d=ns;v=rt((c-a)**2+(d-b)**2)
    else:a,b=ns;z=a*a+b*b;v=rt(z) if lv=='A' else z if lv=='B' else abs(a)+abs(b)-rt(z)
   elif u=='2':
    a,b=ns[:2];v=-a if lv=='A' else a if lv=='B' else ns[4]+ns[5]+ns[2]-a+ns[3]-b if lv=='C' else -a-b
    if lv=='B':assert ns[2]==b
   elif u in '34':
    a,b,c,d=ns;sgn=1 if u=='3' else -1;x,y=a+sgn*c,b+sgn*d;v=x if lv=='A' else y if lv=='B' else x*x+y*y if lv=='C' else x+y
   elif u=='5':a,b,c=ns;v=c*a if lv=='A' else c*b if lv=='B' else c*c*(a*a+b*b) if lv=='C' else c*(a+b)
   elif u=='6':
    if lv=='B':a,b,c=ns;assert a!=0 and c!=0;v=-b*c/a
    else:a,b,c,d=ns;v=(a+c)*a+(b+d)*b if lv=='C' else a*c+b*d
  elif section=='triangles9':
   if u=='0':
    if lv=='D':a,b=ns[1:3];angle=ns[-1]
    else:a,b,angle=ns
    if lv=='C':assert (a-b)**2<angle<(a+b)**2;v=(a*a+b*b-angle)/(2*a*b)
    else:v=a*a+b*b-2*a*b*{60:F(1,2),120:F(-1,2)}[angle];assert (a-b)**2<v<(a+b)**2
   elif u=='1':a,b,c=ns;assert a+b<180;v=2*c if lv in 'AD' else c/2 if lv=='B' else 2*c*c
   elif u=='2':
    if lv=='A':a,b,ang=ns;v=a*b/4;assert ang==30
    elif lv=='B':s,a,ang=ns;v=4*s/a;assert ang==30
    elif lv=='C':s,a,b=ns;v=2*s/(a*b);assert 0<v<=1
    else:a,b,ang=ns[-3:];v=a*b/4;assert ang==150
   elif u=='4':a,b,ang=ns;assert ang==90;v=rt(a*a+b*b) if lv=='A' else rt(b*b-a*a) if lv=='B' else a+b+rt(a*a+b*b) if lv=='C' else a+b-rt(a*a+b*b)
   elif u=='5':
    if lv=='A':ang,a,b=ns;assert ang==60;v=a*a+b*b-a*b
    elif lv=='B':ang,a,b=ns;assert ang==30;v=a*b/4
    elif lv=='C':a,b,ang,c=ns;assert ang==30;v=a*b*c/4
    else:a,b,ang=ns[-3:];assert ang==120;v=a*a+b*b+a*b
  assert v is not None and v==F(t['a']),(v,t['a'],ns)
  counts[key]+=1
 except Exception as e:errors.append((key,lv,q,str(e)))
print('Independent exact recalculation from question:',sum(counts.values()),'/',len(rows));print('Templates:',dict(counts));print('Errors:',len(errors));print(*errors[:20],sep='\n');assert not errors
