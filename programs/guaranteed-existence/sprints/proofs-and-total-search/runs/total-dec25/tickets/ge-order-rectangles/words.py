"""Compute the coefficient in (5) by the two terms of integration by parts."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations
from math import comb, factorial


@cache
def coefficient(forms):
    # (p,q,0) is A, (p,q,1) is B. A wins ties.
    # Outside factors can be ignored only because we extract ONE
    # interior form with NO nonconstant prefactor.
    for i, (p, q, b) in enumerate(forms):
        if p and q and b == int(q < p):
            continue
        c, e = (q, p) if b else (p, q)
        assert c and c >= e
        total = 0
        if e:
            total -= e*coefficient(forms[:i] + ((p, q, 1-b),) + forms[i+1:])
        if i + 1 < len(forms):
            u, v, d = forms[i+1]
            total += coefficient(forms[:i] + ((u+p, v+q, d),) + forms[i+2:])
        if i:
            u, v, d = forms[i-1]
            total -= coefficient(forms[:i-1] + ((u+p, v+q, d),) + forms[i+1:])
        return Q(total, c)
    return int(len(forms) == 1)


def words(m):
    for rows in combinations(range(2*m), m):
        yield tuple(int(j not in rows) for j in range(2*m))


def functional(m):
    # Aggregate signed weights over all labelings of a given color word.
    data = {}
    for word in words(m):
        k = coefficient(tuple((1-b, b, b) for b in word))
        data[word] = k * factorial(m-1) * factorial(m)
    assert sum(data.values()) == 0
    assert sum(x for w, x in data.items() if w[-1] == 0) == 1
    return data

def check_marks(m, data):
    # Fix the name order within the selected rows and columns. For all
    # positions of these marks, record their colors in order and their
    # ranks among the opposite labels. This determines all cells on them.
    # Given a fixed record, multiplicity of assigning unmarked labels is
    # constant. Test h=m-1 since smaller transcripts can be marginalized.
    records = Counter()
    terms = 0
    h = m-1
    for w, value in data.items():
        if not value:
            continue
        r = c = 0
        pattern = []
        for letter in w:
            pattern.append((letter, r if letter else c))
            r += 1-letter
            c += letter
        for subset in combinations(pattern, h):
            records[subset] += value
            terms += 1
    assert all(k == 0 for k in records.values())
    return len(records), terms


def weights(m, data):
    # Push actual permutations down to the matrix, scaling by m!^2.
    result = Counter()
    for word, coef in data.items():
        assert Q(coef).denominator == 1
        coef = int(coef)
        if not coef:
            continue
        for r in permutations(range(m)):
            for c in permutations(range(m)):
                i = j = mask = seen = 0
                for letter in word:
                    if letter:
                        seen |= 1 << c[j]
                        j += 1
                    else:
                        mask |= seen << (m*r[i])
                        i += 1
                result[mask] += coef
    return result


def cube_check(m, data):
    # Sum the weights over both polarities, not only over subcubes
    # requiring a source. On four labels fix the first row to ones:
    # this exhausts all row terms up to a row permutation.
    scale = factorial(m)**2
    first = (1 << m) - 1
    limit = (1 << (m*m))-1
    def included(a, b):
        return (a & b) == b

    def row(v, i):
        return included(v, first << (m*i))

    weights_by_cube = weights(m, data)
    rows = sum(v for w, v in weights_by_cube.items()
               if any(row(w, i) for i in range(m)))
    assert rows == scale and sum(weights_by_cube.values()) == 0
    pinned = first if m == 4 else 0
    coords = [i for i in range(m*m) if not (pinned >> i) & 1]
    matches = [sum(1 << (m*i+p[i]) for i in range(m))
               for p in permutations(range(m))]
    count = failures = largest = source = 0

    def visit(t, table, req, fixed):
        nonlocal count, failures, largest, source
        if t == len(coords):
            val = abs(sum(table.values()))
            count += 1
            if val:
                if not any(included(fixed, match) for match in matches):
                    failures += 1
                largest = max(largest, val)
                if any(row(req, i) for i in range(m)):
                    source = max(source, val)
            return
        if not table:
            count += 3**(len(coords)-t)
            return
        bit = 1 << coords[t]
        zero, one = {}, {}
        for k, x in table.items():
            (one if k & bit else zero)[k] = x
        visit(t+1, table, req, fixed)
        visit(t+1, zero, req, fixed | bit)
        visit(t+1, one, req | bit, fixed | bit)

    visit(0, {k:v for k,v in weights_by_cube.items() if included(k, pinned)},
          pinned, pinned)
    assert failures == 0 and count == 3**(m*m-pinned.bit_count())
    assert 0 < source <= largest <= 18**m * factorial(m-1)*scale
    # The square subcube with every bit one has mass of magnitude 1.
    assert abs(weights_by_cube[limit]) == scale
    print("cubes, peak, row peak", m, count, Q(largest,scale), Q(source,scale))


if __name__ == "__main__":
    for m in range(1, 8):
        data = functional(m)
        assert len(data) == comb(2*m,m)
        norm = sum(map(abs, data.values()))
        assert norm <= (324*m*m)**m
        print("m, words, variation, transcripts, placements",
              m, len(data), norm, *check_marks(m, data))
        if m <= 4:
            cube_check(m, data)
        coefficient.cache_clear()
