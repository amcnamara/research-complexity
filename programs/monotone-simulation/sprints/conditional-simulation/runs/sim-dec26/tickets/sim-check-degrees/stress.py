"""Finite checks on degree histograms, conditional choices and rail costs."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt, prod


def typed(g, mask):
    return [e for e in g if e & mask == e]


def endpoint_laws():
    # Two data bundles and one reserve. Each has two adjacent edges and
    # one isolated edge. A third degree class has one labelled position.
    n = 15
    full = 2**n - 1
    initial_count = n * comb(n - 1, 2)
    outcomes = checks = overlap = loss = 0
    for bits in product((0, 1), repeat=2):
        active = [i for i, bit in enumerate(bits) if bit]
        t = 2 * sum(bits)
        ones = 2 + t
        p0 = Q(comb(12, t), comb(n, t))
        p1 = Q(comb(ones, t), comb(n, t))
        mu = Q(1, n * comb(n - 1, ones))
        by_entry = []
        for shift, stride, width in ((0, 1, 1), (1, 1, 2), (0, 2, 1)):
            def label(i):
                return 1 << ((stride*i + shift) % n)

            groups = [[label(k + a) | label(k + b)
                       for a, b in [(0, 1), (0, 2), (3, 4)]] for k in (0, 5, 10)]
            # Sample from the initial vector, including thinning, live
            # choices at zeros and designated reserve subsets.
            actual = Counter()
            for spare in range(n):
                other = 1 << spare
                for a, b in combinations([i for i in range(n) if i != spare], 2):
                    start = (1 << a) | (1 << b)
                    eligible = [typed(g, full ^ (start | other)) for g in groups]
                    if min(map(len, eligible)) < width:
                        continue
                    options = [list(combinations(g, width)) for g in eligible]
                    unit = Q(1, initial_count * prod(map(len, options)) * width**2)
                    for designated in product(*options):
                        for live in product(*designated[:2]):
                            end = start | sum(live[i] for i in active)
                            actual[other, end] += unit
                            outcomes += 1
            # Condition on endpoints chosen first. Give all their labels
            # class one at the end and distribute the remaining labels.
            predicted = Counter()
            forced = Counter()
            for marks in product(*(groups[i] for i in active)):
                raised = sum(marks)
                assert raised.bit_count() == t
                unused = [i for i in range(n) if not (1 << i) & raised]
                unit = Q(1, 3**len(active) * len(unused) * comb(len(unused) - 1, 2))
                for spare in unused:
                    other = 1 << spare
                    for a, b in combinations([i for i in unused if i != spare], 2):
                        start = (1 << a) | (1 << b)
                        end = raised | start
                        forced[other, end] += unit
                        counts = [len(typed(g, full ^ (start | other))) for g in groups]
                        if min(counts) >= width:
                            density = prod(Q(counts[i], 3) for i in active)
                            predicted[other, end] += unit * p0 / density
            assert sum(forced.values()) == 1
            assert actual == predicted
            for (_, end), mass in forced.items():
                fraction = prod(Q(len(typed(groups[i], end)), 3) for i in active)
                assert mass*p1 == mu*fraction
                checks += 1
            by_entry.append(actual)

        # The winning index minimizes the mass at this labelled vector.
        # At toy sizes common mass can be far smaller than any row total.
        support = set.union(*(set(c) for c in by_entry))
        minimum = [min(c[p] for c in by_entry) for p in support]
        overlap += sum(m > 0 for m in minimum)
        loss += sum(m == 0 for m in minimum)
        assert sum(minimum) < min(sum(c.values()) for c in by_entry)
    assert overlap > 0 and loss > 0
    print("placements", outcomes, "profile identities", checks,
          "common support", overlap, "missing at some entry", loss)


def masks():
    # Counts suffice after the full graph is fixed. A proof can require
    # arbitrary distinct negative labels, even all in one of the groups.
    cases = completions = 0
    r = 3
    for b in (5, 8, 11):
        for g in (1, 2):
            for word in product((0, 1), repeat=r):
                a = sum(word)
                reserve = a + g
                for counts in product(range(b + 1), repeat=r-a+1):
                    data = prod(b - c for c in counts[:-1])
                    safe = data * comb(b - counts[-1], reserve)
                    den = b**(r-a) * comb(b, reserve)
                    assert (den - safe)*b <= den*(1 + reserve)*sum(counts)
                    cases += 1
                for size in range(r + 1):
                    if size > reserve:
                        continue
                    for add in combinations(range(reserve), reserve - size):
                        # Genuine rails after raising just this reserve subset
                        # must dominate the presented (0,0) reserve rails.
                        y = [(int(i in add), int(i not in add)) for i in range(b)]
                        x = [(0, 0) if i < reserve else (0, 1) for i in range(b)]
                        assert all(i <= j and k <= l for (i, k), (j, l) in zip(x, y))
                        assert size - a + sum(i for i, _ in y) == g
                        completions += 1
    print("request counts", cases, "reserve completions", completions)


def cross_rows():
    # Synthetic core. Each slot has two input records and two records
    # copying that input. Four missing fixed edges per slot, plus its
    # variable anchor link. The test concerns degrees, independent of HC.
    b, r = 4, 3
    slots = (r + 1) * b
    trials = 0
    for V in (1024, 1025, 2050, 2051):
        p = (V + 1)//2 + 2*slots
        z = V - p
        N = comb(V, 2)
        for w in ((N + 2)//3, N//2, 2*N//3):
            for a in range(r + 1):
                reference = None
                B = comb(p, 2) - 5*slots + a
                X = w - B
                h = X//(p - 2)
                d0 = p - 1 + h
                for group_size in (1, 2, 4):
                    links = [(i//b)*b + (i % b)//group_size for i in range(slots)]
                    loads = Counter(links)
                    lost = [loads[i] for i in range(slots)] + [3]*slots + [2]*(3*slots)
                    rows = [h+t for t in lost[:2*slots]] + [h]*(3*slots)
                    rows += [0, 0] + [h]*(p//8) + [h+1]*(p//8)
                    left = p - len(rows)
                    avg, rem = divmod(X - sum(rows), left)
                    rows += [avg + (i < rem) for i in range(left)]
                    assert min(rows) >= 0 and max(rows) <= z and sum(rows) == X
                    # Each cyclic row uses a consecutive interval modulo z.
                    changes = [0]*(z+1)
                    cursor = 0
                    for c in rows:
                        stop = cursor+c
                        changes[cursor] += 1
                        changes[min(stop, z)] -= 1
                        if stop > z:
                            changes[0] += 1
                            changes[stop-z] -= 1
                        cursor = stop % z
                    spare = []
                    load = 0
                    for i in range(z):
                        load += changes[i]
                        spare.append(load)
                        assert load == X//z + (i < X % z)
                    base = [p-1+c-t for c, t in zip(rows, lost + [0]*(p-len(lost)))]
                    assert base[:2*slots] == [d0]*(2*slots)
                    for groups in combinations(range(r), a):
                        for live in product(range(b), repeat=a):
                            deg = base.copy()
                            for i, k in zip(groups, live):
                                slot = i*b + k
                                deg[links[slot]] += 1
                                deg[slots+slot] += 1
                            hist = Counter(deg + spare)
                            assert sum(deg) + sum(spare) == 2*w
                            assert min(hist[d0], hist[d0+1]) >= p//8
                            if reference is None:
                                reference = hist
                            assert hist == reference
                            trials += 1
    print("common histograms", trials)


def root(n, steps):
    for _ in range(steps):
        n = isqrt(n)
    return n


def gap(n):
    return 1 + isqrt((n-1).bit_length() - 1)


def scale():
    # beta = gamma = 1/4, xi = 1/8, eta = 1/32. Exact integer floors.
    tests = 0
    before = []
    for v in (*range(4, 14), 31, 128, 1025):
        r = comb(v, 2)
        V = r**128
        N = comb(V, 2)
        assert gap(r) <= gap(N)
        if gap(N) > r:
            before.append(v)
            continue
        for m in (root(N-1, 2) + 1, V//2, V - 2*(root(N-1, 3) + 1)):
            cap = root(m**8//N, 3)
            assert m**4 >= N and m + (m+cap-1)//cap <= V
            # Compute the floors before the outer division to avoid
            # introducing a second rounding at the wrong place.
            b = 2*(root(min(16*m, V)**32//N, 5)//(32*(r+1)))
            k = m//(r+1) - cap
            assert k > 0 and b >= 2*r and b*4096 <= k
            assert 2*cap*16*r*32**2 <= k
            assert (2*(1+r+gap(N))*m)**4 <= b**4*N
            tests += 1
    assert before == [4, 5, 6, 7, 8, 9]
    print("enlargements", tests, "trial orders before g <= r", before)


if __name__ == "__main__":
    endpoint_laws()
    masks()
    cross_rows()
    scale()
