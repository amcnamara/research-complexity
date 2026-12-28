"""Finite checks of the one-bit inequality and the two chain estimates."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def star():
    # Each entry of a decoder is a question-indexed mask. Constant responses
    # are included because the two masks vary independently.
    trials = 0
    observed = {}
    for n in range(2, 7):
        full = (1 << n) - 1
        minimum = [n*n+1] * (n+1)
        for c, d0, d1 in product(range(1 << n), repeat=3):
            k = c.bit_count()
            a = (((full ^ c) & d0) | (c & d1)).bit_count()
            b = (n-k)*d0.bit_count() + k*d1.bit_count()
            minimum[a] = min(minimum[a], b)
            # lambda*a/n - b/n^2 <= lambda-1/2 iff
            # 2*sqrt(2)*n*(n-a) <= 3*n^2 - 4*a*n + 2*b.
            rhs = 3*n*n - 4*a*n + 2*b
            assert rhs >= 0 and rhs*rhs >= 8*n*n*(n-a)**2
            trials += 1
        observed[n] = minimum
    print("arbitrary deterministic stars", trials)
    print("mixture errors", (1-F(37, 64))*(1-F(1, 4)),
          F(37, 128) + F(27, 64)*F(1, 4)**2)

    # Remove acceptances on the class not containing the question. They
    # never help on the diagonal. Optimize over convex combinations of
    # symmetrized tests by checking vertices and crossings of equal errors.
    results = {}
    for n in range(2, 65):
        minimum = [n*n+1] * (n+1)
        for k in range(n+1):
            for a in range(k+1):
                for b in range(n-k+1):
                    minimum[a+b] = min(minimum[a+b], k*a + (n-k)*b)
        if n in observed:
            assert minimum == observed[n]
        points = [(F(n-a, n), F(cost-a, n*(n-1))) for a, cost in enumerate(minimum)]
        best = min(max(x, y) for x, y in points)
        for (x, y), (u, v) in product(points, repeat=2):
            if x > y and u < v:
                r = (v-u) / (x-y+v-u)
                val = r*x + (1-r)*u
                assert val == r*y + (1-r)*v
                best = min(best, val)
        results[n] = best
        assert best >= results.get(n-1, 0)
        assert 14*best-3 < 0 or (14*best-3)**2 < 2
        # (3-sqrt(2))*best >= 1/2-1/n.
        rhs = 3*best - F(1, 2) + F(1, n)
        assert rhs >= 0 and rhs*rhs >= 2*best**2
    print("finite minimax", [(n, str(results[n])) for n in (2, 3, 4, 8, 16, 32, 64)])


def trees():
    def score(depth, w, predict):
        total = 0
        for j in range(depth):
            node = (1 << j) - 1 + (w >> (depth-j))
            bit = (w >> (depth-j-1)) & 1
            total += 1 if predict(node) == bit else -1
        return total

    paths = range(8)
    all_scores = [[score(3, w, lambda k: (table >> k) & 1) for w in paths]
                  for table in range(128)]
    for scores in all_scores:
        assert sum(scores) == 0 and sum(x*x for x in scores) == 24
    best = max(sum(map(max, a, b)) for a, b in product(all_scores, repeat=2))
    assert best**2 <= 3*8**2
    for w in range(512):
        for k in range(9):
            ask = ((w >> (9-k)) << (9-k)) | (1 << (8-k))
            assert (w >= ask) == ((w >> (8-k)) & 1)
    print("trees", 128**2, "ordered pairs at depth 3, best score", F(best, 8),
          "threshold questions", 9*512)


def bits(v):
    while v:
        i = v & -v
        yield i
        v ^= i


def profiles():
    # All nonempty families of distinct profiles on four questions.
    columns = [sum(1 << row for row in range(16) if (row >> j) & 1)
               for j in range(4)]
    depth, star_size = [0]*65536, [0]*65536
    arc_count = 0
    controls = [0]*5
    for family in range(1, 65536):
        size = family.bit_count()
        splits = [(family & col, family & ~col) for col in columns]
        d = max([0] + [1+min(depth[a], depth[b]) for a, b in splits if a and b])
        depth[family] = d
        controls[d] += 1
        # A star after column flips has, for each row, a column isolating it.
        isolated = 0
        for pair in splits:
            for part in pair:
                if part.bit_count() == 1:
                    isolated |= part
        # Only for a pair could one column isolate two different rows.
        # They need distinct columns, so require two separating questions.
        enough = size != 2 or sum(bool(a and b) for a, b in splits) >= 2
        star_size[family] = m = (size if isolated == family and enough else
                                 max(star_size[family ^ i] for i in bits(family)))
        assert size <= (2*m)**d
        if d == 0:
            assert size == 1
            continue
        exceptional = [min(pair, key=lambda a: (depth[a], a.bit_count())) for pair in splits]
        assert all(depth[a] < d for a in exceptional)
        bound = max(a.bit_count() for a in exceptional)
        assert 1 <= bound <= (2*m)**(d-1)
        arcs = {v: next((a ^ v for a in exceptional if a & v), None)
                for v in bits(family)}
        vertices = sum(v for v, out in arcs.items() if out is not None)
        assert (family ^ vertices).bit_count() <= 1
        neighbors = {v: arcs[v] for v in bits(vertices)}
        for v in neighbors:
            for u in bits(arcs[v]):
                neighbors[u] |= v
                arc_count += 1
        chosen = 0
        while vertices:
            v = min(bits(vertices), key=lambda i: (neighbors[i] & vertices).bit_count())
            removed = (neighbors[v] | v) & vertices
            assert removed.bit_count() <= 2*bound - 1
            vertices ^= removed
            chosen |= v
        assert chosen.bit_count() == star_size[chosen] <= m
        assert size <= 1 + (2*bound-1)*m
    print("families by depth", controls, "arcs", arc_count)


def reports():
    # For one supplier class two possible answer strings are allowed. The
    # observer may choose the better after seeing every table bit.
    menus = 0
    best = []
    for n in range(1, 9):
        rows = range(1 << n)
        scores = [[n - 2*(i ^ j).bit_count() for j in rows] for i in rows]
        value = max(sum(map(max, a, b)) for a, b in combinations_with_replacement(scores, 2))
        menus += (1 << n)*((1 << n)+1)//2
        assert value**2 <= n*(1 << (2*n))  # even the second moment bound suffices
        best.append(str(F(value, 1 << n)))
    print("reader menus", menus, "best scores", best)


if __name__ == "__main__":
    star()
    trees()
    profiles()
    reports()
