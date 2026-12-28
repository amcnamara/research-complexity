"""Integer controls for the prefix construction and the arbitrary-cover bound."""
from math import comb
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as Q


def parameters(j):
    s = ((j-1).bit_length()+1)//2
    return s, 1 << s


def row_weights(j, u):
    # The common bit and j disjoint uniform digits in base u.
    return [(u-1)**k + (u-1)**(j-k) for k in range(j+1)]


def actual_prefixes():
    atoms = projections = prefixes = 0
    for j in range(4, 10):
        s, u = parameters(j)
        n = 1 << j
        all_ones = (1 << j) - 1
        assert 1+j*s <= n and 1+2*s+j <= n
        counts = Counter(r % j for r in range(n+4, 2*n))
        assert len(counts) == j and min(counts.values()) >= n//j-4
        assert 3*int(("01"*n)[:n+2], 2) <= (1 << (n+2))
        assert 3*(int(("10"*n)[:n+3], 2)+1) >= 2*(1 << (n+3))

        spread, gated = [0]*n, [0]*n
        for x in range(1 << (1+j*s)):
            flips = sum(1 << g for g in range(j) if ((x >> (1+s*g)) & (u-1)) == 0)
            spread[flips ^ (all_ones*(x & 1))] += 1
            prefixes += 1
        for x in range(1 << (1+2*s+j)):
            opened = ((x >> 1) & (u*u-1)) < 4*(u-1)
            gated[x >> (1+2*s) if opened else all_ones*(x & 1)] += 1
            prefixes += 1
        weights = row_weights(j, u)
        assert all(v > 0 for v in spread+gated)
        assert spread == [weights[a.bit_count()] for a in range(n)]
        for k in range(1, 5):
            for cols in combinations(range(j), k):
                mask = sum(1 << c for c in cols)
                a, b = Counter(), Counter()
                left, right = sum(spread), sum(gated)
                for x in range(n):
                    a[x & mask] += spread[x]*right
                    b[x & mask] += gated[x]*left
                assert (a == b) == (k < 4 or u == 2)
                projections += 1
                atoms += len(a)
    return prefixes, projections, atoms


def traces():
    # Direct weighted histories compared against the occupancy formula
    # after removing the sample-dependent common bit.
    histories = tests = 0
    for j in range(2, 6):
        u = 4
        mass = row_weights(j, u)
        for m in range(1, 5):
            if j*m > 16:
                continue
            total = 0
            for rows in product(range(1 << j), repeat=m):
                w = 1
                for x in rows:
                    w *= mass[x.bit_count()]
                t = len({tuple(x >> g & 1 for x in rows) for g in range(j)})
                total += t*w
                histories += 1
            exact = sum(comb(m, i)*(1-(1-Q((u-1)**(m-i), u**m))**j)
                        for i in range(m+1))
            assert exact == Q(total, (2*u**j)**m)
            assert exact <= 1+m+Q(j*comb(m, 2), u*u)
            tests += 1
    return tests, histories


def subset_law(j, u, size):
    # When too few positives occur, use an independent uniform subset.
    # No independence is asserted between the subset and the omitted list.
    masks = [x for x in range(1 << j) if x.bit_count() == size]
    weights = row_weights(j, u)
    distribution = Counter()
    for hit in range(1 << j):
        inside = [x for x in masks if x & hit == x]
        options = inside or masks
        for draw in options:
            distribution[draw] += Q(weights[hit.bit_count()], len(options))
    assert all(distribution[x] == Q(2*u**j, comb(j, size)) for x in masks)
    return len(masks)


def adaptive():
    # For every nonempty possible omission family on 4 groups and every
    # actual hit set, allow the worst omission set after seeing it.
    j, u, size = 4, 4, 2
    n = 1 << j
    weights = row_weights(j, u)
    den = 2*u**j
    fail = sum(comb(j, k)*weights[k] for k in range(size))
    subsets = [x for x in range(n) if x.bit_count() == size]
    # Scale each deficit by j*size. Negative values can matter for the
    # true loss, while the sampling error uses the positive part.
    raw = [[m.bit_count()*size-j*(m & x).bit_count() for m in range(n)]
           for x in range(n)]
    worst = [None]*n
    # Maxima over each family by deleting the least member.
    for x in range(n):
        arr = [-1000]*(1 << n)
        for f in range(1, 1 << n):
            arr[f] = max(arr[f & (f-1)], raw[x][(f & -f).bit_length()-1])
        worst[x] = arr
    for f in range(1, 1 << n):
        deficit = sum(weights[x.bit_count()]*worst[x][f] for x in range(n))
        sample = sum(max(worst[x][f], 0) for x in subsets)
        assert deficit*len(subsets) <= den*sample + len(subsets)*j*size*fail
    return (1 << n)-1

def optimal_common(j, u, h):
    # Exact minimum average missed mass for a SINGLE comparison set:
    # omit the bottom 1-h fraction in order of row weight (hit count).
    # The map may use the entire input, including any unused suffix.
    den = 2*u**j
    omitted = den*(1-h)
    cost, mult = 0, 1
    a, b = (u-1)**j, 1
    for k in range(j+1):
        take = min(omitted, (a+b)*mult)
        cost += k*take
        omitted -= take
        if not omitted:
            break
        a //= u-1
        b *= u-1
        mult = mult*(j-k)//(k+1)
    assert omitted == 0
    return Q(cost, j*den)


def bounds():
    for s in range(1, 7):
        u = 1 << s
        j = u*u
        ratios = []
        for h in (Q(1, 2), Q(5, 8)):
            t = optimal_common(j, u, h)
            ratio = t*u/(1-h)
            assert 0 <= ratio <= 1
            if s == 6:
                assert ratio > Q(9, 10)
            ratios.append(t)
        print("J, optimum/common upper cost at half and five eighths (ppm)",
              j, *(10**6*r*u//(1-h) for r,h in zip(ratios, (Q(1, 2), Q(5, 8)))))
    skipped = []
    for j in range(16, 1025):
        s, u = parameters(j)
        assert u*u//4 < j <= u*u
        n = 1 << j
        assert 1+j*s+2*s <= n
        assert (n//j-4)*j >= n-5*j
        # Greatest L with L <= Jp-(Jp)^(3/4), using integers.
        t = j//u
        length = max((v for v in range(t+1) if (j-u*v)**4 >= u*j**3), default=0)
        if length == 0:
            skipped.append(j)
            continue
        assert 0 < length <= t and length*(length-1) <= j
        # Uniform draws with replacement conditioned to distinct indices.
        assert 2*comb(length, 2) <= j
        # Exact OR for a batch of size <= u/4 at ceiling five eighths.
        batch = u//4
        assert Q(1, 2)+Q(batch, 2*u) <= Q(5, 8)
        assert 1-Q(1+(u-1)**batch, 2*u**batch) <= Q(5, 8)
    assert skipped == list(range(17, 30))
    return 1025-16-len(skipped)


if __name__ == "__main__":
    print("raw prefixes, projections, atoms", *actual_prefixes())
    print("trace laws and histories", *traces())
    print("uniform subset atoms", sum(subset_law(j, u, k) for j in range(2, 9)
          for u in (2, 4, 8) for k in range(1, j+1)))
    print("adversarial omission families", adaptive())
    print("schedules", bounds())
