"""Fixed price tags, exact scaled payments and the joint data rank."""
from fractions import Fraction as F
from itertools import combinations, product
from blocks import reports, weighted
from panels import encoding, payment, penalty, subsets


def bits(A):
    # Distinct nonzero three-bit columns suffice for Hamming distance two.
    code = 0
    for i in A:
        code ^= i+1
    return tuple((code >> j) & 1 for j in range(3))


def shared():
    n = 5
    sets = subsets(range(n))[1:-1]
    # A simplex vertex picks a position and two integral masks.
    # Bit sets here store the optimizing vertices for each split.
    masks = {A: 0 for A in sets}
    for ix, (j, left, right) in enumerate(product(range(3), subsets(range(n)), subsets(range(n)))):
        for A in sets:
            if (left, right)[bits(A)[j]] == A:
                masks[A] |= 1 << ix
    count = missed = 0
    for A, B in product(sets, repeat=2):
        win = bool(masks[A] & masks[B])
        assert win == (A == B or bits(A) != bits(B))
        if len(A ^ B) <= 2:
            assert win
        count += 1
        missed += int(not win)
    return count, missed


def scaled():
    # Use unequal weights, with both zero and positive inactive shares.
    n = 4
    C, J = 100*n**3, 2000*n**4
    sets = subsets(range(n))
    count = 0
    for a, b in [(1, 0), (1, 2), (0, 3)]:
        weights = [a, b, 4-a-b]
        assert sum(weights) == 4
        for W in sets:
            for A in sets[1:-1]:
                roles = [(sets[(2*j+len(W)) % len(sets)], sets[-j-1]) for j in range(3)]
                pi = {i: tuple(sorted(set(range(n))-A, reverse=bool(i % 2))) for i in A}
                for h in range(n+1):
                    data = encoding(n, h)
                    E0, g = penalty(n, 0, data)
                    target = reports(n, W, A, h, g)
                    for k in [0, 1, 2]:
                        if k > len(A):
                            continue
                        mismatch = regular = 0
                        block = [0]*n
                        for j, wt in enumerate(weights):
                            role = roles[j][bits(A)[j]]
                            obs = reports(n, W, role, h, g)
                            mismatch += wt*len(A ^ role)
                            regular += wt*(C*E0+2 if k == 0 else C*k*k)
                            for i, r in enumerate(obs):
                                regular += wt*(weighted(r, k, C)+r[-1])
                                block[i] -= wt*(weighted(r, k, C)+r[-1])
                        # Only unscaled row inputs and exposed totals are used.
                        for i in range(n):
                            order = sum(2*pi[i].index(y)+1 for y in W-A) if i in A & W else 0
                            block[i] += 4*(order+weighted(target[i], k, C))+J*mismatch
                        assert min([regular]+block) >= 0
                        assert regular+sum(block) == 4*payment(n, W, A, pi, data, k)+n*J*mismatch
                        count += 1
    return count


def rank(rows):
    basis = {}
    for row in rows:
        x = list(map(F, row))
        for j in sorted(basis):
            if x[j]:
                x = [u-x[j]*v for u, v in zip(x, basis[j])]
        if any(x):
            i = next(i for i, v in enumerate(x) if v)
            basis[i] = [a/x[i] for a in x]
    return len(basis)


def paired_rank(n):
    labels = set(range(n))
    pairs = list(combinations(range(n), 2))

    def word(S):
        return [int(i in S) for i in range(n)]+[int(i in S and j in S) for i, j in pairs]

    jumps = []
    for a, j in product(range(n), repeat=2):
        if a == j:
            continue
        active = set(sorted(labels-{a, j})[:2])
        for prefix in [set(), {a}]:
            prev = active | prefix
            jumps.append([x-y for x, y in zip(word(prev | {j}), word(prev))])
    C = 100*n**3
    def price(B, k):
        # Coefficients of the bare losses with one common payload order.
        co = [C*(1-2*k) if i not in B else -k for i in range(n)]
        for i, j in pairs:
            if i in B and j in B:
                co.append(-2*k)
            elif i not in B and j not in B:
                co.append(2*C)
            else:
                co.append(2*B.index(i if i in B else j)+1)
        return co
    rows = []
    for size in (1, 2):
        for B in combinations(range(n), size):
            rows.append([a-b for a, b in zip(price(B, 1), price(B, 2))])
    joint = [[sum(x*y for x, y in zip(row, delta)) for delta in jumps] for row in rows]
    assert rank(joint) == n+len(pairs)
    return n+len(pairs)


if __name__ == "__main__":
    print("pairs of price families and missed pairs", shared())
    print("scaled payments", scaled())
    print("double-chain ranks", [paired_rank(n) for n in range(4, 8)])
