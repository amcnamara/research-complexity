"""Small exact tests of the predicate compression and subset estimates."""
from itertools import product
from math import comb


def basis():
    D = 4
    values = range(1 << D)
    masks = []
    for x in values:
        table = sum(((x & y).bit_count() % 2) << y for y in values)
        masks.extend((table, ((1 << len(values))-1) ^ table))
    span = {0}
    selected = []
    cases = 0
    for f, g, truth in product(masks, masks, range(16)):
        table = 0
        for x in values:
            i = ((f >> x) & 1)*2 + ((g >> x) & 1)
            table |= ((truth >> i) & 1) << x
        if table not in span:
            selected.append(table)
            span.update([s ^ table for s in span])
        assert table in span
        cases += 1
    assert len(selected) == 1+D+comb(D, 2)
    return cases, len(selected)


def bounds():
    cases = 0
    for N in range(1, 35):
        for b in range(N+1):
            for J in range(N+1):
                total = comb(N, J)
                ways = [comb(b, i)*comb(N-b, J-i) for i in range(J+1)]
                assert sum(ways) == total
                moment = sum((1 << i)*v for i, v in enumerate(ways))
                assert moment <= total*(1 << b)
                assert moment*N**J <= total*(N+b)**J
                for i in range(J+1):
                    event = comb(b, i)*comb(N-i, J-i)
                    assert event == sum(v*comb(j, i) for j, v in enumerate(ways))
                    assert event*N**i <= total*comb(J, i)*b**i
                cases += 1
    return cases


if __name__ == '__main__':
    print("affine predicate descriptions, rank", basis())
    print("population, test and sample sizes", bounds())
