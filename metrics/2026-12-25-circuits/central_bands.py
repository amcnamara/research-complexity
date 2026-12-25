"""Exhaust the translation and its off-promise masks, not a circuit search."""


def check(n):
    words = range(1 << n)
    covers = [(x, x | 1 << i) for x in words for i in range(n) if not x >> i & 1]
    count = 0
    for table in range(1 << len(words)):
        if any((table >> x & 1) > (table >> y & 1) for x, y in covers):
            continue
        count += 1
        for width in range(1, n + 1):
            blocks = [(a, min(n, a + width - 1)) for a in range(1, n + 1, width)]
            q = (len(blocks) - 1).bit_length()
            assert 2**q >= len(blocks) and (q == 0 or 2**(q - 1) < len(blocks))
            for x in words:
                target = table >> x & 1
                # The two extremes bound every assignment to off-promise outputs.
                for outside in (0, 1):
                    value = table & 1
                    for a, b in blocks:
                        high = 2 * n - a
                        assert 0 <= high <= 3 * n
                        weight = (x | (((1 << high) - 1) << n)).bit_count()
                        inside = 2 * n <= weight < 2 * n + width
                        answer = target if inside else outside
                        value |= answer & (x.bit_count() >= a) & (x.bit_count() < b + 1)
                    assert value == target
    return count


if __name__ == "__main__":
    counts = [check(n) for n in range(1, 5)]
    assert counts == [3, 6, 20, 168]
    print("Monotone tables by length:", counts)
