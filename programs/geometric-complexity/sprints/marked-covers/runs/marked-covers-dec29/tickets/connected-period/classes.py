"""Small exact orbit controls for the specific T(3,5) cap and one slot."""

from itertools import permutations

from examples import cycles, factors, frame, inv, mul, perm, power
from short import bulk, make_plat, transitive

S5 = list(permutations(range(5)))
A5 = [g for g in S5 if len(cycles(g)) % 2]
ONE = perm(5)
DOUBLES = {g for g in A5 if g != ONE and inv(g) == g}


def five():
    # Other nontrivial meridians have cyclic centralizer of order 3 or 5.
    # Their filling equation is impossible. The involution test has longitude one.
    caps = []
    for a in A5:
        for b in A5:
            if power(a, 3) != power(b, 5):
                continue
            m = mul(inv(a), power(b, 2))
            longitude = mul(power(a, 3), power(m, -15))
            if m in DOUBLES and mul(m, power(longitude, 15)) == ONE:
                caps.append((a, b, m))
                assert transitive([a, b])
    assert len(caps) == 120
    for q, expected in [(1, 1), (3, 5), (5, 9), (7, 1), (15, 13)]:
        # Use actual orbits rather than a uniform weight.
        rows = {(a, b, z) for a, b, m in caps for z in DOUBLES
                if power(mul(m, z), q) == ONE}
        total = len(rows)
        count = 0
        while rows:
            row = next(iter(rows))
            orbit = {tuple(frame(i, g) for i in row) for g in S5}
            assert orbit <= rows and len(orbit) == 120
            rows -= orbit
            count += 1
        assert count == expected
        print("q, transitive tables, classes:", q, total, count)


def deck_at_sixty(top):
    # In a transitive action a commuting bijection is fixed by the image of 0.
    assert transitive(top)
    generators = set(top)
    deck = 0
    for j in range(60):
        image = {0: j}
        queue = [0]
        for i in queue:
            for a in generators:
                if a[i] not in image:
                    image[a[i]] = a[image[i]]
                    queue.append(a[i])
        assert len(image) == 60
        c = tuple(image[i] for i in range(60))
        if len(set(c)) == 60 and all(mul(a, c) == mul(c, a) for a in generators):
            deck += 1
    return deck


def sixty():
    one = perm(60)
    x, blocks, u = bulk(60, 3)
    ordinary = make_plat(60, x, blocks, one, u)
    double = perm(5, (1, 2), (3, 4))
    ((_, v),) = factors(double)

    def left(g):
        return tuple(A5.index(mul(g, h)) for h in A5)

    regular = make_plat(60, left(double), [left(v)] + [one] * (len(blocks)-1), one, one)
    for q in (1, 3):
        reg, a, diagram = regular(q, False)
        cyc, b, same = ordinary(q, False)
        assert reg and cyc and same == diagram
        assert deck_at_sixty(a) == 60 and deck_at_sixty(b) == 1
        assert a[-2] == a[-4] and b[-2] == b[-4]
    extra, c, word = ordinary(3, True)
    assert extra and word == diagram and c[-2] != c[-4]
    assert deck_at_sixty(c) == 1
    print("60 sheets, surviving deck orders 60 and 1, new deck order 1")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    five()
    sixty()
