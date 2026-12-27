"""Independent donor products, exact probability arithmetic and small path tests."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import isclose, log2, prod
from typing import NamedTuple


def bits(k):
    return tuple(''.join(x) for x in product('01', repeat=k))


def project(x, j):
    return ''.join(x[t] for t in j)


class Event(NamedTuple):
    x: str
    part: tuple
    v: tuple
    r: tuple


def event(x, part, local):
    assert sorted(t for j in part for t in j) == list(range(len(x)))
    assert len(part) == len(local)
    return Event(x, part, tuple(project(x, j) for j in part),
                 tuple(zip(part, local)))


def distribution(rows, key):
    result = Counter()
    for z, p in rows.items():
        result[key(z)] += p
    return result


def entropy(d):
    return -sum(p*log2(p) for p in d.values())


def close(*xs):
    assert all(isclose(x, xs[0], abs_tol=1e-10) for x in xs), xs


def check(rows, catalogue):
    den = sum(rows.values())
    rows = {z: Q(n, den) for z, n in rows.items()}
    mu = distribution(rows, lambda z: z.x)
    tags = distribution(rows, lambda z: (z.x, z.part))
    pi = distribution(rows, lambda z: z.part)
    records = distribution(rows, lambda z: z.r)
    pairs = distribution(rows, lambda z: (z.x, z.r))
    n, = {len(z.x) for z in rows}
    k, = {len(z.part) for z in rows}
    k_range = range(k)
    marginal = {j: distribution(mu, lambda x: project(x, j))
                for part in pi for j in part}

    # Use every locally available tuple. Never intersect the local
    # donor list with the joint class.
    s = defaultdict(set)
    for z in rows:
        for i in k_range:
            s[i, z.r[i]].add(z.v[i])
    products = {}
    hybrid = Counter()
    for r, p in records.items():
        choices = [s[i, r[i]] for i in k_range]
        box = set()
        for v in product(*choices):
            y = ['?']*n
            for (j, _), block in zip(r, v):
                for t, b in zip(j, block):
                    y[t] = b
            box.add(''.join(y))
        assert len(box) == prod(map(len, choices))
        assert box <= catalogue
        products[r] = box
        for y in box:
            hybrid[y, r] = p / len(box)
    size = {r: len(b) for r, b in products.items()}
    zlaw = distribution(hybrid, lambda yr: yr[0])
    b = sum(p*log2(size[r]) for r, p in records.items())
    a, h, hr, hp = map(entropy, (tags, mu, records, pi))
    hr_a = entropy(pairs) - a
    overlap = entropy(hybrid) - entropy(zlaw)
    kl = sum(p*log2(p*size[r]/records[r]) for (x, r), p in pairs.items())
    post = sum(entropy(distribution(rows, lambda z: (z.v[i], z.r))) - hr
               for i in k_range)
    local = sum(entropy(distribution(rows, lambda z: (z.v[i], z.r[i])))
                - entropy(distribution(rows, lambda z: z.r[i])) for i in k_range)
    tc = post - (entropy(pairs) - hr)
    close(hr+b, a+hr_a+kl, entropy(zlaw)+overlap, entropy(hybrid))
    close(kl, tc + (local-post) + (b-local))
    assert min(kl, tc, local-post, b-local, hr_a, overlap) >= -1e-10
    assert hr+b <= log2(sum(size.values())) + 1e-10
    assert hr >= -sum(p*log2(sum(mu[x] for x in products[r]))
                      for r, p in records.items()) - 1e-10
    # Moment on tagged words under joint weights. Exact, including
    # the case of multiple records on one word or tag.
    moment = sum(p*records[z.r]/(size[z.r]*tags[z.x, z.part])
                 for z, p in rows.items())
    assert 0 < moment <= 1
    fresh = sum(p*sum(entropy(marginal[j]) for j in part)
                for part, p in pi.items())
    cross = -sum(p*log2(prod(marginal[j][v] for j, v in zip(z.part, z.v)))
                 for z, p in rows.items())
    selected = bias = cond = 0
    for i in k_range:
        jlaw = distribution(rows, lambda z: z.part[i])
        jv = distribution(rows, lambda z: (z.part[i], z.v[i]))
        selected += entropy(jv) - entropy(jlaw)
        bias += sum(p*log2(p/(jlaw[j]*marginal[j][v])) for (j, v), p in jv.items())
        cond += entropy(distribution(rows, lambda z: (z.part, z.v[i]))) - hp
    close(cross, selected+bias)
    close(selected-a, (cond-(a-hp)) + (selected-cond) - hp)
    return dict(a=a, h=h, hr=hr, b=b, fresh=fresh, cross=cross, selected=selected,
                overlap=overlap, tc=tc, moment=moment, hr_a=hr_a, kl=kl)


def word(u, v):
    assert len(u) == len(v)
    return '1'*len(u)+'0'+''.join('0'+b+(u[::-1] if i % 2 else u)
                                  for i, b in enumerate(v))


def run(x):
    """Logical tape symbols. A loop visits adjacent cells in the stated
    direction. Return paired value and seam contents, or reject with None.
    """
    m = len(x) - len(x.lstrip('1'))
    if m < 3 or m == len(x):
        return None
    tape = ['?']*m
    used = [False]*m
    first, direction, pos = True, 1, m+1
    seams = []
    while pos < len(x):
        if x[pos] != '0' or pos + 2 > len(x):
            return None
        pos += 2
        marked = False
        for j in (range(m) if direction > 0 else reversed(range(m))):
            if pos == len(x):
                return None
            if not marked and not used[j]:
                used[j] = marked = True
            if first:
                tape[j] = x[pos]
            elif tape[j] != x[pos]:
                return None
            pos += 1
        if not marked:
            return None
        first, direction = False, -direction
        seams.append((tuple(tape), tuple(used), direction, pos, (x+'#')[pos]))
    if not all(used):
        return None
    return ''.join(tape), tuple(seams[:-1])


def copies(m):
    rows = {}
    n = m*m + 3*m + 1
    offsets = (0,) + tuple(m+1 + j*(m+2) for j in range(1, m+1))
    assert offsets[-1] == n
    part = tuple(tuple(range(a, b)) for a, b in zip(offsets, offsets[1:]))
    for u, v in product(bits(m), repeat=2):
        x = word(u, v)
        data, seams = run(x)
        assert data == u
        local = tuple(seams[max(0, i-1):i+1] for i in range(m))
        rows[event(x, part, local)] = 1
    y = {z.x for z in rows}
    for x in y:
        for i, ch in enumerate(x):
            flip = x[:i] + str(1-int(ch)) + x[i+1:]
            assert (run(flip) is not None) == (flip in y)
        assert run(x[:-1]) is None and run(x + '0'*(m+2)) is None
    t = check(rows, y)
    close(t['fresh'], t['cross'], t['selected'], m*(m+1))
    close(t['a'], t['h'], 2*m)
    close(t['hr'], t['b'], m)
    close(t['overlap'], t['kl'], 0)
    assert t['moment'] == 1
    print('copies', m, 'words', len(y), 'credit', t['fresh'], 'joint', t['hr'],
          'log product', t['b'])


def pairs(k, mode):
    rows = {}
    for data in bits(2*k):
        x = '1'*k+'0'
        own = []
        local = []
        for i in range(k):
            start = len(x)
            a, b = data[2*i:2*i+2]
            x += '0'+a+'00'+b
            offset = 2 + int(mode == 'parity' and a != b)
            cut = start + offset
            assert x[cut] == '0'
            own += [tuple(range(start if i else 0, cut)), tuple(range(cut, len(x)))]
            local += [(cut, a if mode == 'store' else '')]*2
        rows[event(x, tuple(own), tuple(local))] = 1
    t = check(rows, {z.x for z in rows})
    close(t['h'], t['a'], t['fresh'], t['selected'], t['cross'], 2*k)
    close(t['hr'], k)
    if mode == 'parity':
        close(t['overlap'], t['kl'], t['tc'], k)
        close(t['b'], 2*k)
    else:
        close(t['overlap'], t['kl'], t['tc'], 0)
        close(t['b'], k)
    print(mode, k, 'log product', t['b'], 'overlap', t['overlap'])


def biased(k):
    rows = {}
    p = Q(1, 4)
    for bit, weight in [('1', 1), ('0', 3)]:
        x = bit*k
        part = (tuple((i,) for i in range(k)) if bit == '1' else
                (tuple(range(k)),) + ((),)*(k-1))
        rows[event(x, part, (None,)*k)] = weight
    t = check(rows, {z.x for z in rows})
    close(t['h'], t['a'], t['hr'])
    close(t['fresh'], (k*p+1-p)*t['h'])
    close(t['cross']-t['fresh'], (k-1)*p*(1-p)*log2((1-p)/p))
    close(t['b'], t['selected'], 0)
    print('biased', k, 'cross minus fresh', round(t['cross']-t['fresh'], 6))


def extra_paths():
    # A random merge of slots and additional marks independent of the
    # selected partition given X. No joint record need identify the word.
    rows = {}
    for x, merge, mark in product(bits(2), range(2), range(2)):
        part = ((0, 1), ()) if merge else ((0,), (1,))
        rows[event(x, part, (mark, mark))] = (1+int(x[0])) * (1+int(x[1]))
    t = check(rows, set(bits(2)))
    close(t['a'], t['h']+1)
    close(t['cross'], t['h'])
    close(t['hr_a'], 1)
    assert t['moment'] == Q(1, 2)
    print('randomized records, moment', t['moment'])


if __name__ == '__main__':
    for m in range(3, 6):
        copies(m)
    for mode in ('store', 'parity'):
        for k in (1, 2, 4):
            pairs(k, mode)
    for k in (2, 8, 100):
        biased(k)
    extra_paths()
