"""Exact finite checks of the section obstruction. Only fixed toy examples."""
from fractions import Fraction as F
from itertools import combinations, product

def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))

def corr(x):
    return x + tuple(a*b for a, b in combinations(x, 2))

def slice_value(points, h):
    # A section of a polygon meets its edges or vertices.
    scores = [v for t, v in points if t == h]
    scores.extend(a + (b-a)*F(h-s, t-s)
                  for (s, a), (t, b) in combinations(points, 2) if s < h < t)
    return max(scores)

def chords(old, M):
    W = max(y for y, _ in old)
    assert min(y for y, _ in old) == 0
    m = len(old[0][1])
    assert all(sum(map(abs, tail)) <= M for _, tail in old)
    J = 2**(m-1)
    L = 4*J
    D = 16*(1+M+W)
    lengths = [D * 2**i for i in range(m-1)]
    total = sum(lengths)
    cuts = sorted({D*i + t for i in range(J) for t in (0, W//2, W)}
                  | {D*i + D//2 for i in range(J-1)})
    seen, chords_seen, passing = {}, 0, 0
    for signs in product((-1, 1), repeat=m-1):
        price = tuple(F(-2+i, 4) for i in signs)+(F(-1, 2),)
        A = sum(a for i, a in zip(signs, lengths) if i > 0)
        additions = []
        for bits in product((0, 1), repeat=m-1):
            seg = tuple(x*a for x, a in zip(bits, lengths))
            tail = tuple(4*L*v for v in seg) + (-4*L*sum(seg),)
            score = dot(price, tail)
            assert score == L * dot(signs, seg)
            additions.append((sum(seg), score))
        assert max(additions, key=lambda p:p[1]) == (A, L*A)
        # Keep the upper point at each repeated old height.
        levels = {y:max(dot(price, tail) for h, tail in old if h == y)
                  for y, _ in old}
        points = sorted((y+u, f+v) for y, f in levels.items() for u, v in additions)
        vals = {h:slice_value(points, h) for h in cuts}
        for h, f in vals.items():
            assert abs(f-L*(A-abs(h-A))) <= L*W+M
        for s, t in combinations(cuts, 2):
            chords_seen += 1
            delta = vals[t]-vals[s]
            if t <= A:
                assert delta >= L*(t-s)
            if A+W <= s:
                assert -delta >= L*(t-s)
            if abs(delta) <= t-s:
                assert abs(s+t-2*A) < D
                assert seen.setdefault((s,t), A) == A
                passing += 1
    assert len(set(seen.values())) == J
    print('patterns, heights, chords tested, passing:', J, len(cuts), chords_seen, passing)

def sharp(d):
    words = [corr(x) for x in product(range(2), repeat=d)]
    m = len(words[0])
    old = [(0, (0,)*m)] + [(1, word) for word in words]
    chords(old, m)
    # A common boundary optimum at the two heights implies slope h_B.
    # Test both endpoint choices on all zero evaluations of a generator.
    L = 4 * 2**(m-1)
    choices = ties = count = 0
    for w in product((-1,0,1), repeat=m):
        c = max(dot(w, word) for word in words)
        assert max(dot(w, tail)-c*y for y, tail in old) == 0
        values = [4*L*(v-w[-1])-c for v in w[:-1]]
        cap = sum(max(0,v)*2**i for i,v in enumerate(values))
        opts = [(0,1) if v == 0 else (int(v>0),) for v in values]
        for bits in product(*opts):
            assert sum(v*z*2**i for i,(v,z) in enumerate(zip(values,bits))) == cap
            choices += 1
        count += 1
        ties += int(0 in values)
    print('boundary prices, ties on segments, endpoint choices:',count,ties,choices)

if __name__ == '__main__':
    sharp(2)
    sharp(3)
    chords([(0, (1,-2,0)), (1, (-3,0,-1)), (2, (0,1,1)),
            (3, (1,-1,2)), (4, (-1,0,1))], 4)
