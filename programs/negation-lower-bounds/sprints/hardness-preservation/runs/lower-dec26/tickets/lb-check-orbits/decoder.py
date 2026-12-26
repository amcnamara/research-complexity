"""Finite checks of the frozen comparison, rank compression and physical faults."""

from itertools import product
from random import Random


def execute(ops, x, guess=None):
    """A topological gate list. The two constant wires follow the inputs."""
    regs = [*x, 0, 1]
    bits = []
    for kind, i, j in ops:
        if kind == "inv":
            b = regs[i] if guess is None else guess[len(bits)]
            bits.append(regs[i])
            regs.append(1-b)
        elif kind == "meet":
            regs.append(regs[i] & regs[j])
        else:
            regs.append(regs[i] | regs[j])
    return tuple(bits), regs[-1]


def freeze():
    rng = Random(7801)
    tests = 0
    for q in range(6):
        for _ in range(6):
            ops = []
            for i in range(q+1):
                if i < q:
                    # Constant NOTs, NOT chains and raw inversions are all legal.
                    idx = rng.randrange(len(ops)+5)
                    ops.append(("inv", idx, idx))
                for _ in range(4):
                    n = 5+len(ops)
                    # The preceding gate is one input of the next binary gate.
                    ops.append((rng.choice(("meet", "join")), n-1, rng.randrange(n)))
            for x in product(range(2), repeat=3):
                actual = execute(ops, x)
                for bits in product(range(2), repeat=q):
                    frozen, out = execute(ops, x, bits)
                    for parity in (0, 1):
                        # Test lexicographic order by a binary positive sweep.
                        trial = out if parity else 1
                        for a, z in reversed(list(zip(bits, frozen, strict=True))):
                            trial = (z & trial) if a else (z | trial)
                        assert trial == (actual >= (bits, parity))
                        tests += 1
    return tests


def compression():
    tests = 0
    for q in range(4):
        k = 1 << q
        for mask in range(1, 1 << k):
            old = [r for r in range(k) if mask >> r & 1]
            for shared in (False, True):
                # The pin shares a rank only when all k values occur above.
                if shared and len(old) != k:
                    continue
                offset = 2*k-len(old)
                last = offset-1+int(shared)
                scores = set()
                low = [(0, j, r, f, f) for j in range(last+1)
                       for r in {0, k-1} for f in (0, 1)]
                high = [(1, j, r, a, f) for j in {0, last}
                        for r, a, f in product(old, range(2), range(2))]
                for h, j, r, a, f in low+high:
                    actual = 2*(offset+old.index(r) if h else j)+f
                    scores.add(actual//2)
                    for d in range(4*k):
                        if shared and d == 2*offset+1:
                            got = (2*r+f >= 1) and (h or (j == last and a))
                        elif d < 2*offset or (shared and d == 2*offset):
                            got = h or 2*j+a >= d
                        else:
                            addr, parity = divmod(d-2*offset, 2)
                            got = h and 2*r+f >= 2*old[addr]+parity
                        assert got == (actual >= d)
                        tests += 1
                assert scores == set(range(2*k))
    return tests


def decode(score, p, fault=None):
    """Evaluate all active flags. The NOT output is shared across a level."""
    active = {0}
    rank = 0
    for i in range(p):
        half = 1 << (p-1-i)
        bit = int(any(score >= 2*(start+half) for start in active))
        rank = 2*rank+bit
        inv = fault[1] if fault and i == fault[0] else 1-bit
        # The same bit and its possibly faulty inverse feed every live node.
        active = {start+jump for start in active for flag, jump in
                  ((bit, half), (inv, 0)) if flag}
    return rank, int(any(score >= 2*start+1 for start in active))


def faults():
    intact = stuck = 0
    for p in range(1, 10):
        k = 1 << (p-1)
        for score in range(4*k):
            assert decode(score, p) == divmod(score, 2)
            intact += 1
        for i, c in product(range(p), (0, 1)):
            errors = {score for score in range(4*k)
                      if decode(score, p, (i, c))[1] != score % 2}
            # Pinned middle codes give explicit witnesses, including p=1.
            witnesses = {2*r+1-c for r in (k-1, k)}
            assert errors & witnesses
            # Independent disjoint-range proof. The final no can have any
            # high score. Each admissible last choice still forces an error.
            assert errors.intersection(range(1, 2*k)) or all(
                last in errors for last in range(2*k, 4*k, 2))
            stuck += 1
    return intact, stuck


if __name__ == "__main__":
    print("Frozen comparisons", freeze())
    print("Rank compression and endpoint checks", compression())
    print("Intact scores and individual faults", faults())
