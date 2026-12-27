import json,re,sys,collections,statistics
from fractions import Fraction as F

def verify(t):
 k,l,q=t['template'],t['level'],t['q'];i='ABCD'.index(l);nums=[F(s) for s in re.findall(r'\d+(?:/\d+)?',q)]
 mean=lambda xs:sum(xs)/len(xs)
 if k=='statistics9:3':
  if i==0:v=mean(nums)
  elif i==1:m,a,b=nums;v=3*m-a-b;assert mean([a,b,v])==m
  elif i==2:a,c,b,d=nums;v=mean([c]*int(a)+[d]*int(b))
  else:n,m,h=nums;v=(n+1)*h-n*m;assert mean([m]*int(n)+[v])==h
 elif k=='statistics9:4':
  if i<2:v=statistics.median(nums)
  elif i==2:v=statistics.mode(nums);assert collections.Counter(nums).most_common(2)[0][1]>collections.Counter(nums).most_common(2)[1][1]
  else:a,b,d,m=nums;v=2*m-b;assert a<=b<=v<=d and statistics.median([a,b,v,d])==m
 elif k=='statistics9:5':
  if i==0:a,b,c=nums;v=b/sum(nums)
  elif i==1:n,a,b=nums;v=n-a-b
  elif i==2:a,b,c=nums;v=abs(a/sum(nums)-b/sum(nums))*100
  else:n,p,d=nums;v=n*p-d;assert v>=0 and v.denominator==1
 elif k=='ua-curriculum:bars':
  if i==0:a,b=nums;v=a*b
  elif i==1:a,b,c=nums;v=abs(a*b-a*c)
  elif i==2:a,b,c,d=nums;v=sum([a*b,a*c,a*d])
  else:a,b,c,n=nums;v=max(a,b,c)*n/(a+b+c)
 elif k=='ua-curriculum:statistics':
  if i==0:v=max(nums)-min(nums)
  elif i==1:n,x,a=nums;v=a/n
  elif i==2:x,a,y,b,z,c=nums;v=mean([x]*int(a)+[y]*int(b)+[z]*int(c))
  else:x,a,y,b,z,c,w=nums;freq={x:a,y:b,z:c};v=freq[w]/sum(freq.values())
 elif k=='probability11:2':
  if i==0:v=mean(nums)
  elif i in (1,3):v=statistics.median(nums)
  else:a,b,c,m=nums;v=4*m-a-b-c;assert mean([a,b,c,v])==m
 elif k=='pl-curriculum:data':
  if i==0:v=max(nums)-min(nums)
  elif i==1:v=mean(nums)
  elif i==2:v=statistics.median(nums)
  else:m,a,b,c=nums;v=4*m-a-b-c;assert mean([a,b,c,v])==m
 elif k in ('plstats3:0','techreviewdata:0'):
  if i==0:v=mean(nums)
  elif i==1:v=statistics.median(nums)
  elif i==2:m,a,b,c=nums;v=4*m-a-b-c;assert mean([a,b,c,v])==m
  else:x,a,y,b=nums;v=mean([x]*int(a)+[y]*int(b))
 else:raise ValueError(k)
 assert v==F(t['a']),(k,l,q,v,t['a'])
 assert not any(ord(ch)<32 and ch!='\n' for ch in t['solution'])
 return k,l
if __name__=='__main__':
 counts=collections.Counter(verify(t) for t in json.load(open(sys.argv[1])));print('PASS',sum(counts.values()),'answers;',len(counts),'template-level combinations');print('\n'.join(f'{k}\t{l}\t{v}' for (k,l),v in sorted(counts.items())))
