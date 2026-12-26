"""Replay the scan for exact vector targets on planted binary words."""
from collections import Counter
from itertools import product
from random import Random
from prime import independent


def value(x, row, p):
    return sum(a*b for a, b in zip(x, row)) % p


def satisfies(x, atom, p):
    return all(value(x, row, p) == z for row, z in atom)


def accepts(x, clauses, p):
    return all(any(satisfies(x, a, p) for a in clause) for clause in clauses)


def fresh(atom, known, p):
    return next(((r, z) for r, z in atom if independent(known + [r], p)), None)


def scan(x, clauses, p, w, cap):
    # Every equation in a learned true alternative is true on x, so
    # span membership suffices to check its implication along this run.
    fixed, transcript, projections, learned = [], [], [], []
    for i in range(w-1):
        base = list(fixed)
        packed = []
        while True:
            candidate = None
            for j, clause in enumerate(clauses):
                old = [a for a in clause if fresh(a, base, p) is None]
                rest = [a for a in clause if a not in old]
                if len(rest) < 2:
                    continue
                if any(fresh(a, learned, p) is None and satisfies(x, a, p) for a in old):
                    continue
                pick = [fresh(a, fixed, p) for a in rest]
                if None not in pick:
                    candidate = j, old, pick
                    break
            if candidate is None:
                break
            j, old, pick = candidate
            yes = next((a for a in old if satisfies(x, a, p)), None)
            if yes is not None:
                before = len(learned)
                for row, z in yes:
                    if independent(learned + [row], p):
                        learned.append(row)
                assert before < len(learned) <= len(base)
                transcript.append(clauses[j].index(yes))
                continue
            transcript.append(-1)
            assert any(value(x, row, p) == z for row, z in pick)
            fixed.extend(row for row, _ in pick)
            assert independent(fixed, p)
            packed.append(pick)
            projections.append((i, j, tuple(pick)))
            if len(packed) >= cap:
                return tuple(transcript), tuple(projections), None
        for clause in clauses:
            if any(fresh(a, fixed, p) is None and satisfies(x, a, p) for a in clause):
                continue
            assert sum(fresh(a, fixed, p) is not None for a in clause) <= w - i - 1
        transcript.append(-2)
    forced = []
    for clause in clauses:
        if any(fresh(a, fixed, p) is None and satisfies(x, a, p) for a in clause):
            continue
        rest = [a for a in clause if fresh(a, fixed, p) is not None]
        assert len(rest) == 1 and satisfies(x, rest[0], p)
        forced.extend(rest[0])
    return tuple(transcript), tuple(projections), forced + [
        (r, value(x, r, p)) for r in fixed]


def main():
    rng = Random(407)
    words = list(product(range(2), repeat=8))
    counts = Counter()
    for p in (3, 5, 7):
        for _ in range(32):
            anchor = rng.choice(words)
            clauses = []
            for _ in range(rng.randint(3, 9)):
                clause = []
                regions = rng.sample(range(4), rng.choice([2, 3, 4]))
                for index, region in enumerate(regions):
                    atom = []
                    for _ in range(rng.choice([1, 1, 2])):
                        row = [0]*8
                        a = rng.randrange(1, p*p)
                        row[region*2:region*2+2] = divmod(a, p)
                        z = value(anchor, row, p) if not index else rng.randrange(p)
                        atom.append((tuple(row), z))
                    clause.append(tuple(atom))
                rng.shuffle(clause)
                clauses.append(clause)
            winners = {x for x in words if accepts(x, clauses, p)}
            for cap in (1, 2, 4):
                observed = {}
                for x in winners:
                    code, projected, fixed = scan(x, clauses, p, 4, cap)
                    assert observed.setdefault(code, projected) == projected
                    counts["learn events"] += sum(symbol >= 0 for symbol in code)
                    if fixed is None:
                        counts["early"] += 1
                    else:
                        counts["low"] += 1
                        assert satisfies(x, fixed, p)
                        for y in words:
                            if satisfies(y, fixed, p):
                                assert y in winners
                            counts["checks"] += 1
    assert len(counts) == 4 and min(counts.values()) > 0
    print(dict(counts))


if __name__ == "__main__":
    main()
