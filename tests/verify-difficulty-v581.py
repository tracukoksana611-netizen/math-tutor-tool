"""Recalculate answer from visible question data, not from check/solution fields."""
import json,re,sys,collections,math
from fractions import Fraction
rows=json.load(open(sys.argv[1]));counts=collections.Counter();errors=[]
for t in rows:
 key=t['template'];section,u=key.split(':');lv=t['level'];q=t['q'];nums=list(map(int,re.findall(r'-?\d+',q)));v=None
 try:
  if section=='geometry7':
   if u=='4':
    v=2*nums[0]+nums[1] if lv=='A' else (nums[0]-nums[1])//2 if lv=='B' else 180-2*nums[0] if lv=='C' else (180-nums[0])//2
    if lv=='A':assert 2*nums[0]>nums[1]
    if lv=='B':assert nums[0]>2*nums[1]
   elif u=='5':
    if lv=='C':
     sides=[nums[0],nums[1],2*nums[2]];assert max(sides)<sum(sides)-max(sides);v=sum(sides)
    else:v=nums[0]//2 if lv=='A' else 2*nums[0]
   else:
    a,b=nums;possible=[z for z in range(1,a+b+1) if abs(a-b)<z<a+b];v=max(possible) if lv=='A' else min(possible) if lv=='B' else len(possible) if lv=='C' else max(a+b+z for z in possible)
  elif section=='quadrilaterals8':
   if u in '12':
    if lv in 'AD':v=2*sum(nums)
    elif lv=='B':v=nums[0]//2-nums[1]
    elif u=='1':v=180-nums[0]
    else:v=nums[1]*(nums[0]//2-nums[1])
   elif u in '34':
    if lv=='A':v=4*nums[0]
    elif lv=='B':v=nums[0]//4
    elif u=='3':v=nums[0]*nums[1]//2
    else:v=(nums[0]//4)**2 if lv=='C' else nums[0]**2
   elif u=='5':
    a,b,c=nums
    if lv in 'AD':v=Fraction(a+b,2)*c
    elif lv=='B':v=Fraction(2*c,a+b)
    else:v=Fraction(2*c,b)-a;assert v>a
   else:v=nums[0]*2 if lv=='A' else nums[0]//2 if lv=='B' else 2*sum(nums) if lv=='C' else 2*(nums[1]-nums[0])
  elif section=='similarity8':
   a,b=nums;v=a*b if lv in 'AD' else Fraction(b,a)
  elif section=='coordinates9':
   if u=='0' or u=='2' and lv=='C':
    a,b,c,d=nums;s=(a-c)**2+(b-d)**2;v=s if u=='0' and lv=='C' else math.isqrt(s);assert v*v==s or u=='0' and lv=='C'
   elif u=='1':
    a,b,c,d=nums;v=Fraction(a+c,2) if lv=='A' else 2*a-c if lv=='C' else Fraction(b+d,2)
   else:
    m=re.search(r'\(x-\((-?\d+)\)\)\^2\+\(y-\((-?\d+)\)\)\^2=(\d+)',q);assert m,q;v=int(m[1]) if lv=='B' else math.isqrt(int(m[3]))
  elif section=='triangles9':
   sides=[nums[0],nums[0],nums[1]] if lv=='C' else nums;p=Fraction(sum(sides),2);assert max(sides)<sum(sides)-max(sides)
   z=p
   for a in sides:z*=p-a
   v=p if lv=='A' else math.isqrt(z.numerator)//math.isqrt(z.denominator);assert lv=='A' or v*v==z
  else:raise AssertionError(key)
  assert Fraction(str(t['a']))==v,(v,t['a']);counts[key]+=1
 except Exception as e:errors.append((key,lv,q,t['a'],str(e)))
print(json.dumps({'checked':sum(counts.values()),'per_template':dict(counts),'errors':errors[:15],'error_count':len(errors)},ensure_ascii=False,indent=2));assert not errors
