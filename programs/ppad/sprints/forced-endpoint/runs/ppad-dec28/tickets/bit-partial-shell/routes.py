"""Replay by routing explicit partial injections, with the original tile routine."""
from collections import defaultdict
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
import subprocess

from views import BASE, HERE, ROOT, SITES, ring, rows, sets

source = HERE.parent / 'bit-simplex' / 'tiles.py'
assert source.read_bytes() == subprocess.check_output(
    ['git', 'show', BASE + ':' + str(source.relative_to(ROOT))], cwd=ROOT)
spec = spec_from_file_location('original', source)
original = module_from_spec(spec)
spec.loader.exec_module(original)


def graphs(x, y):
    # Use 32 vertices. A row starts at the diagonal, a column ends there.
    heads, tails = range(x-1, x+2), range(y-1, y+2)
    possible = [(a, b) for a, b in product(tails, heads) if a != b]
    for n in range(4):
        for local in combinations(possible, n):
            out, inc = dict(local), dict((v, u) for u, v in local)
            if min(len(out), len(inc)) < n:
                continue
            dangling = [(0, u) for u in tails if u not in out]
            dangling += [(1, v) for v in heads if v not in inc]
            options = []
            for side, _ in dangling:
                if x == y:
                    options.append((-1, 0, 1))
                else:
                    options.append((0, 1 if ((x > y) != bool(side)) else -1))
            for assignments in product(*options):
                low, high = iter(range(2, 8)), iter(range(26, 32))
                links = [(0, 1), *local]
                for (side, a), direction in zip(dangling, assignments):
                    if direction:
                        b = next(high if direction > 0 else low)
                        links.append((b, a) if side else (a, b))
                assert len(set(a for a, b in links)) == len(links) == len(set(b for a, b in links))
                yield links


def trace(links, x, y):
    # Trace every unit tile step including the known source entry.
    all_ports = defaultdict(lambda: [0]*4)
    all_ports[0, 0][0] = 1
    for u, v in links:
        sign = 1 if u < v else -1
        h = 1 if sign == 1 else 3
        for i in range(u, v, sign):
            all_ports[i, u][h] -= 1
            all_ports[i+sign, u][4-h] += 1
            all_ports[v, i][2 if h == 1 else 0] -= 1
            all_ports[v, i+sign][0 if h == 1 else 2] += 1
    block = {}
    for i, j in product(range(-1, 2), repeat=2):
        word = tuple(all_ports[x+i, y+j])
        for (a, b), col in original.tile(word).items():
            pos = (16*i+a, 16*j+b)
            assert block.setdefault(pos, col) == col
    return block


def check(delta):
    x, y = 16+delta, 16
    direction = 0 if not delta else (1 if delta > 0 else -1)
    table = defaultdict(set)
    n = 0
    for links in graphs(x, y):
        n += 1
        d = trace(links, x, y)
        for k, (a, b, o) in enumerate(SITES):
            got = original.square(d[a, b], d[a+1, b], d[a+1, b+1], d[a, b+1], False)[o]
            assert not got or (not delta and got == (1 if k in (0, 2) else -1))
            for t in range(2, 10):
                z = sum(d[a+i, b+j] * 4**r for r, (i, j) in enumerate(ring(t)))
                table[t, k, bool(got)].add(z)
    for t, k in product(range(2, 10), range(4)):
        yes, no = sets(t, k, direction)
        assert set(yes) == table[t, k, True] and set(no) == table[t, k, False]
    return n


def gaps(t):
    # First length at which a gap starting at a given place loses a whole row.
    tests = rows(t)
    def threshold(start):
        keep = (1 << (16*t))-1
        for j in range(8*t):
            keep &= ~(3 << (2*((start+j) % (8*t))))
            if any(not keep & u for u in tests):
                return j+1
        raise AssertionError
    first = [threshold(i) for i in range(8*t)]
    assert min(first) == 2
    return first.count(2), max(first)-1, [ring(t)[i] for i, z in enumerate(first) if z == max(first)]


if __name__ == '__main__':
    original.check_tiles()
    print('local graphs by signed displacement', {k: check(k) for k in (0, 4, -4, 6, -6)})
    print('t, fatal adjacent pairs, longest safe gap, starts')
    for radius in range(2, 10):
        print(radius, *gaps(radius))
