"""Exact small versions of balanced-projection.md, using only the standard library.
The counter and mark scheme follow l2-prior-panels/literal.py at 50a8b16a1.
Each data tape is read at blank except while retrieving one stored bit.
"""
from itertools import combinations


def table(k, address, period=256):
    assert k > 0 and 0 <= address < 1 << (k*k)
    ids, rows = {"start": 0}, []
    zero = (0,)*k

    def add(src, dest, a, out=None, step=(0, 0, 0),
            bank=zero, put=zero, move=zero):
        assert len(bank) == len(put) == len(move) == k
        if out is None:
            out = a
        for state in (src, dest):
            if state not in ("yes", "no"):
                ids.setdefault(state, len(ids))
        triples = [(r, w, m+1) for r, w, m in zip(a+bank, out+put, step+move)]
        rows.append((src, dest, triples))

    for letter in (1, 2):
        add("start", ("fill", k-1), (letter, 0, 0), (letter, 3, 2),
            (0, 0, 1), put=(3,)+zero[1:], move=(1,)*k)
        for j in reversed(range(k)):
            v = tuple(1+((address >> (k*j+h)) & 1) for h in range(k))
            add(("fill", j), ("fill", j-1) if j else "read",
                (letter, 3, 0), put=v, move=(1,)*k)
        add("read", "read", (letter, 3, 0), (letter, 4, 0), (1, 0, 0))
        add("read", "carry", (letter, 4, 0), (letter, 3, 0), (1, 1, 0))
    for letter in (0, 1, 2):
        add("carry", "carry", (letter, 2, 0), (letter, 1, 0), (0, 1, 0))
        for y in (0, 1):
            add("carry", "rewind", (letter, y, 0), (letter, 2, 0), (0, -1, 0))
        for y in (1, 2):
            add("rewind", "rewind", (letter, y, 0), step=(0, -1, 0))
        for y in (3, 4):
            add("rewind", "read", (letter, y, 0))
    for y in (3, 4):
        add("read", 0, (0, y, 0), step=(0, 1, 0))
    for i in range(period):
        for y in (1, 2):
            tick = int(i+1 == period)
            add(i, (i+1) % period, (0, y, 0), (0, y, tick), (0, 1, tick))
    add(0, "back", (0, 0, 0), step=(0, -1, -1))
    for y in (1, 2):
        add("back", "back", (0, y, 1), step=(0, -1, 0))
    for p in (0, 1):
        mismatch, match = ("yes", "no") if p == 0 else ("no", "yes")
        add("back", ("seek", p, 0), (0, 3+p, 1), step=(0, 1, 0))
        for y in (1, 2):
            for j in range(k):
                one = tuple(int(i == j) for i in range(k))
                take = ("take", p, j)
                add(("seek", p, j), take, (0, y, 1), move=tuple(-v for v in one))
                for bit in (1, 2):
                    dest = ("seek", p, (j+1) % k) if y == bit else mismatch
                    add(take, dest, (0, y, 1), step=(0, 1, -1),
                        bank=tuple(bit*v for v in one))
                if j == 0:
                    add(take, ("zeros", p), (0, y, 1), bank=(3,)+zero[1:])
            add(("zeros", p), ("zeros", p) if y == 1 else mismatch,
                (0, y, 1), step=(0, 1, -1))
            add(("zeros", p), match, (0, y, 2))
    ids["no"] = len(ids)
    ids["yes"] = len(ids)
    fields = [len(ids), k+3, 5, len(rows)]
    for a, b, ts in rows:
        fields.extend((ids[a], ids[b]))
        for t in ts:
            fields.extend(t)
    return fields, ids["read"]


def encode(fields, target=None):
    width = sum(fields) + len(fields)
    fields = fields.copy()
    if target is not None:
        assert target >= width
        fields[2] += target-width
    return ''.join('1'*x+'0' for x in fields)


def parse(bits):
    assert set(bits) <= {'0','1'} and bits.endswith('0')
    fields = iter(map(len, bits[:-1].split('0')))
    s, t, a, n = [next(fields) for _ in range(4)]
    assert a >= 5 and s and t >= 4
    rules = {}
    for _ in range(n):
        state, dest = next(fields), next(fields)
        triples = [tuple(next(fields) for _ in range(3)) for _ in range(t)]
        read, write, move = zip(*triples)
        assert state < s-1 and dest < s and max(read+write) < a and max(move) < 3
        assert (state, read) not in rules
        rules[state, read] = dest, write, tuple(j-1 for j in move)
    assert next(fields, None) is None
    return s-1, t, rules


def run(machine, r, pattern, skip_to=None):
    yes, tapes, rules = machine
    data = [dict() for _ in range(tapes)]
    heads = [0]*tapes
    data[0] = {j:1+((j+pattern)&1) for j in range(1 if skip_to else r)}
    state = steps = 0
    while state != yes:
        if state == skip_to:
            # Keep the actual data bank. Inject the post-count configuration.
            data[0].clear()
            data[1] = {j:1+int(bit)+2*(j == 0)
                       for j,bit in enumerate(reversed(bin(r)[2:]))}
            heads[0] = r
            skip_to = None
        read = tuple(t.get(h,0) for t,h in zip(data, heads))
        row = rules.get((state,read))
        if row is None:
            assert state == yes-1  # the rejecting dead state is created last
            return False
        state, write, move = row
        for j in range(tapes):
            data[j][heads[j]] = write[j]
            heads[j] += move[j]
            assert heads[j] >= 0
        steps += 1
        assert steps <= 5*r + 6*r.bit_length()+tapes+8
    return True


def source_checks():
    full = tails = 0
    for k, b in ((1, 3), (2, 5)):
        for a in range(1 << (k*k)):
            fields, _ = table(k,a,1)
            parsed = parse(encode(fields))
            for r in range(1 << b, 2 << b):
                for p in (0,1):
                    assert run(parsed,r,p) == ((r%2 == 0) ^ ((r//2)%(1 << b) == a))
                    full += 1
    for k, b in ((1,3),(2,5),(3,11),(5,26)):
        for a in (0,1,(1 << (k*k))-1):
            fields, read = table(k,a)
            parsed = parse(encode(fields))
            for j in {0, a, a^1, a+(1 << (k*k)), (1 << b)-1}:
                for p in (0,1):
                    r = (1 << (256*b)) + 2*j+p
                    assert run(parsed,r,p,read) == ((p == 0) ^ (a == j))
                    tails += 1
    k, b = 16, 1 << 20
    for a in (0,(1 << (k*k))-1):
        fields, _ = table(k,a)
        assert parse(encode(fields,b)) == parse(encode(fields))
        print("states/tapes/rows/width/padded", *fields[:2], fields[3],
              len(encode(fields)), b)
    print(full, "whole reduced scans,", tails, "after count")


def panel_checks():
    tests = swaps = adversaries = 0
    for b in range(1,7):
        q = 1 << b
        base = tuple(i%2 == 0 for i in range(2*q))
        for bit in range(b):
            def rot(i,h):
                # Remove the selected bit from the pair index, rotate, reinsert.
                a,p = divmod(i,2)
                m = (1 << bit)-1
                x = ((a >> (bit+1)) << bit) | (a & m)
                y = (x+h) % (q//2)
                return 2*((a & (1 << bit)) | ((y >> bit) << (bit+1)) | (y & m))+p

            for h in range(q//2):
                assert sorted(rot(i,h) for i in range(2*q)) == list(range(2*q))
                swaps += 1
            for a in range(q):
                x = tuple(v ^ (i//2 == a) for i,v in enumerate(base))
                assert sum(x) == q and sum(u != v for u,v in zip(x,base)) == 2
                for d in sorted({1, q//2, q//4+1}):
                    y = tuple((all if i%2 == 0 else any)(x[rot(i,h)] for h in range(d))
                              for i in range(2*q))
                    diff = {i for i in range(2*q) if y[i] != base[i]}
                    assert len(diff) == 2*d and sum(y) == q
                    assert all(((i//2) ^ a) & (1 << bit) == 0 for i in diff)
                    tests += 1
                    if b <= 3:
                        for t in range(2*d):
                            for corrupt in combinations(range(2*q),t):
                                z = diff.symmetric_difference(corrupt)
                                assert sum(1 if ((i//2) ^ a) & (1<<bit) == 0 else -1
                                           for i in z) > 0
                                adversaries += 1
    print(swaps,"permutations,",tests,"panels,",adversaries,"bounded edits")
    for b in (37,38,64,512,1<<18):
        q = 1 << b
        assert (q >> 36) * (1 << 36) == q < ((q >> 36)+1) * (1 << 36)
    for n in range(1,9):
        for a in range(2**n+1):
            for h in (1, n, n**2, n**4):
                m = (h*(2**n-a)+2**n-1)//2**n
                fill = m*2**n//h
                assert 2**n*h <= (a+fill)*h < 2**n*(h+1)
    print("Five boundary cases and complementary filler checks passed")


if __name__ == "__main__":
    source_checks()
    panel_checks()
