"""Finite combinatorial checks only. No construction of accepting paths."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb


def series():
    def B(z):
        return z**3 * (1+z) / (1-z)**2

    lo, hi = F(527, 1000), F(528, 1000)
    assert B(lo) < 1 < B(hi)
    assert F(11, 4) * hi**3 / (1-hi) < 1
    assert hi**3 * (1+hi+hi**2) / (1-hi) < 1
    # A fixed tilt whose gain absorbs md <= n/32, before o(n) costs.
    z = F(3, 5)
    assert B(z) * (hi/z)**32 < 1
    # Check a long single unary index and both skew shapes directly.
    for n, m, d in [(100000, 1, 3), (10**6, 2, 1024), (10**6, 1024, 2)]:
        assert m*d <= n//32
        field = n-(2+d+3+4)-m*(3+3*d)
        assert field > n//2
        # Even for an allowed overcount field exceeding the header alphabet.
        assert (hi/z)**200 * B(z)**6 < F(1, 100)
        assert field + (2+d+3+4) + m*(3+3*d) == n
    return 3


def first_assignments():
    # Distinct helpers can have identical supports. Unused labels get 0.
    d, k = 4, 3
    checked = 0
    for masks in product(range(1 << d), repeat=k):
        by_counts = {}
        for size in range(k+1):
            for order in permutations(range(k), size):
                assignment = tuple(next((i for i in order if masks[i] >> t & 1), k)
                                   for t in range(d))
                counts = tuple(assignment.count(i) for i in range(k))
                assert by_counts.setdefault(counts, assignment) == assignment
                checked += 1
        assert len(by_counts) <= comb(d+k, k)
    return checked


def split_classes():
    # A block is represented by one letter. At each level use the class
    # with the most child values, hence dominate any allowed candidates.
    height = 4
    count = 0
    for mask in range(1, 1 << (1 << height)):
        pool = [s for s in range(1 << height) if mask >> s & 1]
        used, excess, choices = set(), 0, 1
        for i in reversed(range(height)):
            groups = {}
            for s in pool:
                groups.setdefault(s >> (i+1), {}).setdefault(s >> i & 1, s)
            children = max(groups.values(), key=len)
            reps = set(children.values())
            reps.remove(min(reps))
            assert not reps & used
            used.update(reps)
            excess += len(children)-1
            choices *= len(children)
        assert excess == len(used) <= len(pool)-1
        assert choices <= 2**excess
        count += 1
    return count


def observations(moves, writes):
    # Replay positions of a supplied trace on an initially blank tape.
    tape, head, result = {}, 0, []
    for move, letter in zip(moves, writes, strict=True):
        result.append(tape.get(head, 0))
        tape[head] = letter
        head += move
        if head < 0:
            return None
    return result


def fixed_traces():
    # Forget all moving writes after which every nonfinal move is a stay.
    count = conflicts = 0
    for moves in product((-1, 0, 1), repeat=5):
        for writes in product((0, 1, 2), repeat=5):
            seen = observations(moves, writes)
            if seen is None:
                continue
            reduced = list(writes)
            for j, a in enumerate(moves):
                if not a:
                    continue
                first = next((i for i in range(j+1, len(moves)-1) if moves[i]), None)
                if first is None:
                    reduced[j] = 0
                elif moves[first] == -a:
                    assert seen[first+1] == writes[j]
                    conflicts += 1
            assert observations(moves, reduced) == seen
            count += 1
    # Why the decoder must also restrict later movements.
    moves = (1, -1, 0)
    assert observations(moves, (1, 0, 0)) == [0, 0, 1]
    assert observations(moves, (0, 0, 0)) == [0, 0, 0]
    assert any(moves[1:-1])
    return count, conflicts


if __name__ == "__main__":
    print("skew and unary cases", series())
    print("order and support cases", first_assignments())
    print("nonempty read pools", split_classes())
    print("legal traces and first returns", fixed_traces())
