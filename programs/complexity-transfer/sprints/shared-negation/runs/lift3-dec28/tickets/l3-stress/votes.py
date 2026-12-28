"""Small exact checks for hierarchical restrictions and grid placement."""
from collections import Counter
from itertools import product
from math import isqrt, prod


def status(bits):
    children = [sum(bits[i:i+3]) for i in (0, 3, 6)]
    votes = [int(x > 1) for x in children]
    regular = all(x in (1, 2) for x in children) and sum(votes) in (1, 2)
    out = int(sum(votes) > 1)
    critical = [i for i in range(9) if bits[i] == votes[i//3] == out]
    return regular, out, critical


def fill(word, pos, val):
    return word[:pos] + (val,) + word[pos+1:]


def restrictions():
    ends = Counter()
    seen = Counter()
    for word in product(range(2), repeat=9):
        reg, y, eligible = status(word)
        if reg:
            ends[y] += 1
            assert len(eligible) == 4
            for i in eligible:
                opposite = fill(word, i, 1-y)
                ok, answer, positions = status(opposite)
                assert ok and answer != y and i in positions
                seen[fill(word, i, None)] += 1
    assert ends[0] == ends[1] == 81 and set(seen.values()) == {2}
    return list(seen)


# A signed, ordered DNF over two depth-two votes. Test all path answers.
TERMS = (((0, 1), (9, 0)), ((4, 1), (3, 0)), ((14, 1), (7, 0)),
         ((8, 0), (12, 1)), ((13, 0), (2, 1)), ((6, 0),), ((10, 1),))


def encode(word, answers):
    path = word
    image = word
    record = []
    for term in TERMS:
        if any(path[i] not in (None, bit) for i, bit in term):
            continue
        group = []
        for index, (i, bit) in enumerate(term):
            if path[i] is None:
                answer = answers[i//9]
                group.append((index, answer))
                image = fill(image, i, bit)
                path = fill(path, i, answer)
        if not group:
            break
        record.append(group)
        if all(path[i] == bit for i, bit in term):
            break
    if not record:
        return 0
    untouched = []
    for j in range(2):
        part = image[9*j:9*j+9]
        if None in part:
            i = part.index(None)
            completed = fill(part, i, answers[j])
            untouched.append(status(completed)[2].index(i))
            image = fill(image, 9*j+i, answers[j])
    # Decode without the queried block IDs, term numbers or path length in advance.
    decoded = image
    marked = []
    for group in record:
        term = next(t for t in TERMS if all(decoded[i] == bit for i, bit in t))
        for index, a in group:
            i, _ = term[index]
            marked.append(i)
            decoded = fill(decoded, i, a)
    for i in marked:
        decoded = fill(decoded, i, None)
    for j in range(2):
        part = decoded[9*j:9*j+9]
        if None not in part:
            i = status(part)[2][untouched.pop(0)]
            decoded = fill(decoded, 9*j+i, None)
    assert not untouched and decoded == word
    return len(marked)


def switches():
    group = restrictions()
    counts = Counter(encode(x+y, a) for x, y in product(group, repeat=2)
                     for a in product((0, 1), repeat=2))
    assert counts[1] and counts[2]
    print("regular edges", len(group), "canonical paths by queries", sorted(counts.items()))


def field():
    # Degree one over GF(4) with three evaluation points. alpha^2 = alpha+1.
    table = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))

    def vote(children):
        return {z for z in range(4) for a in range(4)
                if all((a ^ table[z][j]) in child for j, child in enumerate(children))}

    all_values = set(range(4))
    for bits in product((0, 1), repeat=9):
        leaves = [all_values if x else {0} for x in bits]
        result = vote([vote(leaves[i:i+3]) for i in (0, 3, 6)])
        assert result == (all_values if status(bits)[1] else {0})
    print("field interfaces", 2**9)


def schedule(u):
    exponent = 1
    while 9**exponent < 512*u*exponent:
        exponent += 1
    levels, old = [], 0
    while old < exponent:
        i = len(levels)+1
        new = min(exponent, 2**(i-1)+i+2)
        levels.append(9**(new-old))
        old = new
    assert prod((b+1)//2 for b in levels) >= 128*u
    side = 1
    for b in levels:
        side = isqrt(b)*side + b
    assert side**2 <= 84**2 * prod(levels)


def tracks(n, r, s):
    # One column of n stacked squares, square side s, each fed r bits.
    used = set()
    for row in range(n):
        for bit in range(r):
            track = row*r+bit
            y = row*(s+r)+bit
            dest = n*r+bit
            path = ([(track, j) for j in range(-1, y+1)]
                    + [(x, y) for x in range(track+1, dest+1)]
                    + [(dest, j) for j in range(y+1, row*(s+r)+r+1)])
            assert all(x < n*r or j % (s+r) < r for x, j in path[:-1])
            for e in zip(path, path[1:]):
                assert e not in used
                used.add(e)


def routing():
    for u in range(1, 2001):
        schedule(u)
    for k in range(1, 301):
        schedule(2**k)
    for n in range(1, 10):
        for r in range(1, 9):
            tracks(n, r, r+2)
    for a, north, west in product((0, 1), repeat=3):
        top, bottom = north, west
        top ^= bottom
        bottom ^= top
        if a == 0:
            top ^= bottom
        assert (top, bottom) == (west ^ (a & north), north)
    print("schedules 2300, stacked layouts 72, crossing cases 8")


if __name__ == "__main__":
    switches()
    field()
    routing()
