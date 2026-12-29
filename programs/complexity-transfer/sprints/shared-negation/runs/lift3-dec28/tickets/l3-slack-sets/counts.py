"""Finite checks of (8)-(14) and (17), using only counts and flags."""
from itertools import combinations, product
from math import comb, gcd


def vectors(total, length):
    if length == 1:
        yield (total,)
        return
    for i in range(total + 1):
        for tail in vectors(total - i, length - 1):
            yield (i,) + tail


def color(c, weights, J):
    return sum(x * y for x, y in zip(c, weights)) % J


def live_table(n, m, total, weights, J, forced=None):
    states = {(0, 0)}
    for i, (top, low, h) in enumerate(zip(n, m, weights)):
        states = {(s + v, (t + h * v) % J)
                  for s, t in states for v in range(top + 1)
                  if v >= low and v + s <= total
                  and (forced is None or forced[0] != i or v == forced[1])}
    return {t for s, t in states if s == total}


def small_table():
    # Exhaust all raw words at W=2. Mixed radix separates the whole
    # small box. The growing proof only needs nearby separation.
    n, weights, J = (2,) * 4, (1, 3, 9, 27), 81
    vectors_seen = omissions = 0
    for word in product((0, 1), repeat=sum(n)):
        m = tuple(2 - sum(word[2*i:2*i+2]) for i in range(4))
        h = 8 - 2 * (sum(word) // 2)
        by_color = {color(c, weights, J): c for c in product(range(3), repeat=4)
                    if sum(c) == h and all(x >= y for x, y in zip(c, m))}
        assert by_color and set(by_color) == live_table(n, m, h, weights, J)
        vectors_seen += len(by_color)
        for i in range(4):
            for v in range(3):
                assert live_table(n, m, h, weights, J, (i, v)) == {
                    col for col, c in by_color.items() if c[i] == v}
            for c in by_color.values():
                for e in (2*i, 2*i+1):
                    actual = 2 - m[i] - word[e] >= 2 - c[i]
                    assert actual == (not word[e] or m[i] < c[i])
                    omissions += 1
    print("table words, vectors, omissions", 256, vectors_seen, omissions)


def reassignment():
    # W=48, a=16, d=3, j=6. Compress by permutations of groups.
    # Use arbitrary distinct weights in a mixed-radix injection.
    W, a, d, j, g = 48, 16, 3, 6, 96
    n = 200
    assert W // 8 == j and W // 16 == d and g == 2 * W
    # Every pair (T,support) can be renamed so T is the first j and
    # nonzero exterior increments are among the following d-1 indices.
    T = set(range(j))
    delta = tuple((a // j + int(i < a % j)) if i in T else 0
                  for i in range(g))
    c = (100-a,) + (100,) * (g-1)  # Start at remainder a.
    cc = tuple(x + y for x, y in zip(c, delta))
    weights, J = tuple((n+1)**i for i in range(g)), (n+1)**g
    assert color(cc, weights, J) == (color(c, weights, J)
                                     + color(delta, weights, J)) % J
    passed = dropped = mismatches = 0
    for slack in range(d):
        for start in vectors(slack, j + d - 1):
            xi = start + (0,) * (g-len(start))
            m = tuple(x - y for x, y in zip(c, xi))
            weight = n*g - sum(m)
            assert weight % W == a + slack
            assert sum(cc) == n*g - weight//W * W
            assert all(lo <= v <= n-n//32 for lo, v in zip(m, cc))
            true = {i for i in range(g) if m[i] < cc[i]}
            bad = any(v and i not in T for i, v in enumerate(xi))
            assert bad == (true != T)
            if bad:
                dropped += 1
                continue
            passed += 1
            mismatches = max(mismatches, sum(xi[i] == 0 for i in T))
            assert all(cc[i]-m[i] >= 2 for i in T)
            assert all(cc[i] == m[i] for i in set(range(g))-T)
            assert W/3 <= sum(cc)-sum(m) <= 3*W/5
    # A single omitted assigned increment can spoil truthfulness.
    altered = list(delta)
    altered[0] += altered[1]
    altered[1] = 0
    assert sum(altered) == a and {i for i, v in enumerate(altered) if v} != T
    print("canonical cases kept, discarded, max simultaneous tight guesses",
          passed, dropped, mismatches)


def menus():
    checked = 0
    for u in range(2, 6):
        g = 2*u
        for b in range(1, u+1):
            B = sum(comb(g, i) for i in range(b))
            for slack in range(u):
                a, h = slack//b*b, min(u-1, slack//b*b+b-1)
                for sigma in vectors(slack, g):
                    S = {i for i, v in enumerate(sigma) if v}
                    survive, added = set(), set()
                    for t in range(u):
                        for trial in combinations(range(g), t):
                            T = frozenset(trial)
                            if (S <= T and
                                sum(max(v, int(i in T))
                                    for i, v in enumerate(sigma)) <= h):
                                survive.add(T)
                            if T <= S and sum(sigma[i] for i in T) >= a:
                                added.add(T)
                    assert S in survive and S in added
                    assert len(survive) == sum(comb(g-len(S), i)
                                               for i in range(h-slack+1))
                    assert max(len(survive), len(added)) <= B
                    checked += 1
        # Check the count of d-step outcomes used in (9).
        for d in range(1, u//2+1):
            for s in range(u-d):
                assert comb(g-s, d) >= comb(g-u+1+d, d)
                assert comb(u-1-s, d) * 2**d <= comb(g-s, d)
    print("menu profiles", checked)


def scan(P, u):
    b = u//16
    location = blocks = singles = 0
    candidates = list(range(u, 2*u+1))
    for w in candidates:
        for v in candidates:
            D = gcd(w, v)
            assert D**2 <= sum(i*i for i in range(1, D+1) if D%i == 0)
    while location <= P:
        W = next((w for w in candidates if w <= 3*(location % w)
                  and 2*(location % w) <= w), None)
        blocks += 1
        if W is None:
            singles += 1
            location += 1
            continue
        a, j = location % W, W//8
        assert min(b, P+1-location) <= j and a//j >= 2
        assert 5*(a+b-1) <= 3*W and a+b-1 < W
        location += b
    print("scan P, u, blocks, exceptions", P, u, blocks, singles)


def padding():
    checks = 0
    for p in (16, 32, 64, 128):
        for length in range(1, p+1):
            for start in (p, 2*p-length):
                for weight in range(p+1):
                    ones = start - length * (weight // length)
                    assert 0 <= ones <= 2*p and start <= weight+ones < start+length
                    checks += 1
    print("padding checks", checks)


if __name__ == "__main__":
    small_table()
    reassignment()
    menus()
    for width in (32, 48, 128, 256):
        scan(1 << 18, width)
    padding()
