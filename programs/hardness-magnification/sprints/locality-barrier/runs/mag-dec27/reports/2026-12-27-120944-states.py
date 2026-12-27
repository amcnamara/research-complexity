"""Structural checks for fixed words and repeated positions. Python 3, no packages."""
from itertools import permutations, product
from math import factorial
from random import Random


def apply(first, second):
    return tuple(second[i] for i in first)


def cuts():
    for size in [2, 3]:
        transitions = list(product(range(size), repeat=size))
        valid = fails = 0
        for f, mid, g in product(transitions, repeat=3):
            a, b = set(f), set(g)
            if len(a) != len(b):
                continue
            out = apply(mid, g)
            if len(set(apply(f, out))) >= len(a):
                assert {out[i] for i in a} == b
                assert len({out[i] for i in a}) == len(a)
                valid += 1
            else:
                fails += 1
        assert fails
        print("width, preserved, smaller rank", size, valid, fails)


def scales():
    rng = Random(2709)
    checked = 0
    for _ in range(128):
        word = [rng.randrange(7) for _ in range(16)]
        transitions = [[tuple(rng.randrange(3) for _ in range(3))
                        for _ in range(2)] for _ in word]
        # Freeze frequent inputs. Other repeated occurrences share one value.
        free = [i for i in set(word) if word.count(i) <= 3]
        fixed = {i: rng.randrange(2) for i in set(word)}

        def least(lo, hi):
            found = 3
            for bits in product(range(2), repeat=len(free)):
                x = fixed | dict(zip(free, bits))
                out = tuple(range(3))
                for i in range(lo, hi):
                    out = apply(out, transitions[i][x[word[i]]])
                found = min(found, len(set(out)))
            return found

        ranks = {(t, j): least(j, j + t)
                 for t in (1, 2, 4, 8, 16) for j in range(0, 16, t)}
        for i, name in enumerate(word):
            if name not in free:
                continue
            drops = splits = 0
            for t in (1, 2, 4, 8):
                child, parent = i // t * t, i // (2*t) * (2*t)
                assert ranks[t, child] >= ranks[2*t, parent]
                drops += ranks[t, child] > ranks[2*t, parent]
                splits += any(j // t != i // t and word[j] == name
                              for j in range(parent, parent + 2*t))
            assert drops <= 2 and splits < word.count(name)
            checked += 1
    print("low multiplicity occurrences", checked)


def transport():
    rng = Random(4409)
    for w in [2, 3, 4]:
        labels = tuple(range(w))
        group = list(permutations(labels))
        correct = bad = 0
        for _ in range(128):
            sigma = rng.choice(group)
            # Baseline relabeling after each gap is independent of its toggle.
            charts = [rng.choice(group) for _ in range(9)]
            gaps = []
            for old, new in zip(charts, charts[1:]):
                gaps.append([tuple(new[step[old.index(i)]] for i in labels)
                             for step in (labels, sigma)])
            for bits in product(range(2), repeat=len(gaps)):
                image = charts[0]
                prediction = labels
                for options, bit in zip(gaps, bits):
                    image = apply(image, options[bit])
                    if bit:
                        prediction = apply(prediction, sigma)
                assert image == apply(prediction, charts[-1])
                if sum(bits) % factorial(w) == 0:
                    assert image == charts[-1]
                    correct += 1
                bad += image != charts[-1]
        print("width, zero residues, changes", w, correct, bad)

    # Six letters in S3 need not cancel without a common change.
    s, t = (1, 0, 2), (0, 2, 1)
    result = (0, 1, 2)
    for g in [s, s, s, s, s, t]:
        result = apply(result, g)
    assert result != (0, 1, 2)
    # Four appearances of two bits need not act as two independent letters.
    out = (0, 1, 2)
    for g in [s, t, s, t]:
        out = apply(out, g)
    assert out != (0, 1, 2) and apply(s, s) == apply(t, t) == (0, 1, 2)


if __name__ == "__main__":
    cuts()
    scales()
    transport()
