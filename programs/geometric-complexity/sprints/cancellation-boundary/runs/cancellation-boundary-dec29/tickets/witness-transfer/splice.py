"""Exact finite controls for transfer of witnesses on layered matching graphs."""
from collections import Counter
from fractions import Fraction
from itertools import product

BITS = 0, 1
WORDS = list(product(BITS, repeat=3))


def automata():
    # At depth zero there is one state. At depths one and two allow two.
    for data in product(BITS, repeat=6):
        yield {word: (0, data[word[0]],
                      data[2 + 2*data[word[0]] + word[1]]) for word in WORDS}


def determines(src, dst):
    return all(len({dst[w][i] for w in WORDS if src[w][i] == q}) <= 1
               for i, q in product(range(3), BITS))


def interpolation(src, dst):
    """Fix the first prefix to each reachable node and use zero suffixes."""
    prefix = {}
    table = {}
    for w in WORDS:
        table[w] = Counter(zip(range(3), dst[w], w, strict=True))
        for i, q in enumerate(src[w]):
            prefix.setdefault((i, q), w[:i])
    for w in WORDS:
        value = table[0, 0, 0].copy()
        for i, bit in enumerate(w):
            p = prefix[i, src[w][i]]
            value.update(table[p + (bit,) + (0,)*(2-i)])
            value.subtract(table[p + (0,)*(3-i)])
        if value != table[w]:
            return False
    return True


def check_automata():
    counts = Counter()
    machines = list(automata())
    for src, dst in product(machines, repeat=2):
        affine = determines(src, dst)
        assert interpolation(src, dst) == affine
        counts[affine, determines(dst, src)] += 1
    print("ordered automata by forward and reverse affinity", sorted(counts.items()))


def correct_interpolation():
    # Independent bits. The last hidden binary selector is observed with price zero.
    cases, negatives = 0, 0
    for n in range(2, 9):
        for amplitude in (Fraction(1, 2), Fraction(1, 11), Fraction(1, 127)):
            delta = (n-1)*amplitude
            radius = Fraction(1, 2)
            mix = delta/(delta+radius)
            worst = 0
            for word in product(BITS, repeat=n):
                target = amplitude if not any(word) else 0
                # All reference prefixes and suffixes are zero.
                raw = amplitude*(1-sum(word))
                worst = max(worst, abs(raw-target))
                negatives += int(raw < 0)
                fixed = (1-mix)*raw + mix*radius
                assert 0 <= fixed <= 1
                error = sum(abs((1-mix)*x + mix*radius - x) for x in word)
                assert error == n*mix/2 <= n*mix
                cases += 1
            assert worst == delta
    print("fractional corrections, negative raw outputs", cases, negatives)


if __name__ == "__main__":
    check_automata()
    correct_interpolation()
