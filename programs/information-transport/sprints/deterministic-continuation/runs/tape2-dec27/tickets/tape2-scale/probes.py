"""Check the unknown-length positive recognition rule on small translated rows.

Lengths and tag sizes are toy parameters. Slow full-domain fallback and tape
motion are outside this replay. Addresses go from left to right starting at zero.
"""
from collections import Counter
from dataclasses import dataclass
from itertools import product
from random import Random

# Degree, admissible irreducible polynomials and tag width at each trial.
TRIALS = {6: (1, (3,), 3), 7: (2, (7,), 4), 8: (3, (11, 13), 5),
          9: (3, (11, 13), 9), 10: (4, (19, 25, 31), 11)}
counts = Counter()


@dataclass(frozen=True)
class Body:
    f: int
    modulus: int
    seed: bytes

    @property
    def q(self):
        return 1 << self.f

    def mul(self, x, y):
        out = 0
        while y:
            if y & 1:
                out ^= x
            y >>= 1
            x <<= 1
            if x >= self.q:
                x ^= self.modulus
        return out

    def pair(self, address):
        x = address % self.q
        u = address // self.q
        y, power = 0, 1
        while u:
            y ^= self.mul(u % self.q, power)
            power = self.mul(power, x)
            u //= self.q
        return x, y

    def at(self, i):
        x, y = self.pair(i)
        return self.seed[self.q*y+x]

    def span(self, i, k):
        return bytes(self.at(a) for a in range(i, k))

    def batch(self, z):
        q = self.q
        rows = []
        for x in range(q):
            _, b = self.pair(z*q*q+x)
            row = self.seed[x::q]
            for i in range(self.f):
                half = 1 << i
                if b & half:
                    row = b"".join(row[a+half:a+2*half] + row[a:a+half]
                                   for a in range(0, q, 2*half))
            rows.append(row)
        return bytes(rows[x][a] for a in range(q) for x in range(q))


def paired_equal(old, new, length):
    """Compare [0,length) via dyadic blocks and common choices of free bits."""
    assert old.q <= new.q
    base = 0
    for k in range(length.bit_length()-1, -1, -1):
        if not (length >> k) & 1:
            continue
        for low in range(1 << min(k, new.f)):
            x, a = old.pair(base+low)
            u, b = new.pair(base+low)
            seen = {(a, b)}
            for j in range(new.f, k):
                _, y = old.pair(base+low+(1 << j))
                _, v = new.pair(base+low+(1 << j))
                seen |= {(r ^ y ^ a, s ^ v ^ b) for r, s in seen}
            for y, v in seen:
                if old.seed[y*old.q+x] != new.seed[v*new.q+u]:
                    return False
        base += 1 << k
    return True


def recognize(word):
    old, stop, raw = None, 0, b""
    for n, (f, polys, m) in TRIALS.items():
        size, block = 1 << n, 1 << (2*f)
        end = size - 2*m
        assert size//2 + block <= end
        assert stop+len(raw) <= size//2
        if old:
            assert old.span(0, stop) == word[:stop]
        assert word[stop:stop+len(raw)] == raw
        start = stop + len(raw)
        i = max(block, ((start+block-1)//block)*block)
        if len(word) < i:
            return False
        raw += word[start:i]
        seed = (old.span(0, min(stop, block)) if old else b"") + raw[:max(0, block-stop)]
        possible = []
        for poly in polys:
            cur = Body(f, poly, seed)
            if old and not paired_equal(old, cur, stop):
                continue
            if cur.span(stop, i) == raw:
                possible.append(cur)
        if not possible:
            counts["already contradicted"] += 1
            continue
        while i < end:
            z = i//block
            k = min(i+block, end)
            if len(word) < k:
                return False
            rep = possible[0]
            proposed = rep.batch(z)[:k-i]
            assert proposed == rep.span(i, k)
            if z & (z-1) == 0:
                possible = [p for p in possible if p.span(i, k) == word[i:k]]
                if not possible:
                    counts["failed probe"] += 1
                    old, stop, raw = rep, i, word[i:k]
                    break
            else:
                assert all(p.span(i, k) == proposed for p in possible)
                counts["nonprobe"] += 1
                if word[i:k] != proposed:
                    counts["failed prediction"] += 1
                    bad = next(j for j in range(i, k) if word[j] != proposed[j-i])
                    old, stop, raw = rep, bad, word[bad:bad+1]
                    break
            i = k
        else:
            if len(word) <= size:
                return len(word) == size and word[end:end+m] == word[end+m:]
            counts["continued beyond tags"] += 1
            old, stop, raw = possible[0], end, word[end:size]
    return False


def direct(word):
    if len(word) not in (1 << n for n in TRIALS):
        return False
    f, polys, m = TRIALS[len(word).bit_length()-1]
    end = len(word) - 2*m
    return word[-m:] == word[end:-m] and any(
        Body(f, p, word[:1 << (2*f)]).span(0, end) == word[:end] for p in polys)


def check():
    rng = Random(2747)

    def draw(k):
        return bytes(rng.randrange(2) for _ in range(k))

    # Periodic columns allow two genuinely different shifts to pass the same probes.
    periods = 0
    for v in product(range(2), repeat=4):
        for a, b in product(range(4), repeat=2):
            if all(v[s ^ a] == v[s ^ b] for s in range(4)):
                periods += int(a != b)
                for c in range(4):
                    assert all(v[s ^ a ^ c] == v[s ^ b ^ c] for s in range(4))
    assert periods > 0
    cases = positive = 0
    for n, (f, polys, m) in TRIALS.items():
        k = 1 << n
        for p in polys:
            for j in range(8):
                seed = draw(1 << (2*f)) if j else bytes(1 << (2*f))
                source = Body(f, p, seed)
                body = source.span(0, k-2*m)
                tag = draw(m)
                word = body + tag + tag
                other = Body(f, rng.choice(polys), seed)
                for length in (0, 1, k//2, k-2*m, k-1, rng.randrange(k)):
                    assert paired_equal(source, other, length) == (
                        source.span(0, length) == other.span(0, length))
                assert recognize(word)
                for pos in (0, k//2, k-2*m-1, k-m, k-1, rng.randrange(k)):
                    bad = word[:pos] + bytes([word[pos] ^ 1]) + word[pos+1:]
                    for test in (bad, word[:pos+1], word + draw(k), draw(k)):
                        expected = direct(test)
                        assert recognize(test) == expected
                        cases += 1
                        positive += expected
    assert all(counts[key] for key in ("already contradicted", "failed prediction",
                                       "failed probe", "nonprobe", "continued beyond tags"))
    print("Trials", cases, "recognized", positive, "unequal periodic shifts", periods)
    print(dict(counts))


if __name__ == "__main__":
    check()
