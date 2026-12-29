"""Flag-count masking, comparison intervals and subchains."""
from itertools import product
from collections import Counter
from plateau import branch
out = Counter()


def exercise():
    g, M = 2, 7
    stored = {}
    for answers,flags,w in product(range(1<<g),range(1<<(2*g)),range(M-2)):
        h = flags.bit_count()
        mask = [flags>>(2*i)&3 for i in range(g)]
        active = any(v == 1 for v in mask)
        tail = (max((answers>>i)&1 for i,v in enumerate(mask) if v==1)
                if active else w+2)
        projected = sum(((v>>1)|((v&1)&(answers>>i)))<<i
                        for i,v in enumerate(mask))
        if not active:
            assert projected == sum((v>>1)<<i for i,v in enumerate(mask))
        keys = []
        for j in range(h+1):
            on,off = branch(flags,j,g)
            y = max([0] + ([w+2] if off else [])
                    + [answers>>i&1 for i in range(g) if on[i]])
            keys.append(M*j+y)
        assert max(keys) == M*h+tail
        label = flags | answers<<(2*g)
        for i in range(3*g):
            if label>>i&1:
                old,aux = stored[label^(1<<i), w]
                assert old <= max(keys) and not (aux & ~projected)
                out['comparable'] += 1
        stored[label,w] = max(keys), projected
        out['words'] += 1


def intervals():
    M = 7
    for h,i,j in product(range(6),range(M),range(M)):
        for y in range(M*h+i+1,M*h+j):
            assert y//M == h
            out['intermediate'] += 1
    # Delete any subset of transitions. The retained comparisons
    # still order on a single descending sequence.
    for m in range(1,13):
        for mask in range(1<<m):
            previous = None
            for i in range(m):
                if mask>>i&1:
                    continue
                top,negative,low = 2*(m-i),2*(m-i)-1,2*(m-i)-2
                assert (previous is None or previous >= top) and top>negative>low
                previous = low
                out['retained'] += 1
            out['masks'] += 1


if __name__ == '__main__':
    exercise()
    intervals()
    print(dict(out))
