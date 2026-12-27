"""Independent exact calculations from visible TeX conditions, never key/solution/check fields."""
import collections,json,re,sys,math
from fractions import Fraction as F
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr,standard_transformations,implicit_multiplication_application,convert_xor
x,m=sp.symbols('x m',real=True)
trans=standard_transformations+(implicit_multiplication_application,convert_xor)

def convert(tex):
    tex=tex.replace(r'\left','').replace(r'\right','').replace(r'\cdot','*').replace(r'\div','/')
    def group(i):
        assert tex[i]=='{',(tex,i)
        bal=1;j=i+1
        while bal:
            bal+=(tex[j]=='{')-(tex[j]=='}');j+=1
        return convert(tex[i+1:j-1]),j
    result='';i=0
    while i<len(tex):
        if tex.startswith(r'\frac',i):
            a,j=group(i+5);b,i=group(j);result+=f'(({a})/({b}))'
        elif tex.startswith(r'\sqrt',i):
            i+=5;n=2
            if tex[i]=='[':
                j=tex.index(']',i);n=int(tex[i+1:j]);i=j+1
            a,i=group(i);result+=('*' if result and (result[-1].isalnum() or result[-1]==')') else '')+f'rr(({a}),{n})'
        elif tex[i]=='{':
            a,i=group(i);result+='('+a+')'
        else:result+=tex[i];i+=1
    return result

def expr(tex):return parse_expr(convert(tex),local_dict={'x':x,'m':m,'rr':sp.real_root},transformations=trans)
def equal(a,b):return sp.simplify(a-b)==0

def check(t):
    topic,unit=t['template'].split(':');u=int(unit);lv=t['level'];q=t['q'];parts=re.findall(r'\\\((.*?)\\\)',q);assert parts,q
    s=parts[0];nums=lambda st:list(map(int,re.findall(r'-?\d+',st)))
    if topic=='functions10' and u==0:
        f=expr(s.split('=',1)[1]);
        if lv=='C':
            y=int(re.search(r'дорівнює (-?\d+)\?',q)[1]);return sp.solve(f-y,x)[0]
        vals=[int(a) for a in re.findall(r'f\((-?\d+)\)',parts[1])];assert vals
        return f.subs(x,vals[0]) if len(vals)==1 else f.subs(x,vals[0])-f.subs(x,vals[1])
    if u==1 and topic=='functions10' or u==4 and topic in ('roots10','rationalpower10'):
        # Read the radicand only (not the denominator or exponent).
        p=s.split('=',1)[1];z=re.search(r'\\sqrt\{([^{}]+)\}',p) or re.search(r'\\left\((.*?)\\right\)',p)
        assert z,p;f=expr(z[1]);
        if lv in 'AB':
            [bound]=sp.solve(f,x);assert (f.subs(x,bound+1)>0) == (lv=='A');return bound
        if lv=='C':
            low,high=sorted(map(int,sp.solve(f,x)));assert f.subs(x,low-1)<0 and f.subs(x,high+1)<0
            return sum(bool(f.subs(x,i)>=0) for i in range(low,high+1))
        low,high=nums(parts[1]);return sum(bool(f.subs(x,i)>0) for i in range(low,high+1))
    if topic=='functions10' and u in (2,4,5) or topic=='power10' and u==4:
        f=expr(s.split('=',1)[1]);[v]=sp.solve(sp.diff(f,x),x);y=f.subs(x,v)
        if topic=='functions10' and u==2:
            if lv=='C':
                low,high=nums(parts[1]);return min(f.subs(x,i) for i in [low,high]+([v] if low<=v<=high else []))
            assert (sp.diff(f,x,2)>0)==(lv=='A');return y
        if topic=='functions10' and u==4:
            assert (sp.diff(f,x).subs(x,v+1)>0)==(lv in 'AC');return v
        if lv=='A':return v
        if lv=='B':return y
        if lv=='C':return v-int(re.search(r'перенесли на (\d+)',q)[1])
        return -y
    if topic=='functions10' and u==3:
        s=s.split('=',1)[1]
        if r'\ge' in s:
            assert int(s.split(r'\ge')[1])>0;return 0
        f=expr(s);g=f.subs(x,-x);return 1 if equal(f,g) else -1 if equal(f,-g) else 0
    if topic=='power10' and u<=3:
        if lv in 'AD':return expr(s)
        p=expr(s.split('=',1)[1]);args=re.findall(r'f\(([^()]*)\)',parts[1]);assert args
        vals=[p.subs(x,expr(a)) for a in args]
        return vals[0] if lv=='B' else vals[0]/vals[1]
    if topic=='power10' and u==5:
        l,r=map(expr,s.split('='));rs=sorted(sp.solveset(l-r,x,domain=sp.S.Reals));return rs[-1] if lv=='B' else rs[0]
    if topic=='roots10' and u<=3:
        if '=' not in s:return expr(s)
        l,r=map(expr,s.split('='))
        if u==3:return sp.solve(l-r,m)[0]
        return sp.solve(l-r,x)[0]
    if topic=='rationalpower10' and u<=1:return expr(s)
    if topic=='rationalpower10' and u==2:
        # independently read the exponent fractions from TeX; base equality is verified.
        z=[F(int(a),int(b)) for a,b in re.findall(r'\\frac\{(-?\d+)\}\{(\d+)\}',s)];bases=re.findall(r'(\d+)\^\{\\frac',s)
        assert len(set(bases))==1 and s.endswith(bases[0]+'^m'),s
        if lv=='C':p,=z;return p*int(re.search(r'\)\^\{(\d+)\}',s)[1])
        a,b=z;return a+b if lv=='A' else a-b
    if topic=='rationalpower10' and u==3:
        a=expr(s.split('=')[1]);assert a>0;return sp.simplify(expr(parts[1]).subs(x,a))
    if topic in ('roots10','rationalpower10') and u==5:
        l,r=map(expr,s.split('='));
        # SymPy's solve checks the original radical equation; explicitly re-substitute.
        rs=sp.solve(l-r,x,check=True);assert len(rs)==1,(s,rs);assert equal(l.subs(x,rs[0]),r.subs(x,rs[0]));return rs[0]
    raise ValueError(t['template'])

rows=json.load(open(sys.argv[1]));counts=collections.Counter();errors=[]
for t in rows:
    try:
        result=check(t);key=sp.Rational(t['a']);assert equal(result,key),(result,key)
        counts[t['template']]+=1
    except Exception as e:errors.append((t['template'],t['level'],t['q'],t['a'],repr(e)))
print('checked',sum(counts.values()),'of',len(rows),'templates',len(counts),'errors',len(errors))
for k,v in sorted(counts.items()):print(k,v)
for e in errors[:20]:print(e)
assert not errors
