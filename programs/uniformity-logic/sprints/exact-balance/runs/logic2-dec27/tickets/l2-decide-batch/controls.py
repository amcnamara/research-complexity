"""Finite controls on supplied sets and integers. No source machine is run."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb, isqrt


def toy_walk():
    # Miniature window law with two chunks of four bits and two strides.
    # Small enough to enumerate. The asymptotic seed bound is tested separately.
    increment = Counter((y & 15) | (((y >> h) & 15) << 4)
                        for y in range(256) for h in (0, 1))
    step = Counter()
    for a, u in increment.items():
        for b, v in increment.items():
            step[a ^ b] += u * v

    def bias(mask, law):
        value = sum((-1) ** ((x & mask).bit_count() % 2) * z for x, z in law.items())
        return Fraction(value, sum(law.values()))

    for mask in range(256):
        f = bias(mask, increment)
        assert mask == 0 or abs(f) <= Fraction(1, 2)
        assert bias(mask, step) == f * f
    assert bias(17, step) == Fraction(1, 4)
    assert bias(17, Counter(x ^ x for x in increment)) == 1

    # Prefix events of different widths, including a slow parity and non-half sets.
    same_pair = None
    for width, population in [
        (5, {i for i in range(32) if (i & 17).bit_count() == 1}),
        (6, {i for i in range(64) if i % 3}),
        (7, {i for i in range(128) if (i * 19) % 128 < 64}),
        (8, {i for i in range(256) if i.bit_count() < 4}),
    ]:
        def hit(x):
            return int((x & ((1 << width) - 1)) in population)

        p = Fraction(len(population), 1 << width)
        law = Counter((x, hit(x)) for x in range(256))
        for t in range(1, 5):
            new = Counter()
            old, joint, actual = Counter(), Counter(), Counter()
            for (x, k), mass in law.items():
                old[k] += mass
                for z, copies in step.items():
                    y = x ^ z
                    win = hit(y)
                    count = copies * mass
                    new[y, k + win] += count
                    joint[k] += win * count
                    actual[k + win] += count
            total = sum(new.values())
            prev = sum(law.values())
            assert total == prev * 512**2
            dev = []
            for k in range(t + 2):
                assert abs(Fraction(joint[k], total) - p * Fraction(old[k], prev)) <= Fraction(1, 4)
                assert actual[k] == old[k] * 512**2 - joint[k] + joint[k - 1]
                ideal = comb(t + 1, k) * p**k * (1 - p)**(t + 1 - k)
                dev.append(Fraction(actual[k], total) - ideal)
            assert sum(dev) == 0
            assert max(map(abs, dev)) <= 2 * (t + 1) * Fraction(1, 4)
            assert sum(d for d in dev if d > 0) <= 2 * (t + 1) * (t + 2) * Fraction(1, 4)
            if width == 5 and t == 1:
                same_pair = Fraction(actual[2], total)
                assert same_pair == Fraction(5, 16) > p**2
            law = new
    print("256 Walsh masks, four count laws through five trials, parity double hit", same_pair)


def scale_checks():
    count = 0
    for n in (256, 512, 1024, 2048):
        size = 1 << n
        for trials, tau, delta in [
            (2304 * n, Fraction(7, 12), Fraction(1, 12)),
            (16 * n**3, Fraction(2, 3) - Fraction(1, n), Fraction(1, n)),
        ]:
            blocks = 1 << (8 * trials - 1).bit_length()
            chunk = 2 * size // blocks
            strides = chunk // blocks
            assert strides * blocks == chunk and blocks * chunk == 2 * size
            assert (blocks - 1) * (strides - 1) < chunk
            used = 2 * size + 2 * (trials - 1) * (2 * chunk + strides.bit_length() - 1)
            assert used <= 4 * size
            lam = Fraction(blocks - 1, strides)
            bound = Fraction(1, size**4) + 2 * trials * (trials + 1) * lam**2
            assert trials * delta**2 / 4 >= 4 * n and 12 * size * bound <= 1
            cutoff = -((-tau * trials) // 1)
            assert cutoff - 1 < tau * trials <= cutoff
            count += 1
    print(count, "seed, threshold and tail bounds")


def first_prime(u):
    composite = sorted(i * j for i in range(2, 2 * u + 1)
                       for j in range(2, 2 * u // i + 1))
    q = u + 1
    for v in composite:
        if v > q:
            break
        if v == q:
            q += 1
    assert u < q <= 2 * u
    assert all(q % d for d in range(2, isqrt(q) + 1))
    return q


def packing():
    # Endpoint b = gamma = 1/3 with A = 3, W a perfect cube at these sizes.
    for n in (3, 6, 9, 12, 18, 24):
        size = 1 << n
        w_shell = (1 << 36) * size
        q = first_prime(24 * (1 << (n // 3)))
        reps, tail = divmod(w_shell, q**2)
        errors = 3 * (1 << (2 * ((36 + n) // 3)))
        assert 8 * q * errors <= w_shell and 4 * errors <= q * reps
        assert q * q <= w_shell <= 2 * q * q * reps
        for slot in (0, q - 1, q, q**2 - 1, q**2, reps * q**2 - 1,
                     reps * q**2, w_shell - 1):
            length = slot + w_shell
            base = 1 << (length.bit_length() - 1)
            assert base >> 36 == size
            j, xy = divmod(length - base, q * q)
            x, y = divmod(xy, q)
            assert base + j * q * q + x * q + y == length
            assert (j < reps) == (slot < w_shell - tail)
    for q in (3, 5, 7, 11, 13):
        for width in range(q * q, 4 * q * q + 2):
            reps = width // (q * q)
            assert width <= 2 * q * q * reps
            assert 4 * (width // (8 * q)) <= q * reps
    print("six endpoint shells and all packing seams at five small primes")


def incidence(size, q, reps=1):
    def polynomial(label, x):
        value = 0
        power = 1
        while label:
            label, digit = divmod(label, q)
            value = (value + digit * power) % q
            power = (power * x) % q
        return value

    columns = [sum(1 << (j * q**2 + x * q + polynomial(i, x))
                   for j in range(reps) for x in range(q)) for i in range(size)]
    degree = 0
    while q ** (degree + 1) < size:
        degree += 1
    for i, col in enumerate(columns):
        assert col.bit_count() == reps * q
        assert all((col & other).bit_count() <= reps * degree for other in columns[:i])
    return columns


def all_single_edits():
    # Exact tiny control. Each possible intermediate row may choose either bit.
    q = 5
    cols = incidence(16, q)
    checked = 0
    for special in [None, *range(len(cols))]:
        supported = 0 if special is None else cols[special]
        reply = supported
        while True:
            # Full support also tests the high promise at the special column.
            for edit in [0, *(1 << j for j in range(q**2))]:
                got = [i for i, col in enumerate(cols)
                       if 2 * ((reply ^ edit) & col).bit_count() > q]
                assert all(i == special for i in got)
                if special is not None and reply == supported:
                    assert got == [special]
                checked += 1
            if not reply:
                break
            reply = (reply - 1) & supported
    # No high labels. A positive intermediate at every nonzero label masks zero.
    for x in range(q):
        j = q + (-x) % q
        assert cols[j] & cols[0] & (1 << (x * q))
    print(checked, "single-edit cases and a fully masked low column")


def two_levels():
    size, outer_q, inner_q, reps = 64, 11, 13, 3
    outer = incidence(size, outer_q)
    inner = incidence(size, inner_q, reps)
    over = {11, 22, 33, 44, 55, 1, 2, 3}
    high = {11, 22, 3}
    weight = inner_q * reps
    errors = weight // 4
    assert len(over) <= outer_q and 8 * reps <= weight
    assert inner_q**2 * reps <= 512 < inner_q**2 * (reps + 1)
    light = [0] * size
    crowded_wins = 0
    can_be_one = set(range(size))
    forced_one = set(range(size))
    for g in range(outer_q**2):
        group = {i for i in range(size) if outer[i] & (1 << g)}
        masks = forced = 0
        for i in over & group:
            masks |= inner[i]
        for i in high & group:
            forced |= inner[i]
        for i in group:
            # Extremal votes for each item. The whole budget may concentrate on it.
            max_yes = min(weight, (inner[i] & masks).bit_count() + errors)
            min_yes = max(0, (inner[i] & forced).bit_count() - errors)
            if len(group & over) <= 1:
                light[i] += 1
            if 2 * max_yes <= weight:
                can_be_one.discard(i)
            elif i not in over:
                crowded_wins += 1
                assert len(group & over) > 1
            if 2 * min_yes <= weight:
                forced_one.discard(i)
    assert all(light[i] for i in set(range(size)) - over)
    assert high <= forced_one <= can_be_one <= over
    assert crowded_wins
    print(crowded_wins, "possible local false positives, zero after conjunction")


def obstruction():
    # Exhaust all multisets of nonempty rows in small collections.
    # Distances are calculated directly between the actual OR vectors.
    checks = feasible = 0
    for size, m, width, budget in [(3, 1, 4, 0), (3, 1, 9, 1), (3, 2, 3, 1)]:
        layout = {}
        for rows in combinations_with_replacement(range(1, 1 << size), width):
            layout[rows] = [sum(1 << j for j, row in enumerate(rows) if row & support)
                            for support in range(1 << size)]
        for collections in product(layout.values(), repeat=m):
            for d in range(1, size + 1):
                supports = [s for s in range(1 << size) if s.bit_count() <= d]
                checks += 1
                if any(all((c[i] ^ c[j]).bit_count() <= 2 * budget for c in collections)
                       for i, j in combinations(supports, 2)):
                    continue
                feasible += 1
                total = width * m
                h = min(d, max(0, size - total // (2 * budget + 1)))
                assert d * (2 * budget + 1) <= total
                assert sum(d - j for j in range(h)) <= total
    assert feasible
    # A nontrivial h = d = 2 instance with no singleton rows.
    cols = incidence(16, 5)
    words = [0, *cols, *(i | j for i, j in combinations(cols, 2))]
    assert min((a ^ b).bit_count() for a, b in combinations(words, 2)) > 2
    assert all(sum((col >> j) & 1 for col in cols) >= 2 for j in range(25))
    print(checks, "layout and support-cap cases,", feasible, "robust")


def integer_controls():
    for h, v in [(1, 8), (2, 5), (3, 2)]:
        for r in range(0, 4096):
            z = (r + 1) ** (h + v)
            budget = 1 << ((z.bit_length() - 1) // v)
            assert budget**v <= z < (2 * budget)**v
            assert [0 <= t <= budget for t in (0, budget, budget + 1)] == [True, True, False]
    for m in range(4096):
        t = 1
        while t * 2**t < 2 * m + 1:
            t += 1
        assert t * 2**t <= 4 * (2 * m + 1)
    for c in (1, 3, 11):
        generated = {2 * c * (t + 1)**2 for t in range(128)}
        for size in range(2 * c * 128**2 + 1):
            value, rem = divmod(size, 2 * c)
            assert (size in generated) == (not rem and value > 0 and isqrt(value)**2 == value)
    print("integer deadline, frame padding and scaled positive squares")


if __name__ == "__main__":
    toy_walk()
    scale_checks()
    packing()
    all_single_edits()
    two_levels()
    obstruction()
    integer_controls()
