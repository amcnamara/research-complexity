"""Fixed small face incidences for the scalar outer-weight test."""
from itertools import combinations, product


def dot(x, y):
    assert len(x) == len(y)
    return sum(a*b for a, b in zip(x, y))


def marks():
    for t in (4, 5):
        q = t*(t+1)//2
        v = tuple((i*i % 13)-6 for i in range(q))
        e = list(v[:t]) + [-a for a in v[t:]]
        for (i, j), price in zip(combinations(range(t), 2), v[t:]):
            e[i] += price
            e[j] += price
        for x in product(range(2), repeat=t):
            raw = x + tuple(a*b for a,b in combinations(x, 2))
            flips = tuple(1-a for a in x)
            actual = flips + tuple(a*b for a,b in combinations(flips, 2))
            assert dot(e, [1-z for z in raw]) == dot(v, actual)


def test():
    policies = [[(1, 1, 1)], [(1,0,0),(0,1,0),(0,0,1)],
                [(1,1,0),(1,0,1),(0,1,1)], [(0,4,1),(3,1,0),(0,1,5),(1,3,2)]]
    points = [x+tuple(a*b for a,b in combinations(x,2)) for x in product(range(2), repeat=3)]
    total = 0
    for weights in policies:
        for i in range(3):
            base = [1,2,4]
            base[i] = 100
            best = max(dot(base,w) for w in weights)
            chosen, = [w for w in weights if dot(base,w) == best]
            assert chosen[i] > 0
            for x,y,z in product(range(-2,3), repeat=3):
                values, correction = [], 0
                scales = [1,2,-3]
                scales[i] = 1
                for j in range(3):
                    offset = 1000*base[j]
                    if j == i:
                        score = (offset, x,y,0,0,z)
                        assert max(dot(score,p) for p in points if p[0] == 0) < offset
                    else:
                        # All block shifts are proportional with rational ratios.
                        score = tuple(offset + 6*scales[j]*a for a in (0,x,y,0,0,z))
                        correction += chosen[j]*6*scales[j]*(x+y+z)
                    values.append(max(dot(score,p) for p in points))
                # At i use scale six on the whole score as well.
                values[i] *= 6
                assert max(dot(w, values) for w in weights) == (
                    6000*best+correction+6*chosen[i]*max(0,x,y,x+y+z))
                total += 1
    print("outer weight probes", total)


if __name__ == "__main__":
    marks()
    test()
