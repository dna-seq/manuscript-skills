# /// script
# dependencies = []
# ///
from math import comb,erfc,sqrt,exp
def pearson(n, obs):
    f=sum(obs)/sum(n)
    return sum((k-m*f)**2/(m*f*(1-f)) for m,k in zip(n,obs))
def w(k):
    return comb(13,k)*comb(37,6-k)
def one_sided(odds, subset):
    weights=[w(k)*odds**k for k in range(7)]
    return sum(weights[k] for k in subset)/sum(weights)
def limit(right):
    lo,hi=0,100
    for _ in range(100):
        v=(lo+hi)/2
        p=one_sided(v,range(3,7) if right else range(4))
        if (p<.025)==right: lo=v
        else: hi=v
    return (lo+hi)/2
a=pearson([11,26,13],[1,2,3])
b=pearson([37,13],[3,3])
print('All bins, Pearson df=2',a,exp(-a/2))
print('Upper against rest, Pearson df=1',b,erfc(sqrt(b/2)))
print('Probability-ordered two-sided Fisher',one_sided(1,[k for k in range(7) if w(k)<=w(3)]))
print('Sample odds ratio',3*34/(3*10),'conditional central 95% limits',limit(True),limit(False))
