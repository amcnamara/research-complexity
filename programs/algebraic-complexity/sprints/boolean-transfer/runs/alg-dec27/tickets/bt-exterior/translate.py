"""Boolean translation ranks, equality and sharpness. Standard library only."""
from itertools import combinations
from math import comb, prod
from random import Random

from exterior import anf, toggle
from space import derivative_profile, echelon


def row_rank(f):
    # Row universe = monomial subsets. Column U in row S has coefficient
    # [x^(S union U)]f if disjoint. Row reduction uses packed bit vectors.
    rows = {}
    for mon in f:
        s = mon
        while True:
            rows[s] = rows.get(s, 0) ^ (1 << (mon ^ s))
            if not s:
                break
            s = (s-1) & mon
    return len(echelon(rows.values()))


def orbit(word, n):
    # XOR translations of a truth table, without computing monomials.
    rows = [word]
    for i in range(n):
        step = 1 << i
        mask = sum(1 << j for j in range(1 << n) if not j & step)
        rows += [((v & mask) << step) | ((v >> step) & mask) for v in rows]
    return len(echelon(rows))


def fresh():
    for f in range(1 << 16):
        low, high = f & 255, f >> 8
        a, b = orbit(f, 4), orbit(low ^ high, 3)
        g = low | (low << 8) | (low << 16) | (high << 24)
        assert orbit(g, 5) == a+2*b <= 2*a
    print("65536 truth tables, exact fresh rank identity")


def ports(g, mask):
    # Every gate receives two fresh named primary inputs plus arbitrary
    # sums of previous outputs. A final fresh input is added to the output.
    previous = []

    def port(j):
        nonlocal mask
        F = {1 << j}
        for p in previous:
            if mask & 1:
                F ^= p
            mask >>= 1
        return F

    for i in range(g):
        A, B = port(2*i), port(2*i+1)
        Y = set()
        for a in A:
            for b in B:
                toggle(Y, a | b)
        previous.append(Y)
    return port(2*g)


def check(f, g, layers):
    r = row_rank(f)
    top = max(map(int.bit_count, f), default=0)
    assert r <= 2**(g+1)
    assert (r == 2**(g+1)) == (top == g+1)
    if layers:
        for d in {m.bit_count() for m in f} - {0}:
            P = {m for m in f if m.bit_count() == d}
            assert sum(derivative_profile(P)) <= (top-d+1)*r
    return int(r == 2**(g+1))


def sharp():
    tests = 0
    for r in range(2, 9):
        for t in range(1, r//2+1):
            # One affine equation for each row. Extra columns are disjoint pairs.
            P = {0}
            for j in range(r):
                row = [0, 1 << j]
                if j < 2*t:
                    row.append(1 << (r+j//2))
                Q = set()
                for m in P:
                    for b in row:
                        toggle(Q, m | b)
                P = Q
            assert row_rank(P) == 2**r
            for h in range(r):
                d = r-h
                good = sum(all(sum((m >> (2*j)) & 3 == k for j in range(t)) >= h
                               for k in (0, 3)) for m in range(1 << r))
                P_d = {m for m in P if m.bit_count() == d}
                total = sum(derivative_profile(P_d)) if P_d else 0
                assert (h+1)*good <= total <= (h+1)*2**r
                tests += 1
    print("paired-column difference bounds", tests)

    # All singletons and all pairs give the central-order equality.
    tests = 0
    for r in range(2, 7):
        pairs = list(combinations(range(r), 2))
        P = {0}
        for j in range(r):
            row = [0, 1 << j]+[1 << (r+i) for i, a in enumerate(pairs) if j in a]
            Q = set()
            for m in P:
                for b in row:
                    toggle(Q, m | b)
            P = Q
        for h in range(r//3+1):
            d = r-h
            profile = derivative_profile({m for m in P if m.bit_count() == d})
            for k in range(h, d-h+1):
                assert profile[k] == sum(comb(r, i) for i in range(k, k+h+1))
                tests += 1
    print("all-pair central ranks", tests)


def main():
    fresh()
    rng = Random(135)
    for g in range(5):
        count = 2**(g*g)
        tight = sum(check(ports(g, j), g, g <= 3) for j in range(count))
        assert tight == prod(2**(2*i+1)-2**i for i in range(g))
        print("fresh ports", g, "gates", count, "wirings", tight, "tight")
    count = tight = 0
    for g in range(1, 8):
        for _ in range(100):
            n = rng.randint(3, 6)
            gates = [tuple(rng.randrange(1 << (n+i+1)) for _ in range(2))
                     for i in range(g)]
            out = rng.randrange(1 << (n+g+1))
            f = {m >> 1 for m in anf(n, gates, out)}
            table = sum(1 << a for a in range(1 << n)
                        if sum(m & a == m for m in f) % 2)
            assert row_rank(f) == orbit(table, n)
            hit = check(f, g, True)
            rows = [out]+[z for gate in gates for z in gate]
            rank_y = len(echelon(row >> (n+1) for row in rows))
            rank_all = len(echelon(row >> 1 for row in rows))
            assert hit == (rank_y == g and rank_all == 2*g+1)
            tight += hit
            count += 1
    print("seeded with affine identifications", count, "tight", tight)
    sharp()


if __name__ == "__main__":
    main()
