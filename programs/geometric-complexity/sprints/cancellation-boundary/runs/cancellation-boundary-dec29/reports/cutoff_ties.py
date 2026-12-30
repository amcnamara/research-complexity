"""Cross-check the two terminal states in the published array experiment.

Run from the repository root. Only the two finite bipartite matching controls
are used. Read the array layout at the cited revision to keep the replay stable.
"""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, permutations, product
from math import factorial, prod
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory

PIN = "f905a73b8b4a1b3923c98d5dd055f973d62a0dbf"


def pinned_layout():
    path = Path(__file__).resolve().parents[1] / "tickets/aggregate-faces/arrays.py"
    rel = path.relative_to(Path.cwd())
    with TemporaryDirectory() as work:
        source = Path(work) / "layout.py"
        source.write_bytes(check_output(["git", "show", f"{PIN}:{rel}"]))
        spec = spec_from_file_location("layout", source)
        layout = module_from_spec(spec)
        spec.loader.exec_module(layout)
    return layout


def test_side(layout, p):
    model = layout.Moments(p)
    rows = layout.Rows(model)
    ends = tuple(model.external[side, j] for side in range(2) for j in range(p))
    # Each vacancy has its own two third ports. Neither endpoint is a reader
    # of one of the separately charged products or part of the array.
    terminals = [rows.double[i] for i in ends]
    ports = {z for pair in terminals for z in pair}
    assert len(ports) == 4*p and all(z[1] == 3 for z in ports)
    assert not ports.intersection(rows.readers.values())
    assert not ports.intersection(rows.ext.values())
    assert all(sum(z in link for link in rows.links) == 1 for z in ports)
    assert all(u[0] in rows.copy[i] and v[0] in rows.copy[i]
               for i, (u, v) in zip(ends, terminals, strict=True))

    # Build the diagonal family directly from endpoint occupancy and check
    # its unique selector, rather than assuming a supplied list of prefixes.
    by_sum = [[] for _ in range(2*p-1)]
    for a, b in product(range(p), repeat=2):
        by_sum[a+b].append((a, b))
    configs = {}
    rejected = 0
    for size in range(p+1):
        for left, right in product(combinations(range(p), size),
                                   permutations(range(p), size)):
            edges = tuple(zip(left, right, strict=True))
            sums = {a+b for a, b in edges}
            allowed = []
            for c in range(2*p if size else 1):
                state = model.encode(edges, c)
                assert layout.value(model.g, state) == 0
                v = layout.value(model.v, state) + sum((a+b)**2 for a,b in edges)
                if v:
                    assert v > 0
                    rejected += 1
                    continue
                allowed.append(c)
                rows.check(state, edges)
                state_mask = sum(state[i] << j for j, i in enumerate(ends))
                configs[edges] = (layout.value(model.height, state), state_mask)
            assert set(allowed) == ({0} if not size else sums if len(sums) == 1 else set())

    # For each original configuration take every setting of the terminal
    # links, including combinations of simultaneous changes. The array,
    # bits and old products stay fixed within a row of this check.
    count = 1 << len(ends)
    alternatives = [set() for _ in ends]
    for _, bits in configs.values():
        for link_states in range(count):
            singles = 2 * (bits.bit_count() + link_states.bit_count())
            aggregate = 2 * (bits & link_states).bit_count()
            disagreement = singles - 2*aggregate
            assert disagreement == 2 * (bits ^ link_states).bit_count()
            assert (disagreement == 0) == (link_states == bits)
        for j in range(len(ends)):
            alternatives[j].add(1 if (bits >> j) & 1 else -1)
    assert all(deltas == {-1, 1} for deltas in alternatives)

    seen = set()
    for orders in product(*(permutations(g) for g in by_sum)):
        ranks = {e: i for order in orders for i, e in enumerate(order, 1)}
        scores = {x: h-sum(ranks[e] for e in x) for x, (h, _) in configs.items()}
        assert max(scores.values()) == 0
        tied = frozenset(x for x, z in scores.items() if z == 0)
        assert len(tied) == p*p+1 and tied not in seen
        seen.add(tied)
        for j in range(len(ends)):
            # Both signs of the same old price increment must be nonpositive
            # if all these configurations maximize that old direction.
            assert {(configs[x][1] >> j) & 1 for x in tied} == {0, 1}
        # All changes at a fixed array are distinct. Different arrays are
        # already distinguished by their displayed edge indicators.
        assert len({tuple(sorted(x)) for x in tied}) == len(tied)
    assert len(seen) == factorial(p)*prod(factorial(j)**2 for j in range(1, p))
    print("side", p, "valid arrays", len(configs), "other selectors", rejected,
          "orders", len(seen), "terminal settings", len(configs)*count,
          "extra old configurations per face", (p*p+1)*(count-1))


if __name__ == "__main__":
    assert __debug__
    module = pinned_layout()
    for size in (2, 4):
        test_side(module, size)
