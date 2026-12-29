"""The same rank jumps on all permutations, with many disjoint sensitive sets."""
from collections import Counter

stats = Counter()
for m in range(10,151):
    for g in range(2, min(m,27)):
        u = 9+m%7
        step = g*u+1
        start = (m*step//g+1)*g
        words = [(start-t*step)//g for t in range(m+1)]
        diff = [x-y for x,y in zip(words,words[1:])]
        for t,loss in enumerate(diff):
            assert loss == u+(t%g == 0)
            sign = -1 if t >= m-1-t else 1
            room = max(t,m-1-t)
            j = next(v for v in range(1,g+1)
                     if ((t+sign*v)%g == 0) != (t%g == 0))
            assert room//j >= (m-1)//(2*g)
            if room >= j:
                assert diff[t+sign*j] != loss
            stats['corners'] += 1
        a = words
        deg = 0
        while any(a):
            deg += 1
            a = [x-y for x,y in zip(a,a[1:])]
        assert deg-1 >= m-(m+g-1)//g+1
        stats['symmetric degrees'] += 1
print(dict(stats))
