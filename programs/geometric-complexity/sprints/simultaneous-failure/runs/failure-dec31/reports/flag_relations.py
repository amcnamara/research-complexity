"""Finite checks of the selector graph rank obstruction. Integer arithmetic."""
from itertools import product, combinations
from math import comb, prod
from random import Random


def rank(rows):
    basis = {}
    for row in rows:
        current = list(row)
        for i in sorted(basis):
            pivot = basis[i]
            if current[i]:
                current = [pivot[i] * a - current[i] * b
                           for a, b in zip(current, pivot)]
        if any(current):
            i = next(i for i, a in enumerate(current) if a)
            basis[i] = current
    return len(basis)


def det(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * x * det([v[:j] + v[j+1:] for v in a[1:]])
               for j, x in enumerate(a[0]))


def chart_check():
    count = 0
    for s in (1, 2, 3):
        p = 3
        t = s + 1
        # s chosen controls followed by one control specified in advance.
        for vals in product(range(2), repeat=p*t):
            v = [[(i+1)**j for j in range(s)] for i in range(t)]
            den = det(v[:s])
            assert den != 0
            for h in range(p):
                x = vals[h*t:h*t+t]
                y = [-sum(x[i]*v[i][j] for i in range(t)) for j in range(s)]
                u = [-y[j]-x[s]*v[s][j] for j in range(s)]
                nums = [det(v[:i]+[u]+v[i+1:s]) for i in range(s)]
                assert nums == [den*b for b in x[:s]]
                for z in product(range(2), repeat=s):
                    score = prod(a if b else den-a for a,b in zip(nums,z))
                    assert score == (den**s if z == x[:s] else 0)
            count += 1
    return count


def obstruction():
    count = 0
    rng = Random(84534)
    for r in range(1, 5):
        # In each block the last r entries stand for the actual r graph forms.
        vectors = [tuple(i**k for k in range(2*r)) for i in range(1, 2*r+1)]
        assert rank(vectors) == 2*r
        for group in combinations(vectors, r):
            assert rank([v[:r] for v in group]) == r
            count += 1
        for t in range(1, 5):
            rows = []
            for i in range(t):
                for v in vectors:
                    left = (0,)*(i*r)
                    right = (0,)*((t-i-1)*r)
                    rows.append(left+v[:r]+right+left+v[r:]+right)
            for _ in range(40):
                rng.shuffle(rows)
                blocks = []
                start = 0
                while start < len(rows):
                    width = rng.randint(1, r)
                    blocks.append(rows[start:start+width])
                    start += width
                seen, loss = [], 0
                for block in blocks:
                    bar = [v[:t*r] for v in block]
                    assert rank(bar) == len(block)
                    loss += rank(seen) + len(bar) - rank(seen+bar)
                    seen += bar
                assert rank(rows) == 2*t*r and loss == t*r
                count += 1
    return count


def constants():
    tested = 0
    for p in (128, 512, 2048, 8192):
        for s in (1, 2, 4, 8, 16, 32):
            t, r, nslots = p, p-1, p**3
            bits = (1 + nslots + p + t + r).bit_length()
            if 8*bits > p:
                continue
            q = p*s//(32*bits)
            cap = comb(t, s)*comb(r, s)*comb(q+p*s*s, q)*(nslots+1)**q
            assert cap**2 <= 2**(p*s)
            tested += 1
    return tested


if __name__ == '__main__':
    print('Binary masks', chart_check(), 'minors and partitions', obstruction(),
          'counting bounds', constants())
