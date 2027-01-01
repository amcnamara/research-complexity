"""Exact checks on all small sets of nonzero quotient labels."""
from collections import Counter
for d in range(1,5):
 count=Counter()
 V=range(1<<d)
 cols=[0]+[sum(1<<f for f in V if (f&i).bit_count()%2) for i in V if i]
 for W in range(1<<(len(V)-1)):
  S=[i for i in V if i and (W>>(i-1))&1]
  j=len(S)
  v=0
  for i in S:v^=i
  s=[sum((cols[i]>>f)&1 for i in S) for f in V]
  assert all(2*(t-1)**2-1-(-1)**t==8*(t//2)*((t-1)//2) for t in s)
  assert int(v==0)*len(V)+sum(8*(t//2)*((t-1)//2) for t in s)==len(V)*(j-1)*(j-2)//2
  count['all']+=1; count['higher with zero sum']+=j>2 and v==0
 print('quotient dim',d,dict(count))
