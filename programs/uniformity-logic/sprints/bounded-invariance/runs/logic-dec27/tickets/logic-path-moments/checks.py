"""Exact cost identities, single-entry and balanced tables, and routing controls."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import factorial, isqrt
from unittest.mock import patch

import moments as m
from coupling import reference
from encoding import control
from generators import BOUND, SIDE_MIN, special

L = m.L
flip = [int(x == 1) for x in range(16)]
balanced = reference(2)
invariant = [x.bit_count() % 2 for x in range(16)]


def ceilings():
    for ell in range(8, 21):
        M = 4**ell
        R = L.repetition(ell)
        assert R <= M**2 and m.calls(ell, ell)-2 <= M**4
        assert (1+18*R*R*M*M)*2*(1+2*R*M)**2 <= M**13
        mass = Counter(L.level(ell, i) for i in range(1 << (ell-8)))
        square = 0
        for j, count in mass.items():
            # Sum the pilot and two subsequent lengths without using L.counts.
            n = 2 + R*sum((4**j//4**i)*(sum(4**k for k in range(i+1)) + 2*4**i)
                          for i in range(j+1))
            assert count == (1 if j == 8 else 2**(ell-j))
            assert m.calls(ell, j) == n
            square += count*n*n
        square = Q(square, mass.total())
        assert square == m.square_cost(ell) and square < m.square_cost(ell+1)
        cap = isqrt((square.numerator-1)//square.denominator)+1
        assert (cap-1)**2 < square <= cap**2
        for a, b in ((1, 1), (9, 3), (1 << 1511, 1 << 1800)):
            p = m.plan(ell, a, b)
            space = p.bits+2*ell
            assert m.choose(space, cap, a, b) == p
            assert m.choose(space-1, cap, a, b) != p
            assert m.choose(space, cap-1, a, b) != p
            size = 64*ell*max(a, b)
            assert m.calls(ell, ell)-2 <= 2**len(p.layers) < 2*(m.calls(ell, ell)-2)
            for s, h in p.layers:
                assert s == size and h & (h-1) == 0 and h >= 64*ell+s.bit_length()
                size += 2*h
            assert p.root == size
            assert p.bits == ell-8+4*ell+64*ell*(a+b)+size
    print("39 exact rank-width and RMS boundaries, including one-bit and one-call misses")


def symbolic_size():
    # u=2^(2^2048), q=log2(u). Never form u, any graph, or a tape.
    q, ell = 1 << 2048, 1335
    c = BOUND.bit_length()
    B = 2*special(SIDE_MIN)**3
    w = c*8*BOUND*(1 << (2*c))*B*B
    assert w < 1 << 1800
    p = m.plan(ell, 1 << 1800, 1 << 1800)
    assert m.square_cost(ell) <= q*q < m.square_cost(ell+1)
    assert p.bits + 2*ell < (1 << 1818) < 3*q
    assert m.calls(ell, ell)-3 > 8*q+4
    # The same tree depth with a one-bit step width. Expand only a short prefix.
    small = m.plan(ell, 1, 1)
    assert len(small.layers) == 2711
    assert list(m.islice(m.words(small.layers, 3), 5)) == [3]*5
    print("symbolic q=2^2048: last level 1335 fits, even one fresh bit per move would fail")


def fallback():
    for u in range(2, 65):
        total, tape = m.design(u, 2**100)
        assert tape is None and total > (u-1) << (u*u)
    for table in (flip, balanced, invariant):
        accepts = charge = 0
        for word in permutations(range(1, 8)):
            arc = control["path"](word)
            logs = []
            for adaptive in (False, True):
                log = []

                def ask(u, x):
                    assert u == 2
                    log.append(x)
                    return table[x]

                bit = m.evaluate(7, arc, ask, adaptive=adaptive)
                logs.append((bit, log))
            assert logs[0] == logs[1] and len(log) in (0, 2)
            accepts += bit
            charge += len(log)**2
        assert charge == 64
        assert accepts == (2 if table is flip else 12 if table is balanced else 0)
        print(f"fallback {accepts}/5040 positive, square cost {Q(charge, 5040)}")
    assert m.evaluate(7, [(1, 1)]*6, None) == 0
    assert m.evaluate(6, control["path"](range(1, 7)), None) == 0


def probe(tape, table, seed, digit, coin, expected, adaptive, full=2):
    ell = tape.ell
    block = 1 << (4+tape.bits)
    index = ((seed << (4*ell)) + coin) << (ell-L.FIRST)
    rank = full*block + index + digit
    log = []

    def source(u, x):
        assert u == 2
        log.append(x)
        return table[x]

    bit = m.evaluate_rank(2, rank, source, 10**6, adaptive)
    hit = table[expected[0]] != table[expected[1]]
    assert log == (expected[:2] if adaptive and not hit else expected)
    return bit, len(log)**2


def rare_levels():
    # Reduce alphabet powers, repetition, first level, and block capacity only.
    with patch.object(L, "FIRST", 0), patch.object(L, "repetition", lambda e: 1), \
         patch.object(L, "gap", lambda e: 1), patch.object(L, "base", lambda n: (2, 1)), \
         patch.object(m, "translation", lru_cache(None)(m.translation)):
        ell = 4
        tape = m.plan(ell, 2, 2)
        block = 1 << (4+tape.bits)
        total = 3*block + block//2
        with patch.object(m, "design", lambda u, cap: (total, tape)):
            assert m.evaluate_rank(2, 3*block, None, 100) == 0
            assert m.evaluate_rank(2, total-1, None, 100, True) == 0
            for table in (flip, balanced, invariant):
                hits = 0
                for x, y in product(range(16), range(4)):
                    pair = list(m.islice(m.addresses(2, 4, tape, x+16*y), 2))
                    hits += table[pair[0]] != table[pair[1]]
                a = Q(hits, 64)
                assert a == (Q(1, 16) if table is flip else Q(3, 8) if table is balanced else 0)
                charged = [Q(0), Q(0)]
                # Length is constant given digit and hit. Sample both cases,
                # and both sides of a threshold, on actual generated streams.
                for digit in range(16):
                    j = L.level(ell, digit)
                    for hit in (False, True):
                        if hit and not a:
                            continue
                        seed = (1 if hit else 0) + (3 << 8)
                        ref = list(m.addresses(2, j, tape, seed))
                        assert len(ref) == m.calls(ell, j)
                        assert (table[ref[0]] != table[ref[1]]) == hit
                        for adaptive in (False, True):
                            for coin in (32767, 32768):
                                bit, cost = probe(tape, table, seed, digit, coin, ref, adaptive)
                                assert bit == (hit and coin == 32767)
                            charged[adaptive] += cost*(a if hit else 1-a)/16
                assert charged == [m.square_cost(ell), 4+a*(m.square_cost(ell)-4)]
                print(f"reduced a={a}, full-block squares {charged[0]} and {charged[1]}")
            print(f"top level probability 1/16, calls {m.calls(ell, ell)}")


def moving_score():
    # Exercise nonzero mask indices, changing cluster replies, and a correction.
    with patch.object(L, "FIRST", 2), patch.object(L, "repetition", lambda e: 1), \
         patch.object(L, "gap", lambda e: 1), patch.object(L, "base", lambda n: (2, 1)), \
         patch.object(m, "translation", lru_cache(None)(m.translation)):
        e = 3
        tape = m.plan(e, 2, 2)
        block = 1 << (4+tape.bits)
        root = (1 << tape.root)//7
        seed = (root << 8)+1
        with patch.object(m, "design", lambda u, cap: (3*block, tape)):
            ref = list(m.addresses(2, e, tape, seed))
            assert ref[:2] == [1, 8] and len(set(ref[2:])) > 2
            rows = L.scores(e, e, (1-2*balanced[x] for x in ref[2:]))
            y = L.threshold(e, e, rows, single=True)
            start = sum(sum(row[:k]) for row, (_, k) in zip(rows, L.layout(L.FIRST)))
            raw = L.single_units(start, 4**(e+L.FIRST), 16**e)
            assert 0 < y < raw
            for adaptive, coin in product((False, True), (y-1, y)):
                out, _ = probe(tape, balanced, seed, 1, coin, ref, adaptive)
                assert out == (coin < y)
            print(f"changing score threshold {raw} -> {y}, both stopping modes agree")


if __name__ == "__main__":
    ceilings()
    symbolic_size()
    fallback()
    rare_levels()
    moving_score()
