"""One exceptional box, guaranteed or optional. Enumerate all nonconstant cells.
Absolute box positions are used to catch perimeter and seam conventions.
"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"bit-two-ports"))
from boundaries import sign, tiles, face


def board(size, position, bit, extra, count):
    s = 36*size
    w = 2*s
    data = {(w-1, 0): 0, (w, 0): 1}

    def diagonal(x, y):
        for d in (0, 1):
            assert (x+d, y+d) not in data
            data[x+d, y+d] = d

    def slot(y, z):
        data[w, y], data[w, y+1] = z, 1-z

    diagonal(w-s//2, s//2)
    for j in range(extra):
        diagonal(w-5-4*(j % (s//8-2)), 4+4*(j//(s//8-2)))
    if position is not None:
        y = 8*position+4
        if bit:
            slot(y, 1)
            slot(y+4, 1)
        else:
            data[w, y] = 0
            for dx, dy in ((0, 1), (1, 1), (1, 0), (0, -1)):
                data[w+dx, y+dy] = 1
        if count:
            diagonal(w-s//2, s+s//2)
            for t in range(count):
                slot(s+4*(count*position+t)+2, bit)
    return data


def check(size, position, bit, extra, count):
    s = 36*size
    w = 2*s
    data = board(size, position, bit, extra, count)
    exterior = {(w-1, 0): 0, (w, 0): 1}
    assert {p: z for p, z in data.items() if p[0] in (0, 2*w) or p[1] in (0, w)} == exterior
    totals = Counter(layouts=1)
    mixed, votes = [], []
    for x, y in product(range(4), range(2)):
        ring = tiles["rim"](x*s, y*s, s, s)
        ports = tuple((k, v) for k, (p, q) in enumerate(zip(ring, ring[1:]+ring[:1]))
                      if (v := sign(data.get(p, 2), data.get(q, 2))))
        assert len(ports) <= 3
        flux = sum(v for _, v in ports)
        words = {}
        for i, j in {(i-d, j-e) for i, j in data for d, e in product((0, 1), repeat=2)
                     if (i-d)//s == x and (j-e)//s == y}:
            a, b, c, d = (data.get(p, 2) for p in ((i, j), (i+1, j), (i+1, j+1), (i, j+1)))
            for u, word in enumerate(((a, b, c), (a, c, d))):
                if face(word):
                    words[i, j, u] = word
        assert sum(map(face, words.values())) == flux
        assert not words or flux
        if flux:
            assert ((x >= 2) ^ (flux < 0)) == bit
            votes.append(flux)
        if (x, y) == (1, 0):
            assert ports[0] == (s-1, 1)
            assert len(ports) == 1+2*(position is not None)
            assert flux == 1-2*bit
            assert len(words) == len(ports)+2+2*extra
            assert words[w-s//2, s//2, 0] == (0, 2, 1)
        if (x, y) == (1, 1) and count:
            assert len(ports) == count and words[w-s//2, s+s//2, 0] == (0, 2, 1)
        if (x, y) == (2, 0):
            assert len(ports) == 2*(position is not None)
            assert len(words) == 2*bit
            totals["neutral"] += int(bool(ports) and not flux)
        for triple in combinations(ports, 3):
            if abs(sum(v for _, v in triple)) == 1:
                mixed.append((x, y))
                totals["wrong_singleton_copies"] += len(words)
        totals["full"] += len(words)
    assert sum(votes) == 1
    assert mixed == ([] if position is None else [(1, 0)])
    return totals


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    totals = Counter()
    for size in (1, 2, 4, 8):
        for extra in (0, size):
            totals.update(check(size, None, 0, extra, 0))
            for i, b, count in product(range(size), (0, 1), range(4)):
                totals.update(check(size, i, b, extra, count))
    print(dict(totals))
