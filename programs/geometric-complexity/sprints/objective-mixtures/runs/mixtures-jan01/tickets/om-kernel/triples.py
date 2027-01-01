"""Exact checks for the fixed-winner complementary masks and two-pattern losses."""

from itertools import combinations, product
from math import comb, prod

from polygons import g, words


def rectangles(blocks):
    """Take all nonempty intersections of triple-column supports."""
    d = sum(blocks)
    rows = words(d)
    columns = []
    start = 0
    for width in blocks:
        for triple in combinations(range(start, start + width), 3):
            for pattern in words(2):
                literals = (0,) + pattern
                col = 0
                for j, z in enumerate(rows):
                    hits = sum(z[i] == c for i, c in zip(triple, literals))
                    for mask in (hits, 3-hits):
                        assert g(mask) == int(hits in (0, 3))
                    col |= g(hits) << j
                assert 4 * col.bit_count() == len(rows)
                columns.append(col)
        start += width
    assert len(columns) == 4 * sum(comb(n, 3) for n in blocks)
    closed = {(1 << len(rows)) - 1}
    for col in columns:
        closed.update({a & col for a in closed if a & col})
    largest = max(a.bit_count() * sum(a & col == a for col in columns) for a in closed)
    assert largest * 8 <= 5 * len(rows)
    if max(blocks) >= 5:
        assert largest * 8 == 5 * len(rows)
    print("triple rectangles", blocks, len(closed), largest)


def term_count(d):
    return 1 + d+1 + (d+1)**2 + 2*(1+d+comb(d, 2))


def elementary(f, hits, degree):
    # One term for each subset of variable positions, including empty.
    return [comb(f, degree-j) * prod(bits)
            for j in range(degree+1) for bits in combinations(hits, j)]


def paired_losses(d, r):
    """Test column expansion, every individual payment and the total, in integers."""
    k = 3*r
    u = 4*(k+3)
    count = term_count(d)
    cap = 4*u*u*count
    cases = 0
    for f, literals in product(range(r-d+3), product(words(2), repeat=d)):
        for z, other in product(words(d), repeat=2):
            a, b = ([v[i] for v, i in zip(literals, pattern)] for pattern in (z, other))
            j1, j2 = f + sum(a), f + sum(b)
            hits = [2*f] + [x + y for x, y in zip(a, b)]
            pairs = elementary(f, a, 2) + elementary(f, b, 2)
            triples = elementary(f, a, 3) + elementary(f, b, 3)
            assert sum(hits) == j1+j2
            assert sum(pairs) == comb(j1, 2)+comb(j2, 2)
            assert sum(triples) == comb(j1, 3)+comb(j2, 3)
            actual = [i+j for i, j in zip(z, other)]
            for predicted in product(range(3), repeat=d):
                guess = [(2-c)*v[0]+c*v[1] for c, v in zip(predicted, literals)]
                m = 2*f + sum(guess)
                if m >= 3:
                    scale = 6*(m-2)
                    base = (m-3)*(m-4)*(m-2) + 12*sum(triples)
                    # Combine the two linear terms.
                    terms = [(m-7)*(m-2)] + [(m-3)*x for x in hits]
                    terms.extend(x*y for x, y in product(hits, repeat=2))
                    terms.extend(-6*x for x in pairs)
                else:
                    scale = 1
                    base = 2-m + sum(pairs)
                    terms = [-1] + [0]*(count-1)
                assert len(terms) == count and base >= 0
                assert max(map(abs, terms)) <= 2*u*u*scale
                total, wrong = base, 0
                for c, value, j, v in zip(actual, hits[1:], predicted, guess):
                    payment = int(c != j) * 4*u*u * scale
                    wrong += int(c != j)
                    paid = [(value-v)*term + payment for term in terms]
                    assert min(paid) >= 0
                    total += sum(paid)
                assert total == (g(j1) + g(j2) + wrong * cap) * scale
                cases += 1
    print("paired payments", d, r, cases)


def lift(d):
    """All deterministic tuples, including ties and losers. Twice every price."""
    cap = 4*(4*(3*d+3))**2*term_count(d)
    k = 3*d
    checks = ties = losses = 0
    for z, other in product(words(d), repeat=2):
        for heavy, light in [(0, 0), (1, 0), (3, 1), (2, 1), (1, 1)]:
            h = heavy + light
            a = [2*(heavy*i+light*j)-h for i, j in zip(z, other)]
            r = list(map(abs, a))
            w = min(r)
            tau = (h-w)//2
            assert tau == (light if z != other else 0)
            scores = [(-2*x-h-w, 0, 2*x-h-w) for x in a]
            opt = list(map(max, scores))
            top = sum(opt) + 2*d*sum(r)
            actual = [i+j for i, j in zip(z, other)]
            for c in product(range(3), repeat=d):
                gap = [v-s[i] for s, i, v in zip(scores, c, opt)]
                reserve = [2*tau*int(i != j) for i, j in zip(actual, c)]
                assert all(x >= y for x, y in zip(gap, reserve))
                mass = sum(i != 1 for i in c)
                raw = sum(2*(i-1)*x-h*int(i != 1) for i, x in zip(c, a))
                for t, sign in product(range(d), words(d)):
                    v = [(2*j-1)*(2*d-mass*int(i == t)) for i, j in enumerate(sign)]
                    value = raw + sum(x*y for x, y in zip(v, a))
                    final = [abs(x)*y-x*t0 for x, y, t0 in zip(v, r, a)]
                    assert min(final) >= 0
                    budget = mass*(r[t]-w) + sum(final)
                    assert top - value == sum(gap) + budget
                    for y in words(d):
                        bit = [2*k*(ri-(2*i-1)*ai) for ri, i, ai in zip(r, y, a)]
                        paid = [4*k*w*int(i != j) for i, j in zip(z, y)]
                        assert all(x >= j for x, j in zip(bit, paid))
                        total = sum(bit) + cap*(top-value)
                        if total == 0:
                            ties += 1
                        else:
                            losses += 1
                        checks += 1
    print("lift tuples, optimal, losing", d, checks, ties, losses)


if __name__ == "__main__":
    for widths in [(3,), (4,), (5,), (6,), (7,), (3, 3), (3, 4)]:
        rectangles(widths)
    for dimension in (1, 2, 3):
        paired_losses(dimension, 4)
    for dimension in (1, 2, 3):
        lift(dimension)
