"""Repeated contexts, column and row counts, and positive proofs with many NOTs."""

from itertools import product
from random import Random

from compiler import Positive, compile_proofs, prime_reps, supports


def copy_price(m):
    # Bit positions 0..m-1 query zeros. Positions m..2m-1 query ones.
    mask = (1 << m) - 1
    answers = [(mask ^ x) | x << m for x in range(1 << m)]
    width = [0]
    for tags in range(1, 1 << (2*m)):
        rows = {a: frozenset(i for i in range(2*m) if tags & a & (1 << i))
                for a in answers}
        d = (tags & (tags >> m)).bit_count()
        e = tags.bit_count() - 2*d
        w = len(prime_reps(rows))
        assert w == (e if not d else (1 << d)*(e + 1))
        assert w >= tags.bit_count()
        width.append(w)
    for w in range(1, 2**m + 1):
        size = min(m, w) if w < 2**m else 2*m
        groups = [sum(1 << j for j in range(i, min(i+size, 2*m)))
                  for i in range(0, 2*m, size)]
        assert max(width[g] for g in groups) <= w
        if m <= 4:
            # Independent optimum by set partition.
            best = [0]
            for subset in range(1, 1 << (2*m)):
                best.append(1 + min(best[subset ^ s] for s in range(1, subset + 1)
                                    if s & subset == s and width[s] <= w))
            assert best[-1] == len(groups)
    print('selectors', 2*m, 'nonempty subsets', len(width) - 1)


def histories():
    n = 3
    rng = Random(20261226)
    for h in range(1, 6):
        tested = within_only = bad_omission = skipped = 0
        for _ in range(300):
            s = Positive(n+h-1)
            raw = list(range(2, n+2))
            prefix = list(range(n+2, n+h+1))
            pool = raw[:]

            def piece(depth):
                if not depth or rng.randrange(4) == 0:
                    return rng.choice(pool)
                return s.add(rng.choice('&|'), piece(depth-1), piece(depth-1))

            guards = []
            for t in prefix:
                guards.append(piece(2))
                pool.append(t)
            last = piece(2)
            D, a, b = piece(3), piece(2), piece(2)
            root = D
            for v, t in zip(guards, prefix):
                root = s.add('&', root, s.add('|', v, t))

            def values(word):
                return s.evaluate([(word >> i) & 1 for i in range(s.n)], 1)

            def keep(word):
                return values(word)[last] == 0

            def legal(word):
                for v, t in zip(guards, prefix):
                    word |= (1 - values(word)[v]) << (t - 2)
                return word

            def H(word, z):
                vals = values(word)
                return vals[D] & (vals[a] | z) & (vals[b] | z)

            X = range(1 << n)
            history = [legal(x) for x in X]
            f = [H(y, keep(y)) for y in history]
            falls = [(x, y) for x, y in product(X, repeat=2)
                     if x & y == x and f[x] > f[y]]
            if any(history[x] >> n == history[y] >> n for x, y in falls):
                skipped += 1
                continue
            within_only += bool(falls)
            tested += 1
            result, out, _, _ = compile_proofs(s, root, keep, set())
            proofs, _ = supports(s, root)
            for x, word in enumerate(history):
                for p in proofs[root]:
                    if p & word == p:
                        assert legal(p & ((1 << n) - 1)) == p
                        assert p >> n == word >> n
                J = result.evaluate([(word >> i) & 1 for i in range(s.n)], 1)[out]
                assert H(word, J) == f[x] == (H(word, 0) | J)
                omitted = any(p & word == p and keep(p) for p in proofs[D])
                bad_omission += H(word, omitted) != f[x]
        assert tested + skipped == 300
        if h >= 2:
            assert within_only and bad_omission
        print('h', h, 'tested', tested, 'nonincreasing somewhere', within_only,
              'out of scope', skipped, 'errors without factors', bad_omission)


if __name__ == '__main__':
    for m in range(1, 7):
        copy_price(m)
    histories()
