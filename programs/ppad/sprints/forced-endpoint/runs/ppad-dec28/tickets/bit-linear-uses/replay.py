"""Drive rows.cpp with the two fixed examples, using native 32-bit integers."""

from array import array
from pathlib import Path
from subprocess import PIPE, Popen, run
from tempfile import TemporaryDirectory

from fixtures import Example, cols, fixtures


def stream(ex, a, dest):
    def put(*nums):
        data = array('i', nums)
        assert data.itemsize == 4
        dest.write(data.tobytes())

    put(a.n, a.r, a.d, len(a.groups[3]), a.M)
    put(*a.level)
    put(*a.zero)
    for group in a.groups:
        put(*group)

    # Shift truth entries on the trace. Gates carrying parameters always have
    # offset zero at both ends. Preserve every syntactic input of every gate.
    rows = array('i')
    for k in range(a.n, len(a.wires)):
        op, args, tag = a.wires[k]
        mask = sum(a.zero[t] << j for j, t in enumerate(reversed(args)))
        shifted = sum((a.zero[k] ^ (op >> (j ^ mask) & 1)) << j
                      for j in range(1 << len(args)))
        if tag is not None:
            assert not mask and not a.zero[k] and len(args) == 1
        key = -1 if tag is None else tag[0]*8 + tag[1]*4 + tag[2]
        rows.extend((shifted, *args, *([-1]*(2-len(args))), key))
    dest.write(rows.tobytes())
    del rows

    # Enumerate selected canonical words by their edge and position, independently
    # of the equations printed by the C++ pass. Slot zero always denotes a hub.
    spare = len(ex.states)
    states = ex.states+[ex.spare]
    blank = (-1, 0, 0, 0, 0)
    central = [(0, i, 0, int(i not in ex.g), 0) for i in range(len(states))]
    f, g = {blank: blank}, {blank: blank}
    paths = {}
    for u, v in ex.f.items():
        path = ([central[u]]
                + [(p, u, v, int(p == 1 and u not in ex.g), 0) for p in range(1, a.d+2)]
                + [(p, v, u, 0, 0) for p in range(a.d+2, a.q)] + [central[v]])
        assert len(path) == a.q+1
        paths[u] = path
        for x, y in zip(path, path[1:]):
            assert x not in f and y not in g
            f[x], g[y] = y, x
    assert len(f) == len(g) == a.q*len(ex.f)+1

    mid = paths[ex.middle]
    # The spare has a completely correct outer trace, marker and f-seeded prefix.
    # Without failure guards it gets an incoming edge but fails the reverse seed.
    hub_spare = (0, spare, 0, 0, 0)
    v = ex.f[ex.arrival]
    broken = (a.d+1, spare, v, 0, 0)
    batches = [central[:4]+[blank, broken, hub_spare, mid[a.d+1]],
               [paths[0][p] for p in (1, 2, a.d+1, a.d+2, a.q-1)]
               + [mid[p] for p in (1, a.d+2, a.q-1)]]
    faults = []
    for j, p in enumerate((1, 2, a.d+1, 1, a.d+2, 0, 1, a.q-1, 0, a.d+1, 2), 1):
        faults.append((*paths[0][p][:-1], j))
    batches.extend([faults[:8], faults[8:]+[paths[ex.edges[-1][0]][p]
                                            for p in (1, 2, a.d+1, a.d+2, a.q-1)]])
    assert all(len(batch) == 8 for batch in batches)
    assert all(x not in f and x not in g for x in faults+[hub_spare, broken])
    batches.append(batches[0])  # Final negative control

    ids = {}

    def encode(x):
        p, i, j, marker, fault = x
        return p, ids.setdefault(i, len(ids)), ids.setdefault(j, len(ids)), marker, fault

    packed = []
    for index, group in enumerate(batches):
        ablate = index == len(batches)-1
        packed.append((int(ablate),))
        if ablate:
            f[hub_spare] = (1, spare, v, 0, 0)
            g[hub_spare] = (a.q-1, spare, 0, 0, 0)
            g[broken] = (a.d, spare, v, 0, 0)
        packed.extend(encode(x) for x in group)
        for adj in f, g:
            incidence = sum(1 << i for i, x in enumerate(group) if x in adj)
            check = incidence
            if adj is g and central[0] in group:
                check |= 1 << group.index(central[0])
            packed.append((incidence, check))
            packed.extend(encode(adj.get(x, central[0])) for x in group)
    mask = (1 << len(ids))-1
    data = a.values(cols(states[i] for i in ids), mask)
    shifted = [word ^ (mask if off else 0) for word, off in zip(data, a.zero)]
    # On this spare both port directions could be used without the validity tests.
    assert a.groups[4] and data[a.groups[4][0]] >> ids[spare] & 1
    assert all(data[k] >> ids[spare] & 1 for k in a.groups[5])
    assert any(data[k] >> ids[spare] & 1 for k in a.groups[3])
    put(len(ids))
    for i in ids.values():
        dest.write(bytes(v >> i & 1 for v in shifted))
    put(len(batches))
    for row in packed:
        put(*row)


def main():
    assert __debug__, 'Run with assertions enabled'
    directory = Path(__file__).resolve().parent
    with TemporaryDirectory(dir=directory) as tmp:
        binary = Path(tmp)/'rows'
        run(['c++', '-std=c++17', '-O2', '-Wall', '-Wextra', directory/'rows.cpp',
             '-o', binary], check=True)
        for name, pair, edges in fixtures():
            if name not in ('heavy', 'loop'):
                continue
            ex = Example(pair, edges)
            layout = ex.outer()
            print(name, 'R', layout.r, 'd', layout.d, 'Q', layout.q, 'K', layout.K,
                  'L', len(layout.wires), flush=True)
            with Popen([binary], stdin=PIPE) as child:
                stream(ex, layout, child.stdin)
                child.stdin.close()
            assert child.returncode == 0, child.returncode
            del layout


if __name__ == '__main__':
    main()
