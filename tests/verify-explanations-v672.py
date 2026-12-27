import collections,json,re,sys
from math import comb,prod,perm
from functools import lru_cache

@lru_cache(None)
def digits_count(digits,length,repeat):
    # Count by positional state, not the factorial expression in the generator.
    @lru_cache(None)
    def go(pos,used):
        if pos==length:return 1
        return sum(go(pos+1,0 if repeat else used|1<<d) for d in digits if (pos or d!=0) and (repeat or not (used>>d&1)))
    return go(0,0)

def verify(t):
    key,l,q=t['template'],t['level'],t['q'];i='ABCD'.index(l)
    nums=list(map(int,re.findall(r'\d+',q)))
    if key=='statistics9:0':
        if i==0:a,b=nums;v=a+b
        elif i==1:a,b=nums;v=a*b
        elif i==2:a,b,c=nums;v=a*c+b*c
        else:a,b=nums;v=perm(a,2)*b
    elif key in ('probability11:0','ua-curriculum:counting'):
        if i==0:a,b=nums;v=a*b
        elif i==1:a,=nums;v=perm(a,3)
        elif i==2:a,b=nums;v=comb(a,2)*comb(b,2)
        else:a,c=nums;v=sum(comb(c,j)*comb(a-c,3-j) for j in range(1,min(c,3)+1) if a-c>=3-j)
    elif key in ('plcount4:0','techcount4:0','techreviewdata:1'):
        if i==0:a,b=nums;v=a+b
        elif i==1:a,b,c=nums;v=prod(nums)
        elif i==2:a,b,c=nums;v=a*c+b*c
        else:a,b,c,d=nums;v=b*(a+c)+d
    elif key in ('plcount4:1','techcount4:1'):
        length,*digits=nums;assert len(set(digits))==len(digits) and all(0<=d<=9 for d in digits)
        repeat='nie mogą się powtarzać' not in q
        assert repeat==(i in (0,2)) and (0 in digits)==(i>=2)
        v=digits_count(tuple(digits),length,repeat)
        assert ('Pierwsza cyfra nie może być zerem' in t['solution'])==(0 in digits)
    elif key in ('pll4-combipr:0','plt4-combipr:0'):
        if i==0:b,a=nums;v=sum(comb(b,j)*(a-1)**(b-j) for j in range(1,b+1))
        elif i==1:a,b=nums;v=comb(a-2,b-2)
        elif i==2:a,b=nums;v=comb(a-2,b)+2*comb(a-2,b-1)
        else:b,a=nums;v=perm(a,b)-perm(a-1,b)
    else:raise ValueError(key)
    assert v==int(t['a']),(key,l,q,v,t['a'])
    assert not any(ord(ch)<32 and ch!='\n' for ch in t['solution'])
    assert str(v) in t['solution'],(q,t['solution'])
    return key,l
if __name__=='__main__':
    counts=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
