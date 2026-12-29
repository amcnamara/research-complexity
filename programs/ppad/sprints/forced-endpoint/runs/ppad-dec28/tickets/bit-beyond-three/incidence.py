"""Check wiring and coalescing on synthetic control families, not path search."""
from itertools import combinations, permutations, product
from pathlib import Path
from random import Random
from subprocess import check_output
import sys
from types import ModuleType

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[7]
RNG = Random(398)


def pinned(ticket, module, revision):
    path = HERE.parent / ticket / (module + ".py")
    raw = check_output(["git", "show", revision + ":" + str(path.relative_to(ROOT))], cwd=ROOT)
    assert raw == path.read_bytes()
    obj = ModuleType(module)
    obj.__file__ = str(path)
    sys.modules[module] = obj
    exec(compile(raw, str(path), "exec"), vars(obj))
    return obj


def graph(p):
    # Edges between (x, y) and a line (a, b) when y = ax + b.
    return [(x*p+(a*x+b) % p, p*p+a*p+b)
            for x, a, b in product(range(p), repeat=3)]


def cuts(edges, mask):
    # Compute the control table for a fixed mask by deleting one edge.
    result = {}
    for j in mask:
        u, v = edges[j]
        part = {u}
        while True:
            nxt = set(part)
            for i in mask:
                if i != j and part.intersection(edges[i]):
                    nxt.update(edges[i])
            if nxt == part:
                break
            part = nxt
        assert v not in part
        result[j] = sum(1 << t for t in part)
    return result


def read(word, edge_masks, control, seed, deleted=0, distinguished=False):
    raw = word & ~deleted
    m = max(edge_masks).bit_length()
    state = ((1 << m)-1) * seed
    for i in control:
        if (raw >> i) & 1 and not (distinguished and not i):
            state ^= edge_masks[i]
    restored = state ^ (((1 << m)-1) * seed)
    result = 0
    for i, side in control.items():
        value = seed if distinguished and not i else (restored & side).bit_count() % 2
        assert value == (raw >> i) & 1
        result |= value << i
    return result


def signatures(edges):
    return [(1 << u) | (1 << v) for u, v in edges]


def incidence():
    edges = graph(2)
    sig = signatures(edges)
    r = len(edges)
    tested = 0
    for k in range(6):
        for mask in combinations(range(r), k):
            control = cuts(edges, mask)
            for word in range(1 << r):
                for seed in (0, 1):
                    read(word, sig, control, seed)
                    tested += 1
    print("Parity patterns", tested)
    edges = graph(3)
    sig = signatures(edges)
    for _ in range(1000):
        word = RNG.randrange(1 << len(edges))
        subset = RNG.sample(range(len(edges)), 5)
        read(word, sig, cuts(edges, subset), word & 1, distinguished=True)
    print("Larger graph", len(sig), max(sig).bit_length(), 1000)


def surgery():
    # Actual cell lists: one mask gate per digit apart from the initial
    # bit, one XOR per incident edge at each endpoint. A deletion bypasses
    # the corresponding cells in the lists, leaving the other cells intact.
    edges = graph(2)
    fields = 4
    pairs = list(product(range(fields), range(len(edges))))[1:]
    actions = 0
    for _ in range(64):
        RNG.shuffle(pairs)
        ands = set(pairs)
        chains = {(f, v): [j for j, e in enumerate(edges) if v in e and (f, j) in ands]
                  for f in range(fields) for v in range(8)}
        words = [RNG.randrange(256) for _ in range(fields)]
        seed = words[0] & 1
        control = cuts(edges, RNG.sample(range(8), 5))
        for step in range(len(pairs)+1):
            assert len(ands) + sum(map(len, chains.values())) == 3*(len(pairs)-step)
            for f in range(fields):
                responses = 0
                for v in range(8):
                    out = seed
                    for j in chains[f, v]:
                        assert (f, j) in ands
                        out ^= (words[f] >> j) & int(j in control)
                    responses |= (out ^ seed) << v
                for i, side in control.items():
                    bit = seed if f == i == 0 else (responses & side).bit_count() % 2
                    assert bit == (words[f] >> i) & 1
            if step < len(pairs):
                f, j = pairs[step]
                ands.remove((f, j))
                for v in edges[j]:
                    chains[f, v].remove(j)
                words[f] &= ~(1 << j)
                actions += 1
    print("Three-gate deletions", actions)


def records(raw, m, r, base, blocks, rows):
    # Recompute J from the actual records. At each of the four names
    # touching a row verify equality of both whole records at the
    # original and the recovered representative offset.
    width = m.bit_length()
    q = 6+2*width
    assert len(raw) == 2*m*q
    D = 1 << r
    def rec(i):
        return tuple(raw[(s*m+i-1)*q:(s*m+i)*q] for s in (0, 1))
    sites = [base+j for j in range(blocks*D)]
    active = [t for t in range(r) if any(
        rec(i) != rec(i + ((i % D) ^ (1 << t)) - (i % D)) for i in sites)]
    assert len(active) <= 5 and base % D == 0
    edges = graph(2)[:r]
    slots = cuts(edges, active)
    sig = signatures(edges)
    first = True
    for row in rows:
        for rr in rec(row):
            assert rr[:2] == "10"
            for pos in (2, 2+width):
                original = int(rr[pos:pos+width], 2)
                assert original in sites
                if first:
                    seed = original & 1
                low = read(original % D, sig, slots, seed, distinguished=first)
                first = False
                assert rec(original) == rec(original-original % D+low)
    return len(active)


def printed():
    cut = "ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214"
    sec = "a88b85e1895c63454c88bb560c146370e79d0ade"
    price = "7fe83ce03f6b447a8bce4c8ccb583846b592e4ac"
    lists = pinned("bit-simultaneous-cuts", "lists", cut)
    pins = pinned("bit-shared-crossings", "pins", sec)
    full = pinned("bit-shared-crossings", "full", sec)
    sw = pinned("bit-gate-attribution", "switches", price)
    counts = [0]*4
    sizes = set()
    for js in permutations(range(8), 3):
        for signs in product((0, 1), repeat=3):
            p = lists.Print(104, 1, list(zip(js, signs)), [0, 1, 0, 1], joint=True)
            word = p.word([RNG.randrange(2) for _ in range(2*p.n)])
            sizes.add(records(word, p.m, p.r, p.base, 11, [x+1 for x in p.rows]))
            counts[0] += 1
    for p in lists.tests():
        word = p.word([RNG.randrange(2) for _ in range(2*p.n)])
        sizes.add(records(word, p.m, p.r, p.base, 11, [x+1 for x in p.rows]))
        counts[1] += 1
    p = lists.Print(447, 5, [(j, 1) for j in range(5)], [0, 1, 0, 1, 0, 1])
    sizes.add(records(p.word([RNG.randrange(2) for _ in range(2*p.n)]),
                      p.m, p.r, p.base, 11, [x+1 for x in p.rows]))
    counts[1] += 1
    f = full.Sections(77, 2)
    for mode, selected in f.controls():
        s, p, _ = f.template(mode, selected)
        bits = list(pins.encode(s) + pins.encode(p))
        for i in f.offsets:
            bits[i] = str(RNG.randrange(2))
        sizes.add(records("".join(bits), f.m, 2, f.B, 11, [x+1 for x in f.rows]))
        counts[2] += 1
    loc = list(product(range(2), range(26, 28), range(2), range(2)))
    for pair in combinations(loc, 2):
        for signs in product(range(2), repeat=2):
            maps = sw.build(2, (0, 25, 0, 0), pair, signs, False)
            raw, free = sw.print_rows(maps, 2)
            bits = list(raw)
            for i in free.values():
                bits[i] = str(RNG.randrange(2))
            sizes.add(records("".join(bits), len(maps[0])-1, 2, 28, 8, range(25, 28)))
            counts[3] += 1
    print("Printed controls", counts, "selected counts", sorted(sizes))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    incidence()
    surgery()
    printed()
