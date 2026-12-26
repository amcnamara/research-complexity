"""Mixed-block transfer on 25 labels and integer checks of the scale bounds."""
from collections import Counter
from fractions import Fraction

from chains import clean, cycle, evaluate, orientations, plus, star
from forest import rename
from transfer import identity, lift, normalize, shrink, frequencies, one_cycle


def mixed():
    # Two prescribed blocks each have six groups with two labels, followed by
    # label 24. Block permutations are identical. All the fixed edges point up
    # in label order, including those within each group.
    v = tuple(range(6))
    reps = tuple(2*i for i in v)
    extra = tuple(13+2*i for i in v)
    _, q = identity(v)
    large = Counter()
    for e, c in q.items():
        plus(large, rename(e, reps) | rename(e, extra) | {(0, 1), (8, 24)}, c*Fraction(7, 3))
        plus(large, rename(e, extra) | {(2, 3)}, c*Fraction(-4, 3))
    dummy = frozenset({(0, 2), (2, 4), (4, 0)})
    plus(large, dummy | {(15, 13)}, 23)  # reversed copy
    plus(large, dummy | {(24, 7)}, -29)  # reversed tail

    def image(a, b):
        i, j = a//2 % 6, b//2 % 6
        if a//12 != b//12 or i == j:
            return a < b
        return i, j

    def pull(e):
        z = {image(a, b) for a, b in e}
        z.discard(True)
        if False in z or any((j, i) in z for i, j in z):
            return None
        return frozenset(z)

    raw = Counter()
    assert all(cycle(e) for e in large)
    dead = 0
    for e, c in large.items():
        w = pull(e)
        if w is None:
            dead += 1
        else:
            assert cycle(w)
            raw[w] += c
    assert dead == 2 and raw == q
    target = normalize(v)
    guarded = raw.copy()
    for i in v:
        for e, c in raw.items():
            plus(guarded, star(i, v) | e, -c)
    assert clean(guarded) == target
    small, _ = shrink(v, target, 4, 2)
    final = lift(v, 4, small)
    converted = Counter({rename(e, reps): c for e, c in final.items()})
    assert all(one_cycle(e) and len(e) <= 6 for e in converted)
    pattern = set().union(*large, *converted)
    active = mistakes = 0
    for x in orientations(v):
        big = {e for e in pattern if image(*e) is True or image(*e) in x}
        w = int(len({b for a, b in x}) == 6)
        z = evaluate(large, big)
        assert z == evaluate(q, x)
        assert evaluate(converted, big) == w
        if w:
            active += 1
            assert z == 1
        else:
            mistakes += int(z != 0)
    assert mistakes and active == 26624
    print("mixed", frequencies(large), "converted", frequencies(converted),
          "winnerless", active, "errors on sources before guard", mistakes)


def powers():
    # For N=2^ell and m=2^a there is no rounding in log sizes. Take
    # B=2^(ell-a-6) so pB=1/64. No exponentially large numbers needed.
    for ell, numerator, denominator, r in ((1024, 3, 4, 2), (4096, 9, 10, 5),
                                           (32768, 19, 20, 10)):
        a = ell*numerator//denominator
        k = r*ell
        b = ell-a-6
        assert 8*((8*(k+1)-1).bit_length()) <= b
        log_forest = 2+a+4*a+a*(a+1)//2
        log_orders = 2*k*(2*k-1).bit_length()
        assert log_orders+log_forest <= (b-1)*(k+1)
        t = ell-a+1
        assert (2**ell-2) <= 2**t*(2**a-2)
        lifting = t*(ell+4)-t*(t-1)//2 + ell+2
        print("L, log m, row bound, log overhead bound", ell, a, 2*k+a+t+2, lifting)


if __name__ == "__main__":
    powers()
    mixed()
