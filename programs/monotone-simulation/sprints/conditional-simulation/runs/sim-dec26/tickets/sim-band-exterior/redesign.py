"""Local comparison identities and two compatible template systems.
The vertices are labelled from zero. Some finite controls deliberately use
smaller size ratios than the asymptotic construction.
"""
from itertools import combinations, product
from math import comb


def comparisons():
    count = 0
    for m in range(1, 7):
        for r, code in product(range(m+1), repeat=2):
            for f, a, b, A, B, d, v in product(range(2), repeat=7):
                if not (a <= f <= b and A <= f <= B):
                    continue
                base = m if a else r if b else 0
                rank = max(base, code) if A or v else base
                if d or not B:
                    rank = min(rank, code)
                if not f and not b and not v:
                    assert rank == 0
                if f and a and not d:
                    assert rank == m
                if (A and d) or (not B and v):
                    assert rank == code
                # All off-domain choices are independent.
                for fd, fv in product(range(2), repeat=2):
                    if (d and fd != f) or (v and fv != f):
                        continue
                    for t in range(1, 2*m+2):
                        def j(e):
                            return 2*code+e >= t
                        old = a or (b and 2*r+f >= t)
                        wire = ((A and j(1)) or (v and j(fv)) or
                                (old and (not d or j(fd)) and (B or j(0))))
                        assert wire == (2*rank+f >= t)
                        count += 1
    return count


def edge(a, b):
    return min(a, b), max(a, b)


def moved(pairs, perm):
    return {edge(perm[x], perm[y]) for x, y in pairs}


def switches(bits):
    for i, bit in enumerate(bits):
        x = 4+4*i
        yield ((x, x+2), (x+1, x+3)) if bit else ((x, x+1), (x+2, x+3))


def yes(n, bits):
    absent = {(0, 1), (0, 2), (0, 3), (1, 2)}
    clique = {1, 3}
    for pairs in switches(bits):
        absent.update(pairs)
        clique.update(a for a, _ in pairs)
    for j in range(4+4*len(bits), n, 2):
        clique.add(j)
        if j+1 < n:
            absent.add((j, j+1))
    assert all(x not in clique or y not in clique for x, y in absent)
    b = (n+1)//2
    assert len(clique) == b
    assert len(absent) <= 2*n-3*b+3
    for i, bit in enumerate(bits):
        x = 4+4*i
        assert ((x, x+1) not in absent) == (x in clique and x+1 in clique) == bool(bit)
    return absent


def no(n, bits, groups, reserved, h):
    b = (n+1)//2
    w = comb(b, 2)
    top = comb(n, 2)-(2*n-3*b+3)
    block = set(sum(groups, []))
    gaps = set()
    pre = list(reserved)
    for pairs in switches(bits):
        pre.extend(pairs)
    for group in groups:
        for k in range(0, len(group), 4):
            tail = group[k:k+4]
            if len(tail) == 4:
                for pair in (tuple(tail[:2]), tuple(tail[2:])):
                    gaps.add(pair)
                    pre.append(pair)
            else:
                pre.extend((a,) for a in tail)
    assert len(block) == b and len(gaps) >= sum(bits)
    assert len(set().union(*pre)) == sum(map(len, pre))
    assert w-len(gaps)+sum(bits) <= w
    for deficit in (1, h):
        parts = b-deficit
        assert len(pre) <= parts
        available = iter(sorted(set(range(n))-set().union(*pre)))
        partition = []
        for i in range(parts):
            size = 2+(i < n-2*parts)
            part = list(pre[i]) if i < len(pre) else []
            part.extend(next(available) for _ in range(size-len(part)))
            partition.append(part)
        assert next(available, None) is None
        missing = {edge(a, b) for part in partition for a, b in combinations(part, 2)}
        assert {(a, b) for a, b in missing if a in block and b in block} == gaps
        for i, bit in enumerate(bits):
            x = 4+4*i
            assert ((x, x+1) not in missing) == bool(bit)
        if deficit == 1:
            assert comb(n, 2)-len(missing) == top
            free = sum(any(z not in block for z in part[1:]) for part in partition)
            dense_min_bound = top-comb(free, 2)+sum(bits)
        else:
            assert dense_min_bound <= comb(n, 2)-len(missing)
    return gaps


def templates():
    cases = cross = 0
    p = 2
    reserved = [(12, 13), (14, 15), (16, 17)]
    for u, v in product(range(64, 72), range(192, 200)):
        b, B = (u+1)//2, (v+1)//2
        small = list(range(18, 18+b))
        extra = list(range(u, u+B-b))
        pi = list(range(v))
        pi[:4] = [3, 2, 1, 0]
        for group in (small, extra):
            for k in range(0, len(group)-3, 4):
                i, j = group[k+1:k+3]
                pi[i], pi[j] = pi[j], pi[i]
        assert set(pi[:u]) == set(range(u))
        banks = []
        for bits in product(range(2), repeat=p):
            s, t = yes(u, bits), yes(v, bits)
            assert s <= t
            a = no(u, bits, [small], reserved, 2)
            z = no(v, bits, [small, extra], reserved, 2)
            assert a <= z and not z & moved(z, pi)
            banks += [(s, a, u), (t, z, v)]
            cases += 2
        for (s, a, n), (t, z, n2) in product(banks, repeat=2):
            # Whichever layout is smaller, both forbid all six pairs in
            # the special four-set jointly, and already one forbids
            # disjoint pairs covering all but at most one other vertex.
            l = min(n, n2)
            banned = s | moved(t, pi)
            assert set(combinations(range(4), 2)) <= banned
            unused = [x for x in s if 4 <= x[0] and x[1] < l]
            assert len(set().union(*unused)) == 2*len(unused)
            assert 1+l-4-len(unused) < (l+1)//2
            assert not a & moved(z, pi)
            cross += 1
    return cases, cross


if __name__ == "__main__":
    print("gate checks", comparisons())
    print("templates and joint comparisons", templates())
