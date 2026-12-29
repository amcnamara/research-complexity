"""Print synthetic zero backgrounds. Test adversarial restrictions on the list."""
from itertools import combinations
from math import comb, isqrt

from plant import W


def qprime(k):
    return next(q for q in range(2*k+1, 4*k)
                if all(q % t for t in range(2, isqrt(q)+1)))


def unrank(k, z):
    """Lexicographic ordered triple in [1,k] with distinct entries."""
    a, r = divmod(z, (k-1)*(k-2))
    b, c = divmod(r, k-2)
    b += b >= a
    for used in sorted((a, b)):
        c += c >= used
    assert 0 <= z < k*(k-1)*(k-2)
    return a+1, b+1, c+1


def layout(k, index, q, deg):
    """Use coefficients in ascending degree, all rows of S followed by P."""
    coeff = []
    for _ in range(deg):
        index, c = divmod(index, q)
        coeff.append(c)
    assert index == 0
    for j in range(2*k):
        z = 0
        for c in reversed(coeff):
            z = (q + z*j + c) % q
        yield unrank(k, z)


def parameters(k, count):
    assert k >= 4 and count > 0
    q = qprime(k)
    deg = 1
    while q**deg < count:
        deg += 1
    assert deg <= 2*k
    return q, deg


def record(m, n, triple):
    return ("11" + "".join(format(n+i, f"0{m.bit_length()}b") for i in triple) + "0"*8)


def family(m, n, count):
    """Emit background records with absolute names, ready for the two lists."""
    k = m-n
    q, deg = parameters(k, count)
    for i in range(count):
        yield tuple(record(m, n, t) for t in layout(k, i, q, deg))


def masked_print(m, n, records):
    """Each ? denotes the next copied bit of the core rows, in print order."""
    w, small = m.bit_length(), n.bit_length()
    row = "??" + 3*("0"*(w-small) + "?"*small) + "?"*8
    k = m-n
    return ("1"*m + "0" + row*n + "".join(records[:k])
            + row*n + "".join(records[k:]))


def check_print(m, n, word):
    w, k = m.bit_length(), m-n
    assert len(word) == 2*k
    for row in word:
        assert len(row) == 10+3*w and row[:2] == "11" and row[-8:] == "0"*8
        names = [int(row[2+j*w:2+(j+1)*w], 2) for j in range(3)]
        assert len(set(names)) == 3 and all(n < b <= m for b in names)
    mask = masked_print(m, n, word)
    assert mask.startswith("1"*m + "0")
    assert len(mask) == m+1 + 2*m*(10+3*w)
    assert mask.count("?") == 2*n*(10+3*n.bit_length())
    # Synthetic core with only a constant nonzero successor and zero predecessor.
    core = ("00" + 3*n.bit_length()*"0" + "10000000"
            + "0"*((2*n-1)*(10+3*n.bit_length())))
    bits = iter(core)
    flat = "".join(next(bits) if bit == "?" else bit for bit in mask)
    zero = "0"*(10+3*w)
    first = "00" + 3*w*"0" + "10000000"
    assert flat == "1"*m+"0"+first+zero*(n-1)+"".join(word[:k])+zero*n+"".join(word[k:])


def cover(words, rows, chosen):
    palettes = [set(words[i][j] for i in chosen) for j in rows]
    return {i for i, word in enumerate(words) if
            all(word[j] in palette for j, palette in zip(rows, palettes))}


def samples(m, n, M, ell, exact=False):
    k = m-n
    count = (2 if exact else 4)*M*ell + 1
    q, deg = parameters(k, count)
    assert not exact or ell == 1
    h = deg if exact else max(1, 2*ell*(deg-1))
    assert h <= 2*k
    words = list(family(m, n, count))
    for word in words:
        check_print(m, n, word)
    assert len(set(words)) == count
    agreements = max(sum(a == b for a, b in zip(x, y)) for x, y in combinations(words, 2))
    assert agreements <= deg-1
    # A set can be captured on h rows iff some h columns use at most ell symbols each.
    cap = 1 if exact else 2*ell
    bad = max(sum(len(set(col)) <= ell for col in zip(*group))
              for group in combinations(words, cap+1))
    assert bad < h
    # One length-h exact term per target, or ell targets per all-row rectangle.
    rows = range(h)
    assert all(i in cover(words, rows, [i]) for i in range(count))
    hit = set()
    for i in range(M):
        hit |= cover(words, range(2*k), range(i*ell, (i+1)*ell))
    assert M*ell <= len(hit) <= cap*M < count/2
    # Vary one exact exceptional pattern by core. Their union can cover the list.
    assert set.union(*(cover(words, range(2*k), [i]) for i in range(count))) == set(range(count))
    # Without a term bound the junta on the same fixed h rows hits the whole list.
    tuples = {word[:h] for word in words}
    assert all(word[:h] in tuples for word in words)
    assert all(all(row[-8:] == "0"*8 for row in word) for word in words)
    zeros = 1+k+k*(k-1)+k*(k-1)*(k-2)
    assert 2*zeros < W(k)//2
    print("k, q, D, ell, h, J", (k, q, deg, ell, h, count),
          "tested subsets", comb(count, cap+1), "max qualifying rows", bad,
          "hits by M rectangles", len(hit))


def singleton_test():
    """Test the variable part of the normalized print and description allocation."""
    rows_seen = set()
    for a in range(5, 10):
        n, k = 2+3+a, 7
        choices = list(family(n+k, n, 3))
        seen = set()
        hits = set()
        for i in range(1 << a):
            y = format(i, f"0{a}b")
            # A prefix of two rows and three spare coordinates precedes the tags.
            tags = tuple("01" + format(3+int(b), f"0{n.bit_length()}b")
                         + "0"*(2*n.bit_length()+8) for b in y)
            assert all(len(row) == 10+3*n.bit_length() for row in tags)
            assert (n, tags) not in rows_seen
            rows_seen.add((n, tags))
            size = len(y)-len(y.lstrip("1"))
            if 2*size+1 > a:
                continue
            d = y[size+1:2*size+1]
            assert y.startswith("1"*len(d)+"0"+d)
            seen.add(d)
            # One designated member per core, across three fixed choices.
            mark = int("0"+d, 2) % 3
            hits.add(mark)
            assert sum(word != choices[mark] for word in choices) == 2
        assert len(seen) == 2**((a-1)//2+1)-1
        assert hits == {0, 1, 2}
    print("distinct tag strings", len(rows_seen), "three choices each, two clean per marked core")


if __name__ == "__main__":
    singleton_test()
    for k in range(4, 11):
        assert set(unrank(k, i) for i in range(k*(k-1)*(k-2))) == {
            (i, j, r) for i in range(1, k+1) for j in range(1, k+1)
            for r in range(1, k+1) if i != j and r not in (i, j)}
    samples(5, 1, 4, 2)
    samples(9, 3, 3, 2)
    samples(14, 6, 3, 1)
    samples(7, 3, 61, 1, exact=True)
    samples(12, 5, 20, 1, exact=True)
