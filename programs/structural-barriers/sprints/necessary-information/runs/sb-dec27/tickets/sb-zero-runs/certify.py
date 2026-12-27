"""Exact finite inverse lists and false-positive control for groups.md."""

from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

from walk import order

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sb-correction"))
from check import bits, decision, matched  # noqa: E402


def physical(mask):
    next_row = [0, len(mask)//2]
    for bit in mask:
        yield next_row[bit]
        next_row[bit] += 1
    assert next_row == [len(mask)//2, len(mask)]


def slots(t, n):
    return [t, n-1-t, t+1, n-2-t]


def gaps(word):
    return tuple(map(len, bytes(word).split(b"\x01")))


def source_positives(A, a):
    m, c = 1 << a, len(A)
    n, pivot = 5*m+4*c, 2*(m+c)
    for i, j in product(range(2*m), range(2*c)):
        parity = (bits(A[j//2], i//2) ^ i ^ j) & 1
        for one in range(m) if parity else [None]:
            word = bytearray(n)
            for k in (i, 2*m+j):
                word[k] = word[n-1-k] = 1
            if one is not None:
                word[pivot+one] = 1
            assert decision(A, a, word)
            yield word


def inverse(v, p, mask, row_slots, columns, pivot, m, tally):
    """Recover the bits required by the visits. A supplied bit must match v."""
    front = bytearray()
    for q, (live, group) in enumerate(zip(mask, row_slots, strict=True)):
        block = bytes(v[i] for i in group)
        if live:
            front.extend(block)
        elif any(block):
            tally["excluded changed"] += 1
            return None
        if any(block):
            break
    else:
        raise AssertionError("source positive must contain a hit")
    later = row_slots[q+1:]
    assert all(not v[i] for group in later for i in group)
    checks = bytearray()
    for live in mask[q+1:]:
        if live:
            checks.extend(bytes(4))
    tail = bytes(v[i] for i in columns)
    if v[pivot] != p or any(v[pivot+1:pivot+m]):
        tally["excluded payload"] += 1
        return None
    base = bytes(front) + tail
    s = bytes(front + checks) + tail
    g, g0 = gaps(s), gaps(base)
    assert len(g) == len(g0) == 5
    assert tuple(u-v for u, v in zip(g, g0)) == (0, 0, len(checks), 0, 0)
    # Negative control: withhold the first available check and perform it
    # just before requesting the marker. Same total, wrong gap.
    bad = bytes(front + checks[1:]) + tail + bytes(bool(checks))
    assert len(bad) == len(s)
    return s, bad


def twins(rows, length):
    signatures = [set() for _ in range(length)]
    for i, word in enumerate(rows):
        assert len(word) == length and sum(word) == 4
        for t, hit in enumerate(word):
            if hit:
                signatures[t].add(i)
    groups = defaultdict(list)
    for t, signature in enumerate(signatures):
        groups[frozenset(signature)].append(t)
    if not all(len(group) == 2 for group in groups.values()):
        return None
    return list(groups.values())


def verify_layout(values, live_slots, A, a):
    """Recover copies by incidence alone. Check one witness for the side labels."""
    m, c, n = 1 << a, len(A), 5*(1 << a)+4*len(A)
    pairs = twins(values, len(live_slots))
    assert pairs is not None
    vertex = {}
    for i, j in pairs:
        x, y = live_slots[i], live_slots[j]
        assert x+y == n-1
        vertex[i] = vertex[j] = min(x, y)
    edges = set()
    for word, color in values.items():
        i, j = sorted({vertex[k] for k, bit in enumerate(word) if bit})
        assert i < 2*m <= j
        j -= 2*m
        assert color == (bits(A[j//2], i//2) ^ i ^ j) & 1
        edges.add((i, j))
    assert edges == set(product(range(m, 2*m), range(2*c)))


def test(mask, A, B, a, tally):
    m, c = 1 << a, len(A)
    n, pivot = 5*m+4*c, 2*(m+c)
    row_slots = [slots(2*x, n) for x in physical(mask)]
    cols = [t for z in range(c) for t in slots(2*m+2*z, n)]
    live = [i for q, group in enumerate(row_slots) if mask[q] for i in group] + cols
    assert len(live) == 4*(m//2+c)
    values, delayed = {}, {}
    for v in source_positives(A, a):
        canonical = bytes(v[t] for t in live)
        for p in (0, 1):
            tally["tests"] += 1
            result = inverse(v, p, mask, row_slots, cols, pivot, m, tally)
            compatible = sum(canonical) == 4 and v[pivot] == p and not any(v[pivot+1:pivot+m])
            if not compatible:
                assert result is None
                continue
            s, bad = result
            assert s == canonical
            assert s not in values and bad not in delayed
            values[s] = delayed[bad] = p
            raw = bytearray(n)
            raw[pivot] = p
            for t, bit in zip(live, s, strict=True):
                raw[t] = bit
            assert decision(B, a, raw)
            for t, bit in zip(live, bad, strict=True):
                raw[t] = bit
            assert decision(B, a, raw) == (bad == s)
            tally["surviving"] += 1
            tally["delayed false positives"] += int(bad != s)
    assert Counter(values.values()) == Counter(delayed.values()) == {0: m*c, 1: m*c}
    verify_layout(values, live, A, a)
    assert twins(delayed, len(live)) is None
    tally["orders"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    tally = Counter()
    for a in (3, 4, 5):
        m = 1 << a
        pair = matched(a, 2 if a == 3 else 4, 1)
        if a == 3:
            masks = [[1, 0] + [int(i in H) for i in range(m-2)]
                     for H in combinations(range(m-2), m//2-1)]
        else:
            masks = [order(a, 91), [1, 0]*(m//2)]
        for mask in masks:
            for A, B in (pair, pair[::-1]):
                test(mask, A, B, a, tally)
        print("cumulative through", a, dict(tally))
