"""Small interface tests with hidden signed paths and late flags."""
from collections import Counter
from itertools import product
from random import Random
from plateau import branch

stats = Counter()


def val(x, i):
    return (x >> i) & 1


def cases(n, edges):
    # n is also the index of ground. Every high row has three contacts.
    rows = [tuple(range(i, i+3)) for i in range(0, n, 3)]
    body = {x for x in range(1 << n)
            if all(val(x, a) ^ val(x, b) == s for a, b, s in edges)}
    expected = {tuple(sum(val(x, i) for i in row) % 2 for row in rows) for x in body}
    adj = [[] for _ in range(n+1)]
    for a, b, s in edges:
        adj[a].append((b, s))
        adj[b].append((a, s))
    reach = set()
    for i in range(n+1):
        stack = [(i, 0)]
        while stack:
            j, s = stack.pop()
            if (i, j, s) not in reach:
                reach.add((i, j, s))
                stack.extend((k, s ^ t) for k, t in adj[j])
    if any((i, i, 1) in reach for i in range(n+1)):
        assert not expected
        stats['inconsistent low'] += 1
        return
    assert expected
    links = {(i, j) for i, j, _ in reach}
    live = set(range(len(rows)))
    rounds = 0
    while True:
        contacts = {i for r in live for i in rows[r]}
        keep = {r for r in live if all(any((i, j) in links for j in (contacts | {n}) - {i})
                                      for i in rows[r])}
        if live == keep:
            break
        live = keep
        rounds += 1
    stats['rounds '+str(rounds)] += 1
    blocks = []
    while live:
        block = {live.pop()}
        while True:
            c = {i for r in block for i in rows[r]}
            add = {r for r in live if any((i, j) in links for i in c for j in rows[r])}
            if not add:
                break
            live -= add
            block |= add
        z = sum((i, n) in links or any((i, j) in links for j in c if j < i) for i in c)
        assert len(c) <= 2*z
        masks = {x for x in range(1 << n)
                 if all(val(x, i) ^ val(x, j) == s for i, j, s in reach
                        if i in c and j in c | {n})}
        assert len(masks) == 1 << (n-z)
        blocks.append((block, z, masks))
    stats['multiple blocks'] += len(blocks) > 1
    for rhs in product(range(2), repeat=len(rows)):
        yes = True
        for block, z, masks in blocks:
            hits = sum(all(sum(val(x, i) for i in rows[r]) % 2 == rhs[r]
                           for r in block) for x in masks)
            if hits:
                assert (hits << (z+len(block))) >= (1 << n)
            yes &= hits > 0
            stats['block checks'] += 1
        assert yes == (rhs in expected)
        stats['joint signs'] += 1


def shifted():
    # Subtract the common initial-bin cutoff. Two decisions, four flags.
    for d in (1, 2, 3):
        for mask, K, t, f, a, b in product(range(16), range(3), range(5), *(range(2),)*3):
            on, off = branch(mask, mask.bit_count(), 2)
            tail = 2*(t % d)+f if off else max(c for c, e in zip([a, b], on) if e)
            goal = 2*d*(5*(K+t//d)+mask.bit_count())+tail
            best = weak = -1
            for i in range(K+1):
                guess = mask if i == K else 15
                for j in range(guess.bit_count()+1):
                    enabled, fallback = branch(guess, j, 2)
                    for u in range(t//d+1):
                        tails = [int(K+c > i) for c, e in zip([a,b], enabled) if e]
                        if fallback:
                            tails.append(min(2*d-1, 2*(K+t-i-u*d)+f))
                        value = max(tails, default=0)
                        best = max(best, 2*d*(5*(i+u)+j)+value)
                        weak = max(weak, 2*d*(i+u+j)+value)
            assert best == goal
            stats['shifted codes'] += 1
            stats['weak stride errors'] += weak != 2*d*(K+t//d+mask.bit_count())+tail


if __name__ == '__main__':
    # Each of six links is absent, even or odd.
    for signs in product([-1, 0, 1], repeat=6):
        links = [(0,1), (1,2), (2,3), (3,4), (4,5), (5,6)]
        cases(6, [(i, j, s) for (i, j), s in zip(links, signs) if s >= 0])
    random = Random(412)
    for _ in range(500):
        cases(9, [(*random.sample(range(10), 2), random.randrange(2))
                  for _ in range(random.randrange(3, 13))])
    # A private contact appears in each successive round.
    cases(9, [(1,3,0), (2,9,0), (4,9,0), (5,6,0), (7,8,0)])
    # Two high rows in separate ungrounded blocks.
    cases(6, [(0,1,0), (0,2,1), (3,4,0), (4,5,1)])
    # Pair projections of even triples cannot see three fixed odd-demand bits.
    assert all(len({(x >> i & 1, x >> j & 1) for x in [0,3,5,6]}) == 4
               for i in range(3) for j in range(i))
    assert 7 not in [0,3,5,6]
    shifted()
    assert stats['multiple blocks'] and stats['weak stride errors']
    print(dict(stats))
