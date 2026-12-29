"""Joint loss check for three slots with one hidden field element each."""
from itertools import combinations, product
from random import Random
from fields import mul
from pivots import span
from sample import irreducibles


def support(mask):
    return {i for i in range(3) if mask >> (4*i) & 15}


def tuple_value(equations, raw):
    return sum(((f & raw).bit_count() % 2) << j for j, f in enumerate(equations))


def check(equations, images, totals):
    # K = 2, R = 1 for the support checks.
    joint = span(equations)
    rank = len(joint).bit_length()-1
    raw_image = span(tuple_value(equations, 1 << j) for j in range(12))
    assert len(raw_image) == len(joint)
    sparse = {f for f in joint if 0 < len(support(f)) < 2}
    union = set().union(*(support(f) for f in sparse))
    assert len(union) <= 2*rank
    heavy = False
    previous = span(equations[:-1])
    for pair in combinations(range(3), 2):
        keep = 15 << (4*(3-sum(pair)))
        inside = {f for f in joint if not (f & keep)}
        if len(inside) > 2:
            heavy = True
            # A single proposed new mask can increase the supported dimension
            # by at most one. Projecting away the pair drops at least one.
            assert 2*len({f & keep for f in previous}) <= len(previous)
    if not heavy:
        assert len(sparse) <= (1+2*rank)**2 * 2
    totals[0] += heavy
    for basis in images:
        actual_image = span(tuple_value(equations, v) for v in basis)
        kernel = {f for f in joint if all(not ((f & v).bit_count() % 2)
                                          for v in basis)}
        assert len(actual_image)*len(kernel) == len(raw_image)
        assert (actual_image == raw_image) == (kernel == {0})
        if not heavy:
            totals[1 if kernel == {0} else (2 if kernel & sparse else 3)] += 1


def main():
    f = next(irreducibles(2))
    images = []
    for points in product(range(4), repeat=3):
        basis = [((v << 2) | mul(x, v, f)) << (4*i)
                 for i, x in enumerate(points) for v in (1, 2)]
        images.append(basis)
    rng = Random(20261229)
    cases = [[1], [17], [273], [1, 2], [3, 5, 9]]
    for size in range(1, 6):
        for _ in range(160):
            cases.append([rng.randrange(1, 1 << rng.choice((4, 8, 12)))
                          for _ in range(size)])
    totals = [0]*4
    for eqs in cases:
        check(eqs, images, totals)
    assert min(totals) > 0 and len(images) == 64
    print("mask systems, outer assignments each, heavy systems, then lossless, sparse, dense",
          len(cases), len(images), *totals)


if __name__ == "__main__":
    main()
