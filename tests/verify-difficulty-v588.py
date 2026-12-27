"""Recalculate from visible questions, using exact rational arithmetic and geometric constraints."""
import collections, json, math, re, sys
from fractions import Fraction as F

def root(n):
 assert n>=0 and math.isqrt(n)**2==n,n
 return math.isqrt(n)
def calc(row):
 key=row['template'];lv=row['level'];z=list(map(int,re.findall(r'[0-9]+',row['q'])));a=z[0];b=z[1] if len(z)>1 else None;c=z[2] if len(z)>2 else None
 if key=='perpendicular10:0':
  return {'A':lambda:root(a*a+b*b),'B':lambda:root(a*a-b*b),'C':lambda:a*a+b*b,'D':lambda:a-root(a*a-b*b)}[lv]()
 if key=='perpendicular10:1':
  return {'A':lambda:root(a*a-b*b),'B':lambda:a*a+b*b,'C':lambda:b*b-a*a,'D':lambda:a+b-root(a*a+b*b)}[lv]()
 if key=='spaceangles10:0':
  return {'A':lambda:F(b,a),'B':lambda:F(b,root(a*a-b*b)),'C':lambda:F(b,2),'D':lambda:F(root(a*a-b*b),a)}[lv]()
 if key=='spaceangles10:1':
  return {'A':lambda:F(b,a),'B':lambda:F(b,a),'C':lambda:F(b,2),'D':lambda:F(-b,a)}[lv]()
 if key=='prisms11:0':return {'A':lambda:2*a,'B':lambda:2*(a-1),'C':lambda:2-a+b,'D':lambda:3*(a-2)}[lv]()
 if key=='prisms11:1':
  return {'A':lambda:a*b,'B':lambda:2*(a*b+b*c+a*c),'C':lambda:F(a,b),'D':lambda:a*c+2*b}[lv]()
 if key=='pyramids11:0':
  return {'A':lambda:F(a*b,3),'B':lambda:2*a*b,'C':lambda:root(b*b-(a//2)**2),'D':lambda:F(2*a*b,3)}[lv]()
 if key in ['pyramids11:1','cones11:1']:
  assert 0<a<b and c>0
  if lv=='A':
   # Integrate the square of a linearly varying radius / side along the height.
   return c*(a*a+a*(b-a)+F((b-a)**2,3))
  if key=='pyramids11:1':
   assert c>F(b-a,2)
   if lv=='B':return 2*(a+b)*c
   if lv=='C':return root(c*c-((b-a)//2)**2)
   return 2*(a+b)*c+a*a+b*b
  if lv=='B':return root(c*c+(b-a)**2)
  assert c>b-a
  if lv=='C':return root(c*c-(b-a)**2)
  return (a+b)*c+a*a+b*b
 if key=='cylinder11:0':return {'A':lambda:a*a*b,'B':lambda:a*b,'C':lambda:F(a,b*b),'D':lambda:2*a*(a+b)}[lv]()
 if key=='cones11:0':return {'A':lambda:F(a*a*b,3),'B':lambda:root(a*a+b*b),'C':lambda:root(b*b-(a//2)**2),'D':lambda:a*a+a*root(a*a+b*b)}[lv]()
 if key=='balls11:0':return {'A':lambda:F(4*a**3,3),'B':lambda:a*a,'C':lambda:root(a//4),'D':lambda:3*a*a}[lv]()
 if key=='sections11:0':return {'A':lambda:2*a*b,'B':lambda:root(a*a+b*b)*c,'C':lambda:2*root(a*a-c*c)*b,'D':lambda:a*b}[lv]()
 if key=='sections11:1':return {'A':lambda:root(a*a-b*b),'B':lambda:a*b,'C':lambda:F(a*c,b),'D':lambda:a*a-b*b}[lv]()
 raise AssertionError(key)
rows=json.load(open(sys.argv[1]));counts=collections.Counter()
for row in rows:
 try:
  result=calc(row);assert result==F(str(row['a'])),(result,row['a']);assert not re.search(r'[\x00-\x1f]',row['solution'])
 except Exception:
  print(row['template'],row['level'],row['q'],row['a']);raise
 counts[row['template']]+=1
assert len(rows)==1680 and len(counts)==14 and set(counts.values())=={120}
for key,n in sorted(counts.items()):print(key,n,'PASS')
print('TOTAL',len(rows),'PASS')
