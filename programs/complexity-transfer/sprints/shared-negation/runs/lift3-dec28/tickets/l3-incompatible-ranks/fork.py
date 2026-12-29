"""Exact tests in the independent quotient after the routing step."""
from collections import Counter
from itertools import product, combinations

out = Counter()


def rel(a,l,r):
    return (a ^ r) | ((l ^ r) << 1)


def choices(tag):
    return [(l,r) for l,r in product(range(2),repeat=2)
            if (not l or tag in (1,3)) and (not r or tag in (2,3))]


def translated():
    # Physical boundary coordinates shifted at both ends. tag=3 is
    # the invalid simultaneous enlargement used as the adverse check.
    for tag in range(4):
        for base in choices(tag):
            for a in range(2):
                for x,y,z in product(range(2),repeat=3):
                    t = rel(a,*base) ^ rel(x,y,z)
                    projected = {b for b in (0,1) for l,r in choices(tag)
                                 if rel(b,l ^ y,r ^ z)==t}
                    if tag < 3:
                        assert projected == {a ^ x}
                        for mask in range(4):
                            seen = any((mask >> i) & 1 for i in projected)
                            assert seen == bool(mask >> (a ^ x) & 1)
                            out["permission checks"] += 1
                    else:
                        assert projected == {0,1}
                        out["failed projections"] += 1


def incompatible():
    for n in range(1,7):
        for s,t in combinations(product((1,2),repeat=n),2):
            # In their coordinatewise sum precisely the differing
            # positions have a new projected direction.
            actual = [sum(any(rel(a,*v)==0 for v in choices(p|q))
                          for a in (0,1)) for p,q in zip(s,t)]
            assert actual == [1+(p!=q) for p,q in zip(s,t)]
            assert 2 in actual
            out["incompatible pairs"] += 1
        for tags in product(range(3),repeat=n):
            active = [set(rel(0,*v) for v in choices(p)) for p in tags]
            assert all(1 not in options for options in active)
            for j in range(n):
                # Moving all switches on this prefix are necessary.
                assert all(1 not in options for options in active[:j+1])
                out["prefix checks"] += 1
            out["layouts"] += 1


if __name__ == "__main__":
    translated()
    incompatible()
    print(dict(out))
