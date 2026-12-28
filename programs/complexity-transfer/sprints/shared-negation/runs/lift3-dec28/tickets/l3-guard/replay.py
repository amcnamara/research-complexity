"""Physical DAG tests for the guard. Run with python3 -B replay.py."""
from itertools import product


class Circuit:
    def __init__(self):
        self.ops = []

    def add(self, op, a, b=None):
        i = len(self.ops)
        self.ops.append((op, a, b))
        return i

    def evaluate(self, x):
        values = dict(x)
        for i, (op, a, b) in enumerate(self.ops):
            if op == "N":
                values[i] = 1 - values[a]
            else:
                values[i] = (values[a] & values[b] if op == "A"
                             else values[a] | values[b])
        return values


def compile_case(k, j, lo, hi, cut):
    """One series of multiplexers. Each tested wire also feeds the next stage."""
    c = Circuit()
    gate = c.add
    fixed = j - (lo ^ hi).bit_length()
    h = j - fixed
    flags = {lo >> h: "one"}
    tests, guesses, sides = [], [], []
    nodes = 0
    for i in range(k + 1):
        if i == 0:
            p = "first"
        else:
            p = gate("O", gate("A", tests[-1], ("x", i)),
                     gate("A", guesses[-1], ("y", i)))
        if i == k:
            out = tail = p
            break
        tests.append(p)
        if not cut or i >= j:
            z = gate("N", p)
        elif i < fixed:
            z = "zero" if lo >> (j - 1 - i) & 1 else "one"
        else:
            low, high = lo >> (j-i-1), hi >> (j-i-1)
            terms = []
            nodes += len(flags)
            for u, f in flags.items():
                if 2*u < low:
                    t = "zero"
                elif 2*u+1 > high:
                    t = "one"
                else:
                    name = ("test", i, u)
                    sides.append(name)
                    t = gate("A", name, "enable")  # one paid gate per split
                terms.append(t if i == fixed else gate("A", f, t))
            z = terms[0]
            for term in terms[1:]:
                z = gate("O", z, term)
            if i+1 < j:
                flags = {v: (rail if i == fixed else gate("A", flags[v//2], rail))
                         for v in range(low, high+1)
                         for rail in [p if v % 2 else z]}
        guesses.append(z)
    if cut:
        for i in reversed(range(j)):
            p, z = tests[i], guesses[i]
            if i < fixed:
                out = gate("A" if z == "zero" else "O", p, out)
            else:
                out = gate("O", gate("A", p, z), gate("A", gate("O", p, z), out))
        extra = 3*nodes + 2*h - 2 - 2*(h >= 2) if h else 0
        assert len(sides) == hi-lo
        assert len(c.ops) == 4*k + len(sides) + extra
        assert sum(op == "N" for op, _, _ in c.ops) == k-j
    else:
        assert len(c.ops) == 4*k
    return c, tests, guesses, sides, out, tail


def physical():
    counts = dict(cases=0, runs=0, above=0, below=0, spoiled=0, false_tail=0)
    for k in range(1, 6):
        raw, a, _, _, y, _ = compile_case(k, 0, 0, 0, False)
        for j in range(k+1):
            for lo in range(1 << j):
                for hi in range(lo, 1 << j):
                    dag, p, z, sides, out, tail = compile_case(k, j, lo, hi, True)
                    counts["cases"] += 1
                    for word in product(range(2), repeat=k+1):
                        label = int("0" + "".join(map(str, word[:j])), 2)
                        sign = word[-1]
                        if (sign and label < lo) or (not sign and label > hi):
                            continue
                        for free, unused in product(range(2), repeat=2):
                            x = {"first": word[0], "zero": 0, "one": 1, "enable": 1}
                            for i in range(1, k+1):
                                x["x", i] = word[i] if word[i-1] else unused
                                x["y", i] = unused if word[i-1] else word[i]
                            for name in sides:
                                _, i, u = name
                                demanded = (lo <= label <= hi and
                                            u == label >> (j-i) and word[i] != sign)
                                x[name] = sign if demanded else free
                            original, modified = raw.evaluate(x), dag.evaluate(x)
                            assert tuple(original[v] for v in a+[y]) == word
                            assert modified[out] == sign
                            counts["runs"] += 1
                            counts["above"] += label > hi
                            counts["below"] += label < lo
                            counts["spoiled"] += any(modified[v] != word[i]
                                                     for i, v in enumerate(p))
                            counts["false_tail"] += modified[tail] != sign
    assert all(counts[t] for t in ("above", "below", "spoiled", "false_tail"))
    print(counts)


def ordered_conflict():
    # All states after a divergence may be arbitrary. At the differing bit
    # the low output must be <= the high one for every ordered replacement pair.
    def sweep(p, z, t):
        return (p & z) | ((p | z) & t)
    choices = [(0, 0), (0, 1), (1, 1)]
    for u, v in choices:
        for x, y in product(range(2), repeat=2):
            assert sweep(0, u, x) <= sweep(1, v, y)
        for b in range(2):
            for x, y in choices:
                assert sweep(b, u, x) <= sweep(b, v, y)
    assert (sweep(0, 1, 1), sweep(1, 0, 0)) == (1, 0)



def sparse():
    """Test (6) on every subset of positive labels up to three bits."""
    checks = 0
    for j in range(4):
        words = list(product(range(2), repeat=j))
        for presence in product(range(2), repeat=len(words)):
            labels = [w for w, active in zip(words, presence) if active]
            for w in words:
                for sign in range(2):
                    if sign and w not in labels:
                        continue
                    for enabled in product(range(2), repeat=len(labels)):
                        terms = dict(zip(labels, enabled))
                        if sign and not terms[w]:
                            continue
                        if not sign and any(terms[a] and a < w for a in labels):
                            continue
                        for i, bit in enumerate(w):
                            z = any(terms[a] and not a[i] for a in labels)
                            if z == bit:
                                assert bit == sign
                                break
                            for a in labels:
                                if a[i]:
                                    terms[a] &= bit
                        checks += 1
    print("sparse", checks)


if __name__ == "__main__":
    ordered_conflict()
    physical()
    sparse()
