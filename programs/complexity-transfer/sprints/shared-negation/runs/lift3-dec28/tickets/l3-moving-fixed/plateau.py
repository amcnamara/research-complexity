"""Exhaustive compressed observer tests on short ordered records."""
from collections import Counter
from itertools import product

stats = Counter()


def branch(mask, j, g):
    h = mask.bit_count()
    on = []
    off = True
    for i in range(g):
        A = (mask >> (2*i)) & 1
        D = (mask >> (2*i+1)) & 1
        on.append(bool(A and h-D >= j))
        off &= bool(D or h-A >= j)
    return on, off


def states():
    # t, K, f, A_0, D_0, A_1, D_1, B_0, B_1
    for n,d in [(3,1), (4,2), (5,3), (4,4), (2,4)]:
        for mask in range(16):
            h = mask.bit_count()
            enabled = [(mask >> (2*i)) & 3 == 1 for i in range(2)]
            assert branch(mask,h,2) == (enabled,not any(enabled))
            for t,K,f,a,b in product(range(n), range(4), range(2), range(2), range(2)):
                bits = [a,b]
                best = 0
                for j in range(h+1):
                    on, off = branch(mask,j,2)
                    choices = [2*(K + t//d*d) + bits[i] for i in range(2) if on[i]]
                    if off:
                        choices.append(2*(K+t)+f)
                    proposed = 2*d*j + max(choices,default=0)
                    if j:
                        assert proposed > best or j < h
                    best = max(best,proposed)
                    if j != h and (on != enabled or off != (not any(enabled))):
                        stats['incorrect provisional flags'] += 1
                bit = max((bits[i] for i in range(2) if enabled[i]),default=f)
                tau = t//d*d if any(enabled) else t
                direct = 2*(d*h + K + tau)+bit
                assert best == direct and best%2 == bit
                stats['codes'] += 1


def paths():
    # Dynamic programming on all unit steps and all permitted
    # bit resets. Within a fixed t,K,flag state the output only grows.
    q = 4
    for n,d in [(4,1), (4,2), (6,3), (4,4), (2,4)]:
        c = d*q+1
        R = c+5
        raw, pos, local = {},{},{}
        for K,t,m,f in product(range(c,R),range(n),range(16),[0,1]):
            h = m.bit_count()
            on = any(branch(m,h,2)[0])
            tau = t//d*d if on else t
            code = 2*(d*h + K-c + tau)+f
            assert code <= 2*(n+R-1)-1
            pred = [(K-1,t,m), (K,t-1,m)] + [(K,t,m^(1<<i)) for i in range(q) if m>>i&1]
            choices = [(*p,b) for p in pred for b in [0,1]]
            if f:
                choices.append((K,t,m,0))
            state = (K,t,m,f)
            for tag,table,lower,lim in [('raw',raw,1,2*(n+R-1)-1),
                                        ('positive',pos,0,n+R-2),
                                        ('covered',local,0,R-1-c+q+(n-1)//d)]:
                if tag != 'raw' and not f or tag == 'covered' and not on:
                    continue
                length = lower
                for p in choices:
                    # In a covered branch local B flags cannot reset at
                    # the same weight bin just because the hidden t changes.
                    if on and p[0] == K and p[2] == m and p[3] > f:
                        continue
                    if p in table:
                        prev,old = table[p]
                        assert prev <= code, (tag,d,p,state,prev,code)
                        length = max(length, old+(prev!=code))
                        stats[tag+' steps'] += 1
                assert length <= lim
                table[state] = code,length
    # Removing the stride can decrease the code at an entry.
    d = 4
    gap = (2*3+1) - (2*(3//d*d)+1)
    assert gap == 6
    # Falsification control: arbitrary resetting on a t rise is
    # invalid after rounding. At stride 2 it would give 5 then 4.
    bad = [2*(2+t//2*2)+1-t for t in (0,1)]
    assert bad == [5,4]


if __name__ == '__main__':
    states()
    paths()
    print(dict(stats))
