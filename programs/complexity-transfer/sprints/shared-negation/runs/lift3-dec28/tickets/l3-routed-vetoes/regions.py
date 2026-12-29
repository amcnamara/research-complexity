"""Exhaustive controls for the local deletion rule and active projections."""
from itertools import combinations, product


def connected(nodes, edges):
    if not nodes:
        return False
    seen = {min(nodes)}
    for _ in nodes:
        for u, v in edges:
            if u in nodes and v in nodes and (u in seen or v in seen):
                seen |= {u, v}
    return seen == nodes


def leaves(n, host, regions, edges):
    alive = set(range(n))
    while alive:
        def boundary(region):
            return sum((u in region) != (v in region) for u, v in edges
                       if u in alive and v in alive)
        cuts = [c for c in regions if c & alive and boundary(c) <= 1]
        if not cuts:
            break
        remaining = alive.difference(*cuts)
        for cut in cuts:
            assert boundary(cut) <= 1
            # Serial deletion of surviving connected portions of an overlap.
            part = cut & alive
            while part:
                root = {min(part)}
                for _ in part:
                    for u, v in host:
                        if u in part and v in part and (u in root or v in root):
                            root |= {u, v}
                assert frozenset(root) in regions and boundary(root) <= 1
                part -= root
                alive -= root
        assert remaining == alive
    return alive


def controls():
    total = moves = 0
    for n, host in [
        (5, list(combinations(range(5), 2))),
        (7, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5),
             (5, 6), (6, 4), (1, 5)]),
    ]:
        for h in range(1, 5):
            regions = [frozenset(c) for j in range(1, h + 1)
                       for c in combinations(range(n), j) if connected(set(c), host)]
            record = {}
            for mask in range(1 << len(host)):
                edges = [e for j, e in enumerate(host) if mask >> j & 1]
                active = leaves(n, host, regions, edges)
                record[mask] = active
                for j in range(len(host)):
                    if mask >> j & 1:
                        assert record[mask ^ (1 << j)] <= active
                        moves += 1
                if active:
                    assert len(active) > h
                    assert all(sum(v in e and set(e) <= active for e in edges) >= 2
                               for v in active)
                total += 1
    return total, moves


def blocks():
    # A growing sequence of dense parts with two external ports per part.
    for length in range(2, 18):
        host = [(4*i+u, 4*i+v) for i in range(length)
                for u, v in combinations(range(4), 2)]
        host += [(4*i+3, 4*(i+1)) for i in range(length - 1)]
        groups = [frozenset(range(4*i, 4*i+4)) for i in range(length)]
        assert not leaves(4*length, host, groups, host)
        # Closing the chain gives a cycle with no branch after contraction.
        host.append((4*length - 1, 0))
        assert len(leaves(4*length, host, groups, host)) == 4*length
        assert all(sum((u in group) != (v in group) for u, v in host) == 2
                   for group in groups)
    return 32


def ranks():
    spaces = {frozenset((i,)) for i in range(16)}
    for _ in range(4):
        spaces |= {s | {x ^ a for x in s} for a in range(1, 16) for s in spaces}
    checked = 0
    for table, ports in product(spaces, range(16)):
        active = {x & ports for x in table}
        flags = [j.bit_count() for j in range(16) if j | ports == ports
                 and len({x & j for x in table}) == 2**j.bit_count()]
        d = max(flags)
        assert len(active) == 2**d
        for x in range(16):
            if x | ports == ports:
                assert (len(active - {x}) >= 2**d) == (x not in active)
                checked += 1
    return checked


if __name__ == "__main__":
    print("graphs, edge additions", controls())
    print("chains and cycles of blocks", blocks())
    print("projected membership flags", ranks())
