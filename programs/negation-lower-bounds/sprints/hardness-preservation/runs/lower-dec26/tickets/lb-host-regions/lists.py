"""Finite tests of learning and discharging in the joint small-coordinate case."""
from collections import Counter
from itertools import product
from random import Random
from prime import independent


def value(x, a, p):
    return sum(v*b for v, b in zip(x, a)) % p


def holds(x, arm, p):
    return all(value(x, a, p) == b for a, b in arm)


def check(x, clauses, p):
    return all(any(holds(x, arm, p) for arm in clause) for clause in clauses)


def scan(x, clauses, p, cap, counts):
    n = len(x)
    fixed, learned = set(), {}
    code, stages = [], []
    for _ in range(n+1):
        reserved = set()
        packed = []
        while True:
            for c, clause in enumerate(clauses):
                coords = sorted({i for arm in clause for a, _ in arm
                                 for i, entry in enumerate(a) if entry and i not in fixed})
                if not coords or reserved.intersection(coords):
                    continue
                # This test uses the coordinate span on fixed. The
                # learned linear span can be smaller and non-coordinate.
                parts = [tuple(tuple(v if i in fixed else 0 for i, v in enumerate(a))
                               for a, _ in arm) for arm in clause]
                known = [all(not independent(list(learned)+[u], p) for u in vs) for vs in parts]
                outcomes = {}
                for values in product((0, 1), repeat=len(coords)):
                    raw = list(x)
                    for j, bit in zip(coords, values):
                        raw[j] = bit
                    outcomes[values] = any(k and holds(raw, arm, p)
                                           for k, arm in zip(known, clause))
                if all(outcomes.values()):
                    counts["discharges"] += 1
                    continue
                learn = next((i for i, arm in enumerate(clause)
                              if not known[i] and holds(x, arm, p)), None)
                if learn is not None:
                    arm = clause[learn]
                    old = len(learned)
                    for (a, b), u in zip(arm, parts[learn]):
                        shift = (b - sum(x[i]*a[i] for i in coords)) % p
                        assert value(x, u, p) == shift
                        if independent(list(learned)+[u], p):
                            learned[u] = shift
                    assert old < len(learned) <= len(fixed)
                    code.append(("learn", learn, tuple(x[j] for j in coords)))
                    counts["learn"] += 1
                else:
                    assert outcomes[tuple(x[j] for j in coords)]
                    counts["dropped"] += known.count(False)
                    code.append(("take",))
                    reserved.update(coords)
                    packed.append((c, tuple(coords), tuple(outcomes.items())))
                break
            else:
                break
            if len(packed) == cap:
                stages.append(tuple(packed))
                counts["stops"] += 1
                return tuple(code), tuple(stages), None
        code.append(("end",))
        stages.append(tuple(packed))
        before = len(fixed)
        fixed.update(reserved)
        if len(fixed) == before:
            break
    # The terminal pass learns only a necessary true alternative.
    for clause in clauses:
        arms = []
        for arm in clause:
            if all(i in fixed for a, _ in arm for i, v in enumerate(a) if v):
                arms.append(arm)
        if any(holds(x, a, p) and all(not independent(list(learned)+[u], p)
                                      for u, _ in a) for a in arms):
            continue
        # Any clause that has unfixed positions is already discharged
        # by its learned small alternatives or needs no new information.
        if len(arms) < len(clause):
            continue
        chosen = next(i for i, arm in enumerate(clause) if holds(x, arm, p))
        before = len(learned)
        for a, b in clause[chosen]:
            if independent(list(learned)+[a], p):
                learned[a] = b
        assert len(learned) > before
        counts["terminal"] += 1
        code.append(("finish", chosen))
    counts["certificates"] += 1
    return tuple(code), tuple(stages), tuple(learned.items())


def main():
    rng = Random(558)
    words = list(product((0, 1), repeat=7))
    counts = Counter()
    for p in (3, 5):
        for _ in range(22):
            x0 = rng.choice(words)
            clauses = []
            for _ in range(rng.randrange(4, 10)):
                clause = []
                for j in range(rng.randrange(2, 5)):
                    inds = rng.sample(range(7), rng.choice([1, 2]))
                    arm = []
                    for _ in range(rng.choice([1, 1, 2])):
                        a = tuple(rng.randrange(1, p) if i in inds else 0 for i in range(7))
                        arm.append((a, value(x0, a, p) if not j else rng.randrange(p)))
                    clause.append(tuple(arm))
                rng.shuffle(clause)
                clauses.append(clause)
            passed = {x for x in words if check(x, clauses, p)}
            for cap in (1, 3, 5):
                seen = {}
                for x in passed:
                    code, stages, eq = scan(x, clauses, p, cap, counts)
                    assert seen.setdefault(code, (stages, eq)) == (stages, eq)
                    if eq is None:
                        continue
                    for y in words:
                        if holds(y, eq, p):
                            assert y in passed
                        counts["implications"] += 1
    print(dict(counts))


if __name__ == "__main__":
    main()
