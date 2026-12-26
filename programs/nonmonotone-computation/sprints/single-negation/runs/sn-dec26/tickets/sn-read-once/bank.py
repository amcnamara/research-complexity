"""Controls for (11)-(19). Bits 0 and 1 in the bank supply x0 and x1."""
from itertools import combinations, product

from graphs import hit, parts


def seed(x, z, mask):
    g = x & mask == mask
    return bool((z and (x & 1 or g)) or (g and x & 3))


def ports():
    """Presence of each bank marker at a port and the full-cube identities."""
    m = 4
    vertices = (1 << m) - 1
    edges = tuple((1 << i) | (1 << j) for i, j in combinations(range(m), 2))
    mask = ((1 << len(edges)) - 1) << 2
    all_a = mask | 3
    cases = proofs = mixed = 0
    for assigned in parts(mask):
        need = [sum(4 << i for i, e in enumerate(edges) if e >> v & 1) & assigned
                for v in range(m)]
        for o in parts(vertices):
            q = hit(edges, o)
            supplied = all_a ^ assigned
            for v in range(m):
                if not (o >> v & 1):
                    supplied |= need[v]
            conflicts = sum(4 << i for i, e in enumerate(edges) if e & o == e)
            assert all_a ^ supplied == conflicts & assigned
            qj, qc = bool(conflicts & assigned), bool(conflicts & ~assigned)
            # All projected high seed proof supports in (19).
            for s in (1, mask, mask | 1, mask | 2):
                Y = s | (supplied if q else 0)
                passed = (Y & mask) != mask
                assert passed == ((s & mask != mask) and (not qc or qj))
                proofs += 1
            mixed += qj and qc
            for a in parts(all_a):
                live = sum(1 << v for v, required in enumerate(need)
                           if required & a == required)
                unassigned_on = a | assigned == all_a
                for d in parts(vertices):
                    pm = (o | d == vertices) and (a == all_a)
                    pstar = unassigned_on and (o | (d & live) == vertices)
                    if not q:
                        assert pstar == pm
                    # H(X,z) <= H(X or a,z) for either z. Factor the t in both.
                    for h, ha in ((False, False), (False, True), (True, True)):
                        assert ((pm or q) and (ha if q else h)) == (
                            (pstar and h) or (q and ha))
                        cases += 1
    print("K4 assignments", 1 << len(edges), "continuation cases", cases,
          "proof tests", proofs, "port choices with both conflicts", mixed)


def words():
    """Examine the actual supplies (12) and guard, including t=0 and Q=1."""
    mask = 0b11100
    n = 0
    for x, a in product(parts(mask | 3), repeat=2):
        for t, p, q, z in product((0, 1), repeat=4):
            b, c = t and p and a == mask | 3, t and q
            S = b or c
            data = (x if b else 0) | ((x | a) if c else 0)
            guard = (x | (a if c else 0)) & mask == mask
            Y = x | (a if q else 0)
            assert seed(data, S and z, mask) == (S and seed(Y, z, mask))
            assert seed(data, S and not guard, mask) == (
                S and bool((Y & 1) or (Y & 2 and (Y & mask == mask))))
            n += 1
    print("actual selector and guard cases", n)


def matching(k):
    """Inherited rows and columns on an induced matching, then (15)."""
    full = (1 << k) - 1
    pairs = 0
    for i, j in product(parts(full), repeat=2):
        q = bool(i & j)
        after = (full ^ i) | (full ^ j)
        assert not (q and after == full)
        if i != j:
            assert (i & (full ^ j)) or (j & (full ^ i))
        pairs += 1
    print("matching edges", k, "matrix entries", pairs, "incompatible ones", 1 << k)


def layers():
    # Use all monotone guards on three data bits specified by their (possibly
    # redundant) lists of nonempty minterms. No constant-one guard is eligible.
    full = 7
    terms = range(1, full + 1)
    count = 0
    for idx in range(1 << len(terms)):
        test = tuple(t for t in terms if idx >> (t-1) & 1)
        for y in parts(full):
            if hit(test, y):
                continue
            for u, v in product(parts(full), repeat=2):
                copies = (y, y | u, y | v)
                assert not hit(test, copies[0] & copies[1] & copies[2])
                count += 1
    print("passing layer extensions", count)


if __name__ == "__main__":
    ports()
    words()
    matching(8)
    layers()
