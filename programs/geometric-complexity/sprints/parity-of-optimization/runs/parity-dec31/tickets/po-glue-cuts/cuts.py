"""Certificates at prescribed centers, plus fixed matching and invisible controls.
Only the printed comparisons and support inequalities are tested. No optimum search.
"""
from itertools import combinations, product


def rows(d):
    return [(j,) for j in range(d)] + list(combinations(range(d), 2))


def price_table():
    centers = ties = strict = raised = parity = 0
    for d in range(2, 7):
        # Bit 0 by permutation. First d entries in the normal chart are t, u.
        fields = rows(d)
        words = tuple(product((0, 1), repeat=d))
        selected = {x: [q for q in fields if all(x[j] for j in q)] for x in words}
        for e in (0, 1):
            for u in product((-1, 0, 1), repeat=d-1):
                t = 1 + sum(max(0, -z) for z in u) if e else -1-sum(max(0,z) for z in u)
                c = dict.fromkeys(fields, 0)
                c[0,] = t
                for j, z in enumerate(u, 1):
                    c[0, j], c[j,] = z, -e*z
                apex = e*t
                held = {q for q in fields if 0 in q and (e or len(q) == 2)}
                assert len(held) == d-1+e
                high = 1 + abs(t) + sum(map(abs,u))
                b = {q: c[q] if q in held else high for q in fields}
                assert all(b[q] > c[q] for q in set(fields)-held)
                assert sum(b.values()) > apex
                centers += 1
                for x in words:
                    loss = apex - sum(c[q] for q in selected[x])
                    assert loss == (e-x[0]) * (t + sum(v*z for v,z in zip(u,x[1:])))
                    assert (loss == 0) == (x[0] == e)
                    assert loss >= (x[0] != e)
                    ties += (loss == 0)
                    strict += (loss != 0)
                    # Projected increments include the apex separately.
                    assert [q for q in selected[x] if 0 not in q] == [
                        q for q in fields if 0 not in q and all(x[j] for j in q)]
                    diff = sum(b.values()) - sum(b[q] for q in selected[x])
                    assert diff >= (x != (1,)*d)
                    raised += 1
            # A binary functional killing (1,0) and (1,e_j) must vanish.
            for v in words:
                vals = []
                for z in [(0,)*(d-1)] + [tuple(int(i==j) for i in range(d-1))
                                          for j in range(d-1)]:
                    x = (1-e,) + z
                    m = -3 if z[0] else 5
                    vals.append((m*(e-x[0])*(v[0]+sum(i*j for i,j in zip(z,v[1:]))))%2)
                assert any(vals) == any(v)
                parity += 1
    print(f"{centers} centers, {ties} ties, {strict} strict losses, "
          f"{raised} raised-price checks, {parity} binary functionals")


def fixed_trace(d, i, e, padded):
    # The one-branch projection in the published matching control.
    # Add the same invisible terms to both arms when testing fan-out.
    # Entries are (value at center, projected source id). Only the literal
    # zero, strict-selection, identical-input maximum and reach rules are used.
    g = {}
    def gate(op, left, right):
        idx = len(g)+1
        g[idx] = (op, left, right)
        return idx
    def total(terms):
        z = terms[0]
        for h in terms[1:]:
            z = gate('+', z, h)
        return z
    fields = [f'z{j}' for j in range(d)]
    data = dict.fromkeys(fields, 0)
    data[fields[i]] = 2*e-1
    data['a'], data['o'] = e, 0
    u, v = total([gate('m','o',z) for z in fields]), 'a'
    if padded:
        bank = total([gate('m',gate('m','o',z),gate('+',z,z)) for z in fields])
        u, v = gate('+',u,bank), gate('+',v,bank)
    vals = {z:(s,'o' if z == fields[i] else z) for z,s in data.items()}
    active = {}
    for j,(op,h,k) in g.items():
        a, left = vals[h]
        b, right = vals[k]
        s = a+b if op=='+' else max(a,b)
        addr = j
        if op == 'm' and (a != b or left == right):
            addr = left if a >= b else right
        if op == '+' and 'o' in (left,right):
            addr = left if right == 'o' else right
        if addr == j:
            active[j] = (op,left,right)
        vals[j] = (s,addr)
    assert vals[u][0] == vals[v][0]
    live = set()
    def visit(addr):
        if addr in active and addr not in live:
            live.add(addr)
            _,p,q = active[addr]
            visit(p)
            visit(q)
    visit(vals[u][1])
    visit(vals[v][1])
    lost = set(g)-live
    assert len(g) == (6*d if padded else 2*d-1)
    assert sum(g[j][0]=='+' for j in lost) == (3 if padded else 1)
    assert sum(g[j][0]=='m' for j in lost) == (3 if padded else 1)
    assert len(live) == (6*(d-1) if padded else 2*(d-1)-1)
    # Formal heights at both wires are 0 and 1. Test the residual matching
    # cube formula against its prescribed signed option pattern, ties included.
    for y in product((-1,0,1), repeat=d-1):
        prescribed = sum(z for z in y if z > 0)
        inp = dict(zip([h for h in fields if h != fields[i]], y))
        inp.update(a=prescribed,o=0)
        for j in sorted(live):
            op,left,right = active[j]
            inp[j] = inp[left]+inp[right] if op=='+' else max(inp[left],inp[right])
        assert inp[vals[u][1]] == inp[vals[v][1]] == prescribed*(3 if padded else 1)
    return 3**(d-1)


def controls():
    graphs = inputs = 0
    for d in range(2,8):
        for i,e,padded in product(range(d),range(2),range(2)):
            inputs += fixed_trace(d,i,e,padded)
            graphs += 1
    # Same physical final comparison for every choice of signs.
    labels = set()
    for z in product((-1,1),repeat=9):
        first = sum(int(t>0) for t in z)
        assert first == sum(max(0,t) for t in z)
        labels.add(tuple(int(t>0) for t in z))
    assert len(labels) == 512
    print(f"{graphs} restricted matching traces, {inputs} residual tests, "
          f"{len(labels)} labels for one comparison")


if __name__ == '__main__':
    price_table()
    controls()
