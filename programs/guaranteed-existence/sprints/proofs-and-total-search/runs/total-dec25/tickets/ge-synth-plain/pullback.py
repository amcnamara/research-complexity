"""Exact controls for the two source-preserving transfer obstructions."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations_with_replacement
from math import comb, prod


def cube_dual():
    cells = [(0, 0), (1, 1), (1, 0)]
    weights = [1, 1, -1]
    scores = []
    for a, b in product([None, 0, 1], repeat=2):
        s = sum(w for (x, y), w in zip(cells, weights)
                if a in (None, x) and b in (None, y))
        assert abs(s) <= 1
        scores.append(s)
    # Conditional on a seed the product test on s negative rows is 2^wins.
    # Enumerate all unbiased two-seed laws paired by complementation on these rows.
    tests = 0
    for s in range(8):
        for win in product(range(2), repeat=s):
            a = prod(1+b for b in win)
            c = prod(2-b for b in win)
            assert (a+c)**2 >= 4*2**s
            tests += 1
    print("cell scores", scores, "complement pairs", tests)


def centered_word(weights, n):
    """Centered law at a map atom, aggregated by distinct chosen letters."""
    m = sum(weights)
    coeffs = [1]
    for w in weights:
        coeffs = [x + w*y for x, y in zip(coeffs+[0], [0]+coeffs)]
    falling = 1
    total = Q(0)
    for k, c in enumerate(coeffs):
        # Expansion as the alternating mixture of injection plus uniform rows.
        if k:
            falling *= n+1-k
        total += Q((-1)**(n-k)*comb(m-k-1, n-k)*c, falling*n**(m-k))
    return total


def boxes(m, n):
    """Check the collision columns independently via atoms and the centered tail."""
    rows = []
    cache = {}
    mass = 0
    for word in product(range(n), repeat=m):
        counts = tuple(sorted(word.count(i) for i in range(n)))
        if counts not in cache:
            cache[counts] = centered_word(counts, n)
        v = cache[counts]
        mass += v
        if word[:2] == (0, 0):
            rows.append((word[2:], v))
    assert mass == 1
    full = (1 << n)-1
    count = 0
    peak = Q(0)
    for sets in combinations_with_replacement(range(1, full+1), m-2):
        val = sum((w for word, w in rows if all(s >> x & 1 for s, x in zip(sets, word))), Q(0))
        ars = [Q(s.bit_count(), n) for s in sets]
        # Compute the two top levels by running over full permutations of the holes.
        tail = 0
        for perm in permutations(range(n)):
            dp = {0: Q(1)}
            for a, mask in zip(ars, sets):
                nd = {}
                for k, w in dp.items():
                    nd[k] = nd.get(k, 0)+a*w
                    if k < n:
                        centered = (mask >> perm[k] & 1)-a
                        nd[k+1] = nd.get(k+1, 0)+centered*w
                dp = nd
            tail += dp.get(n, 0) + (2*n*(perm[-1] == 0)-1)*dp.get(n-1, 0)
        denom = prod(range(1, n+1))*n*n
        assert val == Q(tail, denom)
        s = sum(1 < size.bit_count() < n for size in sets)
        if n >= 4:
            assert (val * n*n * Q(3, 2)**(n-1))**2 <= 25 * 2**s
        peak = max(peak, abs(val))
        count += 1
    print("m,n,boxes,peak", m, n, count, peak)


def picked(board, i, coin, q):
    # The q>0 rule inspects a cyclic list until the first nonempty neighbor.
    value = board[i]
    if value != 3:
        return value
    for off in range(1, q+1):
        other = board[(i+off) % len(board)]
        if other:
            if other in (1, 2):
                return 3-other  # avoid a singleton anchor when it is visible
            return 1+(coin ^ (i % 2))
    return 1+coin


def anchor(m, q):
    count = 0
    totals = []
    for a in range(1, m):
        for k in (1, 2):
            v = Q(0)
            no_other = 0
            for free in product((0, 3, 3-k), repeat=m-2):
                board = [0, *free]
                board.insert(a, k)
                sign = (-1)**free.count(3-k)
                for coin in (0, 1):
                    use = {picked(board, i, coin, q) for i in range(m)}
                    used = len(use - {0})
                    v += Q(sign, m-used)
                    no_other += sign * ((3-k) not in use)
                    count += 1
            v /= 2
            z = Q(no_other, 2)
            assert v == 1/Q(m-2) - z/((m-1)*(m-2))
            assert z >= 1
            totals.append(z)
    mean = sum(totals)/len(totals)
    power = 2*(2*q+1)
    assert mean**power >= 2**max(0, m-2-q)
    print("m,q,tests,mean no-other score", m, q, count, mean)


def explicit(m, n):
    # Formal price at both requested scales. No exponential enumeration here.
    bound = Q(2**((m-2)//2)-(m-1), (m-1)*(m-2))
    row = Q(n*n, 5)*Q(3, 2)**(n-1)
    print("m,n,exceed powers of two", m, n,
          *(a.numerator.bit_length()-a.denominator.bit_length()-1 for a in (bound, row)))


if __name__ == "__main__":
    cube_dual()
    for sizes in ((4, 2), (6, 3), (6, 4)):
        boxes(*sizes)
    for q in (0, 1, 2):
        anchor(9, q)
    for n in (32, 128):
        for m in (2*n, n*n):
            explicit(m, n)
