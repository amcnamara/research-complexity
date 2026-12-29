"""Full cap tables, then simultaneous tests in independently relabeled frames."""

from itertools import combinations, permutations, product
from routes import dictionary

ONE = tuple(range(5))
PERMS = list(permutations(ONE))


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    return tuple(p.index(i) for i in ONE)


def power(p, k):
    r = ONE
    for _ in range(k):
        r = mul(r, p)
    return r


def moved(p):
    return sum(x != y for x, y in enumerate(p))


def even(p):
    return sum(i > j for i, j in combinations(p, 2)) % 2 == 0


def frame(f, p):
    return mul(mul(f, p), inv(f))


def caps():
    group = [g for g in PERMS if even(g)]
    meridians = {inv(power(c, 15)) for c in group} - {ONE}
    assert len(group) == 60 and len(meridians) == 15
    assert all(power(m, 2) == ONE and moved(m) == 4 for m in meridians)
    choices = {m: [[], []] for m in sorted(meridians)}
    for a, b in product(group, repeat=2):
        if power(a, 3) != power(b, 5):
            continue
        m = mul(inv(a), power(b, 2))
        if m == ONE:
            assert a == b == ONE
        if m not in meridians:
            continue
        longitude = mul(power(a, 3), inv(power(m, 15)))
        assert longitude in (ONE, m)
        if longitude != ONE:
            assert len({power(b, i)[0] for i in ONE}) == 5
        choices[m][int(longitude != ONE)].append((a, b, longitude))
    assert all(no and yes for no, yes in choices.values())
    print("meridians, (inactive, active) sizes:", len(choices),
          sorted({(len(no), len(yes)) for no, yes in choices.values()}))
    return choices


def joint(n, choices):
    bits, edges = dictionary(n)
    bits = sorted(bits)
    edges = sorted(edges)
    frames = {v: PERMS[(k*31 + n) % 120] for k, v in enumerate(bits)}
    tested = 0
    for m, options in choices.items():
        z = [p for p in PERMS if mul(p, m) == mul(m, p)]
        # Include zero, both constant choices, isolated bits and mixed patterns.
        supports = [set(), set(bits), set(bits[::2]), set(bits[1::3])]
        supports += [{x} for x in bits[:10]]
        for selected in supports:
            extra = int(len(selected) % 2 == 0)
            boundary = options[extra][0][2]
            images = {}
            for k, v in enumerate(bits):
                pool = options[int(v in selected)]
                longitude = pool[k % len(pool)][2]
                boundary = mul(boundary, longitude)
                images[v] = frame(frames[v], longitude)
                assert moved(images[v]) == 4 * (v in selected)
            assert mul(m, power(inv(boundary), 15)) == ONE
            assert extra or selected  # at least one cap with transitive b
            for k, (u, v) in enumerate(edges):
                t = mul(mul(frames[u], z[k % len(z)]), inv(frames[v]))
                word = mul(images[u], frame(t, inv(images[v])))
                assert moved(word) == 4 * ((u in selected) != (v in selected))
                # Keep the transported fiber, but add a fiber turn on return.
                bad = mul(word, frame(frames[u], m))
                assert moved(bad) != moved(word)
            tested += 1
    print(n, "vectors with frames (including repeats):", tested,
          "pair tests and negative controls:", tested*len(edges))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    table = caps()
    for n in (4, 6, 22):
        joint(n, table)
