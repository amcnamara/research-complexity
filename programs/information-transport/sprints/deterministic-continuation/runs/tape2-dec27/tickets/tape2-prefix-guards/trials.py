"""Check dimensions, unknown-length exclusions and recovery on guarded fields."""

from dataclasses import dataclass
from itertools import product
from pathlib import Path
from random import Random
import runpy
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean" / "lean-toolchain").is_file())
PIN = "79972a714f7be3dd35087fe12e14b4300e4bdde8"
PARENT = (HERE.parent / "tape2-prefix-density" / "replay.py").relative_to(ROOT)


def parent():
    with tempfile.TemporaryDirectory() as scratch:
        path = Path(scratch) / "replay.py"
        path.write_bytes(subprocess.check_output(
            ["git", "show", f"{PIN}:{PARENT.as_posix()}"], cwd=ROOT
        ))
        return runpy.run_path(str(path))


old = parent()


@dataclass(frozen=True)
class Size:
    n: int
    p: int
    k: int
    q: int
    m: int

    @property
    def N(self):
        return 1 << self.n

    @property
    def R(self):
        return 32 << (4 * self.k)

    @property
    def V(self):
        return self.R * self.p

    @property
    def b(self):
        return self.m + self.V // 2


def size(n, numerator, denominator, en, ed):
    L = numerator * n // denominator
    lo, hi = 1 << L, 2 << L
    target = 1 << (numerator * n)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** denominator > target:
            hi = mid
        else:
            lo = mid
    assert lo ** denominator <= target < (lo + 1) ** denominator
    B = L * lo
    m = B * (ed - en) // ed
    a = (m - 1).bit_length()
    power = ((B * en // (8 * ed)).bit_length() - 1) // 2
    s = Size(n, 1 << a, L // 16, 1 << power, m)
    d = n - a - 4 * s.k - 6
    degree = (4 * denominator + numerator - 1) // numerator
    assert d >= 9 and (d + a - power - 1) // power <= degree
    assert en * B < 32 * ed * s.q**2 and 8 * ed * s.q**2 <= en * B
    assert s.p % s.q**2 == 0 and s.q**2 * 8 < s.p
    names = (1 << (d - 1 + a)) // s.q
    copies = 16 << (4 * s.k)
    previous = 16 << (2 * s.k)
    assert names * copies * s.q == s.N // 8
    assert copies // previous == 1 << (2 * s.k)
    assert 2 * copies == s.R
    assert s.b < s.N // 4 and s.V**3 < s.N
    assert 32 * s.p > 3 * B and (1 << (d - 2 + a)) > 3 * B
    return s


def rule(earlier, later):
    """The proposed zero and one runs each contain whole unmasked batches."""
    begin = earlier.N // 4
    assert begin % later.V == 0
    assert begin + 4 * earlier.p <= later.N // 4
    assert 4 * earlier.p <= later.V // 2
    assert later.p <= 4 * earlier.p
    assert 2 * later.q**2 <= earlier.p
    assert earlier.p % later.q**2 == 0


def dimensions():
    count = jumps = 0
    for mu, eps in product(((1, 9), (1, 16), (2, 19)), ((1, 64), (1, 4), (499, 1000))):
        models = [size(n, *mu, *eps) for n in range(672, 929)]
        for i, s in enumerate(models[:-3]):
            for larger in models[i+1:i+3]:
                rule(s, larger)
                count += 1
                jumps += larger.k > s.k
            # A failed check stops by the trial half. A successful one
            # excludes two lengths even if a later failure fills the buffer.
            assert s.N // 2 <= models[i+1].N // 4
            assert s.N + s.b <= models[i+3].N // 4
    assert jumps
    return count, jumps


def copies():
    """All physical addresses in small unmasked and masked field regions."""
    checked = 0
    for k in (1, 2):
        d, a, power = 4, 4, 2
        q = 1 << power
        R = 32 << (4 * k)
        N = 2 << (d + a + 4 * k + 5)
        mask = sum((3 if i % 2 else 12) << (4 * i) for i in range(k))
        rows = 1 << (d - 1)
        new, previous = [0] * (rows << (a - power)), [0] * (rows << (a - power))
        last = -1
        for row in range(rows):
            for aux in range(R // 2):
                x = aux >> 4
                for p in range(0, 1 << a, q):
                    begin = ((R * row + aux) << a) + p
                    assert last < begin
                    last = begin + q - 1
                    name = (row << (a - power)) | (p >> power)
                    new[name] += 1
                    previous[name] += x & mask == mask
                    checked += 1
        assert last < N // 4 and sum(new) * q == N // 8
        assert set(new) == {R // 2} and set(previous) == {16 << (2 * k)}
    return checked


def probes():
    # Small physical fields, independent of the asymptotic parameter formulas.
    # The two batches may or may not have different higher coefficients.
    j, p = 2, 64
    q = 1 << j
    early = Size(25, p, 1, q, 43)
    count = 0
    for delta in (1, 2):
        bigger = Size(25 + delta, p << delta, 1, q, 43 << delta)
        rule(early, bigger)
        packets = []
        for start in [early.N // 4, early.N // 4 + 2 * p]:
            labels = []
            for i in range(start, start + q*q):
                row, offset = divmod(i, bigger.V)
                assert row < (bigger.N // bigger.V) // 4 and offset < bigger.V // 2
                name = (row * bigger.p + offset % bigger.p) >> j
                x = i % q
                labels.append(x * q + old["label"](name, x, j))
            assert sorted(labels) == list(range(q * q))
            packets.append(labels)
        for seed in range(1 << (q * q)):
            zeros = all(seed >> i & 1 == 0 for i in packets[0])
            ones = all(seed >> i & 1 == 1 for i in packets[1])
            assert not (zeros and ones)
            count += 1
    return count


def replay():
    # Compare entire earlier field intervals including long runs of zeros.
    # Zero mask means that every X is active in the high-bit-zero half.
    rng = Random(722)
    Model = old["Model"]
    models = [Model(d, a, j, mask, seed) for d, a, j, mask, seed in (
        (4, 2, 1, 0, 0), (4, 2, 1, 0, 15), (4, 2, 1, 0, 5),
        (5, 2, 1, 3, 6), (5, 2, 1, 12, 7), (4, 4, 2, 0, 32141),
    )]
    equal = unequal = 0
    for left, right in product(models, repeat=2):
        stop = 1 << (min(left.n, right.n) - 2)
        errors = [0]
        for addr in range(stop):
            errors.append(errors[-1] + (left.at(addr) != right.at(addr)))
        for length in (1, 32, 256, stop):
            for _ in range(3):
                lo = rng.randint(0, stop - length)
                hi = lo + length
                conflict = old["differ"](left, right, lo, hi)
                assert conflict == (errors[lo] != errors[hi])
                equal += not conflict
                unequal += conflict
    return equal, unequal


if __name__ == "__main__":
    print("neighbor exclusions, including k jumps", dimensions())
    print("physical chunks", copies())
    print("seed and dimension probe pairs", probes())
    print("earlier intervals equal, unequal", replay())
    print("shifted trajectories and strict cases", old["grid"]())
    print("adjustment steps", old["adjustment"]())
    print("query cases, positives, one-bit changes", old["queries"]())
