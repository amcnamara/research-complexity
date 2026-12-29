"""Check the first completed block and paired interventions, with no proof oracle."""

from collections import Counter
from itertools import combinations, product
from random import Random

from selector import descriptions

stats = Counter()


def recognizes(x, j, h):
    return x[j+1:j+h+1] == (1-x[j],)*h


def detect(a, j, tgt, h):
    w, d = list(descriptions(a, [j], h))[1]
    assert w[j] != d[j]
    assert next(t for t in tgt if recognizes(w, t, h)) == j
    for s in tgt:
        if s > j+h:
            assert w[s] == a[s-h]
            assert next(t for t in tgt if t+h < s and recognizes(w[:s], t, h)) == j
            stats["far forecasts"] += 1
    stats["visible first blocks"] += 1


def short(m, r, h):
    # Smaller h exercises the local recovery rule even for distant pairs.
    # Keep all payloads satisfying (7). Do not assume the density estimate.
    tgt = range(m-r, m)
    assert 2*r <= m
    k = m+h
    labels = [a for a in product((0, 1), repeat=m)
              if all(len(set((a+a[:h])[j+1:j+h])) == 2 for j in tgt)]
    n = len(labels)
    assert n
    stats["short labels"] += n
    tests = [[] for _ in range(k)]
    leaves = [[] for _ in range(n)]
    for q, a in enumerate(labels):
        for j in tgt:
            detect(a, j, tgt, h)
        for w, d in descriptions(a, tgt, h):
            zeros = ()
            for t in range(k):
                if d[t]:
                    tests[t].append((q, zeros))
                if not w[t]:
                    zeros += (t,)
            leaves[q].append(zeros)

    one = (1 << n)-1

    def dot(supply, zeros, v):
        for i in zeros:
            v &= supply[i]
        return v

    def produce(supply, t):
        val = 0
        for q, zeros in tests[t]:
            val |= dot(supply, zeros, one & (-1 << q))
        return val

    def run(clamps):
        supply = []
        changed = one
        for t in range(k):
            usual = produce(supply, t)
            if t in clamps:
                forced = supply.copy()
                # Match consecutive sources to consecutive targets.
                forced[t-tgt.start] = clamps[t]*one
                d = produce(forced, t)
                changed &= usual ^ d
            else:
                d = usual
            supply.append(one ^ d)
        failures = cumulative = 0
        for q, terms in enumerate(leaves):
            for zeros in terms:
                cumulative |= dot(supply, zeros, one)
            failures |= cumulative ^ ((1 << (q+1))-1)
        if len(clamps) < 2:
            assert not failures
        else:
            assert failures & ~changed == 0
        return supply, changed, failures

    run({})
    for j in tgt:
        for c in range(2):
            run({j: c})
    for c, e in product(range(2), repeat=2):
        seen = {}
        for j, t in combinations(tgt, 2):
            out, changed, failures = run({j: c, t: e})
            stats["joint trials"] += 1
            stats["joint rank slots"] += n
            stats["joint effective twice"] += changed.bit_count()
            stats["joint wrong reverse ranks"] += failures.bit_count()
            for q in range(n):
                if changed >> q & 1:
                    w = tuple(o >> q & 1 for o in out)
                    # A repeated word must be from the same set of targets.
                    assert seen.setdefault(w, (j, t)) == (j, t)


def long():
    rng = Random(134711)
    for r in (16, 31, 64, 127, 256, 511):
        m = 2*r+4
        tgt = range(m-r, m)
        h = (r-1).bit_length()+8
        for _ in range(40):
            a = (0, 0, 0, 1) + tuple(rng.randrange(2) for _ in range(m-4))
            b = a+a[:h]
            if not all(len(set(b[j+1:j+h])) == 2 for j in tgt):
                stats["inadmissible sampled payloads"] += 1
                continue
            stats["admissible sampled payloads"] += 1
            for j in rng.sample(tgt, 3):
                detect(a, j, tgt, h)


if __name__ == "__main__":
    short(10, 5, 3)
    short(12, 6, 4)
    long()
    for key, value in sorted(stats.items()):
        print(key, value)
