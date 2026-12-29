"""Finite checks of clamping, moving observation sets and a shared signed fallback."""
from itertools import product, combinations, permutations


def sub(a, b):
    return (a & b) == a


def clamp():
    tested = no_ones = no_zeros = 0
    for n in range(1, 6):
        allbits = range(2**n)
        for e in allbits:
            if not e:
                continue
            bad = [x for x in allbits if not sub(e, x)]
            for req in allbits:
                # H is a conjunction of positive comparisons, here raw bits.
                if not sub(req, e):
                    continue
                for probes in allbits:
                    z = probes & ~e
                    o = probes & e
                    for f in bad:
                        x = f & ~z
                        if not sub(req, x) or not sub(o, f):
                            continue
                        assert not sub(e, x)
                        assert (x ^ e) & probes == 0
                        assert sub(req, x)
                        no_zeros += bool((f ^ e) & probes)
                        tested += 1
                    no_ones += any(sub(req, f & ~z) and (f ^ e) & o for f in bad)
    assert no_ones and no_zeros
    print("pinned failures, false admissions without ones / without clamping",
          tested, no_ones, no_zeros)


def slides():
    total = 0
    for n in range(2, 11):
        for seq in product(range(4), repeat=n):
            if list(seq) != sorted(seq):
                continue
            for w in range(1,n):
                rises = sum(seq[i] < seq[i+w] for i in range(n-w))
                costs = sum(seq[i+w]-seq[i] for i in range(n-w))
                assert rises <= costs == sum(seq[-w:]) - sum(seq[:w]) <= 3*w
                total += 1
    print("overlapping interval telescopes", total)


def moving():
    # Per-bin free observations. Only the shared middle bin needs to be matched.
    total = lost = 0
    for width in range(1,9):
        for lag in range(1,6):
            bins = [(j, j+width-1, (j//width) % 4) for j in range(0,41,width)]
            def obs(x,w):
                return [int(w > h or w >= l and x >> r & 1) for l,h,r in bins]
            for e in range(1,16):
                for f in range(16):
                    if sub(e,f):
                        continue
                    for i in range(5,21):
                        r = (i+lag)//width % 4
                        prefix = i + lag + e.bit_count() - f.bit_count()
                        assert i-4-lag <= prefix <= i+4+lag
                        assert prefix + f.bit_count() == i+lag+e.bit_count()
                        a, b, c = obs(e,i), obs(f,i+lag), obs(e,i+2*lag)
                        ok = all(x <= y <= z for x,y,z in zip(a,b,c))
                        if ((e^f) >> r & 1) == 0:
                            assert ok
                            total += 1
                        lost += not ok
    assert lost > 0
    print("matched comparisons, obstructions on unrestricted settings", total, lost)


def cut_words():
    # All possible topological programs on two raws with three added gates.
    # Compare actual words after every proposed constant substitution.
    def dags(n, prev):
        if not n:
            yield prev
            return
        for i in range(len(prev)+2):
            yield from dags(n-1, prev + [(0,i,0)])
            for j in range(i+1):
                for op in (1,2):
                    yield from dags(n-1, prev + [(op,i,j)])
    def run(dag,x,guess=None):
        data = list(x)
        word = []
        for op, i, j in dag:
            if op:
                out = data[i] & data[j] if op == 1 else data[i] | data[j]
            else:
                out = 1 - (data[i] if guess is None else guess[len(word)])
                word.append(data[i])
            data.append(out)
        return tuple(word+[data[-1]])
    total = 0
    for dag in dags(3,[]):
        actual = {x:run(dag,x) for x in product(range(2),repeat=2)}
        for x,y in product(actual, repeat=2):
            if all(a <= b for a,b in zip(x,y)):
                assert actual[x] <= actual[y]
        for x, t in actual.items():
            for guess in product(range(2),repeat=len(t)):
                assert (t >= guess) == (run(dag,x,guess) >= guess)
                total += 1
    print("signed word comparisons", total)


def signed():
    def ev(word,pairs):
        v = {1}
        for i,j in pairs:
            v = {b for a in v for b in (0,1) if (a==b or word[i]) and (not b or word[j])}
        return v

    def fallback(x):
        # A shared producer with feedback from one complemented gate into the next.
        a = (x[0] & x[1]) | x[-1]
        b = (1-a) & x[2]
        c = (a | b) & x[4]
        return (1-c) | b, (a,b,c)

    hist = set()
    patterns = set()
    checked = legal = 0
    # Three pairs move through all four classes.
    cls = [set(z) for z in combinations(range(4),2)]
    for perm in permutations(range(6)):
        p = list(zip(perm[::2],perm[1::2]))
        for idx in ((0,1,2), (1,0,2), (1,2,0), (0,2,1)):
            terms = [[p[idx[0]],p[idx[1]]], [p[idx[2]]]]
            where = {e: next(i for i,g in enumerate(cls) if {z%4 for z in e} <= g) for e in p}
            for raw in product(range(2),repeat=6):
                lower = [1]*6
                upper = [0]*6
                for a,b in p:
                    lower[where[a,b]] &= raw[a] | raw[b]
                    upper[where[a,b]] |= raw[a] & raw[b]
                lo, hi = min(lower), max(upper)
                F = int(bool(ev(raw,terms[0]) & ev(raw,terms[1])))
                # Force term choices through dual local rails.
                yes, no = [], []
                for t in terms:
                    good, bad = [1]*6,[0]*6
                    for a,b in t:
                        good[where[a,b]] &= raw[b]
                        bad[where[a,b]] |= raw[a]
                    yes.append(min(good))
                    no.append(max(bad))
                P = (yes[0] & yes[1]) | (no[0] & no[1])
                nonempty = min(v | F for v in lower)
                double = max(v & F for v in upper)
                central = double | (nonempty & ((1-lo) | (P & (1-hi))))
                assert central == F
                for L,U in ((0,0),(1,0),(1,1)):
                    H = L & (1-U)
                    D = 1-H
                    out,word = fallback([v & D for v in raw])
                    result = (out & D) | (H & central)
                    assert result == (F if H else fallback(raw)[0])
                    if H and lo and not hi:
                        hist.add((U,H,lo,hi,word))
                        patterns.add((sum(i << j for j,i in enumerate(yes)), F))
                        legal += 1
                    checked += 1
    assert len(hist) == 1 and len(patterns) == 4
    print("full masked choices, legal central histories, distinct words, winner patterns",
          checked, legal, len(hist), len(patterns))


if __name__ == "__main__":
    clamp()
    slides()
    moving()
    cut_words()
    signed()
