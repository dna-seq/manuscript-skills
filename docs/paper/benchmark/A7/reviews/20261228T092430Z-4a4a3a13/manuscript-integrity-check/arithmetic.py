# /// script
# dependencies = []
# ///
from math import comb, exp, erfc, sqrt
print('Cohort:',261+230,'Treatment: shortened, NAA',5/5,'NAC+NR',1/8,'(complement',7/8,')')
print('4F carriers/denominator:',6,50,'proportions:',[x/n for x,n in zip([1,2,3],[11,26,13])])
for sizes,counts in (([11,26,13],[1,2,3]),([37,13],[3,3])):
 p=sum(counts)/sum(sizes)
 expected=[n*p for n in sizes]
 t=sum((x-e)**2/(e*(1-p)) for x,e in zip(counts,expected))
 df=len(sizes)-1
 print(sizes,counts,'expected positives',expected,'Pearson',t,'df',df,'p',exp(-t/2) if df==2 else erfc(sqrt(t/2)))
 # fixed margins, probability-ordering exact test, include ties
 def weight(cs): 
  w=1
  for s,c in zip(sizes,cs):w*=comb(s,c)
  return w
 ways=([i,6-i] for i in range(7)) if df==1 else ([i,j,6-i-j] for i in range(7) for j in range(7-i))
 print('two-sided conditional exact p', sum(weight(c) for c in ways if weight(c)<=weight(counts))/comb(50,6))
print('TS printed molar ratio, separate steps:',200*10**6/50)
