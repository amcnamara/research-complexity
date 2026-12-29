"""Cut an arbitrary signed DAG and fuse the two regional answers."""
from itertools import product
from random import Random

rng = Random(8412)


def design(n, k):
    ops, layers = [], [0]*n
    count = [0]*(k+1)
    for j in range(k+1):
        for _ in range(rng.randrange(0, 9)):
            a, b = (rng.randrange(len(layers)) for _ in range(2))
            ops.append((rng.choice("AO"), a, b))
            layers.append(max(layers[a], layers[b]))
            count[layers[-1]] += 1
        if j < k:
            a = rng.choice([len(layers)-1, rng.randrange(len(layers))])
            ops.append(("N", a, a))
            layers.append(j+1)
    return ops, layers, count


def run(x, dag, word=None, cache=None):
    ops, layers, _ = dag
    tape, bits = list(x), []
    for op, a, b in ops:
        if op == "N":
            bits.append(tape[a])
            z = 1 - (tape[a] if word is None else word[len(bits)-1])
        else:
            j = layers[len(tape)]
            key = (len(tape), word[:j]) if word is not None else None
            value = (tape[a] & tape[b]) if op == "A" else (tape[a] | tape[b])
            z = value if cache is None else cache.setdefault(key, value)
            assert z == value
        tape.append(z)
    return tuple(bits), tape[-1]


def fold(bits, proposal, answer):
    z = answer
    for b, a in reversed(list(zip(bits, proposal))):
        z = (b & (1-a)) | ((b | (1-a)) & z)
    return z


def table(x, dag, k):
    word, g = run(x, dag)
    val = sum(b << i for i, b in enumerate(reversed(word)))
    cache = {}
    for prop in product((0, 1), repeat=k):
        bits, answer = run(x, dag, prop, cache)
        assert fold(bits, prop, 1) == (word >= prop)
        assert fold(bits, prop, answer) == ((word, g) >= (prop, 1))
    assert len(cache) == sum((1 << i)*a for i, a in enumerate(dag[2]))
    return val, g


def main():
    checks = probes = edges = signs = 0
    for s, l, h, g in product((0, 1), repeat=4):
        if l <= s <= h and ((l, h) != (0, 1) or g == s):
            assert (l | (h & g)) == s
            signs += 1
    for k in range(7):
        n = 6
        for _ in range(24):
            dag = design(n, k)
            # At rank r, each test is an increasing function of x.
            # No consistency between functions in different bins is needed.
            w = rng.choice((1, 2, 3))
            m = n//w + 1
            tests = [[rng.randrange(n) for _ in range(2)] for _ in range(m)]
            out = {}
            for x in product((0, 1), repeat=n):
                t, g = table(x, dag, k)
                r = sum(x)//w
                a, b = tests[r]
                l, h = x[a], x[b]
                z = max(2*t + 2*r+l, min(2*t + 2*r+h, 2*t+g+2*r))
                assert z == 2*(t+r) + (l | (h & g))
                assert z < 2*((1 << k)+m-1)
                out[x] = z
                checks += 1
                probes += 2 << k
            for x, z in out.items():
                for i in range(n):
                    if not x[i]:
                        assert z <= out[x[:i]+(1,)+x[i+1:]]
                        edges += 1
    print("legal splices", signs, "words", checks, "cuts", probes, "edges", edges)


if __name__ == "__main__":
    main()
