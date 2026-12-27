"""Exact endpoint and center risks on a three-bit line."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb

WORDS = tuple(range(8))
LINE = (1, 2, 4, 3, 6)   # query masks, least significant position first
WEIGHTS = {a: tuple(3 if (a & x).bit_count() % 2 == 0 else 1 for x in WORDS)
           for a in LINE + (5,)}
# Decoder centers are 0 and c. Up to reflection the following masks suffice.
MASKS = (1, 2, 3, 5, 7)


def optimize(cap, ratio=F(1), queries=LINE, masks=MASKS):
    """For (end, middle, end) weights (d, n, d), optimize gain per decoder.

    Return the optimal weighted gain and both extreme middle gains among
    optimizers. Denominator 8 * 4**cap is suppressed in all three entries.
    """
    n, d = ratio.numerator, ratio.denominator

    @lru_cache(maxsize=None)
    def best(w, remaining):
        if remaining == 0:
            a, b, c = (sum(v if not x & i else -v for x, v in enumerate(w))
                       for i in (1, 2, 4))
            result = []
            for mask in masks:
                mid = b if mask & 2 else 0
                ends = (a if mask & 1 else 0) + (c if mask & 4 else 0)
                score = d * ends + n * mid
                if score == 0:
                    result.append((0, -abs(mid), abs(mid)))
                else:
                    signed = mid if score > 0 else -mid
                    result.append((abs(score), signed, signed))
            return tuple(result)
        out = [(-1, 0, 0)] * len(masks)
        for q in queries:
            mult = WEIGHTS[q]
            l = best(tuple(t * v for t, v in zip(mult, w)), remaining - 1)
            r = best(tuple((4 - t) * v for t, v in zip(mult, w)), remaining - 1)
            for i, ((s, u, v), (ss, uu, vv)) in enumerate(zip(l, r)):
                old, low, high = out[i]
                if s + ss > old:
                    out[i] = s + ss, u + uu, v + vv
                elif s + ss == old:
                    out[i] = old, min(low, u + uu), max(high, v + vv)
        return tuple(out)

    answers = best((1,) * 8, cap)
    best.cache_clear()
    gain = max(s for s, _, _ in answers)
    lo = min(u for s, u, _ in answers if s == gain)
    hi = max(v for s, _, v in answers if s == gain)
    equal = F(gain, 2*d + n)
    error = F(1, 2) - equal / (2 * 8 * 4**cap)
    return error, (gain, lo, hi), lo <= equal <= hi

def replay(cap, ratio, queries, direction):
    """Synthesize a tree with centers 000 and 111 from signed counts.

    Optimize the gain, breaking ties by signed middle gain, then enumerate
    all reply strings for each fixed word. No symmetrization in this tree.
    """
    n, d = ratio.numerator, ratio.denominator
    reply = tuple(tuple(1 - 2 * ((q & x).bit_count() % 2) for x in WORDS)
                  for q in queries)

    def move(state, j, sign):
        child = list(state)
        child[j] += sign
        return tuple(child)

    @lru_cache(maxsize=None)
    def policy(left, state):
        if left == 0:
            matches = [(cap + sum(v * row[x] for v, row in zip(state, reply))) // 2
                       for x in WORDS]
            score = [sum(row[x] * 3**matches[x] for x in WORDS) for row in reply[:3]]
            a = d * (score[0] + score[2]) + n * score[1]
            b = direction * score[1]
            return max((a, b, 0), (-a, -b, 7))
        choices = []
        for j in range(len(queries)):
            l = policy(left - 1, move(state, j, 1))
            r = policy(left - 1, move(state, j, -1))
            choices.append((l[0]+r[0], l[1]+r[1], j))
        return max(choices)

    root = (0,) * len(queries)
    gain, tie, _ = policy(cap, root)
    counts = [[0, 0, 0] for _ in WORDS]
    for x in WORDS:
        total = 0
        for answers in product((1, -1), repeat=cap):
            state, prob = root, 1
            for t, sign in enumerate(answers):
                j = policy(cap - t, state)[2]
                prob *= 3 if reply[j][x] == sign else 1
                state = move(state, j, sign)
            out = policy(0, state)[2]
            total += prob
            for i in range(3):
                counts[x][i] += prob * (((out ^ x) >> i) & 1)
        assert total == 4**cap
    policy.cache_clear()

    def error(x, i):
        # Average over an XOR mask and a fair reflection of the physical line.
        hits = 0
        for mask in WORDS:
            z = x ^ mask
            back = 4*(z & 1) + (z & 2) + (z >> 2)
            hits += counts[z][i] + counts[back][2-i]
        return F(hits, 16 * 4**cap)

    risks = [tuple(error(x, i) for i in range(3)) for x in WORDS]
    assert len(set(risks)) == 1
    a, b, c = [(1 - 2*r) * 8 * 4**cap for r in risks[0]]
    assert a == c and d*(a+c) + n*b == gain and direction*b == tie
    return gain, direction*tie, risks[0]


def verify_optimum(cap, ratio, queries, expected, mix):
    error, (g, low, high), possible = optimize(cap, ratio, queries)
    assert possible and error == expected
    a, b, u = replay(cap, ratio, queries, -1)
    c, e, v = replay(cap, ratio, queries, 1)
    assert (a, c, b, e) == (g, g, low, high)
    mixed = tuple((1-mix)*r + mix*t for r, t in zip(u, v))
    assert mixed == (expected,) * 3
    print(cap, len(queries), ratio, (g, low, high), mix, expected)


def stopped_test():
    # Threshold two. Two fresh replies either cancel or finish a vote.
    # The conditional error on agreement is 1/10, independent of the wait.
    p = F(1, 10)
    odd = lambda i: (1 - (1 - 2*p)**i) / 2
    accept = 1-odd(4)
    raw = [odd(i) * odd(4-i) / accept for i in (1, 2, 3)]
    assert accept == F(881, 1250)
    assert raw == [F(61, 1762), F(81, 1762), F(61, 1762)]
    for pairs, expected in [(10, F(45120989, 134217728)), (11, F(175107581, 536870912))]:
        ok = sum(comb(pairs, j)*F(5, 8)**j*F(3, 8)**(pairs-j) *
                 (1-(1-accept)**(j//4)) for j in range(pairs+1))
        risk = [(1-ok)/2 + ok*(F(1, 4) + r/2) for r in raw]
        assert max(risk) == expected
        print("stopped", 2*pairs, *risk)


if __name__ == "__main__":
    verify_optimum(6, F(1), LINE, F(1025, 3072), F(160, 171))
    verify_optimum(7, F(1), LINE, F(661, 2048), F(0))
    avg, cert, equal = optimize(8)
    assert (avg, cert, equal) == (F(31165, 98304), (575584, 151104, 188544), False)
    print("uniform line", 8, cert, avg)
    verify_optimum(8, F(60, 59), LINE, F(1849227, 5832704), F(311, 2136))
    verify_optimum(8, F(1), LINE + (5,), avg, F(3821, 7953))
    stopped_test()
