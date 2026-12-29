"""Exact stress tests of (13), (17) and (19). Run from the repository root."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import reduce
from itertools import product
from math import prod
from operator import xor
from pathlib import Path
import subprocess
import sys

# Use just the fixed lifted table, not the interval-list implementation.
PIN = "ab31d097a0f201e4a3538f630ba4c8fdc12df86e"
SOURCE = Path("programs/guaranteed-existence/sprints/proofs-and-total-search/"
              "runs/total-dec25/tickets/ge-unary-sparse-cost")
for name in ["cost.py", "slice.py"]:
    f = SOURCE / name
    assert f.read_bytes() == subprocess.check_output(["git", "show", f"{PIN}:{f}"])
sys.path.insert(0, str(SOURCE.resolve()))
from cost import table


def multiply(p, q):
    answer = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            answer[i+j] += a*b
    return answer


def high():
    # Top band as one interval. Keep all coefficient signs. The evaluation
    # at 1-b is a lower bound after ANY exact collection at this frozen code.
    for ell in range(2, 12):
        b = 1 << ell
        ds = range(b//2+1, b, 2)
        poly = [1]
        for d in ds:
            poly = multiply(poly, [d, -1])
        den = prod(ds)
        assert poly[0] == den
        val = sum(a*(1-b)**i for i, a in enumerate(poly))
        assert val == prod(d+b-1 for d in ds)
        assert val-den >= den*((1 << len(ds))-1)
        for root in {ds[0], ds[-1]}:
            assert sum(a*root**i for i, a in enumerate(poly)) == 0
    print("top powers through b, s", b, len(ds))


def collected():
    # One b=8 batch with a single direction. Top positive interval {5,7}.
    # Its numerator is 12D-D² with denominator 35. Test complete lifted
    # table rows, then collect by the entire ordinary cube, including overlap.
    b = 8
    rows = table((1, 1, 1, 1), 2)
    counts = defaultdict(int)
    printed = conflicts = before = retained = 0
    factors = [(0, 0, 12)]
    for i in range(2*b):
        for word in [1, 2]:
            factors.append((3 << (2*i), word << (2*i), -1 if i < b else 1))
    for j in range(0, b, 2):
        for bits, change in rows:
            places = (j, j+1, b+j, b+j+1)
            mask = sum(3 << (2*i) for i in places)
            ones = sum((a+2*c) << (2*i)
                       for i, a, c in zip(places, bits[::2], bits[1::2]))
            for m, w, coeff in factors:
                printed += 1
                before += abs(change*coeff)
                if (ones ^ w) & mask & m:
                    conflicts += 1
                    continue
                counts[mask | m, ones | w] += change*coeff
                retained += abs(change*coeff)
    mass = sum(map(abs, counts.values()))
    assert mass <= retained < before
    # Each entry in a frozen row is computed from the actual lifted assignment.
    reached = set()
    for x, y in product(range(b+1), repeat=2):
        word = 0
        for i in range(2*b):
            first = (i+x+y) % 2
            raw = int(i < x) if i < b else int(i-b < y)
            word |= (first+2*(first ^ raw)) << (2*i)
        value = sum(c for (m, w), c in counts.items() if word & m == w)
        D = x-y
        assert value == 12*D-D*D
        if D == 1-b:
            assert mass >= abs(value) >= 3*35
        # Sign, singleton core magnitudes 1 and 3, two top magnitudes per
        # sign, then inactive words. The only eligible D are odd.
        if D % 2:
            F = [Q(value, 35), Q(-12*D-D*D, 35), D, -D, Q(D, 3), Q(-D, 3)]+[0]*10
            assert F.count(1) == 1 and prod(1-v for v in F) == 0
            reached.add(F.index(1))
            # Extra guard on a complete failure and disjoint sites. The
            # projections and ordinary term have the same truth value.
            p = 16**3
            targets = (0,)*4+tuple(i & 1 for i in range(p))
            assert dict(table((-1, -1, 1, 1), 2))[targets[:4]] == 2
            for flip in (0, 1):
                inputs = targets[:-1]+(targets[-1] ^ flip,)
                I = int(all(a == c for a, c in zip(inputs, targets)))
                guard = int(inputs == targets)
                left = [v-I*v for v in F]
                assert prod(1-v-guard for v in left) == 0
                assert prod(1-v for v in left) == 1-flip
    assert len(reached) == 6
    print("terms, conflicts, collected nonzero terms, raw/retained/collected mass",
          printed, conflicts, sum(c != 0 for c in counts.values()),
          Q(before, 35), Q(retained, 35), Q(mass, 35))


def submasks(d):
    return [i for i in range(256) if i & d == i]


def exterior(reverse):
    # Four independent lifts of four fixed raw ones. The first pair is
    # the selected window. Every exterior factor fixes the impossible 00
    # or 11 on the second pair and may reuse bits of the other factors.
    # This is a small test of the cancellation, not the minimum weight bound.
    cost = [sum(256+((1 << j) if reverse else (128 >> j)) for j in range(8) if mask >> j & 1)
            for mask in range(256)]
    gate = [int(cost[v] < cost[255 ^ v]) for v in range(256)]

    def rho(v):
        if (v ^ (v >> 1)) & 85:
            return 0
        return (-1)**((v & 85).bit_count())

    trials = jumps = surviving = wrong = 0
    for count, bit, u, cutoff in product(range(1, 5), (0, 1), (0, 255), (0, 1)):
        outside = [(12 | 16, 12*bit)]*count
        inside = (3 | 16 | 64, 1 | 64)
        cubes = outside+[inside]
        d = 4
        choices = [submasks(m) for m, _ in cubes]
        whole = prod(map(len, choices))
        even = 0
        subs = [0]*(1 << count)
        shifted = 0
        for masks in product(*choices):
            w = reduce(xor, masks, u)
            sign = (-1)**sum((v & ones).bit_count()
                             for v, (_, ones) in zip(masks, cubes))
            if cutoff or not w & 3:
                # Intentionally shift the moment too for the first nonempty
                # subtraction. This wrong variant has no full-pair prefilter.
                arg = w ^ masks[0]
                shifted += sign*gate[arg]*rho(arg)
            if not rho(w):
                continue
            even += 1
            if not cutoff and w & 3:
                continue
            vals = []
            for q in range(1 << count):
                arg = w ^ reduce(xor, (masks[i] for i in range(count) if q >> i & 1), 0)
                vals.append(gate[arg])
                subs[q] += sign*gate[arg]*rho(w)
            mixed = sum((-1)**q.bit_count()*g for q, g in enumerate(vals))
            if mixed:
                jumps += 1
                for i in range(count):
                    assert any(g != vals[q ^ (1 << i)] for q, g in enumerate(vals))
        assert even*(1 << d) == whole
        assert all(x == 0 for x in subs[1:])
        assert abs(subs[0]) <= even
        trials += 1
        surviving += subs[0] != 0
        wrong += shifted != 0
    print("mixed tests, nonzero differences, nonzero totals, shifted failures",
          trials, jumps, surviving, wrong)
    assert jumps and wrong
    return surviving


if __name__ == "__main__":
    high()
    collected()
    assert exterior(False) > 0
    assert exterior(True) == 0
