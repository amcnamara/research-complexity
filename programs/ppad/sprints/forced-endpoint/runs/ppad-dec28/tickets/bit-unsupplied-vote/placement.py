"""Finite geometric controls. Count literal triangles on synthetic inputs."""
from collections import Counter
from itertools import product
from random import Random


def face(a, b, c):
    if len({a, b, c}) != 3:
        return 0
    return 1 if (b-a) % 3 == 1 else -1


def triangles(cell, x, y):
    sw, se = cell(x, y), cell(x+1, y)
    nw, ne = cell(x, y+1), cell(x+1, y+1)
    for side, s in enumerate((face(sw, se, ne), face(sw, ne, nw))):
        if s:
            yield x, y, side, s


def exterior(x, y, w):
    if y == 0 and x in (w-1, w):
        return int(x == w)
    return 2


def raw(w, colours):
    data = dict(zip(product(range(1, 2*w), range(1, w)), colours, strict=True))
    return lambda x, y: data.get((x, y), exterior(x, y, w))


def dense(w, get):
    return {(x, y, t, s) for i in range(2*w) for j in range(w)
            for x, y, t, s in triangles(get, i, j)}


def expanded(x, y, w, d, small, old):
    if y == 0 or x in (0, 2*w) or y == w:
        return exterior(x, y, w)
    a, b = small + (x-w)//d, y//d
    return old(a, b) if 0 <= a <= 2*small and 0 <= b <= small else 2


def image(w, d, small, old_faces):
    return {(w+(x-small+1)*d-1, (y+1)*d-1, t, s)
            for x, y, t, s in old_faces}


def magnify():
    rng = Random(2705)
    runs = cells = hits = mixed = 0
    for small in (2, 3, 5):
        count = (2*small-1)*(small-1)
        boards = (product(range(3), repeat=count) if small == 2 else
                  [[rng.randrange(3) for _ in range(count)] for _ in range(32)])
        for values in boards:
            old = raw(small, values)
            faces = dense(small, old)
            assert sum(s for _, _, _, s in faces) == 1
            for d in (2, 4, 8, 16):
                w = (small+2)*d
                new = dense(w, lambda x, y: expanded(x, y, w, d, small, old))
                assert new == image(w, d, small, faces)
                assert all((x >= small) == (w+(x-small+1)*d-1 >= w)
                           for x, _, _, _ in faces)
                runs += 1
                hits += len(new)
                cells += 2*w*w
                mixed += len({(x >= w) ^ (s < 0) for x, _, _, s in new}) > 1
    print("dense dilations, cells, faces, mixed", runs, cells, hits, mixed)


def band(a, z):
    return 4*a-2+2*z


def check(k, nu, length, small, old, yes):
    """Inspect the unit cells where both coordinates can change."""
    h, c = k*length+2, (4*k+1).bit_length()
    rho = h+c
    w, d = 72 << rho, 1 << (h-nu)
    side = w//2
    left, right = 64 << rho, 80 << rho
    assert length >= 2*nu+1 and 2*small < 1 << nu
    assert w % 72 == 0 and (4*k+1) << h < side

    def get(x, y):
        if y == 0 or y == w or x in (0, 2*w):
            return exterior(x, y, w)
        row = y >> h
        if row == 0:
            return expanded(x, y, w, d, small, old)
        if not left <= x < right or row % 2 or row > 4*k:
            return 2
        a, z = (row+2)//4, int(row % 4 == 0)
        off = y % (1 << h)
        word = off >> (h-nu)
        if word not in yes[a, z]:
            return 2
        phase = (off >> (h-a*length-2)) & 3
        return (z, 1-z, 2, 2)[phase]

    before = dense(small, old)
    xs = {w-2, w-1, w} | {w+x*d-1 for x in range(-small, small+2)}
    ys = {0} | {y*d-1 for y in range(1, small+2)}
    base = {f for x, y in product(xs, ys) for f in triangles(get, x, y)}
    assert base == image(w, d, small, before)
    assert len(base) <= 1 << nu
    actual = Counter()
    boxes = Counter()

    def record(x, y, t, s):
        assert 0 <= t <= 1
        actual[(x >= w) ^ (s < 0)] += 1
        boxes[x//side, y//side] += s

    for f in base:
        record(*f)
    predicted = actual.copy()
    answer = set(actual)
    for a in range(1, k+1):
        voters = set()
        for z in (0, 1):
            if not yes[a, z]:
                continue
            voters.add(z)
            predicted[z] += len(yes[a, z]) * (2 << (a*length-nu))
            start = band(a, z) << h
            # Every possible change, including both edges of the band.
            stride = 1 << (h-a*length-2)
            for y in range(start-1, start+(1 << h), stride):
                for x in (left-1, right-1):
                    for f in triangles(get, x, y):
                        record(*f)
        if voters:
            answer = voters
    assert len(answer) == 1 and predicted == actual
    winner, = answer
    assert set(boxes) <= {(1, 0), (2, 0)} and sum(boxes.values()) == 1
    assert all(boxes.values()) and (boxes[2, 0] > 0) == winner, (k, yes, before, actual, predicted, boxes, winner)
    assert (2 << (length-2*nu)) * actual[1-winner] <= actual.total()
    return actual.total(), actual[1-winner]


def combined():
    small, nu, length = 3, 3, 7
    rng = Random(293)
    runs = faces = wrong = 0
    for k in (1, 2):
        for b in (0, 1):
            masks = [set(), {1}, {0, 7}, set(range(8))]
            for top in masks:
                old = raw(small, ([rng.randrange(3) for _ in range(10)]
                                  if top else [0 if b else 2]*10))
                yes = {(a, z): set() for a in range(1, k+1) for z in (0, 1)}
                yes[k, b] = top
                if k == 2 and top:
                    yes[1, b] = {2, 5}
                    yes[1, 1-b] = set(range(8))
                hit, loss = check(k, nu, length, small, old, yes)
                runs += 1
                faces += hit
                wrong += loss
    print("combined boards, literal faces, wrong votes", runs, faces, wrong)


if __name__ == "__main__":
    magnify()
    combined()
