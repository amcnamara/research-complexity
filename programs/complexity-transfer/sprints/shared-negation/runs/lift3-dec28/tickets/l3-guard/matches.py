"""Check two nested sweeps on one physical circuit, with the hit as an input."""
from collections import Counter
from itertools import product

from replay import Circuit, compile_case


def merged(k, j, lo, hi, c):
    dag, p, z, sides, _, tail = compile_case(k, j, lo, hi, True)
    target = Circuit()
    wires = {}
    for i, (op, a, b) in enumerate(dag.ops[:tail+1]):
        if op == "N":
            r = z.index(i)
            assert r >= j
            wires[i] = "zero" if (c >> (k-1-r)) & 1 else "one"
        else:
            wires[i] = target.add(op, wires.get(a, a), wires.get(b, b))
    g = [wires.get(a, a) for a in p]
    y = wires[tail]
    for i in reversed(range(k)):
        y = target.add("A" if c >> (k-1-i) & 1 else "O", g[i], y)
    inside = y
    wires[tail] = y  # use the comparison as the old sweep's tail
    for i in range(tail+1, len(dag.ops)):
        op, a, b = dag.ops[i]
        wires[i] = target.add(op, wires.get(a, a), wires.get(b, b))
    out = target.add("O", wires[len(dag.ops)-1], "hit")
    assert all(op != "N" for op, _, _ in target.ops)
    assert len(target.ops) == len(dag.ops)+j+1
    return target, g, [wires.get(a, a) for a in z[:j]], sides, inside, out


def main():
    totals = Counter()
    for k in range(1, 5):
        for j in range(k+1):
            for lo in range(1 << j):
                for hi, c in product(range(lo, 1 << j), range(1 << k)):
                    dag, g, z, sides, inner, out = merged(k, j, lo, hi, c)
                    totals["circuits"] += 1
                    for w in product(range(2), repeat=k+1):
                        p = sum(b << (k-1-i) for i, b in enumerate(w[:-1]))
                        u = p >> (k-j)
                        if u > hi:
                            continue
                        sign = w[-1]
                        for free, off in product(range(2), repeat=2):
                            x = {"first": w[0], "zero": 0, "one": 1, "enable": 1, "hit": 0}
                            for i in range(1, k+1):
                                x["x", i] = w[i] if w[i-1] else off
                                x["y", i] = off if w[i-1] else w[i]
                            for name in sides:
                                _, i, r = name
                                demand = lo <= u and r == u >> (j-i) and w[i] != sign
                                x[name] = sign if demand else free
                            vals = dag.evaluate(x)
                            matches = all(vals[a] != vals[b] for a, b in zip(g, z))
                            if u < lo and sign:
                                x["hit"] = 1
                                assert dag.evaluate(x)[out] == 1
                                totals["low_hit"] += 1
                                continue
                            if u < lo:
                                assert not matches
                                totals["low_negative"] += 1
                            if matches:
                                assert u >= lo
                                assert vals[inner] == (p > c or (p == c and sign))
                                totals["different_prefix"] += u != c >> (k-j)
                            else:
                                totals["overwritten"] += vals[inner] != sign
                            should = (p >= c if sign else p <= c)
                            if not matches or should:
                                assert vals[out] == sign
                                totals["required"] += 1
                            elif sign:
                                x["hit"] = 1
                                assert dag.evaluate(x)[out] == 1
                                totals["matched_hit"] += 1
    assert all(totals[key] for key in ("different_prefix", "overwritten", "matched_hit"))
    print(dict(totals))


if __name__ == "__main__":
    main()
