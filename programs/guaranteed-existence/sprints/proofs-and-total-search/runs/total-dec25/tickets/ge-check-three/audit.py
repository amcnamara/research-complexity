"""Replay ge-check-three from the repository. Python 3.12+, assertions enabled."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import prod
from pathlib import Path
from runpy import run_path
from subprocess import check_output
from tempfile import TemporaryDirectory


PIN = "687def1de032af7963a4922f810d037e20fb9f50"
SOURCE = "programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary/degree.py"
DIGEST = "dd24e1305941db2006d9adbed2e8ddf2370b2d0c8764c610d2376371d67b503f"


def read_generator():
    data = check_output(["git", "show", f"{PIN}:{SOURCE}"])
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError("unexpected pinned source")
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "degree.py"
        path.write_bytes(data)
        return run_path(str(path))["clauses"]


def walsh(cube):
    """Use independent coordinates 2x-1. Return coefficients times 2^width."""
    assert len(dict(cube)) == len(cube)
    for size in range(len(cube) + 1):
        for subset in combinations(cube, size):
            yield frozenset(v for v, _ in subset), prod(2*b-1 for _, b in subset)


def line(cubes, width, free=None):
    """Exact row elimination. Solve for all coefficients as intercept + slope*z.

    The optional free column has coefficient z. The last two matrix positions
    encode the constant and linear terms on the right side. Return None on
    inconsistency, and fail if an unexpected column is free.
    """
    count = len(cubes)
    system = defaultdict(dict)
    system[frozenset()][count] = Q(2**width)
    for i, cube in enumerate(cubes):
        assert len(cube) == width
        for key, val in walsh(cube):
            if i == free:
                system[key][count+1] = Q(-val)
            else:
                system[key][i] = Q(val)

    basis = {}
    for row in sorted(system.values(), key=len):
        while row:
            i = min(row)
            if i >= count:
                return None
            factor = row[i]
            if i not in basis:
                basis[i] = {k: v/factor for k, v in row.items()}
                break
            for k, v in basis[i].items():
                row[k] = row.get(k, 0) - factor*v
                if not row[k]:
                    del row[k]
    assert len(basis) == count - int(free is not None)
    answer = [(Q(0), Q(0))] * count
    if free is not None:
        answer[free] = (Q(0), Q(1))
    for i, row in sorted(basis.items(), reverse=True):
        answer[i] = tuple(row.get(count+k, Q(0)) -
                          sum(v*answer[j][k] for j, v in row.items() if i < j < count)
                          for k in (0, 1))
    return answer


def check_identity(terms, width):
    total = Counter()
    for cube, weight in terms:
        assert len(cube) <= width
        for key, val in walsh(cube):
            total[key] += weight * val * 2**(width-len(cube))
    assert {k: c for k, c in total.items() if c} == {frozenset(): 2**width}


def odd_cycle(n):
    # Equality chain with a reversed last triangle edge.
    cubes = [frozenset(((i, b), (i+1, 1-b))) for i in range(1, n) for b in (0, 1)]
    cubes += [frozenset(((n-2, b), (n, b))) for b in (0, 1)]
    assert line(cubes, 2) is None
    cubes += [frozenset(((1, 1), (3, b))) for b in (0, 1)]
    solution = line(cubes, 2)
    weights = [w for w, _ in solution]
    assert all(w.denominator == 1 for w in weights)
    assert sum(map(abs, weights)) == 4*n-2
    check_identity(zip(cubes, weights), 2)


def fix_rows(t):
    return [s for k in range(t) for s in (
        {f"a{k}", f"c{k}"}, {f"b{k}", f"c{k}"}, {f"a{k}", f"b{k}", f"a{k+1}"})]


def unpad(cube):
    return frozenset((x, b) for x, b in cube if not x.startswith("p"))


def degree_four(cubes, t):
    """Use c_i in rows one and two together, and a_(i+1) in row three."""
    groups = defaultdict(list)
    for cube in cubes:
        groups[unpad(cube)].append(cube)

    def emit(name, left, right):
        # One pair of endpoint refinements for the whole run of rows.
        for base in groups[frozenset({(name, 1)})]:
            yield base | ({(f"y{left}", 1)} if left else set()), 1
            if right < 3*t:
                yield base | {(f"y{right}", 1)}, -1
        for k in range(left, right):
            for direction in (1, 0):
                if not direction and (k == 0 or k+1 == 3*t):
                    continue
                target = {(name, 0)}
                if k:
                    target.add((f"y{k}", direction))
                if k+1 < 3*t:
                    target.add((f"y{k+1}", 1-direction))
                for cube in groups[frozenset(target)]:
                    yield cube, 2*direction-1

    for i in range(t):
        yield from emit(f"c{i}", 3*i, 3*i+2)
        yield from emit(f"a{i+1}", 3*i+2, 3*i+3)


def check(generator, t):
    # Ignore parent weights, block labels, projection and checking code.
    cubes = sorted(generator(fix_rows(t)), key=lambda u: sorted(u))
    counts = Counter(v for u in cubes for v, _ in u)
    assert len(counts) == 18*t+4 and max(counts.values()) == 16
    assert len(set(cubes)) == len(cubes) == 40*t-2
    assert all(len(u) == len(dict(u)) == 3 for u in cubes)
    free = next(i for i, u in enumerate(cubes) if unpad(u) == {("a0", 1)})
    solution = line(cubes, 3, free)
    assert all(a.denominator == b.denominator == 1 for a, b in solution)
    assert solution[free] == (0, 1)

    def measure(z):
        weights = [a + z*b for a, b in solution]
        check_identity(zip(cubes, weights), 3)
        if z == 2:
            assert all(weights)
            assert sum(abs(int(w)).bit_length()+1 for w in weights) <= len(cubes)*(t+3)
        return sum(map(abs, weights))

    # Convexity on the integer line makes the neighbor check sufficient.
    best = measure(0)
    assert best < min(measure(1), measure(-1))
    assert 3*best + 1 >= 2**t
    rational = measure(Q(1, 3))
    assert rational <= len(cubes)
    high = list(degree_four(cubes, t))
    allowed = set(cubes)
    for u, w in high:
        assert abs(w) == 1 and 3 <= len(u) <= 4
        assert any(frozenset(s) in allowed for s in combinations(u, 3))
    assert len(high) == 22*t-4
    check_identity(high, 4)
    print(t, len(cubes), len(cubes)-1, best, rational, measure(2), len(high))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for size in (4, 5, 8, 16, 32):
        odd_cycle(size)
    print("Odd-cycle controls passed.")
    make = read_generator()
    print("t columns rank integer_min rational_at_1/3 integer_at_2 degree_four")
    for length in (1, 2, 3, 4, 8, 16, 32):
        check(make, length)
