"""Exhaust block sensitivity and random thinning on all 3-bit response tables."""
from collections import Counter

stats = Counter()
for table in range(256):
    for x in range(8):
        bad = [t for t in range(1,8) if (table >> (x^t) ^ table >> x) & 1]
        packing = [0]*8
        for s in range(8):
            packing[s] = max([0]+[1+packing[s^t] for t in bad if (s&t)==t])
        b = packing[7]
        q = 2*(b+1)
        # Probability of the selected colour pattern is proportional
        # to (q-1)^(number of sites missing this colour).
        n = 0
        for s in range(8):
            if not any(s&t == t for t in bad):
                n += (q-1)**(3-s.bit_count())
        assert n*q >= (q-b)*q**3
        stats['rooted tables'] += 1
        # Enumerate ordered partitions into three colours, including empty cells.
        for a in range(8):
            for c in range(8):
                if not a&c:
                    y = 7^a^c
                    assert sum(any(s&t == t for t in bad) for s in [a,c,y]) <= b
                    stats['partitions'] += 1

# Include the two rounding losses and both ends of the coarse block.
for ell in range(2400,24000,13):
    n_over_m_inv = 8 << ((ell+199)//200)
    low = (2*n_over_m_inv-1).bit_length()
    high = (16*n_over_m_inv-1).bit_length()
    width = min((9*ell//20-(2*ell+4)//5+1)//3-2,ell//24)
    assert low+high < width
    stats['rounded margins'] += 1
print(dict(stats))
