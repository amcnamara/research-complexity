"""Check the exact signed columns at the immutable ge-primal revision.

Run with python3 -B residual.py inside this repository. Only the parent's
generator is used, after checking the file against the pinned SHA-256.
"""

from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from runpy import run_path
from subprocess import check_output
from tempfile import TemporaryDirectory


REV = "bd69bae5f5b897701484e3b7e60b639450b4a55f"
SOURCE = "programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal/verify.py"
DIGEST = "20868823505654ec13abc924848e40afefeb5b24712d6b006d676df6133cbe20"


def generator():
    data = check_output(["git", "show", f"{REV}:{SOURCE}"])
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError("unexpected generator bytes")
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "verify.py"
        path.write_bytes(data)
        return run_path(str(path))["shared"]


def source_edges(vertices, i):
    return frozenset((i, j) for j in vertices if j != i)


def masks(vertices):
    bit = {e: 1 << k for k, e in enumerate(combinations(vertices, 2))}

    def encode(edges):
        yes = no = 0
        for i, j in edges:
            if i < j:
                yes |= bit[i, j]
            else:
                no |= bit[j, i]
        assert not (yes & no)
        assert (yes | no).bit_count() == len(edges)
        return yes, no

    return encode


def residual(columns, n):
    """2^(2n) times E[(sum c_W 1_W - 1)^2] using fair independent edges."""
    terms = [(p, q, c) for (p, q), c in columns.items() if c]
    terms.append((0, 0, -1))
    square = mean = 0
    earlier = []
    for p, q, c in terms:
        volume = 1 << (2*n - (p | q).bit_count())
        mean += c * volume
        square += c*c * volume
        for u, v, d in earlier:
            if not (p & v or q & u):
                square += 2*c*d * (1 << (2*n - (p | q | u | v).bit_count()))
        earlier.append((p, q, c))
    return mean, square


def cost(n):
    if n <= 5:
        return 2**n - n
    b = n // 2
    a = n - b
    # Reexpress the recurrence for total support, including stars.
    return (2*a + 1)*cost(b) + b*cost(a + 1) - a*b - n


def check(shared, n):
    labels = list(range(n))
    encode = masks(labels)
    columns = {encode(source_edges(labels, i)): 1 for i in labels}
    for sign, edges in shared(labels):
        assert sign in (-1, 1) and len(edges) <= n
        assert any(0 in edge for edge in edges)
        out = [0] * n
        incoming = [0] * n
        for i, j in edges:
            out[i] |= 1 << j
            incoming[j] |= 1 << i
        assert sum((out[j] & incoming[i]).bit_count() for i, j in edges) == 3
        pair = encode(edges)
        assert pair not in columns
        columns[pair] = sign
    assert len(columns) == cost(n) == sum(map(abs, columns.values()))
    assert max((p | q).bit_count() for p, q in columns) == n
    assert residual(columns, n) == (0, 0)
    print(n, len(columns), sum(c < 0 for c in columns.values()), "zero")

    if n == 6:
        # Same columns, degree, sign counts and mean. Change the locations of two signs.
        swap = [next(k for k, v in columns.items()
                     if v == sign and (k[0] | k[1]).bit_count() == n)
                for sign in (-1, 1)]
        for pair in swap:
            columns[pair] *= -1
        mean, square = residual(columns, n)
        assert mean == 0 and square > 0
        print("Sign swap, scaled second moment", square)


def misplaced_pivot(shared):
    """Change only the top pivot of the 12-label construction, leaving it last."""
    labels = list(range(12))
    r_block, a_block = labels[:6], labels[6:]
    core, r = r_block[:-1], r_block[-1]
    encode = masks(labels)
    columns = Counter(encode(source_edges(labels, i)) for i in labels)
    raw = len(columns)
    for c, edges in shared(r_block):
        columns[encode(edges)] += c
        raw += 1
    for i in a_block:
        root = source_edges(a_block, i)
        for vertex, factor in [(i, 1), (r, -1)]:
            for c, edges in shared(core + [vertex]):
                columns[encode(root | {(i, r)} | edges)] += factor*c
                raw += 1
        for k in core:
            for u, v in [(i, r), (r, i)]:
                triangle = {(k, u), (u, v), (v, k)}
                columns[encode(root | triangle | source_edges(core, k))] += 1
                raw += 1
    for j in r_block:
        for c, edges in shared([j] + a_block):
            columns[encode(source_edges(r_block, j) | edges)] += c
            raw += 1
    assert residual(columns, 12) == (0, 0)
    support = sum(c != 0 for c in columns.values())
    assert raw == cost(12) and support == raw - 24
    print("Misplaced pivot, raw and merged", raw, support)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    expand = generator()
    print("labels support negatives residual")
    for size in range(3, 17):
        check(expand, size)
    misplaced_pivot(expand)
