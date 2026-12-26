"""Exact integer checks of the signed sum under transcript conditioning."""
from functools import lru_cache
from itertools import combinations

EDGES = list(combinations(range(4), 2))
BITS = [1 << i for i in range(6)]
PLANTS = [sum(b for b, e in zip(BITS, EDGES) if set(e) <= set(s))
          for s in combinations(range(4), 3)]


def heavy(x):
    # Two adaptive tests, first one of mixed term sizes.
    first = bool(x & 1 or x & 6 == 6)
    second = x & 40 == 40 if first else bool(x & 18)
    return first, second


@lru_cache(None)
def fixed(visible, live, plant):
    answers = {}
    for x in range(64):
        if x & ~live != visible:
            continue
        key = x & ~plant
        if answers.setdefault(key, heavy(x)) != heavy(x):
            return False
    return True


def light(x, mask):
    # Decision whether to query an edge depends only on earlier answers.
    q = set()

    def ask(b):
        if mask & b:
            q.add(b)
        return bool(x & b)

    a = ask(2) or (ask(1) and ask(8))
    b = (ask(4) and ask(32)) if a else (ask(8) or ask(16))
    return q, (a, b)


def outputs(x):
    a, b = light(x, 0)[1]
    return (int(a), int(not b), int(a != b),
            int((not a and x & 8) or (not b and x & 17 == 17)) > 0,
            int(x & 3 == 3 or not a), int(x.bit_count() % 2))


def replay():
    checks = forced = nonconstant = identities = 0
    for x in range(64):
        eligible = [[0]*3 for _ in PLANTS]
        joint = [{e: 0 for e in BITS} for _ in PLANTS]
        for M in range(64):
            w = 2**(6-M.bit_count())  # mask retention 1/3, scaled by 3^6
            q, t = light(x, M)
            for j, S in enumerate(PLANTS):
                G = fixed(x & ~(M | S), M | S, S)
                if not G:
                    continue
                for i, e in enumerate(b for b in BITS if b & S):
                    eligible[j][i] += w*(3*bool(M & e)-1)
                    joint[j][e] += w*(3*(e in q)-1)
        for j, S in enumerate(PLANTS):
            for i, e in enumerate(b for b in BITS if b & S):
                assert eligible[j][i] == 0
                assert joint[j][e] <= 0
                checks += 1
                if light(x ^ e, 0)[1] != t:
                    assert joint[j][e] == 0
                    forced += 1

    for M in range(64):
        for outside in range(64):
            if M & outside:
                continue
            good = [S for S in PLANTS if fixed(outside & ~S, M | S, S)]
            c = {e: sum(bool(e & S) for S in good) for e in BITS}
            # Every edge belongs to exactly two of the four triangles.
            assert all(0 <= z <= 2 for z in c.values())
            nonconstant += int(0 < len(good) < 4)
            var = price = 0
            lhs, rhs = [0]*6, [0]*6
            for x in range(64):
                if x & ~M != outside:
                    continue
                w = 3**((~x) & M).bit_count()  # p=1/4 scaled by 4^|M|
                q, _ = light(x, M)
                z = sum(c[e]*(4*bool(x & e)-1) for e in q)
                var += w*z*z
                price += w*3*sum(c[e]**2 for e in q)
                for k, value in enumerate(outputs(x)):
                    rhs[k] += w*4*z*value
                for e in q:
                    assert e in light(x ^ e, M)[0]
                    for k, (hi, lo) in enumerate(zip(outputs(x | e), outputs(x & ~e))):
                        lhs[k] += w*3*c[e]*(hi-lo)
            assert var == price
            assert lhs == rhs
            identities += 1
    print("mask normalizations, forced reads", checks, forced)
    print("revealed states, partial plant survival, signed identities",
          identities, nonconstant, 6*identities)
    assert nonconstant > 0
    # If eligibility observes the live edge itself then a constant
    # response pays zero derivative yet has nonzero centered sum.
    assert sum(w*(4*x-1)*x for x, w in [(0, 3), (1, 1)]) == 3


if __name__ == "__main__":
    replay()
