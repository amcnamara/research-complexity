"""Exact prefix and bucket checks on arbitrary local sets. No decision procedure."""
from collections import Counter
from itertools import product
from random import Random


def words(n):
    return tuple("".join(x) for x in product("01", repeat=n))


def cut(a, v):
    """Return first-hit prefixes or all whole words below threshold."""
    n = len(a[0])
    frontier = {}
    threshold = len(a) << v
    if threshold > (1 << n):
        frontier = {x: 1 for x in a}
    else:
        def visit(prefix, strings):
            if not strings:
                return
            if len(strings) << len(prefix) >= threshold:
                assert (len(strings) << len(prefix)) < 2 * threshold
                frontier[prefix] = len(strings)
                return
            assert len(prefix) < n
            for bit in "01":
                visit(prefix + bit, [x for x in strings if x[len(prefix)] == bit])
        visit("", a)
    assert all(frontier) and sum(frontier.values()) == len(a)
    # The stops are prefix-free, each fair cylinder contributes its full volume.
    assert all(p[:i] not in frontier for p in frontier for i in range(len(p)))
    buckets = Counter()
    for p in frontier:
        b = 1 << (len(p).bit_length()-1)
        buckets[b] += 1 << (n-len(p))
    assert (sum(buckets.values()) << (v+1)) >= (1 << n)
    best = max(buckets, key=buckets.get)
    assert (n.bit_length() * buckets[best] << (v+1)) >= (1 << n)
    return {p for p in frontier if best <= len(p) < 2*best}, best, len(buckets)


def exhaustive():
    stats = Counter()
    for n in range(1, 5):
        u = words(n)
        for mask in range(1, 1 << len(u)):
            a = [x for j, x in enumerate(u) if mask >> j & 1]
            for v in range(1, n+1):
                choices, b, size = cut(a, v)
                stats["cases"] += 1
                stats["several scales"] += size > 1
                stats["non-product"] += len(a) != 1 << sum(
                    len({x[j] for x in a}) > 1 for j in range(n))
                for p in choices:
                    assert b <= len(p) < 2*b
                    if len(p) < n:
                        count = sum(x.startswith(p) for x in a)
                        assert (count << len(p)) >= (len(a) << v)
    assert stats["several scales"] > 0
    return dict(stats)


def shared(rng, sets, width, v):
    # Materialize all banks, then use the same banks for every requested set.
    banks = {}
    length = width.bit_length()
    for scale in range(length):
        b = 1 << scale
        for u in range(0, width, b):
            size = min(3*b, width-u)
            banks[b, u] = [format(rng.getrandbits(size), f"0{size}b")
                           for _ in range(4*length*length << v)]
    assert sum(len(s) for bank in banks.values() for s in bank) <= (
        3*width * length * (4*length*length << v))
    used = Counter()
    wires = 0
    for target in sets:
        s = 0
        local = target
        seen = set()
        output = [0] * width
        while s < width:
            choices, b, _ = cut(local, v)
            u = (s//b)*b
            assert (b, u) not in seen
            seen.add((b, u))
            used[b, u] += 1
            found = None
            for pattern in banks[b, u]:
                frag = pattern[s-u:]
                for stop in range(b, min(len(frag), 2*b-1)+1):
                    if frag[:stop] in choices:
                        found = frag[:stop]
                        break
                if found:
                    break
            assert found, "finite sample missed a bucket"
            # Prefix truncation through the right endpoint AND low-index >= s.
            end = s + len(found)
            for j in range(width):
                bit = int(pattern[j-u]) if u <= j < end else 0
                output[j] |= int(j >= s) & bit
            local = [x[len(found):] for x in local if x.startswith(found)]
            assert local
            s = end
        assert "".join(map(str, output)) in target
        assert (len(target) << ((len(seen)-1)*v)) <= (1 << width)
        wires += len(seen)
    return len(sets), wires, max(used.values())


def scales():
    rng = Random(287)
    outputs = []
    for w in (8, 16, 32):
        batches = [[format(i, f"0{w}b") for i in rng.sample(range(1 << w), k)]
                   for k in (1, 3, 8, 11, 32, 91) for _ in range(15)]
        for v in (1, 2, 3, 5):
            outputs.append(shared(rng, batches, w, v))
    return (sum(x for x, _, _ in outputs), sum(y for _, y, _ in outputs),
            max(z for _, _, z in outputs))


def rates():
    # Check the stated powers and circuit margins at large integral log sizes.
    for L in (1024, 2048, 4096, 8192, 16384, 32768):
        S = 1 << L
        Z = S*L
        Q = 1 << ((Z.bit_length()-1)//2 - 8)
        w = Q//4096
        ell = (L-1).bit_length()
        v = L - (w.bit_length()-1) - 8*ell
        count = (4*L*L) << v
        assert w > L and v > 0
        assert 3*w*L*count <= 12*S//(L**5)
        k = (33*Z+Q-1)//Q
        assert (3*k+2)*w*32 < Z
        assert 2*(Z//5)//v + 3*(k*Q//w) + 3*w*L*count + S//4096 < S
    return 6


if __name__ == "__main__":
    print(exhaustive())
    print("sets, pieces, maximum cross-block uses", scales())
    print("sample sizes", rates())
