"""Independently parse and evaluate the numeric LaTeX in V653 questions and every displayed equality step.
Exact Fraction arithmetic, exact roots; intentionally fails on unknown notation, not a general LaTeX parser.
"""
from fractions import Fraction as F
import collections, json, re, sys

def root(n,d):
    assert isinstance(n,int) and isinstance(d,int) and d>0
    if n<0:
        assert d%2
        return -root(-n,d)
    lo,hi=0,max(1,n)
    while lo<=hi:
        m=(lo+hi)//2
        if m**d==n:return m
        if m**d<n:lo=m+1
        else:hi=m-1
    raise ValueError(f'not an exact root: {n} ^ (1/{d})')

def pow_exact(x,p):
    p=F(p);x=F(x)
    if p.denominator!=1:x=F(root(x.numerator,p.denominator),root(x.denominator,p.denominator))
    return x**p.numerator

class Parser:
    def __init__(self,s):
        s=s.replace(r'\left','').replace(r'\right','').replace(r'\cdot','*').replace('−','-')
        s=re.sub(r'\s+','',s);self.s=s;self.i=0
    def take(self,s):
        if self.s.startswith(s,self.i):self.i+=len(s);return True
        return False
    def expect(self,s):
        if not self.take(s):raise ValueError((s,self.s,self.i))
    def group(self,a,b):
        self.expect(a);x=self.expr();self.expect(b);return x
    def atom(self):
        if self.take(r'\frac'):
            x=self.group('{','}')/self.group('{','}')
        elif self.take(r'\sqrt'):
            d=self.group('[',']') if self.s.startswith('[',self.i) else F(2)
            assert d.denominator==1
            x=pow_exact(self.group('{','}'),F(1,int(d)))
        elif self.s.startswith('(',self.i):x=self.group('(',')')
        elif self.s.startswith('{',self.i):x=self.group('{','}')
        elif self.s.startswith('|',self.i):x=abs(self.group('|','|'))
        else:
            m=re.match(r'\d+',self.s[self.i:]);assert m is not None,(self.s,self.i)
            x=F(m.group());self.i+=len(m.group())
        if self.take('^'):
            p=self.group('{','}') if self.s.startswith('{',self.i) else self.atom()
            x=pow_exact(x,p)
        return x
    def factor(self):
        if self.take('-'):return -self.factor()
        if self.take('+'):return self.factor()
        return self.atom()
    def term(self):
        x=self.factor()
        while True:
            if self.take('*'):x*=self.factor()
            elif self.take('/'):x/=self.factor()
            else:return x
    def expr(self):
        x=self.term()
        while True:
            if self.take('+'):x+=self.term()
            elif self.take('-'):x-=self.term()
            else:return x
    def parse(self):
        x=self.expr();assert self.i==len(self.s),(self.s,self.i);return x

def value(s):return Parser(s).parse()
def math_segments(s):return re.findall(r'\\\((.*?)\\\)',s,re.S)

def check(r):
    key,q,sol=r['template'],r['q'],r['solution'];lines=math_segments(sol)
    assert '\n'.join(r'\('+s+r'\)' for s in lines)==sol
    if key in ('pll4-totalprob:0','plt4-totalprob:0'):
        a,b=map(int,re.findall(r'(\d+)%',q));v=F(a,100)*F(b,100)
        assert lines[0]==r'A:\ \text{wyrób z maszyny I},\quad B:\ \text{wyrób wadliwy}'
        assert lines[1]==r'P(A\cap B)=P(A)\cdot P(B\mid A)'
        prefix=r'P(A\cap B)=';assert lines[2].startswith(prefix)
        eq=lines[2][len(prefix):].split('=')
        assert len(lines)==3 and len(eq)==3
        assert eq[0]==rf'\frac{{{a}}}{{100}}\cdot\frac{{{b}}}{{100}}'
    elif key in ('pll3-vectors:0','plt3-vectors:0'):
        a,b=map(int,re.findall(r'\d+',q));v=F(root(a*a+b*b,2));assert len(lines)==1 and lines[0].startswith('|v|=')
        eq=lines[0][len('|v|='):].split('=');assert len(eq)==4
        assert eq[0]==rf'\sqrt{{{a}^2+{b}^2}}'
    else:
        expression,=math_segments(q);v=value(expression);assert len(lines)==1
        eq=lines[0].split('=');assert eq[0]==expression
        assert len(eq)==(4 if key.startswith('rationalpower') else 3)
    assert F(r['a'])==v,(r['a'],v)
    for e in eq:assert value(e)==v,(e,v)
    return len(eq)

if __name__=='__main__':
    counts=collections.Counter();steps=0;rows=json.load(open(sys.argv[1]))
    for r in rows:
        try:steps+=check(r)
        except Exception as e:raise AssertionError((r['template'],r['level'],r['q'],r['solution'],str(e))) from e
        counts[r['template']+':'+r['level']]+=1
    print(f'PASS {len(rows)} exact answers, {steps} numeric equality expressions, {len(counts)} template/level combinations')
    for k,n in sorted(counts.items()):print(k,n)
