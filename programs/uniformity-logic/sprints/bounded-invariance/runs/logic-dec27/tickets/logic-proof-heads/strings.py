"""Exact bit-string controls for the filtered-output row interface.

A small case table provides clock and work observations. The row checks
model the final copy phase only, not a full Turing-machine compiler.
"""

from itertools import product
import re

ALPHABET = "~[]()!X01"
TAU = "~[(X0)(!X0)]"


def encode(formula):
    return "".join(f"{ALPHABET.index(ch):04b}" for ch in formula)


def answer(x):
    n = len(x)
    q = 1000*(n+2)**2
    w = (n+1).bit_length()**2
    mode = int(x[:3], 2) if n >= 3 else -1
    label = int(x[3:] or "0", 2) if n >= 3 else 0
    good = f"~[(X{label:b})(!X{label:b})]"
    raw = {-1: "", 0: good, 1: f"~[(X{label:b})]", 2: good[:-1],
           3: good+"(", 4: f"~[(X{q:b})]", 5: f"~[(X{w:b})(X0)]",
           6: good, 7: good}[mode]
    stop = q + (mode == 6)  # a timeout, even if all output is complete
    used = w + (mode == 7)
    legal = stop <= q and used <= w and len(encode(raw)) <= q
    # These test cases print only unit clauses, each with one signed name.
    legal &= bool(re.fullmatch(r"~\[(?:\(!?X(?:0|1[01]*)\))+\]", raw))
    high = 0
    for name in re.findall("X([01]+)", raw):
        j = int(name, 2)
        high = max(high, j)
        legal &= j < q and high < j+w
    result = encode(raw if legal else TAU)
    expected = good if mode == 0 else f"~[(X{label:b})]" if mode == 1 else TAU
    assert result == encode(expected)
    return result


def layout(n):
    t = 80+n
    w = 4*(t+2)
    return t, w, w*w-(t+1)*w


def cells(bits, slots):
    # Each pair has an active flag followed by a value.
    assert len(bits) <= slots
    return "".join("1"+b for b in bits).ljust(2*slots, "0")


def code(x):
    t, w, p = layout(len(x))
    bits = answer(x)
    assert len(bits) <= t
    inp = cells(x, t+2)
    rows = [inp+cells(bits[:i], t+2) for i in range(t+1)]
    y = "1"*len(x)+"0"*(p-len(x))+"".join(rows)
    assert len(y) == w*w
    return y


def verify(y):
    n = 0
    while layout(n)[1]**2 < len(y):
        n += 1
    t, w, p = layout(n)
    bad = encode(TAU), False
    if w*w != len(y) or not y.startswith("1"*n+"0"*(p-n)):
        return bad
    leader = trailer = p
    x = y[leader+1:leader+2*n:2]
    if y[leader:leader+w] != cells(x, t+2)+"0"*(w//2):
        return bad
    stream = answer(x)
    leader += w
    for i in range(t):
        # Compare the current and next records at equal offsets. The
        # distinguished tape appends one bit or stays unchanged after EOF.
        for offset in range(w):
            expected = y[trailer+offset]
            cell = offset - w//2
            if i < len(stream) and cell in (2*i, 2*i+1):
                expected = "1" if cell == 2*i else stream[i]
            if expected != y[leader+offset]:
                return bad
        leader, trailer = leader+w, trailer+w
    assert leader == len(y) and trailer == len(y)-w
    # No output has been released yet. Read only the final row's track.
    start = trailer + w//2
    released = "".join(y[j+1] for j in range(start, leader, 2) if y[j] == "1")
    return released, True


def main():
    checks = errors = 0
    outputs = set()
    for n in range(7):
        for word in product("01", repeat=n):
            x = "".join(word)
            y = code(x)
            expected = answer(x)
            outputs.add(expected)
            assert verify(y) == (expected, True)
            checks += 1
            # Damage a symbol in the final row after the simulation,
            # truncate to a recognized shorter size, or add a suffix.
            w = layout(n)[1]
            j = len(y)-w//2+1
            corrupt = y[:j]+("0" if y[j] == "1" else "1")+y[j+1:]
            smaller = layout(n-1)[1]**2 if n else 0
            for bad in (corrupt, y[:smaller], y+"0"):
                assert verify(bad) == (encode(TAU), False)
                errors += 1
    print(checks, "exact histories,", len(outputs), "distinct formula strings,",
          errors, "late faults and length errors")


if __name__ == "__main__":
    main()
