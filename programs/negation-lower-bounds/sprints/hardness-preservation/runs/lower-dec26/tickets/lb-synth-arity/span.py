"""Finite checks of span.md. Units are rational with a common denominator."""
from itertools import product


def masses(r, weights):
    return [sum(w for i, w in enumerate(weights) if x >> i & 1) for x in range(1 << r)]


def tables(r):
    cube = range(1 << r)
    # Build all upward-closed sets by adjoining one principal upset at a time.
    fs = {0}
    for x in cube:
        upset = sum(1 << y for y in cube if x & y == x)
        fs.update([f | upset for f in fs])
    return fs


def compare(weights, a, span, stats, fs=()):
    """Compute all flags. The last gate depends only on their count and the input."""
    r = len(weights)
    xset = range(1 << r)
    v = masses(r, weights)
    t, spend = 0, 0
    for b in sorted(weights):
        if spend + b > span:
            break
        t += 1
        spend += b
    stats["gates"] += 1
    stats["reduced span"] += t < span // min(weights) if weights and min(weights) else 0
    stats["zero weights"] += 0 in weights
    if t == r:
        stats["direct"] += 1
        return
    assert b > 0 and spend <= span < spend + b
    assert span + sum(max(0, b - w) for w in weights) < (t+1)*b
    residuals = masses(r, [max(0, w-b) for w in weights])
    count = r+t+2
    cap = r+1
    assert count <= 2*r+1
    aux = []
    for x in xset:
        flags = sum(residuals[x] >= a+(j-r)*b for j in range(count))
        aux.append(flags)
        z = flags + x.bit_count()
        assert v[x] < a or z >= cap
        assert v[x] > a+span or z <= cap+t
        stats["words"] += 1
        stats["ties"] += v[x] in (a, a+span)
        stats["clip"] += flags in (0, count)
    for f in fs:
        answer = [(f >> x) & 1 for x in xset]
        if any((v[x] < a and answer[x]) or (v[x] > a+span and not answer[x]) for x in xset):
            continue
        stats["rules"] += 1
        last = [[x.bit_count()+k > cap+t or (x.bit_count()+k >= cap and answer[x])
                 for k in range(count+1)] for x in xset]
        # All formal flag patterns, compressed by their Hamming weight.
        for x in xset:
            assert last[x][aux[x]] == answer[x]
            assert last[x] == sorted(last[x])
            for k, bit in enumerate(last[x]):
                z = k + x.bit_count()
                assert (z >= cap if bit else z <= cap+t)
                assert not bit or all(last[x | (1 << i)][k] for i in range(r))
            stats["last inputs"] += 1 << count


def run():
    stats = dict.fromkeys(("gates", "direct", "words", "ties", "clip", "rules",
                           "last inputs", "zero weights", "reduced span"), 0)
    for r in range(4):
        fs = tables(r)
        for weights in product((0, 2, 3, 5), repeat=r):
            for span in range(0, 9):
                for a in range(-span-1, sum(weights)+2):
                    compare(weights, a, span, stats, fs)
    fs = tables(4)
    assert len(fs) == 168
    for weights in ((2, 3, 3, 4), (0, 1, 5, 7), (1, 2, 2**256, 2**256+5)):
        pivots = set(masses(4, weights))
        for span in (0, 1, 2, 3, 5, 10, 2**128):
            for a in {v + shift for v in pivots for shift in (-span, -1, 0, 1)}:
                compare(weights, a, span, stats, fs)
    assert min(stats.values()) > 0
    return stats


if __name__ == "__main__":
    print(run())
