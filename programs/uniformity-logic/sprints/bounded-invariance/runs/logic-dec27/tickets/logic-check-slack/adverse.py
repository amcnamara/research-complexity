"""Independent finite checks for the degree-three square-root allowance."""
from itertools import combinations, permutations, product
from math import isqrt


def ranks(left, right):
    if not left or not right:
        return set()
    lnext, rnext = dict(zip(left, left[1:])), dict(zip(right, right[1:]))
    seen = {(left[0], right[0])}
    while True:
        larger = seen | {(lnext[a], rnext[b]) for a, b in seen if a in lnext and b in rnext}
        if larger == seen:
            return seen
        seen = larger


def evaluate(word):
    # Read the two classes in their auxiliary order. Test list operations,
    # without calling an integer square root or using a computed threshold.
    u = [i for i, t in enumerate(word) if t]
    v = [i for i, t in enumerate(word) if not t]
    if not u or not v:
        return False
    pairs = ranks(u, v)
    covered = {x for a, b in pairs for x in (a, b)}
    rest = [i for i in range(len(word)) if i not in covered]
    if not rest:
        return bool(word[0])
    two = dict(zip(rest, rest[2:]))
    chosen = {rest[0]}
    while True:
        new = chosen | {two[i] for i in chosen if i in two}
        if chosen == new:
            break
        chosen = new
    square = list(product(sorted(chosen), repeat=2))
    return bool(word[0]) and any(a == square[-1] for a, _ in ranks(square, list(range(len(word)))))


def ordered_tests():
    words = polarities = mistaken = 0
    for n in range(15):
        by_count = [set() for _ in range(n+1)]
        for word in product((False, True), repeat=n):
            by_count[sum(word)].add(evaluate(word))
            words += 1
        for b, seen in enumerate(by_count):
            v = n-b
            expected = min(b, v) >= max(1, (n+1)//2-isqrt(n))
            assert (len(seen) == 2) == expected
            assert expected or seen == {False}
            mistaken += (min(b, v) > 0 and (b-v)**2 <= 4*n) != expected
            polarities += 1
    assert mistaken and (1-6)**2 <= 4*7 and not evaluate([True]+[False]*6)
    print("class words", words, "splits", polarities, "wrong raw-square tests", mistaken)


def lengths(marks):
    # Shortest full interval and longest run without an interior cut.
    n = len(marks)
    at = [i for i, present in enumerate(marks) if present]
    boundaries = [0]+at+[n]
    return (min((j-i for i, j in zip(at, at[1:])), default=n+1),
            max(j-i for i, j in zip(boundaries, boundaries[1:])))


def marks():
    # Project onto just the mark bits. A complete interval requires a
    # zero on each transverse line. A run cannot use the same place twice.
    # These necessary inequalities let extra patterns survive.
    windows = diagonal = single_line = candidates = 0
    for small, side in [(2, 4), (2, 6), (3, 6)]:
        n = small+side
        summaries = {m: lengths(m) for m in product((0, 1), repeat=n)}
        offsets = list(product(range(small), repeat=2))
        for (x, (dx, rx)), (y, (dy, ry)) in product(summaries.items(), repeat=2):
            if dx < ry or dy < rx:
                continue
            if (dx < small and dy <= n) or (dy < small and dx <= n):
                continue  # two pairs enclosing a short rectangle
            candidates += 1
            for (a, b), (c, d) in combinations(offsets, 2):
                u, v = x[a:a+side], y[b:b+side]
                if u != x[c:c+side] or v != y[d:d+side]:
                    continue
                assert not (a != c and any(u)) and not (b != d and any(v))
                assert sum(u)+sum(v) <= 1
                for seq in (u, v):
                    assert any(not any(seq[i:i+side//2]) for i in range(side//2+1))
                windows += 1
                diagonal += a != c and b != d
                single_line += sum(u)+sum(v) == 1
    assert diagonal > 0 and single_line > 0
    print("mark patterns", candidates, "shifted pairs", windows,
          "diagonal", diagonal, "one marked line", single_line)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def completions(n, p):
    # All bijections completing the active restriction, including
    # completions different from shortcutting through inactive points.
    missing = sorted(set(range(n))-set(p[:n]))
    for order in permutations(missing):
        it = iter(order)
        q = tuple(y if y < n else next(it) for y in p[:n])
        yield p, inverse(p), q, inverse(q)


def walks():
    n = 3
    cases = probes = hits = shared = 0
    # Directions 0 and 2 are positive, 1 and 3 their respective inverses.
    words = [(0, 2), (2, 0), (1, 2, 3), (3, 1, 0), (3, 2, 0, 1)]
    for holes in (1, 2):
        choices = [pair for p in permutations(range(n+holes)) for pair in completions(n, p)]
        for first, second in product(choices, repeat=2):
            orig = first[:2]+second[:2]
            comp = first[2:]+second[2:]
            exits = {p[x] for p in orig for x in range(n) if p[x] >= n}
            charges = {}
            lost = set()
            for x in range(n):
                for i, word in enumerate(words):
                    a = b = x
                    departure = None
                    for j, d in enumerate(word):
                        a, b = orig[d][a], comp[d][b]
                        if departure is None:
                            if a >= n:
                                departure = (i, j, a)
                            else:
                                assert a == b
                    if a != b:
                        assert departure is not None and departure[-1] in exits
                        assert charges.setdefault(departure, x) == x
                        lost.add(x)
                        hits += 1
                    probes += 1
            assert len(charges) <= sum(map(len, words))*len(exits)
            shared += len(lost) > len(exits)
            cases += 1
    assert shared > 0
    print("pairs of completions", cases, "probes", probes, "different endpoints", hits,
          "more affected roots than exits", shared)


if __name__ == "__main__":
    ordered_tests()
    marks()
    walks()
