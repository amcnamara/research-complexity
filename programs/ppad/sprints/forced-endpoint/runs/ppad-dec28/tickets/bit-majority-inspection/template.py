"""Audit the earlier selector template by adaptive reads of its last gate."""

from random import Random
from subprocess import check_output
import sys
from types import ModuleType

COMMIT = "978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d"
DIRECTORY = "programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/"


def pinned(name):
    path = DIRECTORY+name+".py"
    src = check_output(["git", "show", COMMIT+":"+path])
    mod = ModuleType(name)
    sys.modules[name] = mod
    exec(compile(src, path, "exec"), mod.__dict__)
    return mod


def inspect(length, read):
    # No gate order advice. Infer the fixed record width from the charged
    # lengths. Only the synthetic indexed format is tested here.
    pos = 0

    def unary():
        nonlocal pos
        start = pos
        while read(pos):
            pos += 1
        pos += 1
        return pos-start-1

    def number(start, size):
        value = 0
        for k in range(start, start+size):
            value = 2*value+read(k)
        return value

    dims = []
    for _ in range(3):
        width = unary()
        dims.append(number(pos, width))
        pos += width
    S, t, _ = dims
    i, g = unary(), unary()
    assert i == (2*S*t).bit_length() + (S*t).bit_length()
    w = (i+g+1).bit_length()
    assert length == pos + g*(4+2*w)+2*w+i+1
    # Charge both output indices and the unused supplied answer as well.
    number(length-(2*w+i+1), 2*w+i+1)
    values = {v: int(v == 1) for v in range(i+2)}
    calls = []

    def visit(v):
        if v in values:
            return values[v]
        calls.append(v)
        a = pos+(v-i-2)*(4+2*w)
        row = [read(a+j) for j in range(4)]
        x, y = number(a+4, w), number(a+4+w, w)
        assert x < v and y < v
        r = visit(x) if row[:2] != row[2:] else 0
        s = visit(y) if row[::2] != row[1::2] else 0
        values[v] = row[2*r+s]
        return values[v]

    value = visit(i+g+1)
    assert len(calls) == len(set(calls))
    return value, len(calls)


def probe_trial():
    pinned("storage")
    sample = pinned("indices")
    rng = Random(19)
    counts = set()
    outputs = set()
    calls = set()
    for _ in range(64):
        data = [rng.randrange(16) for _ in range(48)]
        raw, slots = sample.assemble(data)
        seen = set()

        def read(i):
            assert 0 <= i < len(raw) and i not in seen
            seen.add(i)
            return int(raw[i])

        value, gates = inspect(len(raw), read)
        calls.add(gates)
        counts.add(len(seen))
        outputs.add(value)
        assert value == sample.decode(raw)(0, 0)[1]
        assert len(seen) <= len(raw)//2
        assert all(at+b not in seen for at in slots[16:] for b in range(4))
        # The component is not part of the public outputs. Inverting a
        # projection changes only the internal answer on zero coordinates.
        i = sample.I
        g = next(g for g in range(1, len(raw)) if
                 len(raw) == sum(2*d.bit_length()+1 for d in (36, 256, 1))
                 + i+g+2+g*(4+2*(i+g+1).bit_length())+2*(i+g+1).bit_length()+i+1)
        w = (i+g+1).bit_length()
        a = len(raw)-(i+1)-2*w-(4+2*w)
        assert raw[a:a+4] == "0011"
        variant = raw[:a]+"1100"+raw[a+4:]
        assert sample.decode(variant)(0, 0) == (sample.decode(raw)(0, 0)[0], 1-value)
    assert outputs == {0, 1}
    print("64 cones,", min(calls), "to", max(calls), "visited gates,",
          min(counts), "to", max(counts), "bits read out of", len(raw))


def sizes():
    # Charge the whole geometry and supplied face, including when not needed.
    for j in (128, 256, 512, 1024, 2048, 4096):
        n, m, L = 1 << j, 1 << (j//4), 1 << (3*j//4)
        a, H = 16*j, 65536*m
        i = 2*n+13
        h = 2*(6+n+1+j*j+1)+3+i+1
        control = 16*m*(8*j*j+8)+8*m*(2*j*j+5)+2*j*j+2
        B = 400*m*j*j+(2*L+1)*H*a
        assert control <= 400*m*j*j
        assert (2*L+1)*H*a == (1 << 21)*n*j+(1 << 20)*m*j
        gates = H*384*L*a//(j//8)
        assert gates == 3*(1 << 30)*n
        for g in (gates, gates*4, n << 48):
            w = (i+g+1).bit_length()
            length = h+i+g+2+g*(4+2*w)+2*w
            assert j+31 <= w <= 2*j
            assert h+n*j+144 <= length >> 32
            assert h+i+g+2+2*w+(32*n+1)*(4+2*w) <= length//2
            assert h+2*B+4+144 <= length//1536
            assert h+21*B+144 <= length//144
            assert g >= h+2*control+4+8*36
        assert (1 << (2*(j*j-19-69*j//4))) > length+1
    print("18 length budgets, 6 hidden-address counts")


if __name__ == "__main__":
    probe_trial()
    sizes()
