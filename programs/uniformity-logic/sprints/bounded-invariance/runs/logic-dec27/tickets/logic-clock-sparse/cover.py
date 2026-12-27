"""Check the window count, paths and pending constraints of cover.md."""
from itertools import product
from math import gcd


def bits(number, n):
    return tuple((number >> i) & 1 for i in range(n))


def value(word):
    return sum(b << i for i, b in enumerate(word))


def base(a, x, c):
    t = a[0]+x[0]+c
    return a[1:]+a[:1], x[1:]+(t % 2,), t // 2


def cut(a, x, c):
    return a[0] == c == 1 and value(x) == 1


def emit(a, x, c, u):
    """Only for the reference generator. Read the whole intermediate word."""
    b = (a[0]+x[0]+c) % 2
    if x[0] and b:
        j = [i for i in range(1, len(x)) if x[i]]
        if not j:
            return None
        return 1 ^ u[0] ^ u[j[0]] ^ u[j[-1]]
    return u[0]


def accepts(seed, tail):
    """Paired verification. Each letter is (addend, sum bit, payload)."""
    a, x, _ = zip(*seed)
    if not (a[-1] and 0 in a and sum(a) >= 2 and x[-1] and not any(x[:-1])):
        return False
    last = seed[-1][-1]
    pending = None
    c = 1
    # The split after the first sum bit one determines len(seed).
    tape = seed + tail
    for (a, x, u), (s, y, v) in zip(tape, tail):
        if x:
            if pending is not None and pending != u:
                return False
            pending = None
        t = a+x+c
        if (s, y) != (a, t % 2):
            return False
        c = t // 2
        if x and y:
            pending = 1 ^ u ^ last ^ v
        elif v != u:
            return False
        if y:
            last = v
    # Leader EOF. This scan also discharges the last prediction.
    head = True
    for a, x, u in tape[len(tail):]:
        if head:
            if not (a and x and c and (pending is None or pending == u)):
                return False
            head = False
        elif x:
            return False
    return not head


def check(n):
    M = 2**n-1
    hits = paths = seen = longest = altered = 0
    all_records = set()
    primitive = 0
    for A in range(1, M):
        if A.bit_count() < 2:
            continue
        unit = gcd(A, M) == 1
        if unit:
            primitive += 1
        seed_a = bits(A, n)
        if not seed_a[-1]:
            continue
        seed_x = bits(1 << (n-1), n)
        seed = (seed_a, seed_x, 1)
        traj = [seed]
        while not cut(*traj[-1]):
            u = base(*traj[-1])
            assert u not in traj
            a, x, c = u
            assert c == int(value(x)+c <= value(a))
            traj.append(u)
        assert len(traj) <= n*M
        hits += 1
        longest = max(longest, len(traj))
        if unit:
            seen += len(traj)
        if n > 6:
            continue
        for payload in product((0, 1), repeat=n):
            u = payload
            init = tuple(zip(seed_a, seed_x, u))
            ext = []
            for a, x, c in traj:
                row = a, x, c, u
                assert row not in all_records
                all_records.add(row)
                v = emit(a, x, c, u)
                if v is None:
                    break
                ext.append((a[0], (a[0]+x[0]+c) % 2, v))
                u = u[1:]+(v,)
            assert accepts(init, tuple(ext))
            paths += 1
            # Both continuations fail the prediction at the next mark.
            a, x, c = traj[-1]
            for v in (0, 1):
                bad = [(1, 1, v)]
                a1, x1, c1 = base(a, x, c)
                u1 = u[1:]+(v,)
                while not cut(a1, x1, c1):
                    w = emit(a1, x1, c1, u1)
                    bad.append((a1[0], (a1[0]+x1[0]+c1) % 2, w))
                    a1, x1, c1 = base(a1, x1, c1)
                    u1 = u1[1:]+(w,)
                assert not accepts(init, tuple(ext+bad))
            if n <= 4:
                for i, (s, y, v) in enumerate(ext):
                    e = ext.copy()
                    e[i] = s, y, 1-v
                    assert not accepts(init, tuple(e))
                    altered += 1
    assert seen == primitive*M
    assert len(all_records) >= (seen << n) or n > 6
    print(n, hits, longest, seen, primitive, paths, len(all_records), altered)


if __name__ == "__main__":
    print("n cuts longest base-windows units payload-paths records changes")
    for n in range(3, 9):
        check(n)
