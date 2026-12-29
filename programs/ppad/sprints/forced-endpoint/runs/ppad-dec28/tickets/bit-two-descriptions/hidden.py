"""Trace-level checks with compulsory X and optional Y entries."""
from itertools import product


def supports(slots):
    return [set()] + [{j} for j in range(slots)]


def erasure():
    forced = valid = extra = conflicts = 0
    # Two possible selected names, three indices each.
    cells = list(product(range(2), range(3)))
    for a, b in product(supports(3), repeat=2):
        for da, db in product(range(2), repeat=2):
            copies = []
            for _, j in cells:
                copies.append({d for d, seen in [(da, a), (db, b)] if j not in seen})
            if da != db:
                assert any(len(c) > 1 for c in copies)
                conflicts += 1
                continue
            assert all(c in ({da}, set()) for c in copies)
            for v in (0, 1):
                # All annotated defaults, even those on exceptional indices.
                for defaults in product((0, 1), repeat=len(cells)):
                    if any(c - {d} for c, d in zip(copies, defaults)):
                        continue
                    hits = [d != v for d in defaults]
                    corrected = any(c and hit for c, hit in zip(copies, hits))
                    assert corrected == (da != v)
                    valid += 1
                    forced += all(copies)
                    extra += corrected != any(hits)
    print("conflict pairs, legal profiles, forced at every index, unsafe positives",
          conflicts, valid, forced, extra)
    assert conflicts and extra and forced
    # With only two positions, both blank bits can exist but no legal
    # filling need contain both.
    for j in (0, 1):
        assert {d for d in (0, 1) if j != d} == {1-j}


def override():
    tested = contradicted = 0
    for xs, ys, fs in product(supports(3), repeat=3):
        for v, d, l, j in product(range(2), range(2), range(3), range(3)):
            if l in xs or j in ys | fs:
                continue
            # The candidate's initially positive event may inspect X.
            installed = {("X", v, l)}
            marked = installed | {("Y", d, j)}
            default_reads = {("X", v, k) for k in xs} | {("Y", d, k) for k in ys}
            flip_reads = installed | {("Y", d, k) for k in fs}
            assert not default_reads & marked
            assert marked & flip_reads == installed & flip_reads
            tested += 1
            if d != v:
                assert (d ^ 1) != d
                contradicted += 1
    print("insertions, forced contradictions", tested, contradicted)
    assert 2 * contradicted == tested and tested


if __name__ == "__main__":
    erasure()
    override()
