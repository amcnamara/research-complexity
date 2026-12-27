"""Probe the general height and the first alphabet forcing longer arms."""
from arms import Params, make, reader
from caps import full, minimum_small


def boundary():
    d = 4
    h = d+3
    short = minimum_small(d, h-1)
    long, events = full(d, h, audit=True)
    q = 3*2**(h+1)-(h+d+9)+1
    p = Params(d, h, len(short)+1, q)
    assert p.m == 4 and Params(d, h, p.P, q-1).m == 3
    g, (c,) = make((p, short, long), [q-1], [0], [0], seed=927)
    read, weak, checked = reader(g, p)
    assert len(g) == p.C == 2*len(c.votes)
    assert set(checked(c.x).values()) == {c.x}
    recovered = weak(c.x)
    assert recovered.label == q-1 and recovered.votes == c.votes
    assert len(recovered.points) == p.C
    starts = {c.x, c.y}
    for s in (1, 2, 3, 4, 5, q+5):
        # Include both sides of role changes and the withheld-site cutoff.
        take = {1, s, s+p.a-1, s+p.a, p.k}
        if s == 1:
            take.update((p.r, p.r+1))
        else:
            take.add(s-1)
        for i in take:
            u, cap = c.records[s, i]
            starts.update((u, cap[0], cap[-1]))
            if s <= i < s+p.a:
                # Last tree vertex at each depth. All leaves are at depth h.
                starts.update(cap[2**(j+1)-2] for j in range(h+1))
    for f in sorted(starts):
        assert read(f) == (c.x if f in c.votes else None)
    print("required girth", d, "height", h, "completion", events, "alphabet", p.q,
          "m", p.m, "arm", p.k, "size", p.C, "sample", len(starts),
          "sample true", len(starts & c.votes))


if __name__ == "__main__":
    boundary()
