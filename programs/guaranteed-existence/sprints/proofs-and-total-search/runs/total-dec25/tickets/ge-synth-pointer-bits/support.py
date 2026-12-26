"""Exact controls for two ways of testing the width-three support bound."""
from itertools import combinations, product


def assignments(n):
    return product((0, 1), repeat=n)


def cycle(raw, charged, copies, seed, start):
    # External bits meet this cycle in pairs, in positions (0,1), (2,3), (4,5).
    ext = [None]*6
    for j, (which, val) in enumerate(copies):
        ext[2*j+which] = val
        ext[2*j+1-which] = val ^ raw[j]
    # Inside edge i runs from port i to i+1. Charge sits at port 0.
    inside = [None]*6
    inside[start] = seed
    for k in range(1, 6):
        i = (start+k) % 6
        inside[i] = inside[i-1] ^ ext[i] ^ (charged and i == 0)
    broken = {i for i in range(6) if (inside[i-1] ^ ext[i] ^ inside[i])
              != (charged and i == 0)}
    assert broken == ({start} if sum(raw) % 2 != charged else set())
    return ext, inside


def check_cycles():
    count = 0
    for copies in product(tuple(assignments(2)), repeat=3):
        for charged, seed, start in product(range(2), range(2), range(6)):
            for raw in assignments(3):
                ext, inside = cycle(raw, charged, copies, seed, start)
                assert inside[start] == seed
                for j, (which, val) in enumerate(copies):
                    assert ext[2*j+which] == val
                count += 1
    print("local substitutions", count)


def signed_classes(n, edges):
    # Every cut of size at most 4 has a unique shore of size at most n/3.
    sign = {}
    for u in assignments(n):
        cut = sum(1 << i for i, (a, b) in enumerate(edges) if u[a] ^ u[b])
        if sum(u)*2 <= n and cut.bit_count() <= 4:
            assert cut not in sign and sum(u)*3 <= n
            if n == 10:
                assert sum(u)*3 < n
            sign[cut] = (-1)**u[0]
    supports = [sum(1 << i for i in indices)
                for k in range(3) for indices in combinations(range(len(edges)), k)]
    checks = bad = 0
    first = None
    for t in supports:
        same = [s for s in supports if s ^ t in sign]
        for s, u in product(same, repeat=2):
            checks += 1
            if sign[s ^ t]*sign[t ^ u] != sign[s ^ u]:
                bad += 1
                if first is None:
                    first = s, t, u
    if n == 6:
        assert bad and sign[10 ^ 68]*sign[68 ^ 160] != sign[10 ^ 160]
    else:
        assert checks > len(supports) and bad == 0
    print("vertices", n, "signed triples", checks, "disagreements", bad, "first", first)


if __name__ == "__main__":
    check_cycles()
    signed_classes(6, list(product(range(3), range(3, 6))))
    pet = [(i, (i+1) % 5) for i in range(5)] + [(i, i+5) for i in range(5)]
    pet += [(i+5, (i+2) % 5+5) for i in range(5)]
    signed_classes(10, pet)
