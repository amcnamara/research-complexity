"""Finite test of shared XORs, product moments and both local descent directions."""

from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from pathlib import Path
from random import Random


def parent(name):
    # Isolated copy of each parent's routines. The files are read only.
    path = Path(__file__).resolve().parents[1] / "ge-lift-fields" / (name + ".py")
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def members(bits):
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits ^= low


def pyramid(p):
    preds = []
    for span in range(p):
        start = len(preds) - (p - span + 1)
        for j in range(p - span):
            preds.append(3 << (start + j) if span else 0)
    return preds


def descent(p, preds):
    size = len(preds)
    sources = [[] for _ in range(2 * size)]
    lengths = []
    for i, need in enumerate(preds):
        lengths.append(1 + max((lengths[x] for x in members(need)), default=0))
        for u in members(need):
            sources[u].append(i)
        sources[i + size].append(i)
        if i:
            sources[i + size].append(i + size - 1)
    sources[size - 1].append(2 * size - 1)
    assert lengths[-1] == p and max(map(len, sources)) <= 2
    sinks_seen = set()
    merges = 0
    for word in range(1 << size):
        levels = [
            p + size + 1 if word >> i & 1 else d for i, d in enumerate(lengths)
        ] + list(range(p + size, p, -1))
        succ = []
        for i, need in enumerate(preds):
            if word >> i & 1:
                succ.append(i + size)
            else:
                succ.append(next(members(need & ~word), None))
        succ.extend(range(size + 1, 2 * size))
        succ.append(None if word >> (size - 1) else size - 1)
        routes = set()
        for v, u in enumerate(succ):
            if u is None:
                if v < size:
                    assert not (word >> v & 1) and word & preds[v] == preds[v]
                    sinks_seen.add(v)
                else:
                    assert v == 2 * size - 1 and word >> (size - 1)
                    sinks_seen.add(size)
            else:
                assert levels[v] > levels[u]
                slot = sources[u].index(v)
                assert (u, slot) not in routes
                routes.add((u, slot))
        assert len(routes) < 2 * size
        for u, prior in enumerate(sources):
            for j, v in enumerate(prior):
                assert ((u, j) in routes) == (succ[v] == u)
            merges += (u, 0) in routes and (u, 1) in routes
    assert sinks_seen == set(range(size + 1))
    return 1 << size, merges


def reversible(p, preds):
    todo = [0]
    seen = {0}
    while todo:
        state = todo.pop()
        for i, need in enumerate(preds):
            move = state ^ (1 << i)
            if need & state == need and move.bit_count() < p and move not in seen:
                seen.add(move)
                todo.append(move)
    assert not any(s >> (len(preds) - 1) for s in seen)
    return seen


def signed_terms(indices):
    for use in product((0, 1), repeat=len(indices)):
        yield [i for i, b in zip(indices, use, strict=True) if b]


def joint(p, preds):
    rec = parent("recycle")
    wire = parent("wiring")
    rec.P, rec.LEFT, rec.RIGHT = p, p - 1, 2 * p - 1
    forms, old = rec.formula()
    n = len(forms)
    more = []
    for i, need in enumerate(preds):
        pat = {n + v: 1 for v in members(need)}
        pat[n + i] = 0
        more.append(pat)
    more.append({n + len(preds) - 1: 1})
    seen = reversible(p, preds)
    matching = rec.matching_moment(forms)

    @cache
    def pebble(indices):
        return (
            sum(
                (-2) ** len(sub)
                for sub in signed_terms(indices)
                if sum(1 << (i - n) for i in sub) in seen
            )
            % p
        )

    # Affine lines over 23 points in each of 12 rows. Any pair meets at most
    # once, so an XOR of b lines has weight at least b*(13-b) through b=8.
    q, rows = 23, 12
    masks = []
    for i in range(n + len(preds)):
        a, b = divmod(i, q)
        masks.append(sum(1 << (j * q + (j * a + b) % q) for j in range(rows)))
    assert len(masks) <= q**2 and all(m.bit_count() == rows for m in masks)
    assert all((a & b).bit_count() <= 1 for a, b in combinations(masks, 2))
    assert min(b * (13 - b) for b in range(2, 9)) == 22

    @cache
    def value(mask):
        # Recover any support of at most four lines from intersection counts.
        # Members meet the XOR in >=9 places and outsiders in <=4.
        support = [i for i, line in enumerate(masks) if (line & mask).bit_count() >= 9]
        if len(support) > 4:
            return 0
        test = 0
        for i in support:
            test ^= masks[i]
        if test != mask:
            return 0
        left = frozenset(i for i in support if i < n)
        right = frozenset(i for i in support if i >= n)
        return matching(left) * pebble(right) % p

    assert value(0) == 1
    rng = Random(73)
    checks = 0
    for clause, pat in enumerate(old + more):
        # Make this label legal on a genuine pair of binary strings.
        seed = 0
        for i, bit in pat.items():
            free = masks[i]
            for j in pat:
                if i != j:
                    free &= ~masks[j]
            assert free
            if bit:
                seed |= free & -free
        z = wire.binary_input(seed, q * rows, rng)
        assert all((z & masks[i]).bit_count() % 2 == bit for i, bit in pat.items())
        terms = []
        for sub in signed_terms(pat):
            code = 0
            for i in sub:
                code ^= masks[i]
            terms.append((code, (-1) ** sum(pat[i] for i in sub)))
        # Zero, odd weight (no preimage), one within-clause shift and
        # every single logical character from the opposite factor.
        cross = masks[n:] if clause < len(old) else masks[:n]
        for shift in [0, 1, masks[next(iter(pat))], *cross]:
            assert sum(sign * value(shift ^ code) for code, sign in terms) % p == 0
            checks += 1

    # Duplicate a terminal row at the apex. The two opposite units cover
    # every seed assignment, even when each list separately has small overlap.
    terminal = next(next(iter(pat)) for pat in old if len(pat) == 1)
    apex = next(iter(more[-1]))
    assert {terminal: 0} in old and {apex: 1} == more[-1]
    bad_pyramid = masks[n:-1] + [masks[terminal]]
    assert all((a & b).bit_count() <= 1 for a, b in combinations(bad_pyramid, 2))
    assert masks[terminal] ^ bad_pyramid[-1] == 0
    for bit in (0, 1):
        assert (bit == 0) ^ (bit == more[-1][apex])
    return len(seen), n, len(masks), len(old), len(more), checks


if __name__ == "__main__":
    size = 5
    dag = pyramid(size)
    print("Pyramid words and two-way merges", descent(size, dag))
    print("States, old/total bits, old/extra labels, shifts", joint(size, dag))
