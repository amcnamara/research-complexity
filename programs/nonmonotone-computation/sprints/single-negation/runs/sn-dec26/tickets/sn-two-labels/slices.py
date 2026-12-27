"""A genuine missed column with many right supports per left prime."""
from functools import lru_cache
from itertools import combinations
from math import comb
from random import Random

from circuits import build, planes
from checks import Positive, decide, omissions, profile, threshold
from compiler import Table, supports


PAIRS = list(combinations(range(4), 2))


def indispensable(b, proofs, outside, left, right, keep):
    # No extra labels. Test individual incidences against *all* other
    # sublists simultaneously, using the actual columns in the DAG.
    l, r = [Table(proofs[v], outside[v], keep, True) for v in (left, right)]
    tag = 1 << (16*b)
    pairs = {(p, q) for p in l.rows for q in r.rows if keep(tag | p | q)}
    valid = {(i, q) for i in l.c for q in r.rows if all((p, q) in pairs for p in l.cols[i])}
    assert len(valid) == 12*b**3
    forced = set()
    for p, q in pairs:
        x = p | q
        assert [u for u in l.rows if not u & ~x] == [p]
        assert [v for v in r.rows if not v & ~x] == [q]
        # With only q enabled, which proofs pass the right-prime test?
        possible = [v for v in r.rows
                    if all(q in r.cols[j] for j in r.c if v in r.cols[j])]
        assert possible == [q]
        hits = {(i, q) for i in l.c if p in l.cols[i] and (i, q) in valid}
        assert hits
        if len(hits) == 1:
            forced.update(hits)
    assert forced == valid


def instance(b, m, full):
    # Two sides of 4b choices, 8b probe tags, main tag, then 2m shared bits.
    c = Positive(16*b + 1 + 2*m)
    sides = [list(range(2 + i*4*b, 2 + (i+1)*4*b)) for i in range(2)]
    probes = [[u + 8*b for u in side] for side in sides]
    tag = 2 + 16*b
    extra = list(range(tag+1, tag+1+2*m))
    factors = [c.fold("&", extra), threshold(c, extra, m)]

    def groups(side):
        return [c.fold("|", side[j*b:j*b+b]) for j in range(4)]

    def choices(g):
        return [c.add("&", g[a], g[d]) for a, d in PAIRS]

    left, right = [c.add("&", c.fold("|", choices(groups(side))), f)
                   for side, f in zip(sides, factors)]
    join = c.add("&", left, right)
    high = c.fold("|", [c.add("&", join, tag)] +
                  [c.add("&", v, probe) for v, tags in zip((left, right), probes)
                   for probe in tags])
    root = c.add("&", high, 1)  # high cofactor at the NOT output
    bare = len(c.gates)
    # Build separate private cones for the guard and the positive completion.
    gx, gy = [groups(side) for side in sides]
    agree = threshold(c, [c.add("&", u, v) for u, v in zip(gx, gy)], 2)
    guard = c.fold("|", [c.add("&", tag, agree)] +
                   [c.add("&", probe, t) for side, tags in zip(sides, probes)
                    for probe, t in zip(tags, omissions(c, side, 2))])
    common = [c.fold("&", extra), threshold(c, extra, m)]
    px, py = [choices(g) for g in [gx, gy]]
    apart = c.fold("|", [c.add("&", p, q) for i, p in enumerate(px)
                          for j, q in enumerate(py) if i != j])
    positive = [c.fold("&", [tag, common[0], apart])]
    for side, tags, g, f in zip(sides, probes, (gx, gy), common):
        other = [c.fold("|", g[:i] + g[i+1:]) for i in range(4)]
        positive.extend(c.fold("&", [t, f, u, other[j//b]])
                        for j, (u, t) in enumerate(zip(side, tags)))
    completion = c.fold("|", positive)
    low = c.add("&", guard, completion)
    end = c.add("|", root, low)

    @lru_cache(maxsize=20000)
    def guard_low(v):
        mask = (1 << (4*b))-1
        x, y = v & mask, (v >> (4*b)) & mask
        group = (1 << b)-1
        if v >> (16*b) & 1:
            same = sum(bool(x & (group << j*b)) and bool(y & (group << j*b))
                       for j in range(4))
            if same >= 2:
                return False
        for i in range(8*b):
            if v >> (8*b+i) & 1 and ((x if i < 4*b else y)
                                     & ~(1 << (i % (4*b)))).bit_count() >= 2:
                return False
        return True

    def keep(v):
        return guard_low(v & ((1 << (16*b+1))-1))

    src = Positive(c.n)
    src.gates = dict(list(c.gates.items())[:len(c.gates) if full else bare])
    top = end if full else root
    counts = profile(src, top, keep)
    assert all(counts[t] == (6*b*b, 4*b, 0) for t in (left, right))
    assert counts[join] == (1, 1, 1)
    assert decide(src, counts, 4*b-1) is None
    missed, cols = decide(src, counts, 4*b)
    assert missed == 1 and {left, right, join} <= cols
    proofs, outside = supports(src, top)
    if m == 0:
        indispensable(b, proofs, outside, left, right, keep)
    assert len(proofs[left]) == 6*b*b
    assert len(proofs[right]) == 6*b*b*comb(2*m, m)
    assert all((q & ~p).bit_count() == 2 for p in proofs[left] for q in proofs[right])
    return (src, top, keep, left, right, join, cols), (c, high, guard, completion, apart)


def sample(n, b, m):
    if (b, m) in [(1, 0), (1, 1)]:
        return planes(n)
    rng = Random(261226 + b*100 + m)
    words = [0, (1 << n)-1]
    shared = ((1 << (2*m))-1) << (16*b+1)
    # All matching two-group sets, all clones enabled, followed by true pairs.
    for i, j in PAIRS:
        pattern = ((1 << (i*b)) | (1 << (j*b))) * ((1 << b)-1)
        word = pattern | (pattern << (4*b)) | shared | (1 << (16*b))
        words.extend([word, word | (1 << (4*b + next(k for k in range(4) if k not in (i, j))*b))])
    words.extend(rng.getrandbits(n) | (shared if i % 2 else 0) for i in range(1024))
    return [sum(((v >> j) & 1) << i for i, v in enumerate(words))
            for j in range(n)], (1 << len(words))-1


def check(b, m, full=False):
    case, reference = instance(b, m, full)
    c, high, guard, completion, apart = reference
    inputs, ones = sample(c.n, b, m)
    ref = c.evaluate(inputs, ones)
    assert ((ref[high] & ~ref[guard]) | (ref[guard] & ref[completion])) == ref[completion]
    want = ref[apart]
    for wire in inputs[16*b+1:]:
        want &= wire
    for use_columns in (False, True):
        out, bit, root, _, sizes, width, cost = build(case, use_columns)
        answers = out.evaluate(inputs, ones)
        assert answers[root] == ref[completion] and answers[bit] == want
        assert width == len(sizes) == 4*b
        assert all(size == 3*b*b*comb(2*m, m) for size, _ in sizes)
        if m == 0:
            assert all(size == kept for size, kept in sizes)
        if m == 5:
            assert all(size > kept for size, kept in sizes)
    print("b,m", b, m, "binary", len(c.gates), "width", width,
          "list sizes", sorted(set(sizes)), "words", ones.bit_length(), "full DAG", full)


if __name__ == "__main__":
    for b, m in [(1, 0), (1, 1), (2, 0), (3, 0), (1, 3), (1, 5), (2, 2)]:
        check(b, m, full=(b, m) == (1, 0))
