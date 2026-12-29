"""Count information and one-use full witnesses, separate from the triple pairs."""
from itertools import product
from random import Random

from blocks import make
from triples import answers, edges, literal, val


def hidden_word(word):
    n = len(word)
    names = ["blue", "mark"] + [f"b{i}" for i in range(n)]
    names += [f"{a}{j}" for a in "rtd" for j in range(2*n)]
    ix = {v: i for i, v in enumerate(names)}
    s = [(None, 0)]*len(names)
    p = s.copy()
    s[ix["mark"]] = None, 1
    for i, bit in enumerate(word):
        s[ix[f"b{i}"]] = None, bit
        step = (i+1) % n
        for a in range(2):
            j = 2*i+a
            s[ix[f"t{j}"]] = ix[f"r{j}"], 0
            read = f"t{2*step+word[step]}" if bit == a else f"d{j}"
            p[ix[f"r{j}"]] = ix[read], 0
    reads = [i for i, _ in s+p if i is not None]
    assert len(set(reads)) == len(reads) == 4*n and len(s) == 7*n+2
    e = edges(s, p, n == 1)
    ans = answers(e)
    assert len(ans) == 3 and val(s, 0) in ans and all(v % 2 == 0 for v in ans)
    return ans


def marked(z, broken):
    names, s, p, *_ = z.records(False)
    s["colour"] = ("v0",)
    p["colour"] = "v1"
    a, b, ix, uses = literal(["colour"] + names, s, p)
    assert ix["colour"] == 0 and uses[ix["v0"]] == uses[ix["v1"]] == 2
    e = edges(a, b, False)
    ans = answers(e)
    u = val(a, 0)
    assert u in e and u & 1 and val(a, u) & 1
    assert len(ans) == (1 if broken else 3)
    assert {v & 1 for v in ans} == {int(broken)}
    return a, b


if __name__ == "__main__":
    for width in range(1, 6):
        seen = set()
        for w in product(range(2), repeat=width):
            a = hidden_word(w)
            assert not (seen & a)
            seen.update(a)
        print(width, "words", 2**width, "distinct endpoints", len(seen))
    rand = Random(2912)
    changed = 0
    for n in (2, 3):
        for _ in range(100):
            x = make(n, 4, 2*n, 3*n, rand, False)
            s, p = marked(x, False)
            for i, j in product(range(n), sorted(set(range(2*n))-set(x.gamma))):
                t, q = marked(x.switch(i, j), True)
                assert t == s and sum(a != b for a, b in zip(p, q)) == 2
                changed += 1
    print("one versus three", changed, "switches")
