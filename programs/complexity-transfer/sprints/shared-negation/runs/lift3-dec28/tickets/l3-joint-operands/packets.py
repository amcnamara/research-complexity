"""Truth tables at one projection change and exact small digit-path counts.

The geometric examples illustrate the network invariant directly, using small
substitute constants. They do not use (29) as a finite length estimate.
"""
from functools import cache
from itertools import product


def bit(x, j):
    return (x >> j) & 1


def parity(x):
    return x.bit_count() & 1


@cache
def project(rows):
    # Possible form values on the actual label plus one bit.
    return tuple(frozenset(parity(x & u) for x in rows) for u in range(16))


@cache
def affine_sum(A, B):
    left, right = project(A), project(B)
    allowed = tuple({a ^ b for a in l for b in r} for l, r in zip(left, right))
    return frozenset(x for x in range(16)
                     if all(parity(u & x) in allowed[u] for u in range(16)))


def join(A, B):
    return [affine_sum(x, y) for x, y in zip(A, B)]


def payload(Y):
    return parity(Y & 10) + 2*parity(Y & 13)


def label(Y, z, new):
    return z + 2*bit(Y, 1 if new else 2) + 4*bit(Y, 3)


def source(E, R, mode):
    table = [set() for _ in range(8)]
    for Y, z in product(range(16), (0, 1)):
        if (Y ^ (z*E) ^ R) & 3:
            continue
        key = label(Y, z, False)
        if mode == "partial" and key & 4:
            continue
        # One separate bit always missing and one contradictory.
        for j, v in enumerate([Y & 1, bit(Y, 1), bit(Y, 2), bit(Y, 3), z,
                               bit(payload(Y), 0), bit(payload(Y), 1)]):
            if mode == "partial" and j == 5 and key & 2:
                continue
            table[j].add(2*key+v)
        if mode != "silent":
            table[-1].update({2*key, 2*key+1})
    return list(map(frozenset, table))


def change(E, E2, R, mode):
    old = {v: source(E, v, mode) for v in [0, 1, 2, 4, 8]}
    reliable = set()
    for c, lam in product(range(2), repeat=2):
        Q = c*E2 ^ lam*2
        total = old[0]
        for i in range(4):
            if bit(Q, i):
                total = join(total, old[1 << i])
        total = join(total, old[R])
        for key in range(8):
            possibilities = [{x % 2 for x in col if x // 2 == key} for col in total]
            if not all(possibilities[:5]) or 0 not in possibilities[4]:
                continue
            assert all(len(a) == 1 for a in possibilities[:5])
            Y = sum(next(iter(a)) << i for i, a in enumerate(possibilities[:4]))
            if (Y ^ c*E2 ^ R) & 4:
                continue
            assert not ((Y ^ c*E2 ^ R) & 1)
            for j in range(2):
                for v in possibilities[j+5]:
                    reliable.add((label(Y, c, True), j, v))
    return reliable


def edge():
    checks = partial = 0
    for E, E2, R in product((0, 3, 10, 15), (1, 6, 13, 15), (0, 1, 2, 4, 8)):
        truth = {(label(Y, c, True), j, bit(payload(Y), j))
                 for Y, c, j in product(range(16), range(2), range(2))
                 if not ((Y ^ c*E2 ^ R) & 5)}
        assert len(truth) == 16
        # Every new key has two exact observations even if the third
        # observation has no flags at all. A joint completeness gate on
        # all bits would suppress all 16 required flags in that case.
        assert change(E, E2, R, "silent") == change(E, E2, R, "both") == truth
        subset = change(E, E2, R, "partial")
        assert subset < truth
        partial += len(subset)
        checks += 1
    print("list and name cases, exact flags per mode, partial flags", checks, 16*checks, partial)


def network():
    h, s = 7, 48
    p = 2**h
    V = set(range(p))

    def at(i, x, y):
        return x ^ ((x ^ y) & ((1 << i)-1))

    for i in range(h+1):
        counts = [0]*p
        for x, y in product(V, repeat=2):
            counts[at(i, x, y)] += 1
        assert set(counts) == {p}
    # Illustration with fixed lists. Verify the post-fixed budget
    # on the encountered sets directly. No asymptotic sampler assumption.
    def close(fault, broken):
        seen = [len(fault)]
        S = fault
        while True:
            unavailable = {v for v in V if sum((v+19*j) % p in S for j in range(9)) >= 5}
            H = unavailable | fault
            lost = [set() for _ in range(p)]
            for x, y in product(V, repeat=2):
                u = x
                for i in range(h):
                    v = at(i+1, x, y)
                    if u in H or v in H or (i, u, v) in broken:
                        lost[y].add(x)
                        break
                    u = v
            assert sum(map(len, lost)) <= ((h+1)*len(H)+len(broken))*p
            next_set = fault | {y for y in V if 4*len(lost[y]) >= s}
            assert S <= next_set and 4*len(next_set) <= s
            if next_set == S:
                break
            S = next_set
            seen.append(len(S))
        assert all(len(S | lost[y]) < s for y in V-S)
        # Protected transit through a locally untrusted vertex really occurs.
        crossing = sum(any(at(i, x, y) in S-H for i in range(1, h))
                       for y in V-S for x in V-S-lost[y])
        assert crossing
        return seen, len(H), crossing

    for i in range(h):
        x = 101
        print("level, exception sizes, unavailable, restored paths", i,
              *close({0}, {(i, x, x ^ (1 << i))}))


if __name__ == "__main__":
    edge()
    network()
