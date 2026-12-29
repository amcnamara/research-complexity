"""Selector flags, signed replay suppression and adaptive pin controls."""
from itertools import product


def threshold_flags(x, w):
    return [int(x >= i) for i in range(w+1)]


def states():
    # 0 before lower, 1 valid, 2 both, 3 upper alone.
    n = tied = 0
    for m in range(1,6):
        for setting in product(range(4),repeat=m):
            tests = [int(t in (1,2)) for t in setting] + [int(t in (2,3)) for t in setting]
            count = sum(tests)
            neg = [int(sum(tests[:i]+tests[i+1:]) >= count) for i in range(2*m)]
            assert all(t+a == 1 for t,a in zip(tests,neg))
            hits = [tests[i] and neg[i+m] for i in range(m)]
            assert hits == [int(t == 1) for t in setting]
            for weight in range(8):
                # Every possible decomposition of the selected rank.
                total = weight + count
                a, b = threshold_flags(weight,7), threshold_flags(count,2*m)
                tags = [(i,j) for i in range(8) for j in range(2*m+1) if i+j == total and a[i] and b[j]]
                assert tags == [(weight,count)]
                n += 1
                tied += sum(hits) >= 2
    print("split flags, overlapping valid selections", n,tied)


def suffix():
    checked = switched = 0
    for k in range(1,9):
        for t in range(k+1):
            for index in range(2**k):
                for guard in (0,1):
                    high = index >> t
                    original = index % (1 << t)
                    thresholds = [int(not guard and original >= i) for i in range(1,1 << t)]
                    suffix_word = sum(thresholds)
                    word = (high << t) + suffix_word
                    assert (word == (high << t) if guard else word == index)
                    checked += 1
                    if index:
                        # A preceding covered instance need not use the same guard.
                        prev = ((index-1) >> t) << t
                        if guard:
                            assert word >= prev
                            switched += int(word > prev)
    print("suppressed fine words, covered boundaries", checked,switched)


def time_share():
    # The two programs have unrelated lengths. Each stage can read all prior replies.
    def a(i,x,v):
        return (x[i%3] & x[-1]) | (v[-1] if i else 0)
    def b(i,x,v):
        return int(sum(v) >= 2 or (x[1] if i%2 else x[0]))
    def simulate(g,l,x):
        v = []
        for i in range(l):
            v.append(1-g(i,x,v))
        return v
    checked = 0
    for s,t in product(range(7),repeat=2):
        by_x = {}
        for x in product(range(2),repeat=4):
            for h in (0,1):
                v = []
                for i in range(max(s,t)):
                    u = a(i,x,v) if i < s else 0
                    w = b(i,x,v) if i < t else 0
                    v.append(1-((1-h)*u + h*w))
                if h:
                    assert v[:t] == simulate(b,t,x)
                    assert v[t:] == [1]*(max(s,t)-t)
                    assert tuple(v) == by_x.setdefault(x[:2],tuple(v))
                else:
                    assert v[:s] == simulate(a,s,x)
                checked += 1
    print("shared NOT stage schedules",checked)


def tubes():
    # A monotone coarse transcript on each positive horizontal line, frozen suffix.
    checked = 0
    for v in range(1, 8):
        for n in range(4, 40):
            for width in range(1,9):
                for lag in range(1,n//2+1):
                    seq = [((i+v)//width, i >= n//2) for i in range(n)]
                    changes = sum(a != b for a,b in zip(seq, seq[1:]))
                    changes_at_lag = sum(a != b for a,b in zip(seq, seq[2*lag:]))
                    assert changes_at_lag <= 2*lag*changes
                    checked += 1
    print("lagged counts at coarse transcript changes",checked)


if __name__ == "__main__":
    states()
    suffix()
    time_share()
    tubes()
