"""Exact slice and threshold tests for the hour-two decision."""
from fractions import Fraction as F
from itertools import permutations, product


def slice_test():
    # The four scores on two labels are 0, a, b, a+b+c.
    # Every ordering starts with a free score and uses three positive parts.
    size = F(1, 32)
    cases = 0
    for order in permutations(range(4)):
        for j, index in enumerate(order[1:]):
            pair = []
            for sign in (1, -1):
                s = [0]*4
                s[index] = sign*size
                # Subtract the score of the actual empty word.
                a, b, z = [t-s[0] for t in s[1:]]
                c = z-a-b
                # At selector 1 the ordinary sublist with two probes has E=1.
                for x in (a,b,c):
                    assert max(0,x-1) == max(0,-x-1) == 0
                    assert max(0,x)-max(0,-x) == x
                scores = [0,a,b,a+b+c]
                val = scores[order[0]]
                hinges = []
                for i in order[1:]:
                    hinges.append(max(0,scores[i]-val))
                    val += hinges[-1]
                assert val == max(scores)
                pair.append(hinges)
                cases += 1
            # This even test kills all linear forms and returns the identity matrix.
            assert [x+y for x,y in zip(*pair)] == [size*int(t == j) for t in range(3)]
    return cases


def single_hits(sets):
    return sum(sum((s >> i) & 1 for s in sets) == 1 for i in range(4))


def crossing_test():
    # Any family on four labels, including repeated and empty probes.
    families = 0
    crossings = 0
    for family in product(range(16), repeat=3):
        seq = list(family)
        counts = []
        union = seq[0] | seq[1] | seq[2]
        while seq:
            counts.append(single_hits(seq))
            # Drop an index losing the fewest covered labels.
            def remaining(i):
                u = 0
                for j,s in enumerate(seq):
                    if i != j:
                        u |= s
                return u.bit_count()
            seq.pop(max(range(len(seq)), key=remaining))
        assert union.bit_count() * 6 <= max(counts)*11
        counts.append(0)
        width = max(s.bit_count() for s in family)
        assert all(abs(a-b) <= width for a,b in zip(counts,counts[1:]))
        for t in range(width+1, max(counts)+1):
            i = next(i for i in reversed(range(3)) if counts[i] >= t)
            assert counts[i] < 2*t and 3-i >= 2
            crossings += 1
        families += 1
    return families, crossings


if __name__ == '__main__':
    print("slice evaluations", slice_test())
    print("families, threshold crossings", crossing_test())
