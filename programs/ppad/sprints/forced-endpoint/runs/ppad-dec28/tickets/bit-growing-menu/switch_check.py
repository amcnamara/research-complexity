"""Check recovery of whole-term witnesses on a fixed, overlapping family.

Represent a literal by a signed one-based variable number. A restriction
uses -1 for a live bit. A path stores every query in a group, even after
the actual answers have already falsified its term.
"""
from functools import cache
from itertools import product
from math import comb

DNFS = (
    ((1, -2, 3), (2, -4), (5, 1), (-3, 6)),
    ((-2, 5), (1, 3, -6), (-4, -5)),
    ((-1, 2), (-3, -5), (4, 6)),
    ((2, 3, 5), (4, -1), (-5, -6)),
)
N = 6
STAR = -1


def idx(lit):
    return abs(lit) - 1


def val(lit):
    return int(lit > 0)


def set_bits(rho, names, values):
    out = list(rho)
    for j, b in zip(names, values, strict=True):
        out[j] = b
    return tuple(out)


def first_live(f, rho):
    return next((term for term in DNFS[f]
                 if all(rho[idx(lit)] in (STAR, val(lit)) for lit in term)), ())


def first_true(f, rho):
    return next(term for term in DNFS[f]
                if all(rho[idx(lit)] == val(lit) for lit in term))


@cache
def depth_and_values(f, rho):
    if STAR not in rho:
        return 0, frozenset([bool(first_live(f, rho))])
    best = N + 1
    for j, v in enumerate(rho):
        if v != STAR:
            continue
        left, right = (depth_and_values(f, set_bits(rho, [j], [a])) for a in (0, 1))
        values = left[1] | right[1]
        if len(values) == 1:
            return 0, values
        best = min(best, 1 + max(left[0], right[0]))
    return best, values


@cache
def long_path(f, rho, need):
    """One canonical path reaching need, through the last whole term."""
    if need <= 0:
        return ()
    term = first_live(f, rho)
    pos = tuple(i for i, lit in enumerate(term) if rho[idx(lit)] == STAR)
    if not pos:
        return None
    names = [idx(term[i]) for i in pos]
    for b in product((0, 1), repeat=len(pos)):
        nxt = set_bits(rho, names, b)
        rest = long_path(f, nxt, need-len(pos))
        if rest is not None:
            return ((term, pos, b),) + rest
    return None


def paths(rho, level):
    f = next((j for j in range(len(DNFS))
              if depth_and_values(j, rho)[0] >= level), None)
    if f is None:
        yield ()
        return
    canonical = long_path(f, rho, level)
    assert canonical is not None
    names = [idx(term[i]) for term, pos, _ in canonical for i in pos]
    assert level <= len(names) <= level + 2 and len(names) == len(set(names))
    for actual in product((0, 1), repeat=len(names)):
        assignment = set_bits(rho, names, actual)
        for tail in paths(assignment, level):
            yield ((f, canonical, actual),) + tail


def encode(rho, path):
    marked = list(rho)
    records = []
    for f, groups, actual in path:
        rec = []
        for term, pos, b in groups:
            for i in pos:
                j = idx(term[i])
                assert marked[j] == STAR
                marked[j] = val(term[i])
            rec.append((pos, b))
        # Group and block ends are implicit in this nested data.
        records.append((f, tuple(rec), actual))
    return tuple(marked), tuple(records)


def recover(marked, records):
    used = []
    work = marked
    for f, rec, actual in records:
        names = []
        for pos, b in rec:
            term = first_true(f, work)
            batch = [idx(term[i]) for i in pos]
            names += batch
            work = set_bits(work, batch, b)
        work = set_bits(work, names, actual)
        used += names
    assert len(set(used)) == len(used)
    return set_bits(work, used, [STAR] * len(used))


def run(level):
    long = different = multi = 0
    for rho in product((STAR, 0, 1), repeat=N):
        for path in paths(rho, level):
            marked, records = encode(rho, path)
            assert recover(marked, records) == rho
            ids = [f for f, _, _ in path]
            assert ids == sorted(ids)
            total = sum(len(a) for _, _, a in path)
            assert len(ids)*level <= total
            assert comb(len(DNFS) + len(ids) - 1, len(ids)) <= 2**(len(DNFS) + total)
            long += bool(path)
            multi += len(records) > 1
            different += any(tuple(bit for _, block in gs for bit in block) != a
                             for _, gs, a in records)
    assert different and long
    print("threshold", level, "nonempty paths", long, "multiple blocks", multi,
          "different actual and canonical branches", different)


if __name__ == "__main__":
    for threshold in (1, 2, 3):
        run(threshold)
