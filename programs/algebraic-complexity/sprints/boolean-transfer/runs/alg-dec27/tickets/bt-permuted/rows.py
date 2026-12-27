"""Check the local identities on actual Boolean evaluations. Run with -B."""
from functools import cache
from itertools import permutations, product
from math import comb
from random import Random


def odd(terms):
    return sum(terms) & 1


@cache
def points(q, cap):
    """Subset inversion, by XORing all subsets of each retained support."""
    parity = set()
    for support in range(1, 1 << q):
        if support.bit_count() <= cap:
            sub = support
            while True:
                parity.symmetric_difference_update((sub,))
                if not sub:
                    break
                sub = (sub-1) & support
    return tuple(sorted(parity))


@cache
def kernel(q, cap, j, u):
    """The position formula of bt-bands/cost.md, before moving the columns."""
    c = [odd(comb(h, u)*comb(b, h) for h in range(u, j)) for b in range(cap)]
    K = [[0]*q for _ in range(q)]
    for w in range(1, cap+1):
        if not odd(c[:w]) or not odd(comb(q-w, v-w) for v in range(w, cap+1)):
            continue
        for i in range(q):
            K[i][i] ^= odd(c[p]*comb(i, p)*comb(q-1-i, w-1-p) for p in range(w))
            for s in range(i+1, q):
                K[i][s] ^= odd(c[p]*c[z]*comb(i, p)*comb(s-i-1, z-p-1)
                               * comb(q-1-s, w-1-z)
                               for z in range(w) for p in range(z))
                K[s][i] = K[i][s]
    return K


def positions(options, j, u):
    """Run the prefix circuit on the given enabled tuples, in their fixed order."""
    e = [1] + [0]*(j-1)
    for pair in sorted(options):
        if odd(comb(h, u)*e[h] for h in range(u, j)):
            yield pair
        for h in range(j-1, 0, -1):
            e[h] ^= e[h-1]


def direct(pi, cap, j, u, swap):
    """Compute the unary gate and both marginals on each actual restriction."""
    q = len(pi)
    out = [[0]*q for _ in range(q)]
    for mask in points(q, cap):
        edges = [(i, pi[i]) for i in range(q) if mask >> i & 1]
        selected = list(positions((e[::-1] if swap else e for e in edges), j, u))
        if len(selected) % 2:
            for x, y in product(selected, repeat=2):
                out[x[swap]][y[1-swap]] ^= 1
    return out


def moved(K, pi, swap=False):
    q = len(pi)
    if swap:
        # K is symmetric. The earlier coordinate is the outgoing one.
        return [[K[j][pi[i]] for j in range(q)] for i in range(q)]
    inverse = [pi.index(j) for j in range(q)]
    return [[K[i][inverse[j]] for j in range(q)] for i in range(q)]


def permutations_test():
    cases = changed = 0
    for q in range(3, 7):
        for rest in permutations(range(1, q)):
            pi = (0, *rest)
            for k in range(2, min(q, 4)+1):
                for j in range(1, 5):
                    for u, swap in product(range(j), (0, 1)):
                        K = kernel(q, k, j, u)
                        got = direct(pi, k, j, u, swap)
                        assert got == moved(K, pi, swap)
                        changed += got != K
                        cases += 1
    assert 0 < changed < cases
    print("direct matrices, changed by the permutation:", cases, changed)


def codes(k, t, width):
    pools = [list(range(2+i*width, 2+(i+1)*width)) for i in range(t)]
    pads = list(range(2+t*width, 2+t*width+(k-1-t)))
    return [(*bits, *pads) for bits in product(*pools)]


def local_test():
    rng = Random(272612)
    ordinary = isolated = nonzero = 0
    for k, t, width in [(2, 0, 1), (2, 1, 3), (3, 1, 2), (3, 2, 2),
                        (4, 0, 1), (4, 1, 2), (4, 3, 2)]:
        q = max(k+2, 2+t*width+k-1-t)
        labels = list(range(1, q))
        for _ in range(5):
            rng.shuffle(labels)
            pi = (0, *labels)
            for data in range(1, q):
                # Relabel rows so the two pools avoid the live data row.
                name = lambda x: data if x == 1 else 1 if x == data else x
                lists = [tuple(map(name, code)) for code in codes(k, t, width)]
                extra = tuple(map(name, range(2, k+2)))
                for test in range(1, q+1):
                    # W_i is computed by summing the entire nonzero part of row i.
                    evals = []
                    for mask in points(q, test):
                        X = {(i, pi[i]) for i in range(1, q) if mask >> i & 1}
                        W = [odd((i, j) in X for j in range(1, q)) for i in range(q)]
                        evals.append((X, W, all(W[i] for i in extra)))
                    for a, b in product(lists, repeat=2):
                        prod = [(X, all(W[i] for i in a) and all(W[i] for i in b), aux)
                                for X, W, aux in evals]
                        for j in range(1, q):
                            val = odd(hit and (data, j) in X for X, hit, _ in prod)
                            if test == k:
                                assert val == (a == b and pi[data] == j)
                                ordinary += 1
                                nonzero += val
                            if t <= 1:
                                val ^= odd(aux and (data, j) in X for X, _, aux in prod)
                                assert val == (test == k and a == b and pi[data] == j)
                                isolated += 1
    # Without disjointness, a miss at cap two spuriously passes.
    assert odd((m & 2) and (m & 4) and bool(m & 2) for m in points(5, 2))
    print("ordinary, true ordinary, isolated entries:", ordinary, nonzero, isolated)
    print("overlap control produces a false match")


if __name__ == "__main__":
    permutations_test()
    local_test()
