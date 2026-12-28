"""Check supplied literal row histories and the square and timer arithmetic.

The small setup paths are unrolled for particular fixtures. They test the
interface to the old rows, not a compiler or its asymptotic tape cost.
"""
from hashlib import sha256
from itertools import product
from math import isqrt
from pathlib import Path
from runpy import run_path


def fixture():
    # l2-clock/controls.py at bab9e693be0929557b1865c31e2ba1d4125ccc46.
    file = Path(__file__).resolve().parents[1]/"l2-clock"/"controls.py"
    expected = "aeb535fd418d9474e88a4add61566c684915578e7a85ec9ebd9c67746d272d8c"
    assert sha256(file.read_bytes()).hexdigest() == expected
    return run_path(str(file))


pinned = fixture()
fields, pack, trace = [pinned[key] for key in ("fields", "pack", "check_trace")]
stay = (0, 0, 1)
right = (1, 1, 2)
blank_left = (0, 0, 0)
source = [(0, 0, (right, stay, stay)),
          (0, 0, (right, stay, stay)),   # duplicate
          (0, 18, (stay, stay, stay)),
          (0, 18, (stay, blank_left, blank_left))]


def encode(q, rows):
    head = fields(q, 3, 3, len(rows))
    return head + "".join(fields(a, b, *(v for op in ops for v in op))
                          for a, b, ops in rows)


def wrapper(word, r, D, initial):
    """Clear the suffix, rewind, mark and rewind D guard cells, then dispatch."""
    letters = [int(x)+1 for x in word]
    tape = letters[:r]+[0]*(len(word)+1-r)
    setup = []

    def append(op, guard):
        s = len(setup)
        setup.append((s, s+1, (op, stay, guard)))

    for j, x in enumerate(letters):
        append((x, tape[j], 2), stay)
    for j in range(len(letters), 0, -1):
        append((tape[j], tape[j], 0), stay)
    parked = tape[0], tape[0], 1
    for _ in range(D):
        append(parked, (0, 1, 2))
    for j in range(D, 0, -1):
        x = int(j < D)
        append(parked, (x, x, 0))
    s = len(setup)
    if initial:
        return encode(s+1, setup), list(range(s)), []
    rows = []
    lookup = []
    for a, b, (op, work, duplicate) in source:
        assert work == duplicate and a == 0 and b in (0, 18)
        row = (s, s+int(b == 18), (op, work, right))
        if row not in rows:
            rows.append(row)
        lookup.append(s+rows.index(row))
    assert len(rows) == 3
    return encode(s+2, setup+rows), list(range(s)), lookup


def guards():
    cases = end = late = illegal = init = 0
    for r, a in product(range(7), range(3)):
        D = 1 << a
        for x in ["0"*r] + (["0"*(r-1)+"1"] if r else []):
            for y in ("", "1", "01", "101"):
                new, setup, renumber = wrapper(x+y, r, D, False)
                for stop in [2, 3]:
                    # Supplied sequence only. Stop 3 would move left at zero.
                    path = [j % 2 for j in range(r)]+[stop]
                    path2 = setup+[renumber[j] for j in path]
                    old = trace(pack(encode(19, source), x, a), path)
                    # The external clock has ample room. Only the guard cuts off.
                    assert len(path2) < 2**7
                    actual = trace(pack(new, x+y, 7), path2)
                    expected = stop == 2 and "1" not in x and r+1 <= D
                    assert old == actual == expected
                    cases += 1
                    end += old and len(path) == D
                    late += stop == 2 and "1" not in x and len(path) == D+1
                    illegal += stop == 3 and "1" not in x and len(path) <= D
                new0, setup0, _ = wrapper(x+y, r, D, True)
                assert trace(pack(encode(1, []), x, a), [])
                assert trace(pack(new0, x+y, 7), setup0)
                init += 1
    print("guarded histories, final tick, one late, illegal final, initial",
          cases, end, late, illegal, init)


def deadline():
    for r in range(1 << 15):
        b = (r+1)**9
        a = (b.bit_length()-1)//8
        D = 1 << a
        assert D**8 <= b < (2*D)**8
        # Both cutoffs straddle 2/3. Check every bit up to 512 letters.
        if 0 < r <= 512:
            prefix = int(("10"*r)[:r], 2)
            assert 3*prefix < 2 << r < 3*(prefix+1)
    for n in range(1, 2001):
        m, W = 1 << ((n+7)//8), 8 << n
        L, T = 1 << ((3*n+4)//5), 1 << (13*n//25)
        assert L*T <= m*W and W % T == 0
    # Test the running maximum used for the exact-width variant.
    prev = 0
    largest = 0
    for n in range(1, 65537):
        den = (n+1).bit_length()
        largest = max(largest, (n+den-1)//den)
        F = n+32*(1+largest)
        assert F > prev
        prev = F
    print("deadlines, cutoffs, address packs, strictly increasing F", 32768, 512, 2000, 65536)


def index(size, c, d):
    if size <= 0 or size % (2*c):
        return None
    x = size//(2*c)
    root = isqrt(x)
    if root*root != x:
        return None
    lo, hi = 1, root
    while lo <= hi:
        j = (lo+hi)//2
        value = 2*j+4+(j+2)**d
        if value == root:
            return j
        if value < root:
            lo = j+1
        else:
            hi = j-1
    return None


def squares():
    targets = 0
    for c in (1, 3, 37):
        easy = {2*c*(t+1)**2 for t in range(256)}
        for s in range(65536):
            q, rem = divmod(s, 2*c)
            assert (s in easy) == (not rem and q > 0 and isqrt(q)**2 == q)
        for d in (1, 2, 7):
            assert index(0, c, d) is None
            for j in range(1, 513):
                y = bin(j)[3:]
                s = pinned["size"](y, d, c)
                assert index(s, c, d) == j
                assert all(index(s+delta, c, d) is None for delta in (-2, -1, 1, 2))
                targets += 1
    print("ordinary sizes, timer indices, rejected neighbors", 3*65536, targets, targets*4)


if __name__ == "__main__":
    guards()
    deadline()
    squares()
