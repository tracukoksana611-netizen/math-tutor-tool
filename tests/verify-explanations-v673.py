import json,re,sys,collections
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
@lru_cache(None)
def pairs(counts,kind):
    balls=[i for i,n in enumerate(counts) for _ in range(n)]
    pairs=list(combinations(balls,2))
    pred={'both0':lambda a,b:a==b==0,'one0':lambda a,b:0 in (a,b),'different':lambda a,b:a!=b,'both1':lambda a,b:a==b==1}[kind]
    return F(sum(pred(*ab) for ab in pairs),len(pairs))
@lru_cache(None)
def binomial(n,p):
    dist=[F(1)]
    for _ in range(n):
        new=[F(0)]*(len(dist)+1)
        for i,v in enumerate(dist):new[i]+=v*(1-p);new[i+1]+=v*p
        dist=new
    assert sum(dist)==1
    return dist

def verify(t):
    k,l,q=t['template'],t['level'],t['q'];i='ABCD'.index(l);nums=list(map(int,re.findall(r'\d+',q)))
    if k=='probability11:1':
        if i<2:a,b=nums;v=F((a,b)[i],a+b)
        elif i==2:v=pairs(tuple(nums),'both0')
        else:v=pairs(tuple(nums),'one0')
    elif k in ('plprob4:0','techreviewdata:2'):
        if i==0:a,b=nums;v=F(a,a+b)
        elif i==1:a,b,c=nums;v=F(a+b,a+b+c)
        else:v=pairs(tuple(nums), 'both0' if i==2 else 'different')
    elif k=='plprob4:1':
        if i==0:a,b=nums;v=F(b-a,b)
        else:
            N,a,b,*rest=nums;intersection=rest[0] if rest else 0
            A=set(range(a));B=set(range(a-intersection,a-intersection+b));assert A|B<=set(range(N));v=F(len(A|B) if i<3 else N-len(A|B),N)
    elif k in ('plprobpr4:1','techprobpr4:1','techreviewdata:3'):
        if i==0:a,b=nums;v=F(a,a+b)
        elif i==1:a,b,c,d=nums;v=F(a+c,a+b+c+d)
        elif i==2:a,b,c,d=nums;v=F(a,a+c)
        else:a,b,c=nums;badA=a*b;badB=(100-a)*c;v=F(badA,badA+badB)
    elif k in ('plprobpr4:2','techprobpr4:2'):
        n,a,b,*extra=nums;dist=binomial(n,F(a,b));v=dist[0] if i==0 else dist[extra[0]] if i==1 else sum(dist[1:]) if i==2 else sum(dist[:2])
    elif k in ('pll4-totalprob:0','plt4-totalprob:0'):
        if i==0:n,a,b=nums;assert b<=a<=n;v=F(b,a)
        elif i==1:a,b=nums;v=F(a*b,10000)
        else:a,b,c=nums;badA=a*b;badB=(100-a)*c;v=F(badA+badB,10000) if i==2 else F(badA,badA+badB)
    elif k=='techpractice4:1':
        if i==0:a,b=nums;v=F(b,a+b)
        elif i==1:a,b,c,d=nums;v=F(b+d,a+b+c+d)
        elif i==2:v=pairs(tuple(nums),'both1')
        else:v=pairs(tuple(nums),'one0')
    else:raise ValueError(k)
    assert 0<=v<=1 and v==F(t['a']),(k,l,q,v,t['a'])
    assert not any(ord(ch)<32 and ch!='\n' for ch in t['solution'])
    return k,l
if __name__=='__main__':
    counts=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
