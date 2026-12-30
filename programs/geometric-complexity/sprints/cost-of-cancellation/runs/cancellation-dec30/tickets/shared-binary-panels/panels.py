"""Small exact checks on fixed words. No optimization routine."""
from itertools import combinations, permutations, product


def subsets(items):
    return [frozenset(s) for j in range(len(items)+1) for s in combinations(items, j)]


def penalty(n, s, bits):
    l = n.bit_length()
    h = sum(bits[i] << i for i in range(l))
    g = sum(bits[i] << (2*i) for i in range(l))
    E = (h-s)**2
    for k, (i, j) in enumerate(combinations(range(l), 2), l):
        u, v, w = bits[i], bits[j], bits[k]
        E += u*v-2*(u+v)*w+3*w
        g += w << (i+j+1)
    return E, g


def encoding(n, s):
    b = tuple((s >> i) & 1 for i in range(n.bit_length()))
    return b + tuple(x*y for x, y in combinations(b, 2))


def counter_check(n):
    correct = 0
    for s in range(n+1):
        for bits in product([0, 1], repeat=len(encoding(n, s))):
            e, g = penalty(n, s, bits)
            assert e >= 0 and g <= 4*n*n
            assert (e == 0) == (bits == encoding(n, s))
            assert (e > 0 and 100*n**3*e > n*g) or g == s*s
            correct += 1
    return correct


def payment(n, data, A, orders, bits, k=0):
    Y, S = data & A, data - A
    u, s = len(Y), len(S)
    cost = sum(2*orders[i].index(j)+1 for i in Y for j in S)
    if k:
        return 100*n**3*(u-k)**2 + cost - k*s*s
    e, g = penalty(n, s, bits)
    return 100*n**3*e + (u-1)*(u-2) + cost - u*g


def profiles():
    n = 6
    A, B = frozenset(range(3)), frozenset(range(3, n))
    orders = list(product(permutations(sorted(B)), repeat=3))
    scores = {}
    for pi in orders:
        table = {}
        for W in subsets(range(n)):
            Y, S = W & A, W - A
            b = encoding(n, len(S))
            prefix = all(frozenset(pi[i][:len(S)]) == S for i in Y)
            for k in range(3):
                value = payment(n, W, A, pi, b, k)
                ok = (len(Y) == k if k else len(Y) in (1, 2)) and prefix
                assert value >= 0 and (value == 0) == ok
                if not k:
                    table[W] = value
        scores[pi] = table
    assert len({tuple(W for W, v in table.items() if v == 0)
                for table in scores.values()}) == len(orders)
    jumps = 0
    for tau in orders:
        for Y in subsets(A):
            if len(Y) not in (1, 2):
                continue
            winners = [S for S in subsets(B) if scores[tau][Y | S] == 0]
            for S, T in zip(winners, winners[1:]):
                assert S < T
                for pi, values in scores.items():
                    delta = values[Y | T]-values[Y | S]
                    assert delta == 2*sum(pi[i].index(j)-tau[i].index(j)
                                          for i in Y for j in T-S)
                    jumps += 1
    return len(orders), jumps


def switch_check():
    # Every ordered pair of splits. One word and both correct counters,
    # with both profiles fixed across all words for these splits.
    n = 5
    sets = subsets(range(n))
    cases = joint = changed = 0
    for A, B in product(sets[1:-1], repeat=2):
        pi = {i: tuple(sorted(set(range(n))-A)) for i in A}
        tau = {i: tuple(sorted(set(range(n))-B)) for i in B}
        for W in sets:
            b1, b2 = encoding(n, len(W-A)), encoding(n, len(W-B))
            f = payment(n, W, A, pi, b1)
            g = payment(n, W, B, tau, b2)
            assert f >= 0 and g >= 0 and ((f+g == 0) == (f == g == 0))
            cases += 1
            if f+g == 0:
                joint += 1
                if len(W & A) == 1 and len(W & B) == 2:
                    assert b1 != b2
                    changed += 1
    assert changed > 0
    return cases, joint, changed


if __name__ == "__main__":
    print("counter tests", counter_check(8))
    print("profiles and jumps", profiles())
    print("two cuts, joint winners, singleton to double", switch_check())
