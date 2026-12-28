"""Find and verify local replacements on the actual rational floor witness."""

from fractions import Fraction


def letters(w, start, stop):
    x = Fraction(1)
    for t in range(stop):
        p, q = (2, 1) if x <= 3 else (1, 3)
        y = p*x/q
        if t < start:
            x = y
            continue
        a = [i*x.numerator // x.denominator for i in range(w+1)]
        b = [i*y.numerator // y.denominator for i in range(w+1)]
        c = [p*u-q*v for u, v in zip(a, b)]
        row = bytearray()
        for i in range(w):
            d = a[i+1] - a[i]
            assert 1 <= d <= 6 and -1 <= c[i] <= 2 and -1 <= c[i+1] <= 2
            assert p*d - q*(b[i+1] - b[i]) == c[i+1] - c[i]
            row.append(32*(d-1) + 16*(p-1) + 4*(1+c[i]) + 1+c[i+1])
        yield bytes(row)
        x = y


def example(w, pad):
    # Same band in the early headless region. Compare everything except
    # two rows by two columns. All auxiliary fields are encoded injectively.
    size = 2*pad+2
    rows = list(letters(w, 0, w//4))
    for t in range(w//8, len(rows)-size+1):
        seen = {}
        for i in range(w//2, 3*w//4-size+1):
            patch = b''.join(r[i:i+size] for r in rows[t:t+size])
            key = bytearray(patch)
            for u in (pad, pad+1):
                start = u*size + pad
                key[start:start+2] = b'\xff\xff'
            k, other = seen.setdefault(bytes(key), (i, patch))
            if k+size <= i and other != patch:
                return t, k, i
    return None


def verify(w, radius, t, a, b):
    pad, cells = 2*radius, 4*radius+2
    assert w//8 <= t and t+cells <= w//4
    assert w//2 <= a and a+cells <= b and b+cells <= 3*w//4
    rows = list(letters(w, t, t+cells))
    changed = []
    for y, row in enumerate(rows):
        for x in range(cells):
            if row[a+x] != row[b+x]:
                changed.append((x, y))
    assert changed and all(pad <= min(x, y) and max(x, y) < pad+2
                           for x, y in changed)
    assert any(rows[y][a+x]//32 != rows[y][b+x]//32 for x, y in changed)
    # Compare the whole window of every center that could see a change.
    for y in range(radius, cells-radius):
        for x in range(radius, cells-radius):
            for r in rows[y-radius:y+radius+1]:
                new = bytearray(r)
                new[a:a+cells] = r[b:b+cells]
                assert new[a+x-radius:a+x+radius+1] == r[b+x-radius:b+x+radius+1]
    return len(changed)


if __name__ == "__main__":
    # Found with example(w, 2*r). Replay just the relevant rows.
    examples = [(256, 43, 130, 156), (1024, 157, 522, 587),
                (2048, 256, 1048, 1505), (6400, 1441, 3809, 4777)]
    for r, (w, t, a, b) in enumerate(examples, 1):
        if r <= 2:
            assert example(w, 2*r) == (t, a, b)
        print(r, w, (t, a, b), verify(w, r, t, a, b))
