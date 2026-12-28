"""Integer tests of the projection, constant-size choices and actual clock inputs."""
from hashlib import sha256
from itertools import combinations_with_replacement, product
from pathlib import Path
from random import Random
import sys

clock = Path(__file__).resolve().parents[1]/"l2-clock"
assert sha256((clock/"controls.py").read_bytes()).hexdigest() == (
    "aeb535fd418d9474e88a4add61566c684915578e7a85ec9ebd9c67746d272d8c")
sys.path.insert(0, str(clock))
from controls import fields, pack, check_trace, parse, examples


def area(y, d, length):
    return (length*((y+1)**d+2*y+1)+1)**2


def projections(e, word, a, off):
    bits = "1"+pack(e, word, a)
    end = 2+2*len(e)
    y = int(bits, 2)+1
    u = 1 << len(bits)
    v = (int(bits[:end], 2)+1) << (len(bits)-end)
    assert u > v > y > 0 and 8*y >= 5*u
    return (off, off+end, off+end+1+2*len(word)), (0, u, v, y)


def first_cut():
    cases = 0
    for width in (6, 8, 10):
        frames = set()
        for e in range((width-3)//2+1):
            for w in range((width-3)//2+1-e):
                extra = width-3-2*e-2*w
                for off in range(extra+1):
                    for z in product("01", repeat=e+w):
                        _, heights = projections("".join(z[:e]), "".join(z[e:]),
                                                 extra-off, off)
                        frames.add(heights)
        real = {h[3] for h in frames}
        pure = {(h[1], 1) for h in frames}
        parts = pure | {(h[2], 2) for h in frames} | {(h[3], 3) for h in frames}
        for p in [4, 6, 10]:
            powers = {h**p for h in real}
            for arity in (1, 2, 3):
                for terms in combinations_with_replacement(sorted(parts), arity):
                    if sum(cost for _, cost in terms) > 3:
                        continue
                    if sum(u**p for u, _ in terms) in powers:
                        assert arity == 1 and terms[0][1] == 3
                    cases += 1
    print("first cuts including repetitions and empty frames", cases)


def rounding():
    rng = Random(30)
    cases = [0]*4
    for d, length, r in product((2, 3, 8), (11, 97), (2, 57, 160)):
        p = 2*d
        coeff = (p+8)*2**(p-1)
        beta = (16*(coeff+p)+63182+area(0, d, length)).bit_length()
        g = p*r+beta
        width = 2*g+12
        x = 1 << width
        q = x >> r
        s = x >> g
        z = 1 << (g-r)
        assert 2**beta*s*x**(p-1) == q**p
        assert z*q**(p-1) == 2**beta*x**(p-1)
        for e, m, off in ((1, 2, width-9), (g+1, 1, 0), (0, g+1, 0),
                          (0, 0, 0), (3, 2, 1)):
            a = width-off-2*e-2*m-3
            assert a >= 0
            for _ in range(5):
                bits = "".join(rng.choices("01", k=e+m))
                marks, h = projections(bits[:e], bits[e:], a, off)
                if any(r < b <= 2*g for b in marks):
                    continue
                n = sum(b <= r for b in marks)
                u, y = h[n], h[3]
                assert u % q == 0 and abs(u-y) <= s
                assert not u or y == u or y+z <= u
                assert abs(y**p-u**p) <= p*s*x**(p-1)
                assert 0 <= area(y, d, length)-length**2*y**p <= length**2*coeff*x**(p-1)
                cases[n] += 1
    assert all(cases)
    print("common gaps by marks reached", cases)


def lengths():
    total = 0
    for d, t, e, m in product([2, 3, 17], [3, 4, 11, 24], [0, 9, 81], [0, 1, 50]):
        length = 4*2**32+65
        p, delta = 2*d, t+10
        beta = ((2*t+2)*((p+8)*2**(p-1)+p)+63182+area(0, d, length)).bit_length()
        marks = [delta, delta+2*e+2, delta+2*e+2*m+3]
        cuts = []
        while True:
            end = marks[-1]
            trial = []
            for _ in range(3*(t+1)+1):
                trial.append((end, 2*(p*end+beta)))
                end = trial[-1][1]
            cuts.append(trial)
            if len(marks) == 3*t:
                break
            index = len(marks) % 3
            marks.append(end+1 if not index else
                         marks[-1]+2*max(99, end-marks[-1]+1)+(3-index))
        width = end
        assert len(cuts) == 3*(t-1)+1
        for i, gap in enumerate(cuts):
            # Adverse competitors occupying every interval except the last.
            adversary = [hi for _, hi in gap[:-1]]
            lo, hi = next((lo, hi) for lo, hi in gap
                          if not any(lo < b <= hi for b in adversary))
            assert hi <= width and hi == 2*(p*lo+beta)
            assert sum(b <= lo for b in marks) == 3+i
            assert all(b <= lo or b > hi for b in marks)
        total += 1
    print("symbolic padding schedules", total)


def payloads():
    _, bad = examples()
    d, length = 2, 131
    primes = (101, 103, 107)
    modulus = 101*103*107
    low = modulus.bit_length()
    options = {}
    trials = 0
    for p in primes:
        assert p > (4*d+2)**2 and length % p
        residues = {w*w % p for w in range(p)}
        table = {4*area(h, d, length) % p: h for h in range(p)}
        assert (len(table)-1)**2 > p
        for b in range(p):
            options[p, b] = next((table[u], table[v]) for u in table for v in table
                                 if (b+u+v) % p not in residues)
    for first, a, alpha in product(range(1, 81), [0, 1, 22, 100], [3, 5, 40]):
        wanted = [options[p, (4*area(first, d, length)+i*i) % p]
                  for i, p in enumerate(primes)]
        mass = area(first, d, length)
        for i in range(2):
            e = fields(1, 1, alpha+i, 0)
            word = "010"+"0"*low
            base = int("1"+pack(e, word, a+i), 2)+1
            # Finite Chinese remainder choices for the two payloads.
            target = sum(pair[i]*(modulus//p)*pow(modulus//p, -1, p)
                         for p, pair in zip(primes, wanted)) % modulus
            suffix = ((target-base)*pow(2**(a+i), -1, modulus)) % modulus
            word = "010"+format(suffix, f"0{low}b")
            raw = pack(e, word, a+i)
            assert parse(raw)[1:] == (word, a+i) and check_trace(raw, [])
            h = int("1"+raw, 2)+1
            assert h % modulus == target
            mass += area(h, d, length)
        for i, p in enumerate(primes):
            assert all((4*mass+i*i-w*w) % p for w in range(p))
        trials += 1
    print("malformed clock fixtures", bad, "shape exclusions", trials)


if __name__ == "__main__":
    first_cut()
    rounding()
    lengths()
    payloads()
