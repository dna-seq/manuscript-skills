# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
# Sensitivity check only. Under a two-sided Pearson test with intercept and
# n independent strain means, P=I_(1-R²)((n-2)/2,1/2). Evaluate by quadrature
# after substituting r = sin(theta) in the null density for correlation.
from math import asin,pi,sqrt,cos
def tail(x,n):
    a=asin(sqrt(x))
    def mass(lo):
        step=(pi/2-lo)/20000
        return sum(cos(lo+(i+.5)*step)**(n-2) for i in range(20000))*step
    return mass(a)/mass(0)
for x,p in [(0.901,0.0004),(0.833,0.0028)]:
    for n in range(7,11):
        print(f'R²={x}, reported p={p}, n={n}: expected p={tail(x,n):.7f}, rounding range {tail(x+.0005,n):.7f} to {tail(x-.0005,n):.7f}')
print('Fig 2 positive only without / only with / union',853-753,1459-753,853+1459-753)
print('Fig 2 negative only without / only with / union',45-32,149-32,45+149-32)
print('Fig 4 fractions opposite / same',188/507,12/507,258/498,2/498)
print('Fig S31 unresolved',33-25-5)
print('Screen coverage, unavailable, lost, allocated, unallocated',116/196,196-154,154-116,52+63,116-52-63)
print('Confirmation',3+4,'Fig 1 strains',6+2+1,'pair count',9*8//2)
for r in [.901,.833]:
    for n in (9,10):
        print(f'IF r={r} (not R²), n={n}: expected p={tail(r*r,n):.7f}, rounding range {tail((r+.0005)**2,n):.7f} to {tail((r-.0005)**2,n):.7f}')
