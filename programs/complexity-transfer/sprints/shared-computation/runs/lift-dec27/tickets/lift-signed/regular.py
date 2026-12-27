"""Projection and routing checks on the isolated four-occurrence pyramid.

Uses the companion paths.py and two prior trace files pinned by digest.
Record the fixed proof calls. Do not materialize address products.
"""
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys


def check_projection():
    """Check all signs of one six-position word and all representative pins."""
    tests = 0
    for word in product((0, 1), repeat=6):
        required = tuple(a ^ b for a, b in zip(word[::2], word[1::2]))
        forced = [Counter() for _ in range(9)]
        for pin in product(range(4), repeat=3):
            fixed = [2*i + p//2 for i, p in enumerate(pin)]
            wrong = [k for k, j in enumerate(fixed) if word[j] != pin[k] % 2]
            # If two endpoint pins miss, use the first. Never let the middle
            # pin prevent an extreme pin from forcing all switches.
            columns = []
            for z in product((0, 1), repeat=3):
                row = []
                for value, coin in zip(z, pin):
                    bit = coin % 2
                    pair = [bit, value ^ bit]
                    row.extend(pair[::1 if coin < 2 else -1])
                ok = [int(a == b) for a, b in zip(word, row)]
                match = (ok[0]*ok[1], ok[2], ok[3], ok[4]*ok[5])
                if wrong:
                    fall = 0 if 0 in wrong else 3 if 2 in wrong else fixed[1]-1
                    switches = [int(i <= fall) for i in range(5)]
                else:
                    # Fall in the middle block containing the unpinned bit.
                    middle = 4-fixed[1]  # 2 for fixed index 2, 1 for index 3
                    switches = [1] + [match[0] if i <= middle else 1-match[3]
                                      for i in range(1, 4)] + [0]
                failed = [j for j in range(4) if switches[j] and
                          not switches[j+1] and match[j]]
                if wrong or z != required:
                    assert not failed
                else:
                    assert failed == [middle]
                columns.append((*row, *switches[1:-1]))
                tests += 1
            literals = {tuple(b ^ z[i] for z in product((0, 1), repeat=3))
                        for b in (0, 1) for i in range(3)}
            for i, col in enumerate(zip(*columns)):
                if len(set(col)) == 1:
                    forced[i][col[0]] += 1
                else:
                    assert col in literals
        assert all(min(c[0], c[1]) >= 16 for c in forced)
    print("six-bit word, pins, raw input tests", tests)


def check_top():
    """Compute the top coefficient both on full assignments and on monomials."""
    from paths import bit, ends

    for n in (2, 3, 4):
        size = n*(n+1)//2
        allbits = (1 << size)-1
        coeff = [(-1)**(size-z.bit_count()) if ends(n, z) else 0
                 for z in range(allbits+1)]
        values = coeff[:]
        for i in range(size):
            for z in range(allbits+1):
                if z & (1 << i):
                    values[z] += values[z ^ (1 << i)]

        def subsets(mask):
            s = mask
            while True:
                yield s
                if not s:
                    return
                s = (s-1) & mask

        answers = [(0, 1)]
        answers += [(bit(x, n-1), 0) for x in range(n)]
        answers += [(bit(x, t), bit(x, t+1) | bit(x+1, t+1))
                    for t in range(n-1) for x in range(t+1)]
        tested = 0
        for fixed in range(allbits+1):
            free = fixed ^ allbits
            t = fixed.bit_count()
            for ones in subsets(fixed):
                zeros = ones ^ fixed
                if not any(ones & u == u and zeros & v == v for u, v in answers):
                    continue
                direct = sum((-1)**(size-(ones | s).bit_count()) * values[ones | s]
                             for s in subsets(free))
                restricted = sum(coeff[free | s] for s in subsets(ones))
                assert direct == (-1)**zeros.bit_count() * restricted
                assert abs(direct) <= 2**t
                if t < n:
                    assert not direct
                tested += 1
        print("side", n, "refining cubes checked", tested)


def check_trace():
    previous = (Path(__file__).resolve().parents[7] / "guaranteed-existence/sprints/"
                "proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve")
    digests = {
        "inventory.py": "7ec4e2a14fe796d52dfdb16dd425f905bc9f80e87e0b8971d7c66f9868063b77",
        "resolution.py": "1a1dfee19fa603a90ab9535940c05488fed49baa2f8883879bbd7b5223439294",
    }
    for name, digest in digests.items():
        assert sha256((previous / name).read_bytes()).hexdigest() == digest
    sys.path.insert(0, str(previous))
    import resolution

    for n in (2, 3, 4, 8):
        # Each clause gets its earliest proof line. Equal clauses are shareable.
        rules = {}

        def record(frame, event, result):
            if event != "return" or frame.f_code.co_filename != resolution.__file__:
                return
            if frame.f_code.co_name == "given":
                rules.setdefault(result, None)
            if frame.f_code.co_name == "derive":
                f = frame.f_locals
                r, s, i = f["c"], f["d"], f["p"]
                assert r in rules and s in rules and i in r and -i in s
                assert (r - {i}) | (s - {-i}) == result
                assert abs(i) not in set(map(abs, result))
                assert not any(-u in result for u in result)
                rules.setdefault(result, (r, s))

        old = sys.getprofile()
        try:
            sys.setprofile(record)
            resolution.interval_trace(n)
        finally:
            sys.setprofile(old)
        stack = [frozenset()]
        seen = set()
        uses = Counter()
        sizes = Counter()
        while stack:
            row = stack.pop()
            if row in seen:
                continue
            seen.add(row)
            children = rules[row]
            sizes[children is None, len(row)] += 1
            if children:
                uses.update(children)
                stack.extend(children)
            else:
                assert len(row) == 3
        h, u, j = n*(n+1), n+1, n*(n-1)//2
        leaves = 8*u + 48*j
        total = 23*leaves - 2*h + 2*u + 42*j + 3
        assert len(seen) <= 2*total + 1 and max(uses.values()) >= 2
        for m in (2, 4, 6, 256):
            states = sum(count*m**width*(1 if axiom else 2*m-1)
                         for (axiom, width), count in sizes.items())
            assert states <= (total+1)*m**3 + total*(2*m-1)*m**6
            if m == 4:
                print("used lines", len(seen), "largest fan-in to shared line",
                      max(uses.values()), "m=4 allocated states", states)


if __name__ == "__main__":
    check_projection()
    check_top()
    check_trace()
