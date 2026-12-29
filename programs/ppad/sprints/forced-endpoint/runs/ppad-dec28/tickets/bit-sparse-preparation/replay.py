"""Author checks for the sparse preparation restriction."""
from collections import Counter
from itertools import product
from pathlib import Path
import runpy
import shutil
import subprocess
import sys


HERE = Path(__file__).resolve().parent
S, T, B = 8192, 4, 16
K = S.bit_length()-1


def prepare(gates):
    # A binary XOR for every pair of names and a second
    # gate accumulating parity. Add a gate with a repeated
    # raw input pin. Only the low digit of each name is read.
    contacts, values = [], []
    previous = 0
    for j, (a, b, _) in enumerate(gates[3:], 3):
        contacts.extend([(j, 0, 0), (j, 1, 0)])
        pair = (1 ^ (a & 1)) ^ (b & 1)
        previous ^= pair
        values.extend([pair, previous])
    contacts.extend([(3, 0, 0)] * 2)
    values.append((gates[3][0] & 1) | (gates[3][0] & 1))
    return contacts, values


def array_cost(contacts, values):
    # m a power of two. Every w-bit name is legal. The two
    # lists alternate through the same stream of raw literals
    # followed by signed taps of one shared parity output.
    m = 2*S
    w = (m-1).bit_length()
    length = (S-3)*(2*K+4)
    slots = 2*m*(2*w+4)
    support = {((j-3)*(2*K+4) + side*K + col) for j, side, col in contacts}
    counts = Counter()
    for record in range(2*m):
        side = record % 2
        for i in range(2*w):
            slot = record*2*w+i
            if slot < 3*length:
                sign, p = divmod(slot, length)
                counts[side, "inside" if p in support else "outside", sign % 2] += 1
            else:
                counts[side, "tap", slot % 2] += 1
        # Four fixed truth bits, even in helper records.
        counts[side, "constant", 0] += 4
    raw, external, taps, constants = 0, 0, 0, 0
    for (side, kind, _), number in counts.items():
        if kind == "tap":
            taps += number
        elif kind == "constant":
            constants += number
        else:
            raw += number
            external += number if kind == "outside" else 0
    assert all(counts[side, kind, sign] > 0 for side, kind, sign in
               product(range(2), ("inside", "outside", "tap"), range(2)))
    assert raw == 3*length and raw-external == 3*len(support)
    assert slots == raw+taps+constants == sum(counts.values())
    gates = len(values)
    internal = 2*(S-3)-1  # current pair, and previous parity after step one
    assert len(support) == 2*(S-3) and len(contacts)+internal+1 == 2*gates
    print("gates, raw inputs, internal inputs, constant inputs, distinct contacts",
          gates, len(contacts), internal, 1, len(support))
    print("L, N, raw, outside raw, repeated taps, constants",
          length, slots, raw, external, taps, constants)
    # If all truth tables output zero except the first S
    # coordinate always one, the graph is one fixed red edge.
    # The fixture tests cost and dependence, not correctness.


def paths():
    six = runpy.run_path(str(HERE.parent / "bit-leading-length/six_check.py"))
    pool = runpy.run_path(str(HERE.parent / "bit-aggregate-uses/pool_check.py"))
    build = six["fixture"]()
    old_positions = pool["control_positions"](B, T, 16)
    assert all(j == 0 for _, j in old_positions)
    positions = [(g, 1) for g, _ in old_positions]
    # Merely freezing the earlier controls would freeze the
    # demands. A single changed demand reaches every later
    # parity and hence all copies of the final parity.
    trapped = []
    for err in (0, 1):
        old = build([(0, 0, 0)]*T, [0]*T, [0]*T, [0]*T, [err, 0, 0, 0])
        trapped.append(prepare(pool["enlarge"](old, B, T, S, old_positions, six))[1])
    assert trapped[0][-2] != trapped[1][-2]
    # Both selector families can have the same image. Moves
    # preserve the low digit, even on single replacements.
    choices = [(0, 1, 0, 1), (2, 1, 0, 1), (4, 5, 0, 1),
               (0, 1, 2, 1), (4, 5, 4, 5), (6, 7, 6, 7)]
    start = S-1024
    counts = Counter()
    reference = None
    digits = None
    for v, z, family, role, error in product(range(2), choices, range(2),
                                             range(3), range(2)):
        data = [six["bits"]((3*i+v) % 8, 3) for i in range(T)]
        old = build(data, [0]*T, [0]*T, [0]*T, [0]*T)
        src = pool["enlarge"](old, B, T, S, positions, six)
        for i in range(8):
            a, b = 192*B+2*((i+v) % 2), 192*B
            src[start+i] = (a, b, six["XOR"])
        for i, gate in enumerate(z):
            assert gate % 2 == i % 2
            sel = S-17*T+i
            a, b, tab = src[sel]
            src[sel] = ((start+gate, b, tab) if i % 2 else (a, start+gate, tab))
            active = i//2 == family
            r = (role+i % 2) % 3 if active else 3
            wanted = 0
            if active:
                addr = src[start+gate][0]-192*B
                wanted = data[addr][r] ^ data[0][r] ^ (error and i % 2 == 0)
            for j, bit in enumerate((*six["bits"](r, 2), wanted)):
                g, column = positions[3*T+3*i+j]
                src[g] = (B+(bit << column), B, six["PASS"])
        assert all(x < j and y < j for j, (x, y, _) in enumerate(src[3:], 3))
        contacts, values = prepare(src)
        now = tuple(src[j][side] >> bit & 1 for j, side, bit in contacts)
        if reference is None:
            reference = values
            digits = now
            touched = set(contacts)
            assert all((g, 0, j) in touched for g, j in old_positions)
            assert all((g, 0, j) not in touched for g, j in positions)
            array_cost(contacts, values)
        assert now == digits and values == reference
        fg = [six["proposals"](src, x) for x in range(8)]
        flags = tuple(int(not (error and r == role)) for r in range(3))
        path = six["PATH"][flags]
        assert fg[0][0] and fg[0][1] == fg[fg[0][0]][1] == 0
        edges = {(x, f) for x, (f, _) in enumerate(fg) if fg[f][1] == x}
        assert edges == set(zip(path, path[1:]))
        assert len(set(path)) == 7 and (path[-1] >= 4) == (not error)
        counts[family, error] += 1
    assert len(counts) == 4 and len(set(counts.values())) == 1
    print(len(old_positions), "old controls touched,", sum(counts.values()),
          "paths with identical DAG outputs,", counts[0, 0], "per family and colour")


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    subprocess.run([sys.executable, "-B", "switch_check.py"], cwd=HERE, check=True)
    paths()
    lean = shutil.which("lean") or Path.home() / ".elan/bin/lean"
    project = next(p / "lean" for p in HERE.parents if (p / "lean/lean-toolchain").is_file())
    for proof in ("Switch.lean", "Support.lean"):
        subprocess.run([lean, HERE / proof], cwd=project, check=True)


if __name__ == "__main__":
    main()
