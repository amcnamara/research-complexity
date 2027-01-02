"""Exact simultaneous raw disturbance checks for fiber.md. Reduced powers."""
from itertools import combinations, product
from math import comb


def check():
    q, b, S = 6, 3, 128
    K, base = 1 << 20, 1 << 60
    C = comb(S, 2)
    denominator = C*K
    sources = list(product(range(2), repeat=3))
    pairs = list(combinations(range(q), 2))
    B = {0, 1}
    family = [set(A) for A in combinations(range(q), 3) if len(set(A) & B) == 1]
    # Repeat every tie across all source and other-toggle contexts.
    ties = family*(len(sources)*(1 << (b-1)))
    k = len(ties)+1

    def G(A):
        return (1, *(-int(i in A) for i in range(q)), *(int(set(e) <= A) for e in pairs))

    target = [int(i in B) for i in range(q)] + [int(set(e) <= B) for e in pairs]
    H = (sum(target), *(1-2*t for t in target))
    empty = (0,)*len(H)
    nohit = G(set())
    sums = [sum(vec) for vec in zip(*(G(t) for t in ties))]
    D = tuple(k*h-s for h, s in zip(H, sums))  # G(empty) minus one vanishes
    assert D[0] + sum(a*b for a, b in zip(D[1:], target)) == 0
    assert all(v*(1-2*t) >= 0 for v, t in zip(D[1:], target))

    def block(F, marker):
        raw = [base+marker+K*(C*F[0]+(S-1)*sum(F[1:]))]
        raw += [base-K*(S-1)*a for a in F[1:]]
        assert all(0 < u < (1 << 64) for u in raw)
        return tuple((u >> i) & 1 for u in raw for i in range(64))

    metrics = []
    home = block(H, 0)
    for j in range(b):
        d = 1 << j
        T, neg, pos, zero = (block(F, d) for F in (H, nohit, D, empty))
        onehit = [block(G(t), d) for t in family]
        # Every wrong value and every matching value of the subtraction
        # is covered, so either orientation of each bit slack is protected.
        assert all(u in col for u, col in zip(neg, zip(*onehit)))
        copies = len(ties)//len(onehit)
        delta = tuple(denominator*(t-v)+d*(copies*sum(col)-n+p+z-k*t)
                      for col, n, p, z, t, v in zip(zip(*onehit), neg, pos, zero, T, home))
        assert delta[j] == denominator and sum(int(a != c) for a, c in zip(T, home)) == 1
        for m in range(0, len(delta), 64):
            assert sum(a << i for i, a in enumerate(delta[m:m+64])) == 0
        assert all(0 <= denominator*u+a <= denominator for u, a in zip(home, delta))
        assert max(abs(denominator*(v-t)+u) for v, t, u in zip(home, T, delta)) <= (k+2)*d
        metrics.append(delta)

    points = covered = margins = 0
    for source in sources:
        near = [0]*(b*len(home))
        for mask in range(1, 1 << b):
            active = [j for j in range(b) if mask >> j & 1]
            assert denominator > k*sum(1 << j for j in active)
            vector = [u if j in active else 0 for j in range(b) for u in metrics[j]]
            assert sum(vector[j*len(home)+j] for j in range(b)) == len(active)*denominator
            if len(active) == 1:
                near = [a+v for a, v in zip(near, vector)]
            for j in active:
                # One score depends on the entire context. The same choices
                # must cover its subtraction in every one of these tests.
                order = int("".join(map(str, source)), 2)+mask+j
                value = lambda A: (order+2)*(1+len(A)) + (order in A)
                assert max(value(t) for t in family) >= value(set())
                covered += 1
            points += 1
        # b times the singleton mean equals the far deviation exactly.
        assert near == vector
        for other in sources:
            h = 16*sum(a != v for a, v in zip(source, other))
            for scale in [1, 2, 1 << 127]:
                full = sum(abs(a) for a in vector)
                far = scale*(h*denominator+full)-denominator
                bmid = scale*(b*h*denominator+full)-b*denominator
                assert bmid-far == (b-1)*denominator*(scale*h-1)
                assert (bmid < far) == (source == other)
                margins += 1
    print("Covered marker contexts, forced points, deficit identities", covered, points, margins)


if __name__ == "__main__":
    check()
