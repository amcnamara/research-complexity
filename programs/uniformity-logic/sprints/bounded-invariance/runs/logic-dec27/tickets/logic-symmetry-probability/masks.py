"""Integer checks for the horizontal projection argument.

A and B are encoded as 0 and 1. An exact real a+b*sqrt(2) uses the pair
(a,b). No floating-point threshold or recurrence is used.
"""
from itertools import product
from random import Random


SUB = ((0, 0, 0, 1, 1), (0, 0, 0, 0, 1, 1, 1))
SIZE = (116, 164)
TRUE = (17, 24)


def positive(a, b):
    if b < 0:
        return a > 0 and a*a > 2*b*b
    return a >= 0 and a+b > 0 or a < 0 and 2*b*b > a*a


def passes(n, b):
    assert 0 <= b <= n
    return n > 0 and 8*b*(n-b) >= n*n


def counted(letters, h, blocks, roots, good, twice):
    """Check the incidence hypotheses and both physical masks.

    blocks contains the actual output of every good expanded parent.
    h is needed only on good cells, with destination in the checked set.
    """
    d = len(letters)-len(good)
    roots = good & roots
    assert all(letters[x] == 0 for x in roots)
    assert len({h[x] for x in good}) == len(good)
    pairs = [(x, h[x]) for x in good if h[x] in good]
    assert all((x in twice) == (z in twice) for x, z in pairs)
    assert all((x in blocks) == (z in blocks) for x, z in pairs)
    claimed = set()
    complete = {}
    for x, rows in blocks.items():
        assert x in good and len(rows) == 2
        for j, row in enumerate(rows):
            assert tuple(letters[y] for y in row) == SUB[letters[x]]
            for i, y in enumerate(row):
                assert y not in claimed and y not in roots
                claimed.add(y)
                if y in good:
                    if i+1 < len(row):
                        assert h[y] == row[i+1]
                    elif h[x] in blocks:
                        assert h[y] == blocks[h[x]][j][0]
        if all(y in good for row in rows for y in row):
            complete[x] = rows
    assert len(good-roots-claimed) <= 14*d
    assert len(blocks)-len(complete) <= d
    loose = good-roots-{y for rows in complete.values() for row in rows for y in row}
    assert len(loose) <= 28*d
    r = len(roots)

    def w(s):
        b = sum(letters[x] for x in s)
        return len(s)-b, -b

    def variation(s):
        return sum((x in s) != (y in s) for x, y in pairs)

    def project(s):
        v = variation(s)
        p, q = [{x for x, rows in complete.items() if rows[j][0] in s} for j in range(2)]
        assert variation(p)+variation(q) <= v+4*d
        a, b = w(s)
        i, j = w(p)
        u, z = w(q)
        i += u
        j += z
        # W(s) - mu*(W(p)+W(q)), then subtract the permitted error.
        assert not positive(a-3*i+4*j-r-56*d-14*v, b-3*j+2*i)
        assert not positive(a-2*r-120*d-20*v, b)
        return p, q

    project(good)
    project(good & twice)
    n = sum(SIZE[t]*(1+(x in twice)) for x, t in enumerate(letters))
    b = sum(TRUE[letters[x]]*(1+(x in twice)) for x in good)
    assert 4*b <= n and passes(n, b) == positive(4*b-2*n, n)
    if passes(n, b):
        assert r > d
    return project, n, b


def strip(word):
    letters = list(word)
    h = [(i+1) % len(word) for i in range(len(word))]
    rows = {i: [] for i in range(len(word))}
    for _ in range(2):
        start = len(letters)
        for x, t in enumerate(word):
            new = list(range(len(letters), len(letters)+len(SUB[t])))
            letters.extend(SUB[t])
            rows[x].append(new)
        h.extend(list(range(start+1, len(letters)))+[start])
    return letters, h, rows


def checks():
    letters, h, blocks = strip([0])
    pts = set(range(len(letters)))
    total = 0
    for mask in range(1 << len(letters)):
        good = {x for x in pts if mask >> x & 1}
        project, n, b = counted(letters, h, blocks if 0 in good else {}, {0}, good, pts-{0})
        assert passes(n, b) == (good == pts)
        for choice in product([False, True], repeat=len(good)):
            project({x for x, take in zip(good, choice) if take})
            total += 1
    print("one expansion with arbitrary defects and masks", total)

    rng = Random(776)
    tested = 0
    for k in range(1, 6):
        for word in product(range(2), repeat=k):
            letters, h, blocks = strip(word)
            # Supply room for the B parents to be nonroots in this test.
            roots = {i for i, t in enumerate(word) if not t}
            pts = set(range(len(letters)))
            letters += [0]*sum(word)
            for _ in range(35):
                good = {x for x in pts if rng.randrange(8)}
                project, _, _ = counted(letters, h, {i: blocks[i] for i in good if i < k},
                                         roots, good, pts-set(range(k)))
                for _ in range(10):
                    project({i for i in good if rng.getrandbits(1)})
                    tested += 1
    print("additional masks on unequal blocks and partial rows", tested)


def cycles():
    # Abstract bad-parent controls. All children in each first row are
    # parents, but all except its first member have damaged offspring.
    # First-child projection cycles, so induction on depth cannot be used.
    for m in range(1, 13):
        letters = []
        first = []
        second = []
        h = []
        for _ in range(m):
            for lst in (first, second):
                a = len(letters)
                lst.append(list(range(a, a+5)))
                letters.extend(SUB[0])
                h.extend([a+1, a+2, a+3, a+4, a])
        good = set(range(len(letters)))
        # Keep a loop of full projections by routing each pair of
        # complete child rows from the previous row's first parent.
        blocks = {}
        for i, row in enumerate(first):
            x = row[0]
            nxt = (i+1) % m
            blocks[x] = [first[nxt], second[nxt]]
            for p in row[1:]:
                blocks[p] = []
                for _ in range(2):
                    a = len(letters)
                    blocks[p].append(list(range(a, a+len(SUB[letters[p]]))))
                    letters.extend(SUB[letters[p]])
        # Insert a distinct bad endpoint on the right of both rows. It is
        # the first (bad) child of the corresponding incomplete neighbor.
        for i in range(m):
            for j, row in enumerate((first[(i+1) % m], second[(i+1) % m])):
                h[row[-1]] = blocks[first[i][1]][j][0]
        project, n, b = counted(letters, h, blocks, set(), good, set())
        s = {first[0][0]}
        for _ in range(m):
            s, _ = project(s)
        assert s == {first[0][0]} and not passes(n, b)
    print("cyclic first-child projections", 12)


if __name__ == "__main__":
    checks()
    cycles()
