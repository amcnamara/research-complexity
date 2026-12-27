"""Functional tests for transfer.md. The source verdict is a specification."""

from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sb-correction"))
from check import bits, decision, matched, polynomials  # noqa: E402


def paired(slots, n):
    return [p for i in slots for p in (i, n-1-i)]


def fields(a, c, changed):
    m = 1 << a
    n, pivot = 5*m + 4*c, 2*(m+c)
    payload = list(range(pivot, pivot+m))
    prefix = paired([i for i in range(2*m) if i//2 in changed], n)
    deleted = set(prefix + payload)
    live = [i for i in range(n) if i not in deleted]
    return payload, prefix, live


def orders(a, c, changed):
    m = 1 << a
    n = 5*m + 4*c
    payload, prefix, live = fields(a, c, changed)
    rng = Random(91+a)
    canonical = list(range(n))
    yield "logical", canonical
    yield "backwards", canonical[::-1]
    yield "shuffled", rng.sample(canonical, n)
    # For successive front row slots, their matched copies occur a half field
    # away and the two kinds of slot alternate. Scatter column slots as well.
    scatter = [p for i in range(2*m) for p in (i, n-1-((i+m) % (2*m)))]
    for j in range(2*m, 2*(m+c)):
        for p in (j, n-1-j):
            scatter.insert(rng.randrange(len(scatter)+1), p)
    yield "interleaved", payload + scatter
    rng.shuffle(live)
    rng.shuffle(prefix)
    yield "deleted prefix", payload + prefix + live
    dropped = prefix + payload[1:]
    rng.shuffle(dropped)
    cut = len(dropped) - len(live)//2
    assert cut >= 0
    body = [s for i, pad in enumerate(dropped[cut:]) for s in (*live[2*i:2*i+2], pad)]
    yield "period 3", payload[:1] + dropped[:cut] + body


def evaluator(A, a, recovered, changed, name, order, counts):
    m, c = 1 << a, len(A)
    n, pivot = 5*m + 4*c, 2*(m+c)
    assert sorted(order) == list(range(n))
    payload, prefix, live = fields(a, c, changed)
    keep = set(live)
    suffix = [p for p in order if p in keep]
    layout = payload + prefix + suffix
    assert sorted(layout) == list(range(n))
    labels = ["L" if p in keep else "P" if p == pivot else "Z" for p in order]
    if name == "period 3":
        assert labels == ["P"] + ["Z"]*(n-1-3*len(live)//2) + list("LLZ")*(len(live)//2)
    if name == "deleted prefix":
        assert labels == ["P"] + ["Z"]*(n-1-len(live)) + ["L"]*len(live)
    # Column directory: number of required zeros before each event, then
    # the field number and logical signed index. Include a trailing gap.
    directory = []
    gap = 0
    for p in suffix:
        t = min(p, n-1-p)
        if t < 2*m:
            gap += 1
        else:
            directory.append((gap, int(p != t), t-2*m))
            gap = 0
    directory.append((gap, None, None))
    assert len(directory) == 4*c+1

    def converted(stream):
        it = iter(stream)
        p = 0
        for _ in payload:
            b = next(it, None)
            if b is None:
                return False
            p ^= b
        hit = None
        for i in prefix[::2]:
            b = next(it, None)
            if b is None or b != next(it, None) or (b and hit is not None):
                return False
            if b:
                hit = i
        if hit is None:
            counts["live runs"] += 1
            # One source slot per successive requesting cell. On a real
            # marker this test can reject short words by the source rule.
            virtual = [0] * n
            weight = 0
            for slot, tag in zip(order, labels):
                b = next(it, None) if tag == "L" else p if tag == "P" else 0
                if b is None:
                    return False
                weight += b
                if weight > 5:
                    return False
                virtual[slot] = b
            if next(it, None) is not None:
                return False
            if virtual[:2*m] != virtual[:-2*m-1:-1]:
                counts["bad row mirror sent"] += 1
            return decision(A, a, virtual)

        counts["changed runs"] += 1
        found = [None, None]
        for zeros, side, j in directory:
            for _ in range(zeros):
                if next(it, None) != 0:
                    return False
            if side is not None:
                b = next(it, None)
                if b is None or (b and found[side] is not None):
                    return False
                if b:
                    found[side] = j
        if next(it, None) is not None or found[0] is None or found[0] != found[1]:
            return False
        z, x = found[0]//2, hit//2
        entry = bits(A[z], x) if z <= a else recovered[x, z]
        return (entry ^ hit ^ found[0] ^ p) % 2 == 0

    return layout, converted


def controls(A, B, a, tally):
    m, c = 1 << a, len(A)
    n, pivot = 5*m + 4*c, 2*(m+c)
    _, recovered = polynomials(A, B, a, 3*a//4, Counter())
    changed = {x for x in range(m) if (x, a+1) in recovered}
    rng = Random(327)
    implementations = [evaluator(A, a, recovered, changed, name, order, tally)
                       for name, order in orders(a, c, changed)]

    def test(word):
        yes = decision(B, a, word)
        for layout, run in implementations:
            stream = [word[p] for p in layout]
            assert run(stream) == yes
            tally["ordinary"] += 1
            if yes:
                assert not run(stream[:-1]) and not run(stream + [0])
                tally["wrong length"] += 2

    for i, j, parity in product(range(2*m), range(2*c), range(2)):
        word = [0]*n
        word[pivot:pivot+m] = [rng.randrange(2) for _ in range(m)]
        word[pivot] ^= parity ^ (sum(word) % 2)
        t = 2*m+j
        for s in (i, t):
            word[s] = word[n-1-s] = 1
        test(word)
        if parity == 0:
            # Empty address, duplicate hit, sign mismatch, different rows
            # within and between branches, and mismatched column mirrors.
            for flips in ((i, n-1-i), (t, n-1-t), (i^1, n-1-(i^1)),
                          (t^1, n-1-(t^1)), (n-1-i, n-1-(i^1)),
                          (n-1-i, n-1-(i^2)), (n-1-i, n-1-(i^m)),
                          (n-1-t, n-1-(t^1)), (n-1-t, n-1-(2*m+(j+2) % (2*c)))):
                bad = word.copy()
                for s in flips:
                    bad[s] ^= 1
                assert not decision(B, a, bad)
                test(bad)
    for layout, run in implementations:
        word = [0]*n
        for s in (0, 2*m+2*a):
            word[s] = word[n-1-s] = 1
        positive = [word[p] for p in layout]
        assert run(positive)
        for length in range(n):
            assert not run(positive[:length])
            tally["proper prefixes"] += 1


def negative_control():
    """Predicting on unchanged positives alone can accept a malformed pair."""
    a = 4
    A, B = matched(a, 3, 6)
    m, c = 1 << a, len(A)
    n = 5*m+4*c
    # All U-front bits first. They must contain a one on any U-positive.
    U = list(range(m, 2*m))
    C = paired(list(range(m)), n)
    mirror = [n-1-i for i in U]
    cols = paired(list(range(2*m, 2*m+2*c)), n)
    payload = list(range(2*m+2*c, 2*m+2*c+m))
    order = U + C + mirror + cols + payload
    assert sorted(order) == list(range(n))
    # All C pairs were zero in the real prefix. The real suffix has
    # no U-front hit and two U-mirror hits. The zero column is selected.
    raw = [0]*n
    z = 2*m+2*a
    for t in (mirror[0], mirror[1], z, n-1-z):
        raw[t] = 1
    assert not decision(B, a, raw)
    suffix = [raw[p] for p in U+mirror+cols]
    # A predictor changes its instructions only after seeing all U-front
    # slots zero. It takes two live bits at the first C pair instead of
    # at the last two U-mirror positions. All U-positives keep exact labels.
    incorrect = U + C[:2] + mirror[:-2] + cols
    virtual = [0]*n
    for t, bit in zip(incorrect, suffix, strict=True):
        virtual[t] = bit
    assert sum(virtual) == 4 and decision(A, a, virtual)
    assert virtual[0] == virtual[-1] == 1
    print("weakened test: real negative maps to a changed-row positive")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    negative_control()
    totals = Counter()
    for a in (4, 5, 6):
        pair = matched(a, 3, Random(a).getrandbits(1 << (a-2)), mixed=True)
        controls(*pair, a, totals)
        controls(*pair[::-1], a, totals)
        print("cumulative through", a, dict(totals))
