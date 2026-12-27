"""Independent finite controls for the pinned prescribed-size reduction."""

from itertools import product


def words(length):
    for bits in product("01", repeat=length):
        yield "".join(bits)


def field(bits):
    return "1" * len(bits) + "0" + bits


def unframe(bits, count):
    fields = []
    for _ in range(count):
        k = bits.find("0")
        if k < 0 or 2 * k + 1 > len(bits):
            return None
        fields.append(bits[k + 1 : 2 * k + 1])
        bits = bits[2 * k + 1 :]
    if bits or not fields[0]:
        return None
    return tuple(fields)


def framing(limit):
    # Ignore internal syntax of nonempty machine/formula payloads.
    triples, pairs = {}, {}
    for d in range(1, (limit - 2) // 2 + 1):
        for desc in words(d):
            for m in range((limit - 2) // 2 - d + 1):
                for x in words(m):
                    if x.startswith("1"):
                        pairs[field(desc) + field(x)] = (desc, x)
                    for a in range((limit - 3) // 2 - d - m + 1):
                        key = field(desc) + field(x) + field("1" * a)
                        assert len(key) == 2 * (d + m + a) + 3
                        triples[key] = (desc, x, "1" * a)

    previous = 0
    for h in range(limit + 1):
        for y in words(h):
            j = int("1" + y, 2)
            assert j == previous + 1 and bin(j)[3:] == y
            previous = j
            t = unframe(y, 3)
            if t is not None and "0" in t[2]:
                t = None
            assert t == triples.get(y)
            q = unframe(y, 2)
            if q is not None and not q[1].startswith("1"):
                q = None
            assert q == pairs.get(y)
    print(f"{previous} words, {len(triples)} triple frames, {len(pairs)} pair frames")


def relay(j, d):
    """Write on blank tapes, then move timer heads until a signal exits."""
    assert j >= 1 and d >= 1
    tapes = [{} for _ in range(d + 1)]  # last tape carries the input
    pos = steps = 0
    for symbol in "<" + "I" * j + ">":
        for tape in tapes:
            assert pos not in tape
            tape[pos] = symbol
        pos += -1 if symbol == ">" else 1
        steps += 1
    while tapes[-1][pos] == "I":
        pos -= 1
        steps += 1
    assert pos == 0 and all(tape[pos] == "<" for tape in tapes)
    steps += 1  # stay
    heads, directions = [pos] * d, [1] * d
    ticks = 0
    # A bit per possible successful completion time. At entry only
    # immediate success has already been recorded.
    latched = 1
    while True:
        ticks += 1
        # All decisions use pre-tick symbols. Only one joint step elapses.
        symbols = [tape[h] for tape, h in zip(tapes[:-1], heads, strict=True)]
        for i, (symbol, move) in enumerate(zip(symbols, directions, strict=True)):
            if symbol == (">" if move == 1 else "<"):
                directions[i] = -move
            else:
                heads[i] += move
                assert heads[i] in tapes[i]
                break
        else:
            return steps, ticks, latched
        latched |= 1 << ticks
        assert ticks < (j + 2) ** d, "missing final relay"


def clock_cases():
    times = {}
    cases = 0
    for d in range(1, 5):
        last = 0
        for j in range(1, 13):
            setup, ticks, latched = relay(j, d)
            assert setup == 2 * j + 3 and ticks == (j + 2) ** d
            times[j, d] = end = setup + ticks
            assert end > last
            last = end
            # Try every completion time, including zero and two late cases.
            # Acceptance consults the stored bit just before the final tick.
            for k in range(ticks + 2):
                for success in (False, True):
                    stored = success and (latched >> k) & 1
                    hit = end if stored else None
                    expect = success and k < (j + 2) ** d
                    assert hit == (2 * j + 3 + (j + 2) ** d if expect else None)
                    cases += 1
    print(f"{len(times)} head simulations, {cases} synthetic flag cases")

    # Negative control with a different machine that stops as soon as ready.
    fast = 2 * 2 + 3 + 7
    assert fast == times[1, 2] == 14 and times[2, 2] == 23
    print(f"early-stop mutant collides at {fast}, gated stop at {times[2, 2]}")


def length_cases():
    count = 0
    for c in (1, 2, 137, 2**127 + 5):
        for d in (1, 2, 11, 71):
            previous = 0
            for h in (*range(17), 63, 256, 4096):
                for j in sorted({2**h, 2 ** (h + 1) - 1}):
                    total = 2 * c * (2 * j + 4 + (j + 2) ** d) ** 2
                    assert previous < total and total % 2 == 0
                    assert total.bit_length() <= c.bit_length() + 5 + 2 * d * (h + 2)
                    previous = total
                    count += 1
    print(f"{count} size and bit-length cases")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions for this check.")
    framing(15)
    clock_cases()
    length_cases()
