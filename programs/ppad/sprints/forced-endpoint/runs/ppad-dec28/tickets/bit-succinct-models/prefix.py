"""Checks of the single-column address and counter models in prefix.md."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "bit-observable"))
from wiring import example


def size(n):
    return 1 << (2*n+7).bit_length()


def code(n, p):
    # One marker at .len(p), then the address left aligned, then zeros.
    assert len(p) <= n
    return ((1 << len(p)) | (int(p or "0", 2) << (2*n+1-len(p))))


def decode(n, mask):
    j = (mask & ((1 << (n+1))-1)).bit_length()-1
    if j < 0:
        return None
    p = format((mask >> (n+1)) & ((1 << n)-1), f"0{n}b")[:j]
    return p if code(n, p) == mask else None


def advance(n, b, u, v, get_digit):
    if u is None and v is None:
        return ""
    if u is not None and v is not None:
        return ""
    p = v if u is None else u
    if len(p) == n:
        return ""
    return (p + format(get_digit(u is None), f"0{b}b"))[:n]


def small():
    n, b = 6, 2
    L = size(n)
    star = 1 << (L-1)
    visible = star-1
    full = (1 << (1 << n))-1
    raw = [sum(1 << x for x in range(1 << n) if x >> j & 1) for j in range(n)]
    probes = [sum(1 << j for j in range(1 << b) if j >> h & 1) for h in range(b)]

    def state(col):
        return decode(n, col & visible)

    def gate(op, u, v):
        def get_digit(left):
            col = u if left else v
            return sum(((col >> x) & 1) << h for h, x in enumerate(probes))
        p = advance(n, b, state(u), state(v), get_digit)
        y = (u & v) if op == "and" else (u | v)
        val = ((y ^ star) & ~visible) | code(n, p)
        if len(p) == n and int(p, 2) >= L:
            val ^= 1 << int(p, 2)
        assert (val ^ y) & star and state(val) == p
        return val

    def neg(u):
        return full ^ star ^ u

    for x in raw + [0, full]:
        assert state(x) is None and state(neg(x)) is None
    start = gate("and", 0, 0)
    reverse = gate("or", full, full)
    assert start | (reverse ^ full) == (1 << L)-1
    columns = {"": start}
    seen = set()
    for j in range(0, n, b):
        for p in list(columns):
            if len(p) != j:
                continue
            for digit in range(1 << b):
                u = columns[p]
                v = raw[digit]
                val = gate("and", u, v)
                assert gate("and", v, u) == val
                name = p + format(digit, f"0{b}b")
                assert state(val) == name and state(neg(val)) is None
                columns[name] = val
                err = (val ^ (u & v)) >> L
                if len(name) == n and int(name, 2) >= L:
                    assert err == 1 << (int(name, 2)-L)
                    seen.add(name)
                else:
                    assert err == 0
    assert len(seen) == (1 << n)-L

    # Compile each prefix once, then use the full-length indicators to patch.
    count = 0
    for x in range(1 << n):
        row = format(x, f"0{n}b")
        ok = {"": True}
        for p in list(columns)[1:]:
            ok[p] = ok[p[:-b]] and p[-b:] == row[len(p)-b:len(p)]
            assert ok[p] == row.startswith(p)
        assert any(ok[p] for p in seen) == (x >= L)
        count += sum(ok.values())
    print("toy addresses", len(seen), "prefixes", len(columns), "true tests", count)


def printed(b):
    def record(d, free):
        return example(4, 2, d, [int(free[j:j+2], 2) for j in range(0, 40, 2)])
    base, positions = record("1111", "0"*40)
    n = len(base)
    L = size(n)
    h = L.bit_length()-1
    rows = [record("1111", format(x, f"0{h}b").ljust(40, "0"))[0] for x in range(L)]
    assert len(set(rows)) == L
    for col in zip(*rows):
        bits = int("".join(reversed(col[:-1])), 2)
        assert decode(n, bits) is None and decode(n, bits ^ ((1 << (L-1))-1)) is None
    p = [record("1111", "".join(str((j >> i) & 1) for j in range(40)))[0]
         for i in range(b)]
    digits = {sum(int(row[j]) << i for i, row in enumerate(p)): j for j in positions}
    assert len(digits) == 1 << b
    probes = [base, rows[-1]]
    for free in ("0"*40, "01"*20, "1"*40):
        probes.append(record("0110", free)[0])
    for word in probes:
        state = ""
        for pos in range(0, n, b):
            idx = int(word[pos:pos+b].ljust(b, "0"), 2)
            wire = digits[idx]
            digit = sum(int(row[wire]) << i for i, row in enumerate(p))
            state = advance(n, b, state, None, lambda left: digit)
            assert state == word[:pos+b]
            assert decode(n, code(n, state)) == state
            assert decode(n, code(n, state) ^ ((1 << (L-1))-1)) is None
        assert state == word
    print("printed N", n, "blue control rows", L, "bits per gate", b,
          "gates per address", 1+(n+b-1)//b)


def counter():
    for n in range(1, 4):
        m = 1 << (1 << n)
        x = 0
        seen = set()
        for _ in range(m):
            seen.add(x)
            x = (x+1) % m
        assert x == 0 and len(seen) == m
    print("counter reached every column for one through three input bits")


if __name__ == "__main__":
    small()
    printed(1)
    printed(5)
    counter()
