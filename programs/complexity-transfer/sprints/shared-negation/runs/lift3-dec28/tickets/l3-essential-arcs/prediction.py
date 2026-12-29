"""Exact integer checks of the asymmetric erasure and prediction argument."""

from collections import Counter
from itertools import combinations, product
from random import Random

stats = Counter()


def matchings(coords):
    if not coords:
        yield ()
        return
    i, *tail = coords
    yield from matchings(tail)
    for j in tail:
        for edges in matchings([x for x in tail if x != j]):
            yield ((1 << i, 1 << j),) + edges


def patterns(n, i, j):
    # i,j are place values, i>j. Rows in 'triggers' ignore the digit j.
    # Rows in 'effective' come instead from the clamped positive DNF.
    triggers, effective = [], []
    for x in range(n):
        triggers.append(sum(1 << y for y in range(n)
                            if x & i and not y & i and y & j
                            and (x ^ y) < 2*i and x & ~y & -(2*j) == i))
        effective.append(sum(1 << y for y in range(x+1)
                             if y & j and ((x & ~y) & ~i) < 2*j))
    return triggers, effective


def family(n, S, masks, edges):
    # In each polarity use its own orientation of the entire list.
    # Each oriented case is checked even when its trial has repetitions.
    size = S.bit_count()
    count = {}
    for i, j in edges:
        pred, trial = masks[i, j]
        hits = errors = attempts = erased = 0
        for x in range(n):
            fire = bool(pred[x] & S)
            if fire:
                attempts |= 1 << x
            if not (S >> x & 1):
                continue
            changed = (not x & j) and bool(trial[x] & S)
            assert bool(changed) == (fire and not x & j)
            if x & i and x & j:
                hits += 1
                if not fire:
                    erased |= 1 << (x ^ i)
            elif changed:
                errors |= 1 << x
        count[i, j] = (attempts, errors, erased, hits)
    return size, count


def run(k, sets, samples=None):
    n = 1 << k
    all_edges = [(1 << i, 1 << j) for j, i in combinations(range(k), 2)]
    masks = {edge: patterns(n, *edge) for edge in all_edges}
    choices = list(matchings(list(reversed(range(k)))))
    choices.remove(())
    for S in sets:
        d, entries = family(n, S, masks, all_edges)
        stats["word sets"] += 1
        here = choices if samples is None else samples(choices)
        for edges in here:
            occupied = S
            capital = [1]*n
            total = err = abstain = 0
            for edge in edges:
                i, j = edge
                pred, errors, erased, hits = entries[edge]
                assert not (occupied & erased)
                occupied |= erased
                total += hits
                err += errors.bit_count()
                abstain += erased.bit_count()
                for x in range(n):
                    capital[x] *= (3 if x & j else 1) if pred >> x & 1 else 2
            r = len(edges)
            assert sum(capital) == n << r
            assert (total-abstain-2*err) << r <= sum(
                capital[x] for x in range(n) if S >> x & 1)
            assert (4*total-r*d)**2 <= 3*r*d*(n-d)
            assert total <= 2*n-d+2*err
            stats["set and matching pairs"] += 1
            stats["erasures"] += abstain
            stats["predictions missed"] += err
            stats["predictions correct"] += total-abstain


def trial_budget(k, rng):
    # Random monotone DAGs on a chain. A positive cone is the OR over
    # a table of thresholds on the raw rank and selected earlier outputs.
    n = 1 << k
    edges = [(i, j) for i, j in combinations(range(k), 2)]
    for _ in range(45):
        tables = [[(rng.randrange(n), rng.randrange(1 << j))
                   for _ in range(3*j)] for j in range(k)]

        def record(q, fault):
            out = 0
            word = 0
            for j, table in enumerate(tables):
                supplied = out
                if fault and fault[1] == j:
                    i, _, c = fault
                    supplied = (out & ~(1 << i)) | (c << i)
                val = any(q >= cut and req & ~supplied == 0
                          for cut, req in table)
                word |= val << j
                out |= (1-val) << j
            return word

        honest = [record(q, None) for q in range(n)]
        # Across all trials of one polarity, if a changed word is
        # reused its target must be the same. Same-target repetitions
        # are allowed here because this chain is not selected by guards.
        for c in (0, 1):
            seen = {}
            for i, j in edges:
                for q in range(n):
                    w = record(q, (i, j, c))
                    stats["ordinary trial points"] += 1
                    if w == honest[q]:
                        continue
                    stats["effective trial points"] += 1
                    assert w >> j & 1 == c
                    assert (w ^ honest[q]) & ((1 << j)-1) == 0
                    assert seen.setdefault(w, j) == j


if __name__ == "__main__":
    for k in (2, 3, 4):
        run(k, range(1 << (1 << k)))
    rng = Random(628)
    run(8, (rng.getrandbits(256) for _ in range(64)), lambda c: rng.sample(c, 16))
    for k in range(3, 8):
        trial_budget(k, rng)
    for name, freq in sorted(stats.items()):
        print(name, freq)
