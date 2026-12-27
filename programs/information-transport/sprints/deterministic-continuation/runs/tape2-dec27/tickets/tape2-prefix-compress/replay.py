"""Finite checks of the structural read and delayed comparison, not gate costs."""
from dataclasses import dataclass
from itertools import product
from random import Random


@dataclass(frozen=True)
class Segment:
    width: int
    words: tuple[bytes, ...]
    codes: bytes
    literal: bytes

    def expand(self):
        return b"".join(self.words[i] for i in self.codes) + self.literal


def encode(data, s):
    """Use zero and two nonzero entries, including a literal on overflow."""
    result = []
    i = 0
    while i < len(data):
        words, codes = [bytes(s)], bytearray()
        while i < len(data):
            piece = data[i:i+s]
            i += len(piece)
            if len(piece) < s:
                literal = piece
                break
            if piece not in words:
                if len(words) == 3:
                    literal = piece
                    break
                words.append(piece)
            codes.append(words.index(piece))
        else:
            literal = b""
        result.append(Segment(s, tuple(words), bytes(codes), literal))
        s *= 2
    return result


def repeated(template, offset, count):
    offset %= len(template)
    return (template * (1 + (offset + count) // len(template)))[offset:offset+count]


def unmasked(record, word, offset):
    """Test only a first period and the remaining codes in each segment."""
    for run in record:
        s = run.width
        if len(word) % s:
            return False
        d = len(word) // s
        if run.codes[d:] != run.codes[:max(len(run.codes) - d, 0)]:
            return False
        for i, name in enumerate(run.codes[:d]):
            if run.words[name] != repeated(word, offset + i*s, s):
                return False
        offset += len(run.codes)*s
        if run.literal != repeated(word, offset, len(run.literal)):
            return False
        offset += len(run.literal)
    return True


def masked(record, word, flags):
    if len(record) != 1 or record[0].literal:
        return False
    run = record[0]
    s = run.width
    r = len(word) // s
    assert r in (1, 2) and len(run.codes) == r*len(flags)
    needed = {(name, i % r, flags[i // r]) for i, name in enumerate(run.codes)}
    return all(run.words[name] == (word[i*s:(i+1)*s] if live else bytes(s))
               for name, i, live in needed)


def local():
    trials = overflow = wrong = 0
    for size in range(15):
        for bits in product(range(2), repeat=size):
            data = bytes(bits)
            rec = encode(data, 2)
            assert b"".join(r.expand() for r in rec) == data
            overflow += any(len(r.literal) == r.width for r in rec)
            for tau in (2, 4, 8, 16):
                template = (data + bytes(tau))[:tau]
                for phase in (0, tau-1):
                    actual = data == repeated(template, phase, len(data))
                    assert unmasked(rec, template, phase) == actual
                    if actual:
                        assert sum(r.width for r in rec) <= 2*tau
                    wrong += not actual
                    trials += 1
    # Two forced overflows. The second restart has nonzero phase modulo eight.
    head = bytes(map(int, "011011" "000100100011"))
    period = head + bytes(range(2))*7
    assert len(period) == 32
    rec = encode(period * 9, 2)
    assert [r.width for r in rec][:3] == [2, 4, 8]
    assert unmasked(rec, period, 0)
    assert not unmasked(rec, period, 1)
    masktests = 0
    for width in (2, 4):
        for vals in product(range(2), repeat=width):
            template = bytes(vals)
            for flags in product((0, 1), repeat=8):
                data = b"".join(template if f else bytes(width) for f in flags)
                assert masked(encode(data, 2), template, flags)
                changed = data[:-1] + bytes([1-data[-1]])
                assert not masked(encode(changed, 2), template, flags)
                masktests += 2
    print("local", trials, "unequal", wrong, "overflow words", overflow,
          "forced widths", [r.width for r in rec], "masked", masktests)


def bits(x, width):
    return bytes((x >> i) & 1 for i in reversed(range(width)))


def mask(T):
    b = (3 if T & 1 else 0) | (12 if T & 2 else 0)
    return tuple((x & b) == b for x in range(16))


def row(word, flags):
    return b"".join(word if f else bytes(len(word)) for f in flags)


def flip(data):
    return data[:-1] + bytes([data[-1] ^ 1])


def full():
    """Toy q=2, k=1. Both widths at n=18, scaled reserved-row count."""
    n = 18
    N = 1 << n
    j0 = 7
    rng = Random(52773)
    counts = dict(tables=0, frames=0, raw=0, split=0, endings=0, matches=0)
    for p, seed, beta, A in product((4, 8), (0, 6, 15), (0, 1), (1, 2)):
        tau, W = 16*p, 256*p
        nz = N // (4*W)
        m = p-1
        u = bits(rng.randrange(1 << m), m)
        field = bits(seed, 4)
        qword = (bytes([1])*(p-1) + bytes([beta])) * 16
        core = []
        for Z in range(nz):
            if Z < nz//2:
                # x=0 reads the constant coefficient, x=1 XORs all.
                poly = [(Z*(p//2) + i//2) for i in range(p)]
                G = bytes(field[2*((w.bit_count() if i % 2 else w) % 2) + i % 2]
                          for i, w in enumerate(poly)) * 16
            elif Z < 3*nz//4:
                if Z >= 3*nz//4-2:
                    low = bits(rng.getrandbits(2*p), 2*p)
                else:
                    low = bytes(p) + bytes([int(Z >= 5*nz//8)])*p
                G = (low + bytes([1])*(2*p))*4
            elif Z < 7*nz//8:
                G = bytes([1])*tau
            elif Z == nz-1:
                G = (bytes(p-m)+u)*16
            else:
                G = bytes(tau)
            core.extend((G, qword if Z == nz-1 else bytes(tau)))
        halves = [b"".join(row(g, mask(t)) for g in core) for t in (0, A)]
        data = b"".join(halves)
        assert len(data) == N and data[:4] == field
        assert data[3*N//8 + 1024] == (p == 8)
        counts["tables"] += 1
        recovered = bytearray(data[:1 << (j0-1)])
        for j in range(j0, n+1):
            # Make some earlier guesses intentionally small to exercise
            # overflow in the arbitrary adjustment rows.
            if seed == 6 and j < n:
                s, h = 4, 1 << min(2, j-j0)
            else:
                s = 2 << min(5, (j-j0)//2)
                h = 1 << min(4, (j-j0)//2)
            w = s*h
            assert (1 << (j-1)) % w == 0 and W % w == 0
            for i in range(1 << (j-1), 1 << j, w):
                assert len(recovered) == i
                chunk = data[i:i+w]
                if i >= (1 << j) - 4*w:
                    recovered.extend(chunk)
                    counts["raw"] += 1
                    continue
                assert (i+w-1)//W == i//W
                g = core[(i//W) % len(core)]
                rec = encode(chunk, s)
                counts["frames"] += 1
                counts["split"] += len(rec) > 1
                assert sum(run.width for run in rec) <= 2*tau
                if j == n:
                    start = (i % W) // tau
                    assert masked(rec, g, mask(A)[start:start+w//tau])
                else:
                    assert unmasked(rec, g, i % tau)
                recovered.extend(b"".join(r.expand() for r in rec))
        assert recovered == data
        # The last two true rows are raw. Check the ending against the set
        # of admissible complete rows, inferring the query by cleared bits.
        expected = {row(core[-2], mask(A)) + row(qword, mask(T))
                    for T in range(4) if T & A == T}
        for T, v, defect in product(range(4), range(1 << m), (0, 1)):
            query = row(qword, mask(T))
            if defect:
                query = flip(query)
            inferred = sum((1 << i) for i in range(4)
                           if not query[(15 ^ (1 << i))*tau])
            assert inferred == (3 if T & 1 else 0) + (12 if T & 2 else 0)
            ending = data[-2*W:-W-m] + bits(v, m) + query
            yes = ending in expected
            assert yes == (bits(v, m) == u and T & A == T and not defect)
            counts["endings"] += 1
            counts["matches"] += yes
    assert counts["split"] > 0
    print("toy", counts)


if __name__ == "__main__":
    local()
    full()
