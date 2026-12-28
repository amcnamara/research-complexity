"""Exact adverse tests on ballot laws and the original frame syntax."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb, isqrt
from pathlib import Path
import sys

from lift import project, subsets, tv

tickets = Path(__file__).resolve().parents[1]
for relative, digest in (
        ("l2-clock-point/residue.py",
         "dc38828b1863aca3067fb6d682e4f73a8addc69cb3851d4dfe53552fe42e7a6c"),
        ("l2-balance-defect/stream.py",
         "4f803152a0f7bc0e3391a409eac4e811f77a77a1d2314292ebf7787045dcb759")):
    assert sha256((tickets/relative).read_bytes()).hexdigest() == digest
    sys.path.insert(0, str((tickets/relative).parent))

from residue import WAIT
from stream import encode, fields, pack, parse, check_trace
from controls import size


def noise(n, rho, factor):
    # Exact abstract model with a winning isolate. Randomize all other
    # ballots conditional on a fixed count. Ranks are tied throughout.
    h = n//2 - 1
    q = {}
    step = factor * rho / ((n-1)*(n-2))
    for s in subsets(frozenset(range(1, n+1)), 3):
        r = len(s - {1})
        table = q[s] = {}
        for bits in product((0, 1), repeat=r):
            wins = sum(bits)
            words = ((1,) if 1 in s else ()) + bits
            y = tuple((i, b, 0) for i, b in zip(sorted(s), words))
            def prob(t):
                if not 0 <= t-wins <= n-1-r:
                    return F(0)
                return F(comb(n-1-r, t-wins), comb(n-1, t))
            p = (1-rho)*prob(h) + rho*prob(h-1)
            if r == len(s) == 2:
                p += (1-wins)*step
            assert p >= 0
            if p:
                table[y] = p
        assert sum(table.values()) == 1
    defects = [tv(project(table, s - {i}), q[s - {i}])
               for s, table in q.items() for i in s]
    assert max(defects) == step

    def win(*indices):
        return sum(w for y, w in q[frozenset(indices)].items()
                   if all(b for _, b, _ in y))

    mean = sum(win(i) for i in range(1, n+1))
    sq = sum(win(i, j) for i, j in product(range(1, n+1), repeat=2))
    assert n-2*mean == 2*rho
    assert n*n - 4*n*mean + 4*sq == 4*(1-factor)*rho
    return len(defects)


def decode(n, c, d):
    # Small fixtures have d a power of two. Recover the candidate by
    # exact square roots, then check the entire equation.
    side = isqrt(n//(2*c))
    if 2*c*side**2 != n:
        return None
    root = side
    for _ in range(d.bit_length()-1):
        root = isqrt(root)
    j = root - 2
    if j < 1 or 2*j+4+(j+2)**d != side:
        return None
    return bin(j)[3:]


def schedules():
    wait0, stuck, sparse = fields(1, 1, 3, 0), fields(2, 1, 3, 0), encode()
    assert len(WAIT) == 40
    assert len(sparse) == 3486
    checks = yes = exact = missed = sparse_hits = 0
    for c, d in ((123, 8), (257, 16)):
        for table, a in product((wait0, stuck, sparse), (0, 1, 7, 43, 200)):
            word = pack(table, "", a)
            n = size(word, d, c)
            assert decode(n, c, d) == word
            assert decode(n+1, c, d) is None
            assert decode(2*c*(isqrt(n//(2*c))+1)**2, c, d) is None
            j = int("1" + word, 2)
            matches = [base for base in (wait0, stuck, sparse)
                       if j+1 == (int("1" + pack(base, "", 0), 2)+1) << a]
            assert matches == [table]
            if table != sparse:
                assert check_trace(word, []) == (table == wait0)
            else:
                assert len(parse(word)[0][2]) == 127
                sparse_hits += 1
        for r in range(9):
            for bits in product("01", repeat=r):
                for a in range(5):
                    x = "".join(bits)
                    word = pack(WAIT, x, a)
                    n = size(word, d, c)
                    assert decode(n, c, d) == word
                    assert parse(word)[1:] == (x, a)
                    # The two letter transitions and the final blank.
                    outcome = check_trace(word, list(map(int, x)) + [2])
                    assert outcome == (r+1 <= 2**a)
                    checks += 1
                    yes += outcome
                    exact += (r+1 == 2**a)
                    missed += (r == 2**a)
    print(f"wait traces={checks} accepted={yes} exact deadline={exact} "
          f"one tick late={missed} sparse frames={sparse_hits}")


if __name__ == "__main__":
    checked = sum(noise(n, rho, f)
                  for n, rho, f in product((8, 10, 12),
                                           (F(1, 16), F(1, 2**200)),
                                           (0, 1, 2)))
    print("ballot deletions", checked)
    schedules()
