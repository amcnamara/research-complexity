"""Checks of the time ledger and bin identity on supplied event times only."""

from itertools import product


def parameters(r, a):
    # log2 of a power of two divided by r+1, rounded down.
    z = a-r.bit_length()
    b = max(2, 2-z)
    q = 1 << (b+z-2)
    assert 4*q*(r+1) <= 1 << (a+b) < 8*q*(r+1)
    return b, q


def timing():
    cases = 0
    for j, g, d in product(range(23), (3, 6, 8, 12, 16, 24), (4, 8, 16, 32, 64)):
        # Model the two heads of the prelude, including the empty word.
        elapsed = head = depth = rem = 0

        def tick():
            nonlocal elapsed, depth, rem
            elapsed += 1
            rem += 1
            if rem == d-1:
                rem = 0
                depth += 1

        while True:
            for _ in range(g-1):
                tick()
            if head == j:
                break
            head += 1
        while head:
            head -= 1
            tick()
        tick()  # restore the flagged origin and finish on this tick
        p = g*(j+1)
        assert head == 0 and elapsed == p and (depth, rem) == divmod(p, d-1)
        for t in range(depth+5):
            assert elapsed == max(p+t, d*t)
            cases += 1
            if depth:
                depth -= 1
                elapsed += 1
            else:
                elapsed += d-rem
                rem = 0
    return cases


def differences():
    total = 0
    for r, a in product(range(50), range(13)):
        b, q = parameters(r, a)
        d = 1 << b
        n = 2*r+a+b
        for j in range(n//2+1):
            budget = 1 << (n-2*j)
            cuts = [budget//d, budget-3*q*(j+1), budget-8*q*(j+1), 1 << a]
            for t in {0, 1} | {v+off for v in cuts for off in (-1, 0, 1) if v+off >= 0}:
                left = max(3*q*(j+1)+t, d*t) <= budget
                right = max(8*q*(j+1)+t, d*t) <= budget
                assert left-right == int(j == r and t <= 1 << a)
                total += 1
    return total


def synthetic():
    # Arbitrary prescribed times for each fixed-width word. Repetitions do
    # not multiply that word's contribution. The two mock table sizes differ.
    def times(j, w):
        return [(), (0,), (1, 2, 2), (2*j+1,), (j+1, j+2)][(j+w) % 5]

    def bin_count(k, ell, g, d):
        n = ell-2*k-2
        return sum(any(max(g*(j+1)+t, d*t) <= 1 << (n-2*j)
                       for t in times(j, w))
                   for j in range(n//2+1) for w in range(1 << j))

    tested = misaligned = 0
    for r, a in product(range(9), range(7)):
        target = sum(any(t <= 1 << a for t in times(r, w)) for w in range(1 << r))
        b, q = parameters(r, a)
        ell = 2*29+2*r+a+b+2
        first = bin_count(29, ell, 3*q, 1 << b)
        second = bin_count(30, ell+2, 8*q, 1 << b)
        assert first-second == target
        wrong = bin_count(30, ell, 8*q, 1 << b)
        misaligned += first-wrong != target
        tested += 1
    assert misaligned
    return tested, misaligned


def boundary():
    r, a, t = 7, 3, 8
    b, q = parameters(r, a)
    p, d = 3*q*(r+1), 1 << b
    budget = d*(1 << a)
    assert max(p+t, d*t) == budget == 32
    assert max(p+t, d*t)+1 > budget and p+d*t > budget


if __name__ == "__main__":
    print("Delay ledger cases", timing())
    print("Length and time comparisons", differences())
    print("Synthetic pairs and errors without length adjustment", synthetic())
    boundary()
    print("Extra halt tick loses the boundary case")
