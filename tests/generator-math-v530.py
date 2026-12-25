"""Evaluate the mathematical check expressions emitted by our generator using exact arithmetic.
Run with JSON files produced by V527_SAMPLES and V528_SAMPLES tests. Not a natural-language proof audit.
"""
import ast, json, sys, sympy as sp
class Exact(ast.NodeTransformer):
    def visit_Constant(self,n):
        if type(n.value) is int:return ast.copy_location(ast.Call(func=ast.Name(id='Integer',ctx=ast.Load()),args=[n],keywords=[]),n)
        return n
x=sp.Symbol('x',real=True)
def quadrant(a,b):
    return 1 if a>0 and b>0 else 4 if a>0 else 2 if b>0 else 3
scope={k:getattr(sp,k) for k in ['Integer','sqrt','root','gcd','lcm','ilcm','log','diff','integrate','solve','solveset','S','binomial']}
scope.update(x=x,quadrant=quadrant,abs=abs,max=max,min=min,len=len,sum=sum,range=range,__builtins__={})
rows=[r for p in sys.argv[1:] for r in json.load(open(p))]; errors=[]
for r in rows:
    try:
        tree=ast.fix_missing_locations(Exact().visit(ast.parse(r['check'],mode='eval')))
        v=eval(compile(tree,'<generated check>','eval'),scope)
        if sp.simplify(sp.sympify(v)-sp.Rational(r['a']))!=0:errors.append((r['q'],r['a'],str(v)))
    except Exception as e:errors.append((r['q'],r['a'],str(e)))
print(f'Exact symbolic checks {len(rows)-len(errors)}/{len(rows)}; errors {len(errors)}')
for row in errors[:40]:print(row)
sys.exit(bool(errors))
