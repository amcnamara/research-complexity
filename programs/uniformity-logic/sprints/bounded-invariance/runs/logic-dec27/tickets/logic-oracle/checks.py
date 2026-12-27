"""Finite controls for the two oracle arguments. Run with python3 -B checks.py."""

from itertools import permutations, product


def words(n):
    return map("".join, product("01", repeat=n))


def payloads(n):
    """Decode the fields in oracle.md, retaining both malformed cases."""
    seen = set()
    bad_size = bad_perm = total = 0
    for z in words(n + 2 * n**2):
        total += 1
        head, rest = z[:n], z[n:]
        if "01" in head:
            bad_size += 1
            continue
        v = head.count("1")
        graph, matrix = rest[:v*v], rest[n*n:n*n+v*v]
        rows = [matrix[k*v:(k+1)*v] for k in range(v)]
        if not all(row.count("1") == 1 for row in rows) or not all(
            col.count("1") == 1 for col in zip(*rows)
        ):
            bad_perm += 1
            continue
        seen.add((v, graph, tuple(row.index("1") for row in rows)))
    expected = {(v, graph, perm) for v in range(n+1)
                for graph in words(v*v) for perm in permutations(range(v))}
    assert seen == expected
    assert n != 2 or (bad_size and bad_perm)
    print(f"bound {n}: {total} payloads cover {len(seen)} graph-permutation pairs,"
          f" {bad_size} bad sizes, {bad_perm} bad permutations")


def path(labels, i):
    n = len(labels)
    if n < i + 4:
        return None
    x = "".join("1" if a < b else "0"
                for a, b in zip(labels[2:n-i-1], labels[3:n-i]))
    return labels[0] < labels[1], "10" + "1"*i + "0" + x


def addresses(n):
    """At one length, check marker coverage, flag swaps and summary slots."""
    slots = set()
    if n >= 3:
        # L = n-1 in the table. Includes the packed test at 111 followed by zeros.
        for prefix in ("110", "111"):
            for a in range(n-2):
                address = prefix + "1"*a + "0"*(n-3-a)
                assert len(address) == n and address not in slots
                slots.add(address)
    retained = 0
    for i in reversed(range(n-3)):
        column = set()
        for tail in permutations(range(3, n+1)):
            flag, addr = path((1, 2, *tail), i)
            assert flag and path((2, 1, *tail), i) == (False, addr)
            assert len(addr) == n and addr not in slots
            column.add(addr)
        assert column == {"10" + "1"*i + "0" + x for x in words(n-i-3)}
        slots.update(column)
        retained += len(column)//2
        assert retained + 1 == len(column)
    assert path(tuple(range(1, n+1)), max(0, n-3)) is None
    assert len(slots) == 2*max(n-2, 0) + sum(2**(n-i-3) for i in range(n-3))


def shared_probes():
    """At n=5 the smaller column's trial probes the larger column first."""
    small = "10100"
    large = ["100" + x for x in words(2)]
    first = lambda row: large[0] not in row
    second = lambda row: large[1] not in row and large[2] not in row
    assert first(set()) and second({small})
    # Changing a site missed only by the second trial spoils the first.
    assert not first({small, large[0]})
    safe = [q for q in large if first({small, q}) and second({small, q})]
    assert safe == [large[3]]
    print(f"five vertices: unique safe site in larger column {safe[0]}")


if __name__ == "__main__":
    for size in range(3):
        payloads(size)
    for size in range(10):
        addresses(size)
    print("path flags, all payloads and slot lengths checked through nine vertices")
    shared_probes()
