"""Finite checks for cr-count-menu. All probability calculations are rational."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def subsets(n, k):
    return [sum(1 << i for i in s) for s in combinations(range(n), k)]


def sites(mask):
    return [i for i in range(mask.bit_length()) if mask & (1 << i)]


def pmf(s, law, theta):
    if law == "count":
        return [comb(s, y) * theta**y * (1 - theta)**(s-y)
                for y in range(s + 1)]
    zero = (1 - theta)**(s if law == "diluted" else int(s > 0))
    return [zero, 1 - zero] if s else [F(1)]


def live_records(B, law, theta, rows):
    probs = [pmf((B & A).bit_count(), law, theta) for A in rows]
    for y in product(*(range(len(p)) for p in probs)):
        yield y, prod(p[x] for p, x in zip(probs, y))


def transcripts(B, law, theta):
    first = [0b111, 0b10110]
    # Distinct lengths (zero, one and three), then pad to length five.
    menus = [[], [0b10011], [0b10101, 0b100110, 0b10101]]
    for h, q in live_records(B, law, theta, first):
        second = menus[(h[0] + 2*h[1]) % 3]
        last = second + [0] * (3 - len(second))
        for z, w in live_records(B, law, theta, last):
            yield h + z, q*w, first + last


def adaptive():
    # For each restoration use one common deterministic decision on the
    # whole record. Neither its quality nor a success guarantee is assumed.
    n, k = 6, 3
    answers = subsets(n, k)
    checks = 0
    for law, theta, B in product(("count", "diluted", "post"),
                                  (F(1, 5), F(1, 2), F(4, 5)), subsets(n, k + 1)):
        gamma = theta / (1 - theta)
        recs = list(transcripts(B, law, theta))
        assert sum(q for _, q, _ in recs) == 1
        decision_sum = 0
        for i in sites(B):
            S = B ^ (1 << i)
            # P uses the same policy on exactly these records.
            actual = {y: (p, rows) for y, p, rows in transcripts(S, law, theta)}
            assert actual.keys() <= {y for y, _, _ in recs}
            assert sum(p for p, _ in actual.values()) == 1
            norm = small = ref = 0
            for y, q, rows in recs:
                p, own = actual.get(y, (F(0), rows))
                assert own == rows
                costs = [F(1, 1+(A & S).bit_count()) for A in rows if A & (1 << i)]
                discount = prod(1 + gamma*w for w in costs)
                norm += p*p / (q*discount)
                answer = answers[sum((j+1)*v for j, v in enumerate(y)) % len(answers)]
                if answer == S:
                    decision_sum += q
                    ref += q*discount
                    if sum(costs) < F(3, 2):
                        small += p
            assert norm <= 1 and small*small <= norm*ref
            if law == "count":
                assert norm == 1
            checks += 1
        assert decision_sum <= 1
    return checks


def families():
    # Each nonempty subfamily of the six size-two supports, with each
    # of two priors. Conditional probabilities use the entire prefix.
    supports = subsets(4, 2)
    checks = 0
    for family, skew in product(range(1, 1 << 6), (False, True)):
        weights = {supports[j]: (j+1)**2 if skew else 1 for j in sites(family)}
        total = sum(weights.values())
        sums = [F(0)] * 16
        variance = neg = 0
        for S, w in weights.items():
            p = []
            for i in range(4):
                prev = (1 << i) - 1
                same = {A: v for A, v in weights.items() if (A ^ S) & prev == 0}
                p.append(F(sum(v for A, v in same.items() if A & (1 << i)),
                           sum(same.values())))
            variance += w * sum(x*(1-x) for x in p)
            neg += w * sum(p[i] for i in sites(15 ^ S))
            for A in range(16):
                u = sum((p[i] for i in sites(A)), F(0))
                sums[A] += w * u / (1+(A & S).bit_count())
            for rows in ([3, 7, 13, 3], [15, 15, 14, 0, 11], [0, 5]):
                W = [sum((F(1, 1+(S & A).bit_count()) for A in rows
                          if A & (1 << i)), F(0)) for i in range(4)]
                tau = F(4, 3)
                low = sum(W[i] < tau for i in sites(15 ^ S))
                dot = sum(x*y for x, y in zip(p, W))
                assert sum(p[i] for i in sites(15 ^ S)) <= low + dot/tau
                assert dot == sum(sum((p[i] for i in sites(A)), F(0))
                                  / (1+(A & S).bit_count()) for A in rows)
        assert variance == neg and max(sums) <= 4*total
        checks += len(sums)
    return checks


def rotation(mask, d):
    return sum(1 << (i - i % d + (i + 1) % d) for i in sites(mask))


def orbits():
    # Include ties, empty certificates and defaults. A fixed ordered menu
    # is visible on the tape. We enumerate all probabilities of S,C.
    checks = 0
    for k, d in [(3, 2), (3, 3), (4, 2), (4, 4), (5, 5)]:
        n, a = 2*k, 1
        candidates = subsets(n, k-a)
        for offset in range(3):
            book = candidates[offset::3][:4]
            images = []
            for E in book:
                orbit = [E]
                for _ in range(1, d):
                    orbit.append(rotation(orbit[-1], d))
                assert rotation(orbit[-1], d) == E
                images.append(orbit)

            def select(C):
                return next(((v, j) for v, orbit in enumerate(images)
                             for j, E in enumerate(orbit) if E & C == E), (0, None))

            # A positive is certified with probability 2/3. Outcome C
            # given S has integer weight 2^|C| over the denominator 3^k.
            mass = defaultdict(int)
            ones = defaultdict(int)
            success = tie = default = 0
            for S in subsets(n, k):
                C = S
                while True:
                    v, j = select(C)
                    assert select(rotation(C, d))[0] == v
                    if j is not None:
                        assert (S ^ images[v][j]).bit_count() == a
                        success += 1
                        tie += sum(E & C == E for orbit in images for E in orbit) > 1
                    else:
                        default += 1
                    w = 1 << C.bit_count()
                    mass[v] += w
                    for i in sites(S):
                        ones[v, i] += w
                    if not C:
                        break
                    C = (C-1) & S
            assert success and tie and default
            den = comb(n, k) * 3**k
            assert sum(mass.values()) == den
            for i in range(n):
                other = i - i % d + (i+1) % d
                assert all(ones[v, i] == ones[v, other] for v in mass)
                advantage = F(sum(abs(2*ones[v, i] - m) for v, m in mass.items()), 2*den)
                assert advantage**2 <= F(n-d, 4*d*(n-1))
                checks += 1
    return checks


def hits():
    checked = 0
    for k in range(1, 101):
        for a in range(1, k+1):
            probability = F(comb(k-a//2, k-a), comb(2*k, k-a))
            # Square both sides to handle odd a with integer arithmetic.
            assert (probability * 2**(2*k))**2 >= F(k, a)**a
            checked += 1
    return checked


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("restored comparisons", adaptive())
    print("family and row pairs", families())
    print("orbit marginal checks", orbits())
    print("entry bounds", hits())
