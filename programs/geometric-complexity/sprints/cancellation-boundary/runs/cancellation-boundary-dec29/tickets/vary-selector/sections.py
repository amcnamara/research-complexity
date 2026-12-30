"""Exact checks of the section argument. No search for faces or lifts."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
from random import Random
from runpy import run_path

from windows import cor, delta, dot, minus


PATHS = run_path(str(Path(__file__).resolve().parent.parent / "face-transfer" / "paths.py"))


def words(length, radius):
    return [sum(1 << i for i in chosen)
            for j in range(radius+1) for chosen in combinations(range(length), j)]


def bits(code, width):
    return tuple((code >> i) & 1 for i in range(width))


def ball(length, threshold):
    for r in range(1, length+1):
        offsets = words(length, r)
        if len(offsets) >= threshold:
            return r, offsets
    raise AssertionError("ball too small")


def nearby(rng, length, k, arbitrary):
    # All columns are light for the sections below. One family fixes
    # duplicate bits. A second table just meets the density in this slice.
    q = 1 << k
    size = 1 << length
    r, offsets = ball(length, 2*q)
    center = rng.randrange(size)
    rows = [x ^ center for x in rng.sample(offsets, 2*q)]
    masks = defaultdict(list)
    for c in range(size):
        active = (rng.sample(rows, 2) if arbitrary else
                  [x for x in rows if (x ^ c) % q == 0])
        for pair in combinations(sorted(active), 2):
            masks[pair].append(c)
    ij = max(masks, key=lambda pair: len(masks[pair]))
    common = set(masks[ij])
    assert len(common) * 4*q*q >= size
    assert (ij[0] ^ ij[1]).bit_count() <= 2*r
    t, shifts = ball(length, 40*q*q)
    for c0 in range(size):
        hits = [v ^ c0 for v in shifts if (v ^ c0) in common]
        if len(hits) >= 10:
            js = rng.sample(hits, 10)
            assert all((j ^ l).bit_count() <= 2*t for j,l in combinations(js, 2))
            return [[bits(x, length)+bits(c, length) for c in js] for x in ij], r, t
    raise AssertionError("no center")


def cross(u, v):
    a,b,c = u
    x,y,z = v
    return b*z-c*y, c*x-a*z, a*y-b*x


def minor(vectors):
    for triple in combinations(range(len(vectors)), 3):
        columns = [vectors[i] for i in triple]
        a = b = None
        for row in zip(*columns):
            if a is None and any(row):
                a = row
            elif a is not None and b is None and any(cross(a, row)):
                b = row
            elif b is not None and dot(row, cross(a,b)):
                return triple, tuple(zip(a, b, row))
    return None


def test_probe(images, ambient, grid):
    triple, (u,v,w) = minor(images)
    det = dot(u, cross(v,w))
    assert det
    sign = 1 if det > 0 else -1
    # Correct by a third direction in the ambient hyperplane.
    def score(z):
        return sum(t*(2*grid+1)**j for j,t in z.items() if t)
    h1, h2, h3 = (score(ambient[i]) for i in triple)
    assert h1 and h2 and h3
    first, second, last = (ambient[i] for i in triple)
    for v0,h0 in ((first,h1),(second,h2)):
        corrected = {i:h3*v0.get(i,0)-h0*last.get(i,0) for i in v0.keys() | last.keys()}
        assert score(corrected) == 0
    for j in range(9):
        price = tuple(sign*(6*j*x-3*y) for x,y in zip(cross(v,w), cross(w,u)))
        assert max(map(abs,price)) <= 48*8+24
        assert dot(price,w) == 0
        def corrected_price(z,h):
            value = grid*dot(price,tuple(h3*x-h*y for x,y in zip(z,w)))
            assert value % h3 == 0
            return value // h3
        a, b = corrected_price(u,h1), corrected_price(v,h2)
        assert max(a*i+b*i*i for i in range(9)) == 3*grid*abs(det)*j*j


def examples():
    rng = Random(275)
    total = largest = 0
    for k in range(4):
        length = 6+2*k
        n = 2*length
        f0 = PATHS["face"](n)
        for _ in range(3):
            f = PATHS["face"](n, rng.sample(range(f0["s"]), 3*f0["m"]))
            coords = {z:i for i,z in enumerate(f["projection"])}
            for arbitrary in (False, True):
                table, r, t = nearby(rng, length, k, arbitrary)
                # Actual sparse mixed configurations for all twenty cells.
                ones = [[PATHS["extend"](f,x) for x in row] for row in table]
                for row in ones:
                    assert all(sum(f["normal"].get(z,0) for z in cell) == f["s"]
                               for cell in row)
                if arbitrary:
                    labels = rng.sample(range(1 << (n-k)), 20)
                    output = [[cor(bits(labels[10*i+j], n-k)) for j in range(10)]
                              for i in (0,1)]
                else:
                    output = [[cor(x[:length]+x[length+k:]) for x in row] for row in table]
                def diffs(arr):
                    return [delta(arr[0][j],arr[1][j],arr[0][0],arr[1][0]) for j in range(1,10)]
                terminal = diffs(output)
                planes = []
                for j, vector in enumerate(diffs([[cor(x) for x in row] for row in table]),1):
                    z = Counter(ones[0][j])
                    z.subtract(ones[1][j])
                    z.subtract(ones[0][0])
                    z.update(ones[1][0])
                    plane = {coords[a]:v for a,v in z.items() if v}
                    assert all(f["projection"][i][0] == "z" for i in plane)
                    assert plane == {i:v for i,v in enumerate(vector) if v}
                    assert len(plane) <= 4*r*t
                    largest = max(largest,len(plane))
                    planes.append(plane)
                test_probe(terminal,planes,1)
                # Half-integral coordinates with repeated cubic monomials and XOR.
                def extended(x):
                    return tuple(2*z for z in cor(x))+tuple(
                        x[i]*x[(i+1)%n]*x[(i+length)%n]+(x[i]^x[(i+length)%n])
                        for i in range(n) for _ in range(3))
                more = diffs([[extended(x) for x in row] for row in table])
                assert all(max(map(abs,v)) <= 4 for v in more)
                test_probe(terminal,[{i:c for i,c in enumerate(v) if c} for v in more],2)
                total += 1
    print(total, "mixed rectangles and half-grid extensions, largest path support",largest)


def spectrum():
    count = 0
    for values in product(range(3),repeat=8):
        cs = [sum(x*(-1)**((i & mask).bit_count()) for i,x in enumerate(values))
              for mask in range(8)]
        degree = max((i.bit_count() for i,c in enumerate(cs) if c),default=0)
        assert all(c*2**degree % 8 == 0 for c in cs)
        assert sum(c*c for c in cs) == 8*sum(x*x for x in values)
        count += 1
    # Two rows and four columns can be the full three-dimensional cube.
    rows = [[cor((i,)+bits(j,2)) for j in range(4)] for i in (0,1)]
    ds = [minus(*pair) for pair in zip(*rows)]
    assert minor([minus(z,ds[0]) for z in ds[1:]]) is None
    print(count, "grid functions and an eight-word rank failure")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    spectrum()
    examples()
