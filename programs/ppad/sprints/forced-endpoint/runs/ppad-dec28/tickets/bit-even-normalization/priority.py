"""Replay the shared k-bit word and both term families of witness.md exactly."""
from collections import Counter, defaultdict
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT / "bit-joint-cell" / "pair_replay.py"
PIN = "e5e55cc0101bef0e6e8853ed905ece324a549f91"
assert OLD.read_bytes() == subprocess.check_output(
    ["git", "show", f"{PIN}:{OLD.relative_to(Path.cwd())}"])
sys.path.insert(0, str(OLD.parent))
# The parent checks its own replay, the generator and switch ports against Git.
from pair_replay import Circuit, coefficients, lookup, number, pair

n, k, b, J = 32769, 4, 4, 8
m = (8*n-1).bit_length()
M = 1 << m
S = 512*(2*m-1)*M//2
G = (512*((m+1)//2 + m//2)+1)*M//b + J
g = G//2
assert (n-1).bit_length() == 1 << k and b == J//2 == 1 << (k-2)


def price():
    # Counts by lifted pattern type over all physical first-link steps.
    types = {((-1, -1, 1, 1), 2): n,
             ((-1, 0, 1, 1), 2): 1,
             ((0, 0, 1, 1), 2): M//2-n-1,
             ((1, 1, 1, 1), 2): S-M//2,
             ((1, 1), 1): 4*n, ((1, 0), 1): M-4*n}
    assert sum(types.values()) == S+M
    terms = 12*J + sum(cnt*b*lookup(*key)[1] for key, cnt in types.items())
    mass = 8*J + sum(cnt*lookup(*key)[2] for key, cnt in types.items())
    assert lookup((-1, -1, 1, 1), 2)[1:] == (12, 32)
    assert terms <= 12*J+b*(256*S+16*M) and mass <= 8*J+1024*S+32*M
    # Independent boundary decodes, with each singleton's two output decodes
    # reused for the flags. Padding constants need no XOR gate.
    decodes = 2*b*(G-J) - (M-2*J) - (M-4*n) + 2*J
    net = Circuit()
    a = net.leaf([net.zero]*b, [net.zero]*b)
    leaf_cost = net.count
    ab = pair(net, a, a)
    join_cost = net.count-leaf_cost
    net.join(ab, ab)
    assert net.count-leaf_cost == 2*join_cost
    assert join_cost == 1+3*(k-1)
    extra = J+(J-1)*join_cost+3*(k-1)
    gates = decodes+G*leaf_cost+(G-1)*join_cost+extra
    print("S, rank, terms, mass, binary gates, input incidences",
          S, g+1, terms, mass, gates, 2*gates)


def raw_gate(left, right, constant=False):
    shape = tuple(-v if constant else 1 for v in left) + (1, 1)
    values = (() if constant else left) + right
    lifted = tuple(z for v in values for z in (0, v))
    return lookup(shape, 2)[0].get(lifted, 0)


def trace(left, right, initial):
    # Two successive directions. The four middle bits are zero.
    return (raw_gate(left[:2], (0, 0), initial), raw_gate(left[2:], (0, 0), initial),
            raw_gate((0, 0), right[::2]), raw_gate((0, 0), right[1::2]))


def test(mask, x):
    net = Circuit()

    def decoded(v):
        return net.xor(net.zero, (v, 0))

    def branch(l, r):
        return net.leaf(list(map(decoded, l)), list(map(decoded, r)))

    flags, changes, outputs = [], [], []
    for j in range(J):
        u = 1-((mask >> j) & 1)
        outputs.append((u, u))
        changes.append(raw_gate((1, 1), (u, u), True))
        flags.append((net.gate(decoded(u), decoded(u), 1),
                      [((j >> bit) & 1, 0) for bit in range(k-1)]))
    assert all(d in (0, 2) for d in changes)
    assert all((sum(outputs[j])+sum(outputs[j+1])) % 2 == 0 for j in range(0, J, 2))
    while len(flags) > 1:
        flags = [(net.gate(p, q, 14), [net.mux(p, v, w) for v, w in zip(i, j)])
                 for (p, i), (q, j) in zip(flags[::2], flags[1::2])]
    mode, index = flags[0]

    l, mid, r = (1, 1, 1, 1), (x, 0, 0, 0), (1, 1, 1, 0)
    traces = [trace(l, mid, True), trace(mid, r, False)]
    assert list(map(sum, traces)) == [4-x, x-3]
    if x:
        assert traces[0] == (2, 2, -1, 0)
    group = pair(net, branch(l, mid), branch(mid, r))
    # Pair the four other odd cells together. All groups off this leftmost
    # path are even. Only their parity can affect the inferred output.
    assert (2*n+1) % b == 3 and (2*n+1)//b*b == 65536
    assert len({v & ~(3 << 4) for v in (0, 4, 8)}) == 3
    assert group[0][0] == 1
    depth = g.bit_length()-1
    for _ in range(depth):
        group = net.join(group, (net.zero, [net.zero]*(k-1)))
    z = [mode[0]] + [net.mux(mode, i, a)[0] for i, a in zip(index, group[1])]
    assert len(z) == k

    # Every term sees these same four bits. Price includes all inactive paths.
    c, denominator = coefficients(k-2)
    even = sum(d*denominator//2 for j, d in enumerate(changes)
               if z[0] and z[1:] == [(j >> i) & 1 for i in range(k-1)]
               and (j != 0 or outputs[0] == (0, 0)))
    odd = sum(s*e*w for side, tr in enumerate(traces) for e in tr for s in (-1, 1)
              for u, w in enumerate(c)
              if not z[0] and side == z[1] and s == 1-2*z[2] and not u & z[3])
    assert even+odd == denominator
    if mask:
        assert even == denominator and z[0] == 1
        assert sum(bit << i for i, bit in enumerate(z[1:])) == (mask & -mask).bit_length()-1
    else:
        assert odd == denominator and z[0] == 0 and z[1] == 1-x
        assert number([(bit, 0) for bit in z[2:]]) == (-3 if x == 0 else 3)
    return outputs[0], tuple(z)


if __name__ == "__main__":
    price()
    settings = defaultdict(Counter)
    for subset in range(1 << J):
        for x in (0, 1):
            reading, word = test(subset, x)
            settings[reading][word] += 1
    assert settings[(0, 0)] == Counter({(1, 0, 0, 0): 256})
    assert len(settings[(1, 1)]) == 9 and sum(settings[(1, 1)].values()) == 256
    print("forced fiber and variable fiber", dict(settings))
