"""Test the rare-request argument, then the independent weight repair."""

from itertools import combinations
from random import Random


def check_count():
    # Fresh coordinates only. Include the empty mask, allow a response
    # to add positions other than the one requested. Check every possible
    # rare request and every still-small response in these tiny families.
    menus = nodes = moves = doubles = 0
    for m, b, depth, bound in ((6, 2, 2, 4), (5, 2, 3, 4), (7, 3, 1, 6)):
        small = [w for w in range(1, 1 << m) if b * w.bit_count() <= bound]
        bits = [1 << i for i in range(m)]
        for size in range(b ** depth):
            for choice in combinations(small, size):
                menu = (0, *choice)
                menus += 1
                stack = [(0, 0)]
                while stack:
                    w, stage = stack.pop()
                    fs = [z for z in menu if z & w == w]
                    assert fs and stage < depth
                    nodes += 1
                    hits = {u: sum(bool(u & z) for z in fs) for u in bits}
                    frequent = {u for u, n in hits.items() if b * n >= len(fs)}
                    assert len(frequent) <= bound
                    for u in bits:
                        if u in frequent:
                            continue
                        for nxt in fs:
                            if not u & nxt:
                                continue
                            retained = sum(z & nxt == nxt for z in menu)
                            assert retained <= hits[u] and b * retained < len(fs)
                            assert nxt != w and not w & u
                            moves += 1
                            doubles += int((nxt ^ w).bit_count() > 1)
                            stack.append((nxt, stage + 1))
    print(f"{menus} menus, {nodes} states, {moves} small moves, "
          f"{doubles} moves adding multiple bits")
    assert doubles and nodes > menus


def sample_set(rng, s, n):
    return set(rng.sample(sorted(s), n))


def check_refill():
    # Isolate the deterministic update in (5)-(6). A set chosen as the
    # new witness below plays the role of an arbitrary terminal witness.
    # We do not require finite samples here to satisfy the asymptotic
    # polynomial-image hypotheses.
    rng = Random(120269)
    m, p, k, c = 5000, 920, 32, 2
    all_bits = set(range(m))
    added = dropped = unchanged = reuse = extensions = stronger = 0
    for _ in range(250):
        order = rng.sample(range(m), m)
        reserve = set(order[:1260])
        y = sample_set(rng, all_bits, k)
        e = set()
        union = set()
        j = set()
        x = y.copy()
        while len(x) < p:
            x.add(order[len(j)])
            j.add(len(j))
        for _ in range(18):
            assert x == (y - union) | {order[i] for i in j} | e
            assert len(x) == p
            w = sample_set(rng, all_bits, rng.choice((1, 12, 30, 70, 90)))
            # Cases that remove many planted points make replenishing
            # the original weight necessary even after adding extras.
            available = y - union - e - {order[i] for i in j}
            w |= sample_set(rng, available, min(len(available), rng.choice((0, 2, 6, 8, 14))))
            w.add(rng.choice(sorted(all_bits - x)))
            z = x - w
            extra = set(sorted(all_bits - (w | e))[:4*c])
            if len(extra & y) >= c or len(extra & reserve) >= 2*c:
                continue
            assert len(extra - z) >= c
            h = rng.randrange(c + 1)
            extension = sample_set(rng, extra - z, h)
            witness = extension | sample_set(rng, z, k - h)
            extensions += int(h > 0)
            assert witness <= (z | extension)
            old_fill = {order[i] for i in j}
            union |= w
            e |= extra
            core = (y - union) | e
            x_star = core | old_fill
            assert witness <= x_star and len(x_star) <= p + 4*c
            t = len(x_star) - p
            if t <= 0:
                added += int(t < 0)
                unchanged += int(t == 0)
                for i in range(1260):
                    if len(x_star) == p:
                        break
                    if i not in j:
                        j.add(i)
                        x_star.add(order[i])
            else:
                dropped += 1
                assert len(j) >= (3*k+1)*t and len(e) <= k
                original = sorted(j)
                for i in range(3*k + 1):
                    candidate = set(original[i*t:(i+1)*t])
                    cut = {order[l] for l in candidate}
                    if cut.isdisjoint(witness | y | e):
                        j -= candidate
                        x_star -= cut
                        stronger += int(i > 0)
                        break
                else:
                    raise AssertionError("no safe block")
            x = core | {order[i] for i in j}
            assert len(x) == p and witness <= x and x == x_star
            reuse += int(bool((x & union) - e))
            # The small examples can exceed the asymptotic bound on E.
            if len(e) > k - 4*c:
                break
    print(f"{added} increases, {dropped} decreases, {unchanged} exact weights, "
          f"{extensions} extended terminals, {reuse} refills reusing deletions, "
          f"{stronger} drops skipping a protected block")
    assert min(added, dropped, unchanged, reuse, extensions, stronger) > 0


if __name__ == "__main__":
    check_count()
    check_refill()
