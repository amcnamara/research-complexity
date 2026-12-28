"""Finite interval controls for left-counts.md. All arithmetic is integral."""
from itertools import product


def walk(v, counts, ref, scale):
    n = len(v).bit_length()-1
    size, lo = len(v), 0
    assert ref and size == 1 << n and sum(v) < size
    while size > 1:
        size //= 2
        a, c = sum(v[lo:lo+size]), sum(counts[lo:lo+size])
        assert 4*scale*abs(c-ref*a) <= (2*scale-1)*ref
        side = 1 if a < size else -1
        x = 2*side*scale*((2*size-1)*ref-2*c)
        assert ref <= x < 4*len(v)*scale*ref
        grid = ref << ((x//ref).bit_length()-1)
        assert 3*abs(x-grid) <= x+grid
        if side < 0:
            lo += size
        assert sum(v[lo:lo+size]) < size
    assert v[lo] == 0


def run():
    cases = 0
    for scale in (1, 2, 4, 8):
        ref = 4*scale
        for v in product(range(4), repeat=4):
            if sum(v) >= 4:
                continue
            # All three dyadic left blocks, including overlapping ones.
            for errors in product((1-2*scale, 0, 2*scale-1), repeat=3):
                m = [ref*x+y for x, y in zip(v, errors+(0,))]
                if min(m) < 0 or abs(sum(errors[:2])) > 2*scale-1:
                    continue
                walk(v, m, ref, scale)
                cases += 1
    for n in range(2, 15):
        v = [1, 0, 1, 0]*(1 << (n-2))
        m = [5, 0, 3, 0]*(1 << (n-2))
        assert sum(min(x % 4, (-x) % 4) for x in m) > 1
        for j in range(n):
            h = 1 << j
            for i in range(0, len(v), 2*h):
                assert abs(sum(m[i:i+h])-4*sum(v[i:i+h])) <= 1
        walk(v, m, 4, 1)
    # At normalized error 1/2 an ideal left move can have score zero.
    assert 2*((2*1-1)*2-2*1) == 0
    print(cases, "four-label instances, 13 alternating examples, tie passed")


if __name__ == "__main__":
    run()
