"""Replay physical plat closures and the marked orbit counts. Run with -B."""

from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import runpy
from subprocess import check_output
from tempfile import TemporaryDirectory

from family import marked, manifold, ordinary, probes, source


PIN = "99227fa4c09bfe7ecdf8caad4b58339b8cbc9523"


def published(relative):
    here = Path(__file__).resolve().parent
    contents = check_output(["git", "show", f"{PIN}:../{relative}"], cwd=here)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / Path(relative).name
        path.write_bytes(contents)
        return runpy.run_path(str(path))


def fixed(g):
    return sum(i == j for i, j in enumerate(g))


def closed(rows, n, start, conj):
    # Try arbitrary fixed-first-meridian down tuples on literal plat crossings.
    # Do not assume the insertion lemma, the seed closure or any legal input pair.
    steps = [(i-1, i) if i > 0 else (-i, -i-1) for i in rows]
    for tail in product(range(15), repeat=n+2):
        top = (start,) + tail
        colors = [a for g in top for a in (g, g)]
        for u, o in steps:
            x, y = colors[u], colors[o]
            colors[u], colors[o] = y, conj[x][y]
        if colors[::2] == colors[1::2]:
            yield top


def run():
    if not __debug__:
        raise SystemExit("Use Python without -O")
    frame = published("framed-period/replay.py")
    linear = published("linear-diagram/linear.py")
    perm, mul, inv = frame["perm"], frame["mul"], frame["inv"]
    walk, pairs, power, read = (frame[k] for k in ("trace", "pairs", "power", "read"))
    identity = frame["ONE"]
    d, x, y, z = (perm((1, 2), (3, 4)), perm((1, 3), (2, 5)),
                  perm((1, 2), (4, 5)), perm((1, 5), (2, 4)))
    h = mul(z, y)
    assert h == perm((1, 4), (2, 5)) == mul(y, z)
    sym = list(permutations(identity))
    doubles = [g for g in sym if mul(g, g) == identity and fixed(g) == 1]
    assert len(doubles) == 15
    conj = [[doubles.index(mul(mul(b, a), b)) for b in doubles] for a in doubles]

    def relabel(g, labels):
        return tuple(mul(mul(g, a), inv(g)) for a in labels)

    def canonical(bits):
        return (d, x, y) + tuple(z if bit else y for bit in bits)

    def verify_one(top, data, out):
        geometric = pairs(*top)
        raw = walk(geometric, data["crossings"])
        hyp = walk(geometric, out["crossings"])
        assert raw and hyp and raw[:4] == hyp[:4]
        assert (hyp[4] - raw[4]) % 60 == 0
        assert raw[4] == len(top) + 7
        assert raw[3] == top[0] and mul(top[0], power(raw[3], 15)) == identity
        # Using the raw multiplier as a slope longitude is wrong for odd n.
        assert (raw[2] == identity) == ((len(top) - 3) % 2 == 1)
        return raw[4], hyp[4]

    def recover(top, words):
        n = len(top) - 3
        k = read(top, [2, 3, 2])
        marks = {tuple(p["indices"]): read(top, p["word"]) for p in words}
        bits = []
        for i in range(1, n+1):
            single = marks[i,]
            assert fixed(single) in (1, 5)
            bit = (5 - fixed(single)) // 4
            assert mul(mul(k, single), inv(k)) == power(top[0], bit)
            bits.append(bit)
        for i, j in combinations(range(1, n+1), 2):
            pair = marks[i, j]
            assert pair == mul(marks[i,], inv(marks[j,]))
            u, v = bits[i-1], bits[j-1]
            assert 4 * (u+v-2*u*v) == 5 - fixed(pair)
        return tuple(bits)

    for n in (0, 1, 2):
        data = source(n)
        seen = Counter()
        exterior = 0
        for indices in closed(data["crossings"], n, doubles.index(d), conj):
            top = tuple(doubles[i] for i in indices)
            exterior += 1
            raw = walk(pairs(*top), data["crossings"])
            assert raw
            if mul(d, power(raw[3], 15)) != identity:
                assert top == (d,) * (n+3)
                continue
            bits = recover(top, probes(n))
            seen[bits] += 1
            orbit = {relabel(g, canonical(bits)) for g in sym}
            assert len(orbit) == 120 and top in orbit
            if n:
                verify_one(top, data, manifold(n))
        assert exterior == 1 + 8 * 2**n
        assert len(seen) == 2**n and set(seen.values()) == {8}
        print(f"n={n} tested={15**(n+2)} closed={exterior} "
              f"filled={sum(seen.values())} fixed_first_per_vector=8")

    for n in (1, 2, 3, 4, 5):
        data, out = source(n), manifold(n)
        assert len(ordinary(n)) == 25*n + 10
        assert sum(a < 0 for a in ordinary(n)) == 12*n
        assert len(data["crossings"]) == 75*n + 30
        assert out == linear["replace"](data, 60)
        assert len(out["crossings"]) == 2401*n + 970
        words = marked(n)["probes"]
        assert sum(len(p["word"]) for p in words) == n*(n+1)
        for bits in product((0, 1), repeat=n):
            top = canonical(bits)
            assert recover(top, words) == bits
            wr = verify_one(top, data, out)
            if n == 3:
                # Simultaneous conjugation, including the all-zero vector.
                assert all(recover(relabel(g, top), words) == bits for g in sym)
        print(f"n={n} printed={len(out['crossings'])} vectors={2**n} writhes={wr}")


if __name__ == "__main__":
    run()
