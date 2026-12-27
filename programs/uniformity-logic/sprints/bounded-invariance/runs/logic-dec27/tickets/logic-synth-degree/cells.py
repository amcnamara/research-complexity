"""Specialize the published degree-three cell interface to a contrary local rule."""
from functools import cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product
from math import isqrt
from pathlib import Path
import sys

# Original generator and local block decoder, pinned without changing the receiver.
# 48a6cdee567142a1379f1df55ab295b09b95d9f9, logic-symmetry-degree/ports.py
sys.dont_write_bytecode = True
source = Path(__file__).resolve().parents[1] / "logic-symmetry-degree" / "ports.py"
assert sha256(source.read_bytes()).hexdigest() == "97d598007ff305161b38c624a867dbe74736eaba308f913963973efdaab01485"
spec = spec_from_file_location("receiver_ports", source)
ports = module_from_spec(spec)
spec.loader.exec_module(ports)

k = 12
c = ports.size(k)


def all_votes(g):
    """Read only adjacency. Check own letter zero and right neighbor letter one."""
    _, block = ports.reader(g, k)

    def walk(a, b, steps):
        for _ in range(steps):
            a, b = b, ports.one({z for z in g[b] - {a} if g[z] != {b}})
        return b

    @cache
    def checked(root):
        cell = block(root)
        adjacent = {}
        for side, (tip, next_point) in cell.tips.items():
            axis = int(side >= 6)
            hub = walk(tip, next_point, k)
            inward = ports.one({p for p, depths in ports.terminal_depths(g, hub, k-1).items()
                                if depths == {4 + 3*axis}})
            dest = walk(hub, inward, 2*k)
            other = block(dest)
            ports.need(other.hubs[axis] == hub)
            ports.need(other.tips[(15 if axis else 9) - side] == (next_point, tip))
            adjacent[side] = dest
        return adjacent

    votes = set()
    for f in range(len(g)):
        try:
            ds = ports.terminal_depths(g, f, c+k)
            v = ports.one({u for u in g[f] if len(ds[u]) >= 2})
            prev = f
            for i in range(1, c+1):
                if i == c or len(g[v] - {prev}) != 1:
                    break
                prev, v = v, ports.one(g[v] - {prev})
            ports.need(block(v).tail[i-1] == f)
            right = checked(v)[4]
            checked(right)
            if block(v).color == 0 and block(right).color == 1:
                votes.add(f)
        except (KeyError, ValueError):
            pass
    return votes


def compare(letters, h, v, seed):
    g, blocks = ports.make(letters, h, v, k=k, seed=seed)
    assert max(map(len, g)) == 3
    expected = {f for i, (_, tail, _) in enumerate(blocks)
                if letters[i] == 0 and letters[h[i]] == 1 for f in tail}
    votes = all_votes(g)
    assert votes == expected
    n, b = len(g), len(votes)
    assert 2*b < n
    return n, b


if __name__ == "__main__":
    attempts = positive = 0
    for labels in product(range(2), repeat=2):
        for h in permutations(range(2)):
            for v in permutations(range(2)):
                n, b = compare(labels, h, v, attempts)
                attempts += 1
                positive += b > 0
    print(attempts, "two-cell fixtures,", positive, "with a passing cell")
    for repetitions in (1, 2, 4):
        rows = range(2*repetitions)
        n, b = compare([0, 1]*repetitions, [i ^ 1 for i in rows], list(rows), 90+repetitions)
        log, root = n.bit_length(), isqrt(n-1)+1
        assert b == c*repetitions and min(b, n-b) >= max(log, root)
        print(n, "points,", b, "true,", n-b, "false, cutoffs", log, root)
