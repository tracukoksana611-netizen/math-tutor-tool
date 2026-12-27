"""Exact independent verification of answers from generated problem statements."""
import json,re,sys
from fractions import Fraction as Q
from collections import Counter

def verify(row):
    key,L,q=row['template'],row['level'],row['q']
    nums=list(map(int,re.findall('[0-9]+',q)))
    if key=='geometry:0':
        if L=='A': return 90-nums[0]
        if L=='B': a,total=nums;return total-a
        if L=='C': return Q(180-nums[0],2)
        a,r,d=nums;return a+a*r+(a*r+d)
    if key=='geometry:1':
        a,b,*c=nums
        if L=='A':return 2*(a+b)
        if L=='B':return Q(a,2)-b
        if L=='C':return Q(b-2*a,4)
        assert 0<c[0]<=min(a,b);return 2*(a+b)-c[0]
    if key=='geometry:2':
        a,b,*c=nums
        if L=='A':return a*b
        if L=='B':return Q(a,b)
        if L=='C':return (Q(a,2)-b)*b
        assert c[0]<min(a,b);return a*b-c[0]**2
    if key=='geometry:3':
        a,b,*c=nums
        if L=='A':return (a+b)*12
        if L=='B':return a*6*b*b
        h=c[0];return 2*(a*b+b*h+a*h) if L=='C' else a*b+2*h*(a+b)
    if key=='geometry:4':
        a,b,c,*d=nums
        if L=='A':return a*b*c
        if L=='B':return Q(a,b*c)
        if L=='C':return Q(a*b*c,1000)
        assert 0<d[0]<c;return Q(a*b*(c-d[0]),1000)
    if key=='ua-curriculum:remainder':
        if L=='A':return nums[0]%nums[1]
        if L=='B':return nums[0]//nums[1]
        if L=='C':d,k,r=nums;assert 0<=r<d;return d*k+r
        limit,d,r=nums;assert 0<=r<d;return next(x for x in range(limit-1,0,-1) if x%d==r)
    if key=='ua-curriculum:powers':
        if L=='A':return nums[0]**2
        if L=='B':return nums[0]**3+nums[1]**2
        if L=='C':return (nums[0]+nums[1])**2-nums[2]**2
        return nums[0]**3-nums[1]**2+nums[2]**2
    if key=='pl-curriculum:triangles':
        if L=='A':res=180-sum(nums)
        elif L=='B':res=180-2*nums[0]
        elif L=='C':
            res=Q(180+(-1 if 'większy' in q else 1)*nums[0],3);assert 0<180-2*res<180
        else:res=180-2*nums[0]-nums[1]
        assert 0<res<180;return res
    if key=='pl-curriculum:roman':
        def decode(s):
            m=dict(I=1,V=5,X=10,L=50,C=100,D=500,M=1000);assert re.fullmatch('M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})',s)
            return sum(-m[c] if i+1<len(s) and m[c]<m[s[i+1]] else m[c] for i,c in enumerate(s))
        ns=[decode(s) for s in re.findall(r'\b[IVXLCDM]+\b',q)]
        if L in 'AB':return ns[0]
        return ns[0]+ns[1] if L=='C' else ns[0]-ns[1]
    if key=='pl-curriculum:units':
        a,b=nums;return 100*a+b if L=='A' else 1000*a+b if L=='B' else 10*a*b
    if key=='pl-curriculum:integers':
        if L=='A':return -nums[0]+nums[1]
        if L=='B':return nums[0]+nums[1]
        if L=='C':return -nums[0]+nums[1]-nums[2]
        b,c,a=nums;return -a-b+c
    raise AssertionError(key)
rows=json.load(open(sys.argv[1]));counts=Counter()
for row in rows:
    actual=verify(row);expected=Q(str(row['a']));assert actual==expected,(row['template'],row['level'],row['q'],actual,expected);counts[row['template']]+=1
for key,count in sorted(counts.items()):print(key,count,'PASS')
print('TOTAL',len(rows),'PASS')
