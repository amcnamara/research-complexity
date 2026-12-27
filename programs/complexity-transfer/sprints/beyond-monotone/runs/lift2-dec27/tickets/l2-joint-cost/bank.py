"""Physical-gate replay. Integers index actual wires, even for equal truth tables."""

import random


class Bank:
    def __init__(self, n):
        self.n = n
        self.inputs = list(range(2, n + 2))
        self.ops = []

    def gate(self, name, a, b=None):
        i = self.n + 2 + len(self.ops)
        assert 0 <= a < i and (b is None if name == "~" else 0 <= b < i)
        self.ops.append((name, a, b))
        return i

    def meet(self, *args):
        return self.fold("&", 1, args)

    def join(self, *args):
        return self.fold("|", 0, args)

    def fold(self, op, empty, args):
        if not args:
            return empty
        a = args[0]
        for b in args[1:]:
            a = self.gate(op, a, b)
        return a

    def thresholds(self, bits):
        table = [1]
        for bit in bits:
            old = table + [0]
            table = [1] + [self.join(old[i], self.meet(bit, old[i - 1]))
                           for i in range(1, len(old))]
        return lambda t: 1 if t <= 0 else table[t] if t < len(table) else 0

    def evaluate(self):
        count = 1 << self.n
        full = (1 << count) - 1
        data = [0, full]
        for i in range(self.n):
            data.append(sum(((w >> i) & 1) << w for w in range(count)))
        for name, a, b in self.ops:
            if name == "&":
                data.append(data[a] & data[b])
            elif name == "|":
                data.append(data[a] | data[b])
            else:
                assert name == "~"
                data.append(full ^ data[a])
        return data


def open_circuit(old, out):
    k = sum(name == "~" for name, _, _ in old.ops)
    m = 1 << k
    new = Bank(old.n)
    decisions, producers = [], []
    for leaf in range(m):
        mapping = [0, 1] + new.inputs
        p = []
        for name, a, b in old.ops:
            if name == "~":
                bit = (leaf >> (k - len(p) - 1)) & 1
                p.append(mapping[a])
                mapping.append(1 - bit)
            else:
                mapping.append(new.gate(name, mapping[a], mapping[b]))
        decisions.append(mapping[out])
        producers.append(p)
    cuts = {0: 1, m: 0}

    def split(lo, hi, level):
        if hi - lo == 1:
            return
        mid = (lo + hi) // 2
        cuts[mid] = new.join(cuts[hi], new.meet(cuts[lo], producers[lo][level]))
        split(lo, mid, level + 1)
        split(mid, hi, level + 1)

    split(0, m, 0)
    assert len(new.ops) == m * (len(old.ops) - k) + 2 * (m - 1)
    return new, cuts, decisions


def select(bank, cuts, decisions):
    m = len(decisions)
    if m == 1:
        return decisions[0]
    start = len(bank.ops)
    layer, terms = [(0, m, 1)], []
    while layer:
        parents = []
        for lo, hi, flag in layer:
            if hi - lo == 1:
                terms.append(bank.meet(flag, decisions[lo]))
            else:
                mid = (lo + hi) // 2
                parents.append((lo, mid, hi, flag, bank.meet(flag, cuts[mid])))
        if not parents:
            break
        left = bank.gate("~", bank.join(*(p[4] for p in parents)))
        layer = []
        for lo, mid, hi, flag, right in parents:
            layer.extend([(lo, mid, bank.meet(flag, left)), (mid, hi, right)])
    answer = bank.join(*terms)
    assert len(bank.ops) - start == 5 * m - 4 <= 6 * (m - 1)
    assert sum(g[0] == "~" for g in bank.ops[start:]) == (m - 1).bit_length()
    return answer


def exercise():
    rng = random.Random(27122026)
    count = 0
    for k in range(6):
        for trial in range(100):
            n = 6
            old = Bank(n)
            available = [0, 1] + old.inputs
            schedule = ["~"] * k + [rng.choice("&|") for _ in range(17)]
            rng.shuffle(schedule)
            for op in schedule:
                a = available[-1] if trial % 2 else rng.choice(available)
                available.append(old.gate(op, a, None if op == "~" else rng.choice(available)))
            out = available[-1]
            actual = old.evaluate()
            new, cuts, decisions = open_circuit(old, out)
            assert all(name != "~" for name, _, _ in new.ops)
            result = select(new, cuts, decisions)
            data = new.evaluate()
            assert data[result] == actual[out]
            for w in range(1 << n):
                rank = 0
                for name, a, _ in old.ops:
                    if name == "~":
                        rank = 2 * rank + ((actual[a] >> w) & 1)
                assert all(((data[b] >> w) & 1) == (rank >= i) for i, b in cuts.items())
                assert ((data[decisions[rank]] ^ actual[out]) >> w) & 1 == 0
                count += 1
    print("arbitrary circuit-word checks", count)
    count = 0
    for m in range(1, 71):
        bank = Bank(7)
        total = bank.thresholds(bank.inputs)
        splits = sorted(rng.randrange(9) for _ in range(m - 1))
        cuts = {i: total(t) for i, t in enumerate(splits, 1)}
        ds = [rng.choice([0, 1] + bank.inputs) for _ in range(m)]
        out = select(bank, cuts, ds)
        data = bank.evaluate()
        for w in range(128):
            rank = sum(w.bit_count() >= t for t in splits)
            assert ((data[out] ^ data[ds[rank]]) >> w) & 1 == 0
            count += 1
    print("arbitrary leaf-count word checks", count)


if __name__ == "__main__":
    exercise()
