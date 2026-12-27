"""Finite checks of the short logs and dense family. No circuit search."""
from collections import Counter, defaultdict
from itertools import product


def bands_distinct(rows, a):
    d = len(rows)
    return all(len({row[i*a:(i+1)*a] for row in rows}) == d for i in range(d))


def run_log(rows, a, k, bits):
    """Tape fields grouped into records, with read/write positions implicit
    in the list traversal. Return only logged data and failure location."""
    R = len(rows[0])
    slots = [[] for _ in rows]
    i = 0
    for _ in range(k):
        for j, row in enumerate(rows):
            tag = bits[i:i+a]
            i += a
            hit = tag == row[j*a:(j+1)*a]
            slots[j].append((tag, hit))
            if hit:
                for pos in range((j+1)*a, R):
                    if bits[i] != row[pos]:
                        return slots, ('tail', pos), i
                    i += 1
                break
        else:
            return slots, ('bands', None), i
    return slots, ('accept', None), i


def recover(rows, a, logs, stop):
    """Independent decoder. It does not see the tested input or cursor."""
    output = ()
    used = [0]*len(logs)
    for i in range(len(logs[0])):
        last = i+1 == len(logs[0])
        for j, entries in enumerate(logs):
            tag, match = entries[used[j]]
            used[j] += 1
            output += tag
            if match:
                end = stop[1] if last and stop[0] == 'tail' else len(rows[j])
                output += rows[j][(j+1)*a:end]
                break
        else:
            assert last and stop[0] == 'bands'
    assert used == list(map(len, logs))
    return output


def test_rows():
    R, d, a, k = 4, 2, 1, 2
    s = d*a
    stats = Counter()
    for payload in product((0, 1), repeat=d*R):
        rows = [payload[j:j+R] for j in range(0, len(payload), R)]
        good = bands_distinct(rows, a)
        stats['good payloads'] += good
        for bits in product((0, 1), repeat=k*R):
            logs, stop, cursor = run_log(rows, a, k, bits)
            stats[stop[0]] += 1
            assert recover(rows, a, logs, stop) == bits[:cursor]
            assert sum(len(log)*(a+1) for log in logs) <= k*d*(a+1)
            sampled = all(bits[j:j+R] in rows for j in range(0, len(bits), R))
            if good and sampled:
                assert stop[0] == 'accept'
                stats['good samples'] += 1
            if stop[0] == 'accept':
                assert cursor == len(bits)
                assert all(any(bits[j+s:j+R] == x[s:] for x in rows)
                           for j in range(0, len(bits), R))
                stats['extra accepts'] += not sampled
    print('rows', dict(stats))
    assert all(stats.values())


def test_intervals():
    """Use strict supersets of the planted language, including full mergers."""
    totals = Counter()
    for m in range(1, 5):
        masks = range(1 << m)
        for a in masks:
            check = {uv: a ^ (uv >> m) ^ (uv & ((1 << m)-1))
                     for uv in range(1 << (2*m))}
            for h in range(1, m+1):
                for i in range(2*m-h+1):
                    L = 2*m-i-h
                    seen = set()
                    for uv, w in check.items():
                        key = (uv >> (L+h), uv % (1 << L), w)
                        assert key not in seen
                        seen.add(key)
                    totals['intervals'] += 1
                    totals['cross join'] += i < m < i+h
                    # Require agreement on any initial number of check bits.
                    for free in range(m+1):
                        fibers = defaultdict(list)
                        accepted = 0
                        for history in range(1 << (i+h)):
                            endings = tuple((r, w) for r in range(1 << L)
                                            for w in masks
                                            if w >> free == check[(history << L)+r] >> free)
                            fibers[history >> h, endings].append(history)
                            accepted += len(endings)
                        total = 0
                        heavy = 0
                        for (_, endings), histories in fibers.items():
                            c = len(histories)
                            assert len(endings) >= c * (1 << L)
                            total += c*c * (1 << L)
                            if c*c > (1 << h):
                                heavy += c
                        assert total <= accepted
                        assert heavy**2 * (1 << (2*L+h)) <= accepted**2
                        totals['catalogues at cuts'] += 1
                        totals['with heavy histories'] += bool(heavy)
    print('packed', dict(totals))
    assert all(totals.values())


def parameters():
    """Integer inequalities well into the asymptotic range. Never form 2^n."""
    cases = 0
    for H in range(16, 21):
        L = 1 << H
        S = 1 << L
        w, u = 1 << (3*H), L-6*H
        D = w * (S*(L-10*H)//w)
        R = 1 << ((1024*S*H-1).bit_length())
        d = D//R
        a = (d**5-1).bit_length()
        assert d >= 2 and d*a <= u and 2**a >= d**5
        m = 1 << ((D//3).bit_length()-1)
        b = D-3*m
        assert 0 <= b < 3*m and b % w == m % w == 0
        assert 128*S*H <= m and w <= R
        for n in (L+2*H+2, 2*L, 8*L, 1 << (L//2)):
            assert n*n <= S
            assert (b+4*m-1).bit_length() <= n
            assert (D-1).bit_length() <= n-1
            room = n - R.bit_length()
            lim = S*H//(64*L)
            k = lim if lim.bit_length() <= room else 1 << room
            assert k >= 1 and (2*k*R-1).bit_length() <= n
            assert k*a < R
            shared = D//u + ((w+u-1)//u) * (1 << u)
            assert shared + 100*(n+w+D//w+1) <= S
            assert shared + 100*(n+w+R//w+D//w+1) + 6*(d+1)+9*k <= S
            assert (S+1)*(S+n+1).bit_length() + 16*S <= D + 12*S*H
            cases += 1
    print('integer cases', cases)


if __name__ == '__main__':
    test_rows()
    test_intervals()
    parameters()
