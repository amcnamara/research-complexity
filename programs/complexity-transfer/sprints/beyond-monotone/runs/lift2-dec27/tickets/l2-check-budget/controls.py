"""Adverse finite incidence checks for total additions. Python 3.12+."""
from itertools import product
from functools import reduce
from operator import xor


def bitset(indices):
    return sum(1 << i for i in indices)


def parity(indices):
    return reduce(xor, (1 << i for i in indices), 0)


def image(edges):
    # Boundary vectors, with one representative edge set for each vector.
    result = {0: 0}
    for i, (x, y) in enumerate(edges):
        result.update({p ^ (1 << x) ^ (1 << y): f | (1 << i)
                       for p, f in result.items()})
    return result


def shared_cycles():
    # Six triangle layers. Consecutive layers have three vertical edges.
    triangles = [[(3*j+i, 3*j+(i+1) % 3) for i in range(3)] for j in range(6)]
    links = [[(3*j+i, 3*((j+1) % 6)+i) for i in range(3)] for j in range(6)]
    edges = sum(triangles+links, [])
    assert len(edges) == len({frozenset(e) for e in edges}) == 36
    assert all(sum(x in e for e in edges) == 4 for x in range(18))
    offsets = image(edges)
    assert len(offsets) == 1 << 17

    # At an active vertex allow parity y on internal incidences. Other
    # addresses are zero. Inactive rows contain just the zero tuple.
    for dense in (False, True):
        other = 1 if dense else 3
        left, right = triangles[0], triangles[other]
        support = left + right + (links[0] if dense else [])
        verts = sorted({x for edge in support for x in edge})
        degrees = {v: sum(v in edge for edge in support) for v in verts}
        assert set(degrees.values()) == {3 if dense else 2}
        cost = sum((1 << (d-1))-1 for d in degrees.values())
        exact = image(support)
        two_cycles = image(left + right)
        answers = set()
        # Blank extra positions and the nontrivial fixed exterior bits both
        # give a unique parity adjustment on the overlapping masks.
        for fixed in range(8):
            for bits in range(8):
                guessed = [((bits & ((2 << i)-1)).bit_count() ^ (fixed >> i)) & 1
                           for i in range(3)]
                recovered = 0
                for i in range(3):
                    h = (guessed[i] ^ (fixed >> i) ^ recovered.bit_count()) & 1
                    recovered |= h << i
                assert recovered == bits
                if dense:
                    delta = parity(v for i, e in enumerate(links[0])
                                   if recovered >> i & 1 for v in e)
                    answers.update(y ^ delta for y in two_cycles)
        if dense:
            assert answers == set(exact)
            # Fixing any one vertex leaves every other internal degree at
            # least two. Every residual parity still projects to both bits.
            for w in verts:
                assert all(sum(v in e and w not in e for e in support) >= 2
                           for v in verts if v != w)
        else:
            # At a pinned triangle its other two vertices each determine
            # the third edge. They agree exactly for even total demand.
            for a, b, c, t in product(range(2), repeat=4):
                assert ((a ^ t ^ b) == (c ^ t)) == ((a ^ b ^ c) == 0)

        # On every inconsistent pattern choose slopes on just one odd
        # component. Check every enabled tuple against actual two-bit
        # tables at each location of the single public charge.
        neg = checks = 0
        for word in range(64):
            demand = bitset(v for i, v in enumerate(verts) if word >> i & 1)
            if demand in exact:
                continue
            neg += 1
            bad = support if dense else (left if (word & 7).bit_count() % 2 else right)
            active = bitset({v for e in bad for v in e})
            assert (demand & active).bit_count() % 2 == 1
            slope = bitset(i for i, e in enumerate(edges) if e in bad)
            for c in range(18):
                mask = offsets[(demand & active) ^ (1 << c)]
                for v in range(18):
                    star = [i for i, e in enumerate(edges) if v in e]
                    used = [i for i in star if edges[i] in support]
                    for t in range(1 << len(used)):
                        if t.bit_count() % 2 != (demand >> v & 1):
                            continue
                        row = bitset(e for i, e in enumerate(used) if t >> i & 1)
                        value = (mask ^ (slope & row)) & bitset(star)
                        assert value.bit_count() % 2 == (v == c)
                        checks += 1
        print("prism" if dense else "separated triangles",
              "extra ports", cost, "coherent", len(exact), "Bob", neg, "tests", checks)


def odd_component():
    # Enumerate cut indicators of odd sets and odd factors independently.
    edges = list(product(range(3), range(3, 6)))
    all_edges = (1 << len(edges))-1
    cuts = [bitset(i for i, (a, b) in enumerate(edges) if (x >> a ^ x >> b) & 1)
            for x in range(64) if x.bit_count() % 2]
    factors = []
    for keep in range(512):
        boundary = parity(v for i, e in enumerate(edges) if keep >> i & 1 for v in e)
        if boundary == 63:
            factors.append(keep)
    true, no_matching = 0, 0
    for x in range(512):
        witness = any(c & x == c for c in cuts)
        refutations = [f for f in factors if not f & x]
        assert witness != bool(refutations)
        true += witness
        if refutations and min(f.bit_count() for f in refutations) > 3:
            no_matching += 1
    assert true and no_matching
    # A direct ternary parity, a binary test, and an equality splitter
    # for four uses with a common internal value.
    for a, b, c, d in product(range(2), repeat=4):
        assert (a ^ b ^ c ^ d == 0) == (a ^ b == c ^ d)
        assert (a == b or c == 1) == ((a, b) in
                ([(0, 0), (1, 1)] + ([(1, 0), (0, 1)] if c else [])))
    assert all_edges == 511
    print("K3,3 deletion words", true, "odd,", 512-true, "even,", no_matching,
          "even without perfect matching")


if __name__ == "__main__":
    shared_cycles()
    odd_component()
