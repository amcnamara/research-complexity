"""Check grid paths, marked actions and peripheral transport using published inputs."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
import runpy
from subprocess import check_output
from tempfile import TemporaryDirectory

from layout import HEIGHT, bounds, expanded, network, probe, slots, stream, vertices


PIN = "b3ebd63eb4f4bdbb8b5e5e14cad952e7435298b1"


def published(relative):
    here = Path(__file__).resolve().parent
    contents = check_output(["git", "show", f"{PIN}:../{relative}"], cwd=here)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / Path(relative).name
        path.write_bytes(contents)
        return runpy.run_path(str(path))


def check_paths():
    # Recover the word using cuts at half-integer x running to the back.
    for pair in [False, True]:
        size = 8 if pair else 4
        word = probe(pair)
        walk = list(vertices(0, 0, word))
        assert walk[0] == walk[-1]
        assert len(set(walk)) == len(walk) - 1 == (27412 if pair else 1056)
        cuts = {8*j - 4: j for j in range(1, size + 1)}
        actual = []
        for (x, y, z), (a, b, c) in zip(walk, walk[1:]):
            assert 0 < x < 8*size and 0 < y < HEIGHT and -8 < z < 8
            assert abs(x-a) + abs(y-b) + abs(z-c) == 1
            assert all(max(abs(x-u), abs(z)) > 1 for u in cuts)
            if x != a and z < -1 and min(x, a) in cuts:
                actual.append((a-x) * cuts[min(x, a)])
        assert word == actual
        assert len(walk) - 1 == sum(16 * abs(j) + 30 for j in word)
        print(f"ports={size} recovered_letters={len(actual)} grid_edges={len(walk)-1}")


def check_schedule():
    for n in range(1, 65):
        tags = list(range(1, 4*n+7))
        names = []
        levels = crossings = 0
        for row, windows in network(n):
            levels += 1
            if row is None:
                occupied = set()
                for start, indices in windows:
                    expected = []
                    for i in indices:
                        expected.extend(range(4*i-2, 4*i+2))
                    assert tags[start-1:start-1+len(expected)] == expected
                    span = set(range(start, start+len(expected)))
                    assert occupied.isdisjoint(span)
                    occupied.update(span)
                    names.append(indices)
                continue
            occupied = set()
            for a in row:
                j = abs(a) - 1
                assert occupied.isdisjoint([j, j+1])
                occupied.update([j, j+1])
                tags[j], tags[j+1] = tags[j+1], tags[j]
                crossings += 1
        assert levels == 33*n + 1 and crossings == 16*n*(n-1)
        assert tags == list(range(1, 4*n+7))
        expected = [(i,) for i in range(1, n+1)] + list(combinations(range(1, n+1), 2))
        assert sorted(names) == sorted(expected)
    print("widths=1..64 every port at its designated windows and restored")


def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    check_paths()
    check_schedule()
    source = published("based-plat/plat.py")["source"]
    metric = published("one-filling/filling.py")
    frames = published("framed-period/replay.py")
    read, mul, inv = frames["read"], frames["mul"], frames["inv"]
    identity, m = frames["ONE"], frames["A"]

    def fixed(g):
        return sum(a == b for a, b in enumerate(g))

    def cross(colors, letter):
        j = abs(letter) - 1
        x, y = colors[j:j+2]
        if letter > 0:
            colors[j:j+2] = y, mul(mul(inv(y), x), y)
        else:
            colors[j:j+2] = mul(mul(x, y), inv(x)), x

    # Compute local closure directly by ten signed Hurwitz moves.
    doubles = [g for g in permutations(identity) if mul(g, g) == identity and fixed(g) == 1]
    options = defaultdict(list)
    for triple in product(doubles, repeat=3):
        current = list(triple)
        for letter in [1, 2] * 5:
            cross(current, letter)
        if tuple(current) == triple:
            options[triple[0]].append(triple[1:])
    assert len(options) == 15 and all(len(row) == 9 for row in options.values())

    def chains(top, k):
        if k == 0:
            yield top
            return
        for tail in options[top[-1]]:
            yield from chains(top + tail, k - 1)

    for n in [1, 2, 3]:
        data = source(n)
        prefix = list(network(n))
        counts = Counter()
        naive_bad = changed = 0
        example = {}
        for top in chains((m,), n+1):
            if read(top, data["relator"]) != identity:
                continue
            reference = {tuple(p["indices"]): read(top, p["word"]) for p in data["probes"]}
            bits = tuple((5 - fixed(reference[i,])) // 4 for i in range(1, n+1))
            counts[bits] += 1
            example.setdefault(bits, top)
            colors = frames["pairs"](*top)
            seen = {}
            for row, windows in prefix:
                if row is not None:
                    for letter in row:
                        cross(colors, letter)
                    continue
                for start, key in windows:
                    group = colors[start-1:start-1+4*len(key)]
                    value = read(group, probe(len(key) == 2))
                    assert fixed(value) == fixed(reference[key])
                    assert (5 - fixed(value)) == 4 * (sum(bits[i-1] for i in key) % 2)
                    assert key not in seen
                    seen[key] = value
                    changed += value != reference[key]
                    if len(key) == 2:
                        bad = mul(read(group[:4], probe(False)), inv(read(group[4:], probe(False))))
                        naive_bad += fixed(bad) != fixed(value)
            assert seen.keys() == reference.keys()
            assert colors == frames["pairs"](*top)
        for bits in product((0, 1), repeat=n):
            w = sum(bits) | 1
            assert counts[bits] == 8**w
            assert 15 * counts[bits] == 120 * 8**(w-1)
        if n > 1:
            assert naive_bad > 0
        print(f"n={n} fixed_first={sum(counts.values())} zero={counts[(0,)*n]} "
              f"changed_elements={changed} naive_bad_traces={naive_bad}")

        peer_rows = list(metric["rows"](2*n+3, data["crossings"], 60))
        assert list(slots(n)) == peer_rows
        literal = [a for row in peer_rows for a, count in row for _ in range(count)]
        parallel = [a for row in expanded(n) for a in row]
        routed = [a for row, _ in prefix if row is not None for a in row] + parallel
        header = bounds(n)
        assert len(routed) == header["crossings"]
        num_marks = num_crossings = 0
        for obj in stream(n):
            num_marks += len(obj.get("marks", ())) if "y" in obj else 0
            num_crossings += len(obj.get("crossings", ())) if "y" in obj else 0
        assert (num_marks, num_crossings) == (header["marks"], header["crossings"])
        # Compare all three physical diagrams on the padding-only and all-active
        # visible patterns. The added crossings must cancel in the writhe too.
        for bits in [(0,)*n, (1,)*n]:
            geometric = frames["pairs"](*example[bits])
            old = frames["trace"](geometric, data["crossings"])
            printed = frames["trace"](geometric, literal)
            grid = frames["trace"](geometric, routed)
            assert printed == grid and grid[:4] == old[:4]
            assert grid[3] == m and (grid[4] - old[4]) % 60 == 0
        print(f"n={n} expanded={len(literal)} routed={len(routed)} writhe={grid[4]}")


if __name__ == "__main__":
    run()
