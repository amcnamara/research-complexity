"""Adverse tests of adaptive branch accounting and single-path mixing."""
from itertools import product

from layout import grid, make, selected


def tree_shapes(depth):
    yield ("",)
    if depth:
        smaller = tuple(tree_shapes(depth-1))
        for left,right in product(smaller,repeat=2):
            yield tuple("0"+p for p in left) + tuple("1"+p for p in right)


def branch_test():
    # A leaf is first exposure of the selector, possibly before budget runs out.
    cases = 0
    for B in range(5):
        for leaves in tree_shapes(B):
            padded = set()
            for path in leaves:
                for suffix in product("01",repeat=B-len(path)):
                    word = path+"".join(suffix)
                    assert word not in padded
                    padded.add(word)
            assert len(padded) == 2**B
            cases += 1
    # Two visits, with a fixed extra separator exposed on crossing.
    # Spend one choice to continue if the first bit is 1, and one
    # to continue if the second is 0. Both choices must be zero.
    def cap(a,b):
        first,second = a,1-b
        return (first,first+second), "0"*(first+second)
    L,R = cap(0,0),cap(1,1)
    assert L[1] == R[1] == "0" and L[0] != R[0]
    assert cap(1,0)[1] == "00"
    return cases


def splits(k, labels, bit):
    p = k*k
    tested = (0,3,4) if bit else (0,1,2)
    return {row[j] for v in range(p) for row in [grid(k,v)] for j in tested
            if labels[5*v+j] != labels[5*p+row[j]]}


def mixing():
    k, p = 2,4
    sources = [make(k, tuple((u >> i) & 1 for i in range(p))) for u in range(1<<p)]
    cases = 0
    for row in product(range(2),repeat=p):
        for y in product(range(2),repeat=p):
            base = tuple(l for l in row for _ in range(5))+y
            # Arbitrary bundle colors plus one internal change of bit owner.
            for flip in range(-1,5*p):
                raw = tuple(l ^ int(j==flip) for j,l in enumerate(base))
                start = raw[:5*p:5]
                heavy = next((l for l in (0,1) if start.count(l)>p//2),None)
                # Assign the post-cut portion of a heavy tile a fresh label.
                labels = tuple(2 if l==heavy and j>=5*p else l for j,l in enumerate(raw))
                bad = sum(len(set(raw[i:i+5]))>1 for i in range(0,5*p,5))
                vals = [splits(k,labels,b) for b in (0,1)]
                assert p <= 448*(bad+sum(map(len,vals)))
                if heavy is not None:
                    assert min(map(len,vals)) > p//2
                for b in (0,1):
                    fixed = sum(1<<i for i in vals[b])
                    compatible = 0
                    for diff,src in enumerate(sources):
                        ok = True
                        # Repeat the change at every occurrence of one label.
                        for label in set(labels):
                            mixed = tuple(x if l==label else 0 for x,l in zip(src,labels))
                            ok &= selected(k,mixed,b)
                        assert ok == (fixed & diff == 0)
                        compatible += int(ok)
                        cases += 1
                    assert compatible == 1 << (p-len(vals[b]))
    return cases


if __name__ == "__main__":
    print("binary tree shapes",branch_test())
    print("label and seed-difference trials",mixing())
