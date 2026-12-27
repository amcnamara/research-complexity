"""Exact finite test. Each read has success 3/4. Values below are signed biases."""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, prod

SINGLE = ((0,), (1,), (2,), (3,))
BLOCKS = ((0, 1), (2, 3))
SHARED = ((0, 1), (0, 2))
EARLY = ((0, 1),)
WORDS = tuple(product((-1, 1), repeat=4))


def score(bias, questions, weights):
    return sum(w * prod(bias[i] for i in q)
               for q, w in zip(questions, weights, strict=True)) / F(sum(weights))


def posterior(d):
    return F(3**d - 1, 3**d + 1)


def adaptive_bound(questions, weights, cap):
    """Best prior-weighted bias under uniform input with the full transcript."""
    @cache
    def solve(d, left):
        if not left:
            return score(tuple(map(posterior, d)), questions, weights)
        choices = []
        for i, gap in enumerate(d):
            same = F(1, 2) + posterior(gap) / 4
            def branch(j):
                return solve(d[:i] + (j,) + d[i+1:], left - 1)
            choices.append(same * branch(gap + 1) + (1 - same) * branch(abs(gap - 1)))
        return max(choices)

    return solve((0, 0, 0, 0), cap)


@cache
def majority(n):
    return sum(F(comb(n, j) * 3**j, 4**n) * ((2*j > n) - (2*j < n))
               for j in range(n+1))


def fixed_bound(questions, weights, cap):
    """A mixture of predetermined schedules cannot beat the best weighted one."""
    return max(score(tuple(map(majority, counts)), questions, weights)
               for counts in product(range(cap+1), repeat=4) if sum(counts) == cap)


def disjoint(replies, pair):
    """Try for one agreement at the start of a distinguished pair."""
    a = 2 * pair
    c = 2 - a
    for _ in range(3):
        yield a
        yield a
        if replies[-1] == replies[-2]:
            for i in {2: (a+1, a+1, a+1, c, c+1), 4: (a+1, c, c+1), 6: (a+1,)}[len(replies)]:
                yield i
            return
    yield a


def common(replies, omit):
    """After a tie, spend one of the three remaining reads on the center."""
    yield 0
    yield 0
    if replies[0] == replies[1]:
        yield from (1, 2, 3)
    else:
        yield 0
        yield from (i for i in (1, 2, 3) if i != omit)


def fixed(schedule):
    return [(F(1), lambda replies: iter(schedule))]


def replay(questions, strategies, cap):
    """Check all inputs by the raw flip law, without using the posterior recursion."""
    assert sum(p for p, _ in strategies) == 1
    denominator = 4**cap
    results = set()
    for word in WORDS:
        result = [F(0)] * len(questions)
        for probability, strategy in strategies:
            totals = [0] * len(questions)
            for flips in product((-1, 1), repeat=cap):
                replies = []
                votes = [0] * 4
                path = strategy(replies)
                for flip in flips:
                    i = next(path)
                    answer = word[i] * flip
                    replies.append(answer)
                    votes[i] += answer
                assert next(path, None) is None
                # Report the four coordinate majorities. Zero votes use separate fair coins.
                correlations = [word[i] * ((v > 0) - (v < 0)) for i, v in enumerate(votes)]
                weight = 3**flips.count(1)
                for j, q in enumerate(questions):
                    totals[j] += weight * prod(correlations[i] for i in q)
            for j, n in enumerate(totals):
                result[j] += probability * F(n, denominator)
        assert min(result) >= F(1, 3)
        results.add(tuple(result))
    assert len(results) == 1
    return results.pop()


def main():
    cases = [
        ("blocks", BLOCKS, (1, 1), 7, F(161, 512), F(11, 32), F(19, 64),
         [(F(1, 2), lambda path, j=j: disjoint(path, j)) for j in (0, 1)],
         (0, 0, 0, 1, 2, 2, 2, 3)),
        ("common", SHARED + ((3,),), (2, 2, 1), 5, F(3, 10), F(27, 80), F(3, 10),
         [(F(w, 15), lambda path, j=j: common(path, j)) for j, w in ((1, 1), (2, 1), (3, 13))],
         (0, 0, 0, 1, 2, 3)),
        ("early pair", EARLY, (1,), 4, F(1, 4), F(11, 32), None,
         fixed((0, 0, 0, 1)), (0, 0, 0, 1)),
    ]
    for name, tests, weights, cap, previous, sharp, fixed_max, policies, schedule in cases:
        questions = tests[:2] + SINGLE if name != "early pair" else EARLY
        assert adaptive_bound(tests, weights, cap-1) == previous < F(1, 3)
        assert adaptive_bound(tests, weights, cap) == sharp
        assert min(replay(questions, policies, cap)) == sharp
        if fixed_max is not None:
            assert fixed_bound(tests, weights, cap) == fixed_max < F(1, 3)
        assert min(replay(questions, fixed(schedule), len(schedule))) >= F(1, 3)
        print(f"{name}: adaptive {cap} (bias {sharp}, prior bound at {cap-1} is {previous}),"
              f" fixed {len(schedule)}")
    assert adaptive_bound(((0,),), (1,), 0) == 0
    assert replay(((0,),), fixed((0,)), 1) == (F(1, 2),)
    print("early singleton: one read")


if __name__ == "__main__":
    main()
