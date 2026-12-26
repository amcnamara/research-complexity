"""Full-cube controls and clone wiring for blocks.md. Run with python3 -B blocks.py."""

from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

# Pin the physical proof-table compiler in the shared checkout.
source = (Path(__file__).resolve().parents[8] / "programs/representation-complexity/"
          "sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire")
assert sha256((source / "compiler.py").read_bytes()).hexdigest() == (
    "511686ecf879764135b1963b5d74d24e72e7c02ff7a98d7d757b26dd5fcffe96"
)
sys.path.insert(0, str(source))
from compiler import Positive, compile_proofs  # noqa: E402


def seeds(d):
    if not d:
        yield ()
    else:
        for part in seeds(d-1):
            for label in range(max(part, default=-1)+2):
                yield part + (label,)


def cube(n):
    ones = (1 << (1 << n)) - 1
    return [ones // ((1 << (1 << i)) + 1) << (1 << i) for i in range(n)], ones


def skeleton(block, h):
    """Build actual copies, with a fixed pointer per tagged edge."""
    d = len(block)
    cross = [set(block[:i]) & set(block[i:]) for i in range(d+1)]
    pins = [None] * (d+1)
    free = set()
    for i in range(d, -1, -1):
        free &= cross[i]
        free.update(sorted(cross[i]-free)[:h-len(free)])
        pins[i] = sorted(cross[i]-free)
    circuit = Positive(2*d)
    layer = [{(): 1}]
    for i, label in enumerate(block, 1):
        level = {}
        for name in product(range(2), repeat=len(pins[i])):
            fixed = dict(zip(pins[i], name))
            arms = []
            for bit in (0, 1):
                # A conflicting arm can go anywhere, here use the new bit.
                prev = {**fixed, label: bit}
                child = layer[-1][tuple(prev[j] for j in pins[i-1])]
                arms.append(circuit.add("&", child, 2*i+bit))
            level[name] = circuit.add("|", *arms)
        layer.append(level)
    assert len(circuit.gates) == 3*sum(map(len, layer[1:]))
    return circuit, layer, [1 << len(s) for s in cross]


def check(block):
    d = len(block)
    groups = [[i for i in range(d) if block[i] == j] for j in set(block)]
    edges = [(a, b) for g in groups for a, b in zip(g, g[1:])]
    x, ones = cube(2*d)
    collision, guard, occupied, agreement = 0, 0, ones, ones
    for i in range(d):
        collision |= x[2*i] & x[2*i+1]
        occupied &= x[2*i] | x[2*i+1]
    for a, b in edges:
        guard |= (x[2*a] & x[2*b+1]) | (x[2*a+1] & x[2*b])
    for g in groups:
        yes = [ones, ones]
        for i in g:
            for b in (0, 1):
                yes[b] &= x[2*i+b]
        agreement &= yes[0] | yes[1]
    target = occupied & (collision | (ones ^ guard))
    assert target == ((occupied & collision) | agreement)
    assert not edges or (target != occupied and target != (occupied & collision))

    def keep(support):
        return all((support >> (2*a) & 3) == (support >> (2*b) & 3)
                   for a, b in edges)

    count = 0
    for h in range(d//2+1):
        q, layer, states = skeleton(block, h)
        root = layer[-1][()]
        assert q.evaluate(x, ones)[root] == occupied
        for cols in (set(), set(range(2+2*d+len(q.gates)))):
            out, j, tables, width = compile_proofs(q, root, keep, cols)
            assert width == min(1 << h, max(states))
            assert out.evaluate(x, ones)[j] == agreement
            for level, s in zip(layer, states):
                assert len(level) == (s+(1 << h)-1) >> h
                for v in level.values():
                    assert len(tables[v].r) == len(tables[v].c) == min(s, 1 << h)
            count += 1
    return count


def profile(block):
    """Enumerate the full independent occurrence profiles by word splitting."""
    d = len(block)
    legal = [w for w in product(range(2), repeat=d)
             if all(w[i] == w[block.index(v)] for i, v in enumerate(block))]
    profiles = []
    for i in range(d+1):
        # One histogram for T_i, then one per arm for both P and its port.
        for bit in ([None, 0, 1] if i else [None]):
            suffixes = Counter(w[i:] for w in legal if bit is None or w[i-1] == bit)
            hist = Counter(suffixes.values())
            hist[0] = 2**(d-i)-len(suffixes)
            r = len(set(block))
            done = r-len(set(block[i-(bit is not None):]))
            assert hist[1 << done] == 2**(r-done-(bit is not None))
            assert hist[0]+hist[1 << done] == 2**(d-i)
            profiles.append(hist)
    return profiles


def orders(m):
    pairs = tuple(v for j in range(1, m+1) for v in (j, j))
    staggered = tuple(v for j in range(1, m+1) for v in (0, j))
    return (0,)*m+pairs+(0,), tuple(range(1, m+1))+staggered+(0,)


if __name__ == "__main__":
    instances = [p for d in range(2, 6) for p in seeds(d) if len(set(p)) < d]
    instances.extend(orders(2))
    print(len(instances), "orders,", sum(4**len(p) for p in instances),
          "full inputs,", sum(map(check, instances)), "compilations")
    for m in range(2, 5):
        a, b = orders(m)
        assert profile(a) == profile(b)
        print(m, "matched, widths", max(skeleton(a, m+1)[2]), max(skeleton(b, m+1)[2]))
