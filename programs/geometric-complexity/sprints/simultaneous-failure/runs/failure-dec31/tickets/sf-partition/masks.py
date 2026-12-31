"""Check the simultaneous mean-translate implication on integer point sets."""
from itertools import combinations, product


def minor(rows):
    (a, b, c), (d, e, f), (g, h, i) = rows
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def diff(a, b):
    return tuple(x-y for x, y in zip(a, b, strict=True))


def orientation(four):
    return minor([diff(x, four[0]) for x in four[1:]])


def full(four):
    rows = [diff(x, four[0]) for x in four[1:]]
    return any(minor([v[:i]+v[i+1:] for v in rows]) for i in range(4))


def verify():
    # D=3. The exact high-scale points are used only for containment checks.
    patterns = list(product((0, 1), repeat=4))
    vertices = [(x, y, x*y) for x, y in product((0, 1), repeat=2)]
    images = [tuple(v[j]+7**(j+1)*v[3] for j in range(3)) for v in patterns]
    scale = 10**9
    anchors = probes = 0
    for ids in combinations(range(len(patterns)), 4):
        if not full([patterns[i] for i in ids]):
            continue
        assert orientation([images[i] for i in ids])
        negative = [tuple(scale*images[i][j] + ((2*i+3*j) % 5)-2 for j in range(3))
                    for i in ids]
        # Scale all coordinates by four to avoid dividing at the mean.
        positive = [tuple(4*(v[j]+vertices[i % 4][j]) for j in range(3))
                    for v, i in zip(negative, ids, strict=True)]
        det = orientation(positive)
        assert det
        mean = tuple(map(sum, zip(*negative, strict=True)))
        for c in vertices:
            point = tuple(mean[j]+4*c[j] for j in range(3))
            numerators = [orientation(positive[:j]+[point]+positive[j+1:]) for j in range(4)]
            assert sum(numerators) == det and all(a*det > 0 for a in numerators)
            # Test epsilon=1/16 and tau=1/64 at the extrapolated point.
            total = tuple(map(sum, zip(*positive, strict=True)))
            far = tuple(4*64*point[i]-63*total[i] for i in range(3))
            # far/4 has the same origin as the scaled positive coordinates.
            expanded = [tuple(4*x for x in v) for v in positive]
            weights = [orientation(expanded[:j]+[far]+expanded[j+1:]) for j in range(4)]
            assert sum(weights) == 64*det and all(a*det > 0 for a in weights)
            for num, w in zip(numerators, weights, strict=True):
                assert 4096*num == 1008*det+w
                assert 15*abs(det) <= 64*abs(num) <= 17*abs(det)
            probes += 1
        anchors += 1
    large = 0
    for five in combinations(patterns, 5):
        assert any(map(full, combinations(five, 4)))
        large += 1
    print("Independent quadruples, translated words, five-element sets", anchors, probes, large)


if __name__ == "__main__":
    verify()
