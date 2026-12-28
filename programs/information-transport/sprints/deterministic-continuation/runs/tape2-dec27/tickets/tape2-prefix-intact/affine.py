"""Test directional differences on all preserving hyperplanes of a toy field."""
from random import Random
from replay import evaluate


def walsh(data):
    width = 1
    while width < len(data):
        for start in range(0, len(data), 2 * width):
            for j in range(start, start + width):
                a, b = data[j], data[j + width]
                data[j], data[j + width] = a + b, a - b
        width *= 2
    return data


def experiment():
    rng = Random(285977)
    seed = [rng.randrange(2) for _ in range(256)]
    # Six row bits z, four argument bits x, four constant coefficient bits s.
    # The two row coefficients implement a degree-at-most-two translation.
    value = [seed[x * 16 + evaluate((s, z & 15, z >> 4), x)]
             for z in range(64) for x in range(16) for s in range(16)]
    size = len(value)
    total = 0
    least = size
    for row in range(1, 64):
        shift = row << 8
        delta = [v ^ value[i ^ shift] for i, v in enumerate(value)]
        spectrum = walsh(delta.copy())
        assert spectrum[0] == sum(delta)
        for normal in range(1, size):
            if (normal & shift).bit_count() % 2:
                continue
            # Each unequal unordered pair contributes two differences
            # within its own side of this shift-invariant equation.
            num0 = (spectrum[0] + spectrum[normal]) // 4
            num1 = (spectrum[0] - spectrum[normal]) // 4
            if normal in (1, 19, 255):
                assert num0 == sum(delta[i] for i in range(size)
                                   if not (i & normal).bit_count() % 2) // 2
            assert num0 + num1 == spectrum[0] // 2
            least = min(least, num0, num1)
            total += 2
    assert least > 0
    print("shift and affine hyperplane pairs", total)
    print("minimum unequal unordered pairs", least, "of", size // 4)


if __name__ == "__main__":
    experiment()
