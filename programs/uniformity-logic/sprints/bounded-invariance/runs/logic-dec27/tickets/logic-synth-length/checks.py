"""Finite structural checks for the length comparison. Use Python 3.10+ with asserts."""
from itertools import product
from math import isqrt
import re


def loglen(n):
    return (n + 1).bit_length()


def stop(s):
    return 2 * (s + 1) + (2 * (s + 1) + 1) * 2**(s + 1)


def count_moves(s):
    # s source transitions, one extra digit, delimiter and return.
    digits = [0] * (s + 1)
    ticks = s + 1 + 1 + s
    while True:
        carry = 1
        for i, bit in enumerate(digits):
            carry, digits[i] = divmod(bit + carry, 2)
            ticks += 1
        ticks += 1  # delimiter to the left
        for _ in range(s):
            ticks += 1
        ticks += 1  # stationary at origin
        if carry:
            return ticks


def late_hit(s, m):
    # For these fixtures s is the actual halt count, with None for no halt.
    observed = s if s is not None and s <= loglen(m) else None
    return observed is not None and stop(observed) == m


def test_timing():
    for s in range(16):
        assert count_moves(s) == stop(s)
        assert s + 2 <= loglen(stop(s)) ** 2
        assert stop(s) > s
        for t in (s, stop(s) - 1, stop(s), stop(s) + 1):
            assert late_hit(s, t) == (t == stop(s))
    # One actual stop at t=25 with 26 visits cannot be fixed by a query at 31.
    assert loglen(25)**2 < 26 <= loglen(31)**2
    # A different run with 32 visits at 31 is legal despite its earlier prefix.
    assert 32 <= loglen(31)**2
    for k in range(1, 10):
        for m in range(128):
            n = (m + 2)**(2*k) + 2 * (m + 2)**5 + 2
            assert loglen(n)**2 >= k * loglen(m)**2
    print("16 exact late-stop clocks, 1152 name paddings, actual-time boundaries")


# Canonical unit-clause fragment using the pinned four-bit character code.
ALPHABET = "~[]()!X01"
TAU, RHO = "~[(X0)(!X0)]", "~[(X0)]"


def encode(s):
    return "".join(f"{ALPHABET.index(ch):04b}" for ch in s)


def field(bits):
    return "1"*len(bits) + "0" + bits


def tag(e, m):
    signs = field(e) + "1"*m
    units = "".join("(X0)" if bit == "1" else "(!X0)" for bit in signs)
    tail = "".join(f"(X{i:b})" for i in range(1, (m + 1)*loglen(m) + 1))
    return TAU[:-1] + units + tail + "]"


def decode(text):
    unit = re.match(r"~\[\(X0\)\(!X0\)((?:\(!?X0\))*)", text)
    if unit is None:
        return None
    bits = "".join("0" if u == "!" else "1" for u in re.findall(r"\((!?)X0\)", unit[1]))
    ones, sep, rest = bits.partition("0")
    if not sep or len(rest) < len(ones):
        return None
    e, suffix = rest[:len(ones)], rest[len(ones):]
    if "0" in suffix or text != tag(e, len(suffix)):
        return None
    return e, len(suffix)


def check_tags():
    tags = set()
    for size in range(5):
        for digits in product("01", repeat=size):
            e = "".join(digits)
            for m in range(49):
                text = tag(e, m)
                assert text != TAU and decode(text) == (e, m)
                assert decode(text[:-1]) is None and decode(text + "]") is None
                names = [int(j, 2) for j in re.findall("X([01]+)", text)]
                assert names == sorted(names)
                assert 2**len(set(names)) >= (m + 2)**(m + 1)
                bits = encode(text)
                assert bits not in tags
                tags.add(bits)
    print(f"{len(tags)} distinct canonical tags, all name and truth-table bounds")


def simulated_length(e, s, t):
    """Boundaries for V* on the test family. Huge G padding is counted symbolically."""
    if late_hit(s, t):
        return None  # RHO, no proof
    if s is None or s > t:
        return 1 + len(encode(tag(e, t)))  # raw available
    names = 1 + (t + 1)*loglen(t)
    return 2**names  # necessary length on the only remaining branch


def release(e, s, m, fuel, choices):
    # A finite branch fixture with one live initial choice. One tick per
    # through-bound test and output bit, not a universal machine simulation.
    answer = encode(RHO if late_hit(s, m) else tag(e, m))
    if len(choices) != fuel or not choices.startswith("0"):
        return encode(TAU)
    if fuel < m + 1 + len(answer):
        return encode(TAU)
    if any(late_hit(s, j) for j in range(m + 1)):
        return encode(TAU)
    return answer


def check_prefixes():
    examples = 0
    for s in (None, 0, 1, 2):
        e = "00" if s is None else f"{s+1:02b}"
        last = 70 if s is None else stop(s) + 1
        costs = []
        for n in range(last + 1):
            absence = s is None or n < stop(s)
            costs.append(simulated_length(e, s, n))
            assert all(k is not None for k in costs) == absence
            if s == n:
                assert costs[n] >= (s + 2)**(s + 1)
            if absence:
                assert sum(2*k + 1 for k in costs) <= (n+1)*(2*max(costs)+1)
            actual = encode(RHO if late_hit(s, n) else tag(e, n))
            z = "1" + "0"*n
            ticks = n + 1 + len(actual)
            for fuel in (ticks - 1, ticks, ticks + 1):
                choices = "0"*fuel
                frame = "1" + field(e) + field(z) + field(choices)
                assert len(frame) == 2*len(e) + 2*len(z) + 2*fuel + 4
                result = release(e, s, n, fuel, choices)
                assert result == (actual if absence and fuel >= ticks else encode(TAU))
                assert release(e, s, n, fuel, "1"*fuel) == encode(TAU)
                assert release(e, s, n, fuel, choices[:-1]) == encode(TAU)
            examples += 1
        if s is not None:
            assert costs[-1] is not None and costs[-2] is None
    print(f"{examples} through-bound decisions, including late errors and good final indices")


def check_quantifiers():
    # Full truth tables for the three supplied words of length <=1 and four
    # times. Each bit indicates one already-eligible acceptance at that time.
    mixed = both = 0
    for size in (lambda n: loglen(n)**2, isqrt):
        for mask in range(1 << 12):
            seen_failure = False
            for n in range(4):
                allowed = range(3 if size(n) else 1)
                clear = [not any(mask & (1 << (4*i+t)) for t in range(n+1))
                         for i in allowed]
                joint = all(clear)
                assert not (seen_failure and joint)
                seen_failure |= not joint
                mixed += not joint and any(clear)
                # Positive joint branch plus a complete pointwise branch.
                assert [joint or bit for bit in clear] == clear
                both += 1
    scales = set()
    for n in range(512):
        for t in range(n + 1):
            m = (n + 1)**2 + t
            assert m not in scales and m >= n
            scales.add(m)
            assert isqrt(m)-1 == n and m - isqrt(m)**2 == t
    print(f"{both} joint tests, {mixed} mixed bounds, {len(scales)} unique reflection scales")


if __name__ == "__main__":
    test_timing()
    check_tags()
    check_prefixes()
    check_quantifiers()
