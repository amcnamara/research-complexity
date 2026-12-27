"""Finite checks for the capped crossing argument. Run with python3 -B."""
from collections import defaultdict
from itertools import combinations, product


def shifts():
    """Check simultaneous offset averaging, including arbitrary exterior traffic."""
    cases = 0
    for width in range(2, 6):
        for size in range(7):
            early = [1 + (3 * e) % 5 for e in range(size)]
            for late in product((0, 1, width - 1, width, 10**8), repeat=size):
                budget = 7 * sum(early) + sum(min(width, x) for x in late)
                totals = []
                for shift in range(width):
                    edges = list(range(shift, size, width))
                    visits = [10**12] + [late[e] for e in edges] + [10**12]
                    clipped = sum(min(width, late[e]) for e in edges)
                    # Exterior tiles use cut snapshots regardless of excursions.
                    cost = 0
                    for left, right in zip(visits, visits[1:]):
                        cost += width if max(left, right) >= width else left + right
                    assert cost <= 2 * (width + clipped)
                    totals.append(7 * sum(early[e] for e in edges) + clipped)
                assert sum(totals) == budget
                assert min(totals) * width <= budget
                cases += 1
    return cases


def mixed_visits():
    """One tile bit is toggled by the parity consumed on each visit.

    In the post phase an advancing visit has a count but no absolute cursor.
    A paused visit carries the held symbol. Exteriors keep reference visits.
    Independently switch two interior tiles between snapshots and visit replay.
    """
    route = (0, 1, 2, 3, 2, 1, 0)
    # The first three visits consume three bits. The last four consume two.
    plans = tuple(a+b for a in ((0, 1, 2), (0, 2, 1))
                  for b in ((1, 0, 0, 1), (0, 0, 2, 0), (0, 0, 0, 2)))
    runs = []
    for counts in plans:
        for word in product((0, 1), repeat=sum(counts)):
            i = 0
            tape = [0] * 4
            visits = []
            for j, (tile, k) in enumerate(zip(route, counts)):
                if j == 3:
                    cut = tuple(tape)
                bits = word[i:i + k]
                held = (word + (2,))[i], (word + (2,))[i + k]
                ports = (i if j < 3 else None, k, held)
                visits.append((ports, bits, tape[tile]))
                tape[tile] ^= sum(bits) % 2
                i += k
            runs.append((cut, visits))

    tests = changes = shifted = 0
    for modes in product((False, True), repeat=2):
        replay = (False, *modes, False)
        def owned(j, tile):
            return route[j] == tile and (j < 3 or replay[tile])

        def key(run, tile):
            cut, visits = run
            return (None if replay[tile] else cut[tile],
                    tuple(v[0] for j, v in enumerate(visits) if owned(j, tile)))

        groups = [defaultdict(list) for _ in range(4)]
        for run in runs:
            for tile in (1, 2):
                groups[tile][key(run, tile)].append(run)
        for ref in runs:
            for a, b in product(*(groups[t][key(ref, t)] for t in (1, 2))):
                donors = (ref, a, b, ref)
                visits = [(donors[t] if owned(j, t) else ref)[1][j]
                          for j, t in enumerate(route)]
                word = sum((v[1] for v in visits), ()) + (2,)
                i = 0
                tape = [0] * 4
                for t, ((cursor, count, held), bits, read) in zip(route, visits):
                    assert cursor is None or cursor == i
                    assert held == (word[i], word[i + count])
                    assert tape[t] == read
                    tape[t] ^= sum(bits) % 2
                    i += count
                shifted += any(
                    sum(v[0][1] for v in donors[t][1][:j])
                    != sum(v[0][1] for v in ref[1][:j])
                    for j, t in enumerate(route) if j >= 3 and replay[t]
                )
                tests += 1
                changes += visits != ref[1]
    assert changes > 0 and shifted > 0
    return tests, changes, shifted


def conflict_graph():
    """Upper bound the number of edges after projecting away all leading bits."""
    checked = 0
    vertices = range(4)
    pairs = list(combinations(vertices, 2))
    for mask in range(1 << len(pairs)):
        edges = [e for j, e in enumerate(pairs) if mask >> j & 1]
        # Both orientations and two different beginnings can witness one edge.
        accepted = {(f, a, a) for a in vertices for f in range(2)}
        for i, (a, b) in enumerate(edges):
            accepted.add((i % 2, a, b))
            if i % 2:
                accepted.add((0, b, a))
        projected = {tuple(sorted((a, b))) for _, a, b in accepted if a != b}
        assert set(edges) == projected
        best = max(len(sub) for r in range(5) for sub in combinations(vertices, r)
                   if all((f, a, b) not in accepted for a in sub for b in sub
                          for f in range(2) if a != b))
        assert best * (4 + 2 * len(projected)) >= 16
        checked += 1
    return checked


if __name__ == "__main__":
    print("Offset and price tests", shifts())
    print("Mixed, changed, shifted-cursor traces", mixed_visits())
    print("Projected graphs", conflict_graph())
