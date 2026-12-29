"""Toy replays of the one-extra-NOT search in interval.md, including faults."""
from itertools import product
from functools import cache
from random import Random


class Code:
    def __init__(self, t, lo, hi):
        N = 1 << t
        assert 0 <= lo <= hi < N
        self.t, self.h, self.n = t, t+1, N
        self.lo, self.hi = lo, hi
        self.d = (16*t-1).bit_length()
        self.span = 3*N//2
        self.Q = self.span-self.A(hi)+self.A(lo)
        assert self.Q >= 7*N//16
        self.a, self.b, self.W, self.m = [], [], [self.span], []
        for j in range(t+1):
            a = min(t, j+self.d)
            self.a.append(a)
            self.b.append(max(0, j-self.d-1))
            error = (2 << (t-a))-1 if a < t else 0
            width = self.W[-1]//2+error
            step = self.W[-1]-width
            assert step > 0
            self.W.append(width)
            self.m.append(step)
            assert (width << (j+1)) < 2*N
        assert self.W[-1] == 0
        self.b.append(t)

    def clamp(self, x):
        return min(max(x, self.lo), self.hi)

    def A(self, x):
        return x+sum(((1 << h) >> self.d)*(x >> h) for h in range(self.t))

    def value(self, x, q, a):
        rem = self.t-a
        rounded = (self.clamp(x) >> rem) << rem
        return max(0, self.A(rounded)-self.A(self.lo)) + q

    def history(self, p, q, depth):
        y = self.value(p, q, self.t)
        L = word = 0
        for j in range(depth):
            bit = self.value(p, q, self.a[j]) >= L+self.m[j]
            L += bit*self.m[j]
            word = 2*word+bit
            assert L <= y <= L+self.W[j+1]
        return word


def fold(digits, supplies, answer):
    for b, s in reversed(list(zip(digits, supplies))):
        answer = (b & s) | ((b | s) & answer)
    return answer


def extend(flags, b, s):
    return {2*f+v for f in flags for v, ok in enumerate((s, b)) if ok}


def test_raw(i, x, shared, sup):
    # Long and adjacent dependencies, both using the preceding supplies.
    return x[i] | (shared & (sup[i-1] if i else 0)) | (shared & sum(sup[:1]))


def clampbit(code, i, raw, sup, flags):
    # i is zero based, flags describe virtual prefixes of length i.
    s = 1 << (code.t-1-i)
    guard = fold(raw[:i], sup[:i], raw[i])
    pivots = [(2*f+1)*s-1 for f in flags]
    return int(any(v < code.lo or (v < code.hi and guard) for v in pivots))


def ladder(t, lo, hi, x, shared, out, q, edits, *, segments=None):
    code = Code(t, lo, hi) if segments is None else segments
    old, p = [], 0
    for i in range(t):
        d = test_raw(i, x, shared, old)
        old.append(1-d)
        p = 2*p+d
    bit = out | (shared & old[-1])
    required = 0 if p < lo else 1 if p > hi else bit
    goal = code.history(p, q, code.h)
    z = code.clamp(p)
    @cache
    def G(v, j):
        return code.history(v, q, j)
    # Actual active flags, raw and clamped permanent producers, and supplies.
    paths = {0}
    raw, virt, sup, prefix = [], [], [], {0}
    wrong = None
    for j in range(code.h+1):
        while len(raw) < code.b[j]:
            i = len(raw)
            step = 1 << (t-i-1)
            raw.append(test_raw(i, x, shared, sup))
            c = clampbit(code, i, raw, sup, prefix)
            # G here takes a virtual argument. Extend past the clipped
            # endpoints by the two constant answers.
            ss = int(any(v >= hi or (v >= lo and G(v, j) >= branch)
                         for f in prefix for branch in paths
                         for v in [(2*f+1)*step-1]))
            virt.append(c)
            sup.append(ss)
            prefix = extend(prefix, c, ss)
            if wrong is None:
                assert c == (z >> (t-i-1) & 1) == 1-ss
            if wrong != 0:
                assert z >> (t-i-1) in prefix
        if j == code.h:
            break
        # A fresh pass reuses these permanent wires. No state is copied back.
        tent_raw, tent_c, tent_s = list(raw), list(virt), []
        live = {0}
        a = code.a[j]
        for i in range(a):
            step = 1 << (t-i-1)
            if i >= code.b[j]:
                # Through the settled portion use the actual permanent values.
                u = sup + tent_s[code.b[j]:]
                tent_raw.append(test_raw(i, x, shared, u))
                tent_c.append(clampbit(code, i, tent_raw, u, live))
            ss = int(any(G((2*f+1)*step-1, j+1) >= 2*branch+1
                         for f in live for branch in paths))
            tent_s.append(ss)
            live = extend(live, tent_c[i], ss)
        accept = int(any(G(f << (t-a), j+1) >= 2*branch+1
                         for f in live for branch in paths))
        b = fold(tent_c, tent_s, accept)
        if wrong is None:
            assert b == (goal >> (code.h-1-j) & 1)
        else:
            assert b == wrong
        s = edits[j] if edits[j] >= 0 else 1-b
        if wrong is None and s == b:
            wrong = b
        paths = extend(paths, b, s)
    if segments is not None:
        answer = code.finish(raw, virt, sup, paths, G, x, shared, out)
        desired = code.pivot_answer(z, required)
        assert answer == (desired if wrong is None else wrong)
        return goal, wrong, answer
    correct_on_match = fold(raw, sup, out | (shared & sup[-1]))
    answer = int(any(2*G(u, t+1)+correct_on_match >= 2*branch+1
                     for u in prefix for branch in paths))
    assert answer == (required if wrong is None else wrong)
    return goal, wrong, answer


def small():
    cases = faults = 0
    for t in (1, 2, 3):
        n = 1 << t
        for lo in range(n):
            for hi in range(lo, n):
                code = Code(t, lo, hi)
                for q in range(code.Q+1):
                    for x in product((0, 1), repeat=t):
                        for shared, out in product((0, 1), repeat=2):
                            edits = (-1,)*(t+1)
                            ladder(t, lo, hi, x, shared, out, q, edits)
                            cases += 1
                for edits in product((-1, 0, 1), repeat=t+1):
                    if max(edits) < 0:
                        continue
                    for high in (0, 1):
                        x = (high,)*t
                        goal, wrong, answer = ladder(t, lo, hi, x, 0, 1-high,
                                                     high*code.Q, edits)
                        assert goal == high*(2*n-1)
                        faults += 1
                        if high == next(z for z in edits if z >= 0):
                            assert wrong == high and answer == high
    print("ordinary passes, edited endpoint runs", cases, faults)


def schedule():
    rounds = settlements = joint = 0
    for t in range(1, 65):
        n = 1 << t
        c = Code(t, 0, n-1)
        for j, b in enumerate(c.b):
            w = c.W[j]
            assert (w << j) < 2*n
            rounds += 1
            for i in range(1, b+1):
                assert 1+((n >> i) >> c.d) > w
                settlements += 1
        for i in range(1, t):
            copies = sum(b < i and i+1 <= a for a, b in zip(c.a, c.b))
            assert copies <= 2*c.d
        if t <= 16:
            test = list(range(n)) if t <= 10 else list(range(0, n, max(n//65, 1)))
            for q in sorted({0, c.Q//11, c.Q//2, c.Q-1, c.Q}):
                histories = [c.history(p, q, t+1) for p in test]
                assert histories == sorted(set(histories))
                joint += len(test)
    print("widths, settled positions, ordered inputs", rounds, settlements, joint)


def longer():
    rng = Random(612)
    honest = first_zero = first_one = 0
    for t in (11, 12, 13):
        n = 1 << t
        for repeat in range(7):
            lo, hi = sorted(rng.choices(range(n), k=2))
            if not repeat:
                lo, hi = 0, n-1
            c = Code(t, lo, hi)
            assert c.a[0] < t and c.b[t] > 0
            x = rng.choices((0, 1), k=t)
            q = rng.randrange(c.Q+1)
            shared, out = rng.choices((0, 1), k=2)
            goal, err, _ = ladder(t, lo, hi, x, shared, out, q, [-1]*c.h)
            assert err is None
            honest += 1
            for j in range(c.h):
                # First wrong supply at j. Later supplies can be wrong too.
                b = goal >> (t-j) & 1
                edits = [-1]*j+[b]+rng.choices((-1, 0), k=t-j)
                _, err, _ = ladder(t, lo, hi, x, shared, out, q, edits)
                assert err == b
                first_zero += 1-b
                first_one += b
    print("longer passes, dead, lower sibling", honest, first_zero, first_one)


if __name__ == "__main__":
    small()
    schedule()
    longer()
