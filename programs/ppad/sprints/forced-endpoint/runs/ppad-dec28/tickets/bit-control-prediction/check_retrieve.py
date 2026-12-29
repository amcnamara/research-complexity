"""Finite checks of agreement, recursive restriction and exact register cleanup."""

from collections import Counter
from functools import cache
from itertools import combinations
from random import Random


def mobius(table, j):
    row = list(table)
    for k in range(j):
        for a in range(len(row)):
            if a & (1 << k):
                row[a] ^= row[a ^ (1 << k)]
    return row


def monomial():
    # A maximal degree monomial remains after all exterior assignments.
    count = 0
    for bits in range(256):
        truth = [(bits >> j) & 1 for j in range(8)]
        terms = [m for m,c in enumerate(mobius(truth, 3)) if c]
        for mask in terms:
            if any(m.bit_count() > mask.bit_count() for m in terms):
                continue
            for base in range(8):
                if base & mask:
                    continue
                assert sum(v for j,v in enumerate(truth) if j & ~mask == base) % 2 == 1
                count += 1
    return count


def independent():
    rng = Random(8621)
    for _ in range(100):
        # Blocks are disjoint. Each support can address at most four others.
        n = rng.randrange(2, 80)
        supp = [set([i] + rng.choices(range(n), k=4)) for i in range(n)]
        left = set(range(n))
        keep = []
        while left:
            graph = {i: {j for j in left if j != i and (i in supp[j] or j in supp[i])}
                     for i in left}
            j = min(graph, key=lambda t: len(graph[t]))
            assert len(graph[j]) <= 8
            keep.append(j)
            left -= {j} | graph[j]
        assert all(i not in supp[j] and j not in supp[i] for i,j in combinations(keep,2))
        assert 9*len(keep) >= n


def recursive():
    # Five unknown bits controlling local truth tables on six label pins.
    # One known nonlinear baseline cancels from all pair differences.
    width = 6
    masks = (7, 14, 28, 48, 33)
    words = range(1 << len(masks))
    rng = Random(67112)
    stats = Counter()

    @cache
    def raw(x,z):
        y, sites = int((z & 41) == 41), 0
        for j,mask in enumerate(masks):
            if z & mask == mask:
                y ^= ((x >> j) & 1) << (j+1)
                sites |= 1 << j
        return y, sites

    @cache
    def restricted(x,domain):
        return tuple(raw(x,z)[0] for z in domain)

    @cache
    def supports(domain, candidates):
        all_t = set()
        for x in candidates:
            v = [a ^ b for a,b in zip(restricted(x,domain),restricted(candidates[0],domain))]
            all_t.update(m for m,c in enumerate(mobius(v,len(domain).bit_length()-1)) if c)
        return tuple(sorted(all_t))

    @cache
    def prepare(x,domain,candidates,deg,label):
        reply, sites = raw(x,label)
        keep = tuple(y for y in candidates if not ((x^y) & sites))
        assert all(raw(y,label) == (reply, sites) for y in keep)
        support = supports(domain, keep)
        assert max((m.bit_count() for m in support), default=0) <= deg
        pins = 0
        for mask in support:
            if mask.bit_count() == deg and not mask & pins:
                pins |= mask
        branches = []
        if deg:
            for pattern in range(len(domain)):
                if pattern & ~pins:
                    continue
                sub = tuple(z for j,z in enumerate(domain) if j & pins == pattern)
                assert all(m.bit_count() < deg for m in supports(sub,keep))
                branches.append(sub)
        else:
            assert len({restricted(y,domain) for y in keep}) == 1
        return keep, tuple(branches), (reply, sites, x & sites)

    for x in words:
        for trial in range(4):
            # Each node has a reversible tape. Record work and inverse actions
            # separately to check every update at replay time.
            tape, registers, log = {}, {}, []

            def flip(name, val):
                assert name not in registers or registers[name] == val
                if name in registers:
                    del registers[name]
                else:
                    registers[name] = val

            def do(name, val):
                flip(name, val)
                log.append((name,val))
                stats["raw_peak"] = max(stats["raw_peak"], sum(t[0]=="raw" for t in registers))
                stats["updates"] += 1

            def build(path, dom, candidates, deg):
                tape[path] = rng.choice(dom)
                keep, sub, t = prepare(x,dom,candidates,deg,tape[path])
                stats["nodes"] += 1
                stats["ambiguous"] += int(len(keep)>1)
                do(("raw",path),t)
                start = len(log)
                for i,ds in enumerate(sub):
                    build((*path,i),ds,keep,deg-1)
                work = log[start:]
                compatible = [y for y in keep if all(
                    restricted(y,ds)==registers["answer",(*path,i)] for i,ds in enumerate(sub))]
                vals = {restricted(y,dom) for y in compatible}
                assert len(vals) == 1
                val = vals.pop()
                assert val == restricted(x,dom)
                do(("answer",path),val)
                for name,v in reversed(work):
                    do(name,v)
                do(("raw",path),t)

            whole = tuple(range(1<<width))
            build((), whole, tuple(words), 3)
            assert registers == {("answer",()):restricted(x,whole)}
            for name,v in reversed(log):
                flip(name,v)
            assert not registers
    assert stats["raw_peak"] <= 4
    return stats


if __name__ == "__main__":
    print("maximal monomials", monomial())
    independent()
    print(recursive())
