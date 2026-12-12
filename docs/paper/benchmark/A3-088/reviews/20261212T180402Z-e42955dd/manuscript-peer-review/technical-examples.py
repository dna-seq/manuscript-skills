"""Small logical counterexamples, independent of the manuscript data."""
from math import cos,sin,pi
def score(tp,fp,fn):
    return tp/(tp+fp+fn)
print('Two equal objects merged into a single exact union. Both overlaps equal 0.5.')
print('At 0.4 a one-to-one assignment gives',score(1,0,1),'where credit for both would give',score(2,0,0))
print('At exactly 0.5 strict > gives',score(0,1,2),'and inclusive >= with single credit gives',score(1,0,1))
print('Sparse and dense volume example. Image scores one of one and zero of nine.')
print('Image mean', (score(1,0,0)+score(0,0,9))/2, 'vs pooled',score(1,0,9))
print('Ratio of means vs mean of ratios, two thresholds')
p=[.80,.4]; b=[.70,.20]
print('relative gains',sum(p)/sum(b)-1,sum(x/y-1 for x,y in zip(p,b))/len(p))
print('High scores fixed at .40 in both cases. Low scores change from .80 to .50.')
print('High/low ratios',.40/.80,.40/.50)
print('One frequency pair of a real cosine. Both phases shifted by +pi/3.')
phi=pi/3
print('Pair sum at zero is now',complex(cos(phi),sin(phi)), 'vs original 1. Its real part is',cos(phi))
print('Reconstruction example, marker f-h, nearest neighbours, h=2')
f=[0,5,4,3,4,5,0]
r=[v-2 for v in f]
while True:
    new=[min(v,max(r[max(0,k-1):k+2])) for k,v in enumerate(f)]
    if new==r:break
    r=new
print('f',f,'R',r,'R>=2',[int(v>=2) for v in r],'f-R>=2',[int(x-v>=2) for x,v in zip(f,r)])
