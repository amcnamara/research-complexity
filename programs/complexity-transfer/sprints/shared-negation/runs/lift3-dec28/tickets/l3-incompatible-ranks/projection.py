"""Small binary tests for the projection join, including every input list."""
from collections import Counter
from itertools import product
from functools import reduce
from operator import xor


def subsets(s):
    yield frozenset()
    for i in range(1, 1 << len(s)):
        yield frozenset(a for j,a in enumerate(s) if i >> j & 1)


def plus(a,b):
    return frozenset(x ^ y for x in a for y in b)


def spans(*xs):
    return reduce(plus,xs,frozenset({0}))


def tables():
    out = Counter()
    for dirs in (({0,1},{0,1},{0,2},{0,2}),({0,3},{0,1},{0,2},{0,4}),
                 ({0,1,2,3},{0,3},{0,4},{0,2,4,6}),
                 ({0,1},{0,2},{0,4},{0,8})):
        # One reference image per target, including shifts not
        # attained by the *allowed* sublists.
        targets = {reduce(xor,xs):xs for xs in product(*dirs)}
        width = max(len(spans(*dirs[:2]) & spans(*dirs[2:])),
                    *(len(set(dirs[k]) & spans(*(dirs[i] for i in range(4) if i != k)))
                      for k in range(4)))
        out["max states"] = max(out["max states"],width)
        for allowed in product(*(subsets(s) for s in dirs)):
            genuine = spans(*allowed)
            for target in range(16):
                out["cases"] += 1
                if target not in targets:
                    assert target not in genuine
                    out["out of image"] += 1
                    continue
                shift = targets[target]
                def visit(ids):
                    comp = spans(*(dirs[i] for i in range(4) if i not in ids))
                    if len(ids) == 1:
                        i, = ids
                        ways = {b ^ shift[i] for b in allowed[i]}
                    else:
                        k = len(ids)//2
                        ways = plus(visit(ids[:k]),visit(ids[k:]))
                    out["removed"] += len(ways - comp)
                    return ways & comp
                assert (0 in visit(range(4))) == (target in genuine)
    return out


def guards():
    out = Counter()
    # With two cosets, compare all possible enabled lists.
    for mask in range(16):
        raw = {j for j in range(4) if mask >> j & 1}
        hit = {i//2 for i in raw}
        a = any({2*j,2*j+1} <= raw for j in range(2))
        b = len(hit) > 1
        if a and not b:
            assert raw in ({0,1},{2,3})
        if hit and not b:
            assert len(hit)==1
        out["local guards"] += 1
    return out


if __name__ == "__main__":
    print(dict(tables()+guards()))
