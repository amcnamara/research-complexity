"""Small exact tests of the selected-transcript and common-child arguments."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import log2
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "bit-fixed-depth"))
from audit import Net, toggle


def guesses(n, mode):
    if mode == "none":
        return [()]
    if mode == "first":
        return [(0,)*j+(1,) for j in range(n)] + [(0,)*n]
    assert mode == "full"
    return list(product((0, 1), repeat=n))


class Check(Net):
    """One fixed topology testing equality and a control-selected prefix."""
    def __init__(self, n):
        super().__init__(n)
        aux = range(3*n+1, 5*n+1)
        self.level.update((i, 0) for i in aux)
        # Two control bits per position specify a forbidden zero or one.
        conditions = []
        for j in range(n):
            a, b = 3*n+2*j+1, 3*n+2*j+2
            conditions.extend((self.gate(1, -a, j+1), self.gate(1, -b, -(j+1))))
        for i in range(n):
            term = [self.gate(0, 1+(i+r) % n, 1+2*n+r) for r in range(n)]
            u, v = self.gate(1, *term), n+1+i
            conditions.extend((self.gate(1, u, -v), self.gate(1, -u, v)))
        self.root = self.gate(0, *conditions)

    @lru_cache(None)
    def inputs(self, x, y, r, guess):
        controls = tuple(int(r == i) for i in range(self.n))
        flags = tuple(int(i < len(guess) and guess[i] == v)
                      for i in range(self.n) for v in (1, 0))
        vals = [0, *x, *y, *controls, *flags]
        records = {}
        for k, (ctrl, src) in self.gates.items():
            assert len(vals) == k
            idx = next((j for j, a in enumerate(src, 1)
                        if vals[abs(a)] ^ int(a < 0) == ctrl), 0)
            records[k] = idx
            vals.append(ctrl if idx else 1-ctrl)
        return vals, records

    def matched(self, x, r, guess):
        return self.inputs(x, x[r:]+x[:r], r, guess)

    def verify(self, words, r, menu):
        for x in words:
            for y in words:
                actual = [g for g in menu if self.inputs(x, y, r, g)[0][self.root]]
                assert actual == ([g for g in menu if x[:len(g)] == g]
                                  if y == x[r:]+x[:r] else [])
                assert len(actual) <= 1
        self.inputs.cache_clear()


def code_length(count, total):
    return ((total+count-1)//count - 1).bit_length()


def restricted_depths(n, table):
    """Minimax query depths of one fixed Boolean table on every subcube."""
    @lru_cache(None)
    def depth(fixed):
        live = [j for j, a in enumerate(fixed) if a is None]
        if not live:
            return 0, table[fixed]
        best = n
        for j in live:
            a, b = [depth(fixed[:j]+(v,)+fixed[j+1:]) for v in (0, 1)]
            if a[1] is not None and a[1] == b[1]:
                return 0, a[1]
            best = min(best, 1+max(a[0], b[0]))
        return best, None
    return depth


def charge(net, words, r, gates, selected):
    # One predicate per observed (guess, joint record) at this level.
    n = net.n
    def record(x, guess):
        indices = net.matched(x, r, guess)[1]
        return tuple(indices[k] for k in gates)
    labels = {x: (g, record(x, g)) for x, g in selected.items()}
    counts = Counter(labels.values())
    lengths = {a: code_length(f, len(words)) for a, f in counts.items()}
    cap = max(lengths.values())
    assert sum(1 << (cap-k) for k in lengths.values()) <= 1 << cap
    # For these finite tables p=1/4. Count each sample with integer weight.
    per_point = 4**n
    weights = [(mask, 3**(n-sum(mask))) for mask in words]
    retained = chosen_depth = chg = 0
    for key in counts:
        g, t = key
        table = {x: int(record(x, g) == t) for x in words}
        dt = restricted_depths(n, table)
        moment = 0
        for x in words:
            changes = [i for i in range(n) if table[toggle(x, i)] != table[x]]
            if labels[x] == key:
                assert table[x]
                chg += len(changes)
            for mask, mult in weights:
                subcube = tuple(None if b else v for b, v in zip(mask, x))
                d = dt(subcube)[0]
                moment += (1 << d)*mult
                if labels[x] == key:
                    alive = sum(mask[i] for i in changes)
                    assert alive <= d
                    retained += alive*mult
                    chosen_depth += d*mult
        assert moment <= 3*len(words)*per_point
    assert retained*4 == chg*per_point
    assert chosen_depth <= (sum(lengths[a] for a in labels.values())+3*len(words))*per_point
    entropy = sum(f*log2(len(words)/f) for f in counts.values()) / len(words)
    assert chosen_depth/(len(words)*per_point) <= entropy+log2(3)+1e-10
    return len(counts), chg


def check(mode, n=4):
    net = Check(n)
    words = list(product((0, 1), repeat=n))
    menu = guesses(n, mode)
    selected = {x: next(g for g in menu if x[:len(g)] == g) for x in words}
    changed = pairs = predicates = quiet_values = union = 0
    for r in range(n):
        net.verify(words, r, menu)
        for cap in (1, 2, n, n+1):
            extra = list(net.gates[net.root][1]) if cap > n else []
            marks = sorted(net.cuts([net.root]+extra, cap))
            paths = net.paths(marks)
            for level in sorted({net.level[g] for g in marks}):
                block = [g for g in marks if net.level[g] == level]
                count, directions = charge(net, words, r, block, selected)
                predicates += count
                union += directions
            for x, g in selected.items():
                a, ka = net.matched(x, r, g)
                y = x[r:]+x[:r]
                for i in range(n):
                    j = (i+r) % n
                    b, _ = net.inputs(toggle(x, j), y, r, g)
                    c, kc = net.matched(toggle(x, j), r, g)
                    assert a[net.root] and not b[net.root]
                    if any(ka[h] != kc[h] for h in marks):
                        changed += 1
                        quiet_values += all(a[h] == c[h] for h in marks)
                        continue
                    h = next(h for h in marks if a[h] != b[h])
                    src = net.gates[h][1]
                    v = abs(src[ka[h]-1]) if ka[h] else next(
                        abs(u) for u in src if a[abs(u)] != b[abs(u)])
                    assert v not in marks and a[v] == c[v] != b[v]
                    assert any(a[t] != b[t] for t in paths[v])
                    assert any(b[t] != c[t] for t in paths[v])
                    pairs += 1
            net.inputs.cache_clear()
    assert changed+pairs == n*n*(1 << n)*4
    assert changed <= union
    if mode == "full":
        assert changed and not pairs
    else:
        assert pairs and quiet_values
    print(mode, "predicates", predicates, "marked", changed, "common child", pairs,
          "unchanged marked values", quiet_values, "level sum", union)


if __name__ == "__main__":
    for mode in ("none", "first", "full"):
        check(mode)
