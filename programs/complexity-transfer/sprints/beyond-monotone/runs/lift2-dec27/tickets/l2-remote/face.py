"""Truth tables on a copied face of a four-regular graph, with shared flags."""

from itertools import combinations


def edge(u, v):
    return tuple(sorted((u, v)))


def chain(k):
    edges = set()
    for i in range(k):
        edges.update(combinations(range(5 * i, 5 * i + 5), 2))
    for i in range(k - 1):
        x = 0 if i == 0 else 5 * i + 3
        y = 5 * (i + 1)
        edges.remove((x, x + 1))
        edges.remove((y, y + 1))
        edges.update([(x, y), (x + 1, y + 1)])
    assert all(sum(i in e for e in edges) == 4 for i in range(5 * k))
    return edges


def components(vertices, edges, selected):
    blocks = [{v} for v in vertices]
    for i, (u, v) in enumerate(edges):
        if selected & (1 << i):
            a = next(block for block in blocks if u in block)
            b = next(block for block in blocks if v in block)
            if a is not b:
                a.update(b)
                blocks.remove(b)
    return blocks


def odd_right(support, rhs):
    return sum(rhs[u] for u in support) % 2


def test(k, path, b, vertices):
    G = chain(k)
    V = range(5 * k)
    source = list(combinations(vertices, 2))
    spine = [edge(u, v) for u, v in zip(path, path[1:])]
    attachments = [edge(u, b) for u in vertices]
    flags = spine + [edge(path[-1], b)] + attachments
    live = flags + source
    assert len(set(live)) == len(live) and set(live) <= G
    unused = sorted(G.difference(live))
    full_edges = live + unused
    around = {path[0]}
    for _ in range(2):
        around |= {u for e in G for u in e if set(e) & around}
    assert path[-1] not in around  # radius one in these finite examples
    incidence = {u: sum(1 << i for i, e in enumerate(full_edges) if u in e) for u in V}
    core = set(V).difference(vertices)
    # Force a physical one across a prescribed cut, plus flips on spare edges.
    twist = sum(1 << i for i, e in enumerate(full_edges)
                if (e == spine[1] or (e in unused and i % 2)) and set(e) <= core)
    if not (twist & (1 << 1)):
        twist |= 1 << 1
    height = len(vertices) - 1
    size = len(vertices) * (1 << height)
    words = 1 << size
    all_words = (1 << words) - 1
    input_truth = [(all_words // ((1 << (1 << j)) + 1)) << (1 << j) for j in range(size)]
    flag_mask = (1 << len(flags)) - 1
    ports = {}
    source_ports = {}
    copied = 0
    for u in V:
        if u in vertices:
            ports[u] = {twist & incidence[u]: all_words}
            source_ports[u] = {}
            here = [i for i, e in enumerate(source) if u in e]
            for a in range(1 << len(here)):
                local = sum(((a >> j) & 1) << i for j, i in enumerate(here))
                source_ports[u][local] = input_truth[copied]
                port = (local << len(flags)) | (incidence[u] & flag_mask)
                ports[u][port ^ (incidence[u] & twist)] = input_truth[copied]
                copied += 1
        else:
            allowed = (flag_mask,) if u == path[0] else (0, flag_mask)
            ports[u] = {(a ^ twist) & incidence[u]: all_words for a in allowed}
    assert copied == size
    # Source upper and lower closures, independently computed from the full product.
    src_pos = src_neg = 0
    for a in range(1 << len(source)):
        truth = all_words
        for u, local in source_ports.items():
            truth &= local[a & (incidence[u] >> len(flags)) & ((1 << len(source)) - 1)]
        src_pos |= truth
    for table in range(1 << (2 * len(source))):
        truth = all_words
        for u, local in source_ports.items():
            for port, val in local.items():
                parity = sum((table >> (2 * i + ((port >> i) & 1))) & 1
                             for i, e in enumerate(source) if u in e) % 2
                if parity != (u == vertices[0]):
                    truth &= ~val
        src_neg |= truth
    assert src_pos & src_neg == 0
    # Only the prescribed fixed addresses on unused edges can possibly occur.
    tgt_pos = 0
    for a in range(1 << len(live)):
        physical = a ^ twist
        truth = all_words
        for u in V:
            truth &= ports[u].get(physical & incidence[u], 0)
        if truth:
            assert a & flag_mask == flag_mask
            assert not physical & (1 << 1)  # reject anchoring to one on this edge
        tgt_pos |= truth
    assert tgt_pos == src_pos
    for i, v in enumerate(path):
        physical = ((1 << i) - 1) ^ twist
        bad = {u for u in V if ports[u].get(physical & incidence[u], 0) != all_words}
        assert bad == {v}
    # Each permanent tuple determines the actual right side at its star.
    # Sweep every active slope choice. In the small case also sweep EVERY unused one.
    # In the larger case count the independent unused toggles by multiplicity.
    tgt_neg = pairs = assignments = 0
    width = len(full_edges) if k == 2 else len(live)
    permanently = [next(local for local, val in ports[u].items() if val == all_words) for u in V]
    # Precompute the local table of enabled-word tests for each physical slope mask.
    tests = []
    for u in V:
        table = {}
        indices = [i for i, e in enumerate(full_edges) if u in e]
        for mask in range(16):
            slope = sum(((mask >> j) & 1) << i for j, i in enumerate(indices))
            rhs = (slope & permanently[u]).bit_count() % 2
            truth = all_words
            for port, enabled in ports[u].items():
                if (slope & port).bit_count() % 2 != rhs:
                    truth &= ~enabled
            table[slope] = (rhs, truth)
        tests.append(table)
    for slopes in range(1 << width):
        truth, rhs = all_words, []
        for u in V:
            r, val = tests[u][slopes & incidence[u]]
            rhs.append(r)
            truth &= val
            if not truth:
                break
        if not truth or sum(rhs) % 2 == 0:
            continue
        assignments += 1
        pairs += truth.bit_count()
        tgt_neg |= truth
        assert slopes & ((1 << len(spine)) - 1) == (1 << len(spine)) - 1
        odd = [c for c in components(V, full_edges, slopes) if odd_right(c, rhs)]
        assert len(odd) == 1 and set(path) <= odd[0]
    assert tgt_neg == src_neg
    print("target vertices", len(V), "source words", words, "pos", src_pos.bit_count(),
          "neg", src_neg.bit_count(), "gap", words - (src_neg | src_pos).bit_count())
    print("slope patterns swept", 1 << width, "admitting a word", assignments,
          "word-witness pairs", pairs, "unused toggles factored", len(full_edges) - width,
          "path vertices", len(path))


if __name__ == "__main__":
    test(2, [2, 4, 0, 5, 7], 8, [6, 9])
    test(3, [2, 0, 5, 7, 8], 10, [12, 13, 14])
