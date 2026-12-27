"""Finite label and prefix recovery controls, with no membership algorithm."""
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("enable assertions")


def bits(x, width):
    return format(x, f"0{width}b") if width else ""


def prescribed(n):
    s = (n-1).bit_length()
    return "".join(bits(x, n-s).ljust(2**s, "0") for x in range(1 << (n-s)))


def lists(n, k, h, palette):
    s = (n-1).bit_length()
    width = 1 << s
    ell = n-s-h
    # Each header is followed by its complete successive records.
    # Elements of a record are (bit width, tag or literal).
    layout = []
    for vector in product(range(palette), repeat=h//k):
        layout.append(None)
        for j in range(1 << ell):
            layout.extend((k, c) for c in vector)
            tail = bits(j, ell) + "0"*(width-h-ell)
            layout.extend((1, int(a)) for a in tail)
    layout.append(None)
    return layout


def recover(word, k, h, palette, color, layout, expected):
    # The literal first group has been supplied to the length check.
    # Include a candidate with an early end or delayed first one.
    at = word.find("1")+1
    if at < 2:
        return word, "literal", 0
    s = (at-1).bit_length()-1
    n = at-(1 << s)+s
    if n < 6 or (n-1).bit_length() != s or h > n-s:
        return word, "literal", 0
    B = 1 << (n-h)
    if len(word) < B or 1 << n != len(expected) or word[:B] != expected[:B]:
        return word, "literal", 0
    read = B
    flags = 0
    for u in range(1, 1 << h):
        high = bits(u, h)
        count = 0
        for j in range(0, h, k):
            count = count * palette + color[int(high[j:j+k], 2)]
        head = 0
        flags += 1
        while count:
            head += 1
            while layout[head] is not None:
                head += 1
            count -= 1
            flags += 2
        assert head+1 < len(layout)
        flags += 1
        head += 1
        while layout[head] is not None:
            size, value = layout[head]
            token = word[read:read+size]
            if len(token) < size or (int(token, 2) if size == 1 else
                                      color[int(token, 2)]) != value:
                # Calculate the location BACK from the physical slot. The
                # simulated input cursor is used only to check the result.
                prefix = u*B
                j = head-1
                while layout[j] is not None:
                    prefix += layout[j][0]
                    j -= 1
                assert prefix == read
                return (expected[:prefix] + token + word[read+len(token):],
                        "partial" if len(token) < size else "detected", flags+1)
            read += size
            head += 1
        assert read == (u+1)*B
    return expected + word[read:], "extra" if read < len(word) else "match", flags


def exercise(n, h, palette, stats):
    k = 2
    expected = prescribed(n)
    layout = lists(n, k, h, palette)
    colors = list(product(range(palette), repeat=1 << k))
    b = 1 << (n-1).bit_length()
    B = 1 << (n-h)
    T = palette**(h//k)
    # Cover every high token as a first mismatch, with three possible
    # replacements. Some also have an arbitrary different continuation.
    for start in range(B, len(expected), b):
        for pos in range(start, start+h, k):
            old = int(expected[pos:pos+k], 2)
            for new in range(1 << k):
                if old == new:
                    continue
                suffix = expected[pos+k:]
                if (pos+new) % 2:
                    suffix = suffix.translate(str.maketrans("01", "10"))
                word = expected[:pos]+bits(new, k)+suffix
                failures = 0
                for c in colors:
                    fixed, why, _ = recover(word, k, h, palette, c, layout, expected)
                    assert len(fixed) == len(word)
                    assert (fixed != word) == (c[old] == c[new])
                    failures += fixed != word
                    stats["changed chunk trials"] += 1
                assert failures*palette == len(colors)
    for c in colors:
        fixed, why, flips = recover(expected, k, h, palette, c, layout, expected)
        assert (fixed, why) == (expected, "match")
        assert flips <= 2*T*((1 << h)-1)
        stats["clean trials"] += 1
        # Every truncation of an exact prefix, a long tail, and literal
        # failures at each post-copy row. A wrong candidate n is covered
        # separately by the length gate, not by this fixed layout.
        for i in range(len(expected)):
            w = expected[:i]
            fixed, why, _ = recover(w, k, h, palette, c, layout, expected)
            assert fixed == w and why != "match"
            stats["truncations"] += 1
            stats["mid-token ends"] += why == "partial" and i % k != 0
        for i in range(B+h, len(expected), b):
            w = expected[:i] + str(1-int(expected[i])) + expected[i+1:]
            fixed, why, _ = recover(w, k, h, palette, c, layout, expected)
            assert (fixed, why) == (w, "detected")
            stats["literal failures"] += 1
        w = expected + "10"*100
        assert recover(w, k, h, palette, c, layout, expected)[:2] == (w, "extra")
        stats["long tails"] += 1


def lengths():
    for n in range(64, 1025):
        s = (n-1).bit_length()
        b, r, h = 2**s, n-s, 8*(n//16)
        first = b+r
        assert (first-1).bit_length()-1 == s
        B, G, T = 2**(n-h), 2**h, 2**(h//4)
        assert first < B and 2**n <= B*B
        assert G*B == 2**n
        assert B + T*B + G*T <= 260 * 2**((5*n+7)//8)
    return 1025-64


if __name__ == "__main__":
    stats = Counter()
    exercise(6, 2, 4, stats)
    exercise(8, 4, 2, stats)
    print(dict(stats))
    print("production length checks", lengths())
