# /// script
# requires-python = ">=3.11"
# dependencies = ["typer>=0.12", "pydantic>=2"]
# ///
import sys, runpy,math
from pathlib import Path
src=Path(sys.argv[1])
sys.path.insert(0,str(src.parent))
p=runpy.run_path(str(src))['p_r']
f=runpy.run_path(str(Path(__file__).with_name('printed-arithmetic.2.py')))['tail']
for n in (7,8,9,10):
    for x in (0.901,0.833):
        for r in (x, math.sqrt(x)):
            calc=p(r,n-2)
            print('n',n,'r',r,'p_r',calc)
            assert abs(calc-f(r*r,n))<1e-9
print('All 16 quadrature results match number_check.py p_r to absolute tolerance 1e-9.')
