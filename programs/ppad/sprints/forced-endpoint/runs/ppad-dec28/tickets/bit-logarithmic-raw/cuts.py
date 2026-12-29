"""Check perimeter pairing on abstract signed subbox interfaces, plus report sizes."""
from collections import Counter, defaultdict
from itertools import product

# Two adjacent 2 by 2 arrays. A vertex here is (half, local square).
# Internal horizontal and vertical contacts in each array, then two seam contacts.
interfaces = [((h, i), (h, j)) for h in (0, 1)
              for i, j in ((0, 1), (2, 3), (0, 2), (1, 3))]
interfaces += [((0, 1), (1, 0)), ((0, 3), (1, 2))]
source = "source"


def one(signs, stats):
    local = defaultdict(dict)
    outer = [{10: 1}, {}]
    local[0, 1][10] = 1
    for e, ((a, b), z) in enumerate(zip(interfaces, signs)):
        if z:
            local[a][e] = -z
            local[b][e] = z
            if e >= 8:
                outer[0][e], outer[1][e] = -z, z
    charge = [sum(h.values()) for h in outer]
    assert sum(charge) == 1
    if any(charge[h] == 0 and sum(f.values()) for (h, _), f in local.items()):
        return  # neutral with a nonzero subcharge violates coverage
    succ, pred, present = {}, {}, set()
    expected = set()

    def link(u, v, z):
        if z < 0:
            u, v = v, u
        assert u not in succ and v not in pred and u != v
        succ[u], pred[v] = v, u

    for h in (0, 1):
        keys = sorted(outer[h])
        for mask in range(1, 1 << len(keys)):
            tag = frozenset(x for i, x in enumerate(keys) if mask >> i & 1)
            rev = 1 if len(tag) % 2 else -1
            for j in range(4):
                nd = (h, j)
                plus, minus = (sorted(x for x, t in local[nd].items() if t == z)
                               for z in (1, -1))
                for x in local[nd]:
                    u = (nd, tag, x)
                    present.add(u)
                    z = local[nd][x]
                    if x < 8:
                        a, b = interfaces[x]
                        if nd == a:
                            link((b, tag, x), u, z*rev)
                    elif tag == {x}:
                        if x == 10:
                            link(source, u, 1)
                        elif h == 0:
                            link((interfaces[x][1], tag, x), u, z)
                    elif x in tag:
                        link((nd, tag-{x}, x), u, z*rev)
                for a, b in zip(plus, minus):
                    link((nd, tag, a), (nd, tag, b), rev)
                for x in (plus+minus):
                    own = plus if x in plus else minus
                    if own.index(x) >= min(len(plus), len(minus)):
                        expected.add((nd, tag, x))
    assert set(succ) | set(pred) == present | {source}
    assert source in succ and source not in pred
    assert (set(succ) ^ set(pred)) == expected | {source}
    v = source
    for _ in range(len(present)+1):
        if v not in succ:
            break
        v = succ[v]
    assert v in expected
    stats["layouts"] += 1
    stats["detached answers"] += len(expected)-1
    shared = len(outer[0]) == 3 and abs(charge[0]) == 1
    for (h, _), tag, _ in expected:
        z = outer[h][min(tag)]
        vote = bool(h) ^ (z < 0)
        flip = h == 0 and shared and z*charge[h] < 0
        assert (vote ^ flip) == (charge[1] > 0)
        stats["answers"] += 1
        stats["flips"] += int(flip)


def reports():
    tests = 0
    for p, r in product((1, 2, 8, 32, 128), (1, 2, 5)):
        n, u = 4*r+3, 8*4*64*p+16
        l = max(12*(p+r+1)+2, 1+(p+1)*(n+2))
        j = l*l
        size = 108*u*l
        m = (l-2)//3
        extra = (1 << ((size//16).bit_length()-1))**2
        assert m >= 4*(p+r+1)
        assert (extra-m)//(4*p) >= j+2
        assert extra-m-p >= n-1 and extra-m > p+r+2
        for (lower, pairs), slots in product(
                ((1, 0), (3, 1), (5, 1), (2*j+5, j+1)), (0, 1, 3)):
            assert pairs + (extra-pairs) + 1 == extra+1
            kept = extra-slots-(lower-1)//2
            assert kept >= 0 and lower+2*slots+2*(1+kept) == 2*extra+3
            tests += 1
    print(tests, "size and report checks")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    stats = Counter()
    for pattern in product((-1, 0, 1), repeat=10):
        one(pattern, stats)
    print(dict(stats))
    reports()
