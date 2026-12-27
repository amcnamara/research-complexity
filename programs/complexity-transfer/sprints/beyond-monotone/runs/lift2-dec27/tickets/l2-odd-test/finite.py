"""Exhaustive checks for masks.md and rigidity.md. Python standard library."""
from itertools import combinations, product
from math import comb
from examples import add, bits, eliminate, gram, par, rank, rows, total, vector


def spaces(r):
    # Grow subspaces starting with the all-ones vector. At each step use
    # only the least representative in each coset of the current subspace.
    size = 1 << (2*r)
    active = {frozenset((0, size-1))}
    for _ in range(r-1):
        more = set()
        for c in active:
            for a in range(1, size):
                if par(a) or any(a ^ e <= a or par(a & e) for e in c if e):
                    continue
                more.add(c | frozenset(a ^ e for e in c))
        active = more
    return active


def layer(inp, lab, b, h, radius, k):
    # Indices include unreachable states. Each update charges both gates.
    q = len(lab)
    prev, gates = {(0, 0)}, 0
    for j in range(q):
        curr = set()
        for u in range(h+1):
            if abs(u*q-(j+1)*h) > radius*q:
                continue
            for c in range(1 << k):
                take = (inp >> j & 1) and (u-1, c ^ lab[j]) in prev
                if take or (u, c) in prev:
                    curr.add((u, c))
                gates += 2
        prev = curr
    return (h, b) in prev, gates


def slow(inp, lab, b, h, radius):
    q = len(lab)
    for subset in combinations(bits(inp), h):
        if total(lab, vector(subset)) != b:
            continue
        if all(abs(sum(t < j for t in subset)*q-j*h) <= radius*q for j in range(1, q+1)):
            return True
    return False


def witness_matrix(c, r):
    piv, _ = eliminate(sorted(c))
    basis = [a for a, _ in piv.values()]
    assert len(basis) == r
    cols = rows(basis, 2*r)
    assert not any(gram(cols, r))
    return cols


def count_law():
    r, h, q = 5, 3, 7
    systems = spaces(r)
    assert len(systems) == 3*5*9*17
    x0 = (1 << h)-1
    f = 3 << q
    t = 1 << (2*r-1)
    law_count, containing, conditioned = 0, 0, 0
    chosen = None
    allx = [vector(indices) for indices in combinations(range(q), h)]
    for c in systems:
        word = (x0 | t) in c
        containing += word
        law = [x for x in allx if x | t in c and
               all(v & ~(x | f) for v in c if v)]
        conditioned += x0 in law
        law_count += len(law)
        if not law or chosen is not None:
            continue
        a = witness_matrix(c, r)
        tau = add(a[:q])
        assert tau == add(a[q:])
        lam = range(1, 4)
        y = [j % 3+1 for j in range(q)]
        sets = [[i for i, color in enumerate(y) if not par(j & color)] for j in lam]
        options = [[v for v in range(1 << r) if par(v & tau)
                    and all(not par(v & a[i]) for i in group)] for group in sets]
        if all(options):
            chosen = a, law, tuple(o[0] for o in options)
    assert containing * (2**(r-1)+1) == len(systems)
    assert conditioned * 10 >= containing
    assert law_count == comb(q, h)*conditioned
    print("spaces, fixed word, fixed word with basis, all full positives",
          len(systems), containing, conditioned, law_count)
    assert chosen
    a, law, filters = chosen

    def sig(v):
        return vector(j for j, f0 in enumerate(filters) if par(f0 & v))

    labels = [sig(v) for v in a[:q]]
    b = sig(a[-1])
    assert sig(add(a[:q])) == 7
    assert 7 not in labels
    cases = 0
    for radius, x in product(range(h+1), range(1 << q)):
        accept, gates = layer(x, labels, b, h, radius, 3)
        assert accept == slow(x, labels, b, h, radius)
        assert gates <= 2*q*min(h+1, 2*radius+1)*8
        if x in law:
            assert total(a, x) == a[-1]
            assert radius < h or accept
            assert not layer(x ^ ((1 << q)-1), labels, b, h, radius, 3)[0]
        cases += 1
    print("small mask circuit versus direct subsets", cases)


def mask_identity():
    # All possible independent color subsets up to g=4, including
    # repetitions implicitly (repeating a color adds no constraint).
    for g in (1, 2, 3, 4):
        k = (1 << (g+1))-1
        colors = range(1, k+1)
        cases = 0
        for l in range(g+1):
            for ds in combinations(colors, l):
                assert any(all(not par(lam & y) for y in ds) for lam in colors)
                cases += 1
        # A basis of g+1 colors need not have a common vanishing check.
        assert not any(all(not par(lam & (1 << i)) for i in range(g+1)) for lam in colors)
        print("gap, color subsets", g, cases)


def mask_law():
    # An independent toy list tests the variable-total argument at g=2.
    g, h = 2, 2
    q = 2*h+g
    a = [1 << i for i in range(q)]
    colors = range(1, (1 << (g+1)))
    tested = 0
    for delta in range(1 << q):
        if delta.bit_count() <= g:
            continue
        y = [1]*q
        for j, i in zip(range(g+1), bits(delta)):
            y[i] = 1 << j
        f = []
        for lam in colors:
            # One nonvanishing coordinate of this delta gives a valid functional.
            idx = next(i for i in bits(delta) if par(y[i] & lam))
            f.append(1 << idx)
        def sig(v):
            return vector(i for i, u in enumerate(f) if par(u & v))
        assert sig(delta) == (1 << len(f))-1
        lab = list(map(sig, a))
        for support in combinations(range(q), h+g):
            y0 = vector(support)
            b = total(a, y0) ^ delta
            assert not layer(y0, lab, sig(b), h, h, len(f))[0]
            tested += 1
    print("variable discrepancy rejection cases", tested)


if __name__ == "__main__":
    count_law()
    mask_identity()
    mask_law()
