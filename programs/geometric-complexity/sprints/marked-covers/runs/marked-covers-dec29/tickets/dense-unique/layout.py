"""Uniform schedule for the marked hyperbolic plat.

Run with n to get bounds. With --emit also print the fixed triangle template
and one JSON record per grid level. Slopes are in meridian, longitude order.
Strand slots and bit labels start at one. Item zero is the shared reference.
"""

import argparse
import json

from triangle import patch


def bounds(n):
    if type(n) is not int or n < 1:
        raise ValueError("positive integer required")
    k, b, q = n + 1, n + 3, 15
    old = 2401*n + 970
    marks = k*(k-1)//2
    body = 2*k + 16*(6*k + old)
    width, height = 8*(2*b+2), body+18
    cubes = width * height * 16
    intervals = 2*b*body + 6*b
    # Conservative constants of dense-loops/grid.md, plus the local cones.
    e = 4*72*2048
    overlays = 16*e*7*6*q
    collar = 10*27*overlays**2 + 10
    local = 4*160*72*24
    tets = 24*(144*cubes + (9*q + (e+6*q)*collar)*intervals)
    star = 24*(16*72 + 6*q + 2*(e+6*q)*collar)
    caps = [[2*j+1, 2*j+2] for j in range(b)]
    return dict(n=n, strands=2*b, top_caps=caps, bottom_caps=caps, start_down=1,
                right_over_positive=True, slope=[1, q], width=width, height=height,
                depth=[-8, 8], intervals=intervals, levels=7*k+old,
                old_crossings=old, crossings=old + 8*marks, marks=marks,
                max_tetrahedra=tets+local*marks, max_star=star+local, edges_per_mark=3)


def ordinary(n):
    for j in range(2, n+2):
        yield from [-(j+1)]*4 + [j]*6 + [j+1]*5 + [-j]*6
        yield j+1
        yield j
    for j in range(n+1, 1, -1):
        yield -j
        yield -(j+1)
    yield from [1, 2]*5


def old_letters(n):
    """Literal alternating single-fibers output, before the identity braid."""
    b = n + 3
    even = range(2, 2*b, 2)
    for row in (even, range(1, 2*b-1, 2)):
        for j in row:
            yield from [j if j % 2 == 0 else -j]*60
    for a in ordinary(n):
        odd = 2*abs(a)-1
        for letter in (-odd, 2*a, odd):
            target = abs(letter) if letter % 2 == 0 else -abs(letter)
            yield from [target] * (1 if target == letter else 59)
    for j in even:
        yield from [j]*60


def matches(k, t):
    return range(t % 2, k-1, 2)


def rows(k, t):
    starts = [5+2*p for p in matches(k, t)]
    mid = [j+1 for j in starts]
    outer = [a for j in starts for a in (j, j+2)]
    return mid, outer, mid


def windows(k, t, tags, y):
    """Read first, then update the names carried by the two physical pairs."""
    for p in matches(k, t):
        i, j = tags[p:p+2]
        first = 5+2*p
        yield dict(first=first, center=[8*first+16, y+1, 0],
                   label=[j] if i == 0 else [i, j],
                   direction=1 if i == 0 else -1)
        tags[p], tags[p+1] = j, i


def levels(n):
    """Each crossing row takes 16 grid steps. Each reading takes two."""
    k, y = n+1, 9
    tags = list(range(k))
    for t in range(k):
        yield dict(y=y, readings=list(windows(k, t, tags, y)))
        y += 2
        for row in rows(k, t):
            yield dict(y=y, crossings=row)
            y += 16
    for t in reversed(range(k)):
        for row in reversed(rows(k, t)):
            yield dict(y=y, crossings=[-a for a in reversed(row)])
            y += 16
    for letter in old_letters(n):
        yield dict(y=y, crossings=[letter])
        y += 16


def rectangle(direction):
    """Back midpoint first, coordinates relative to a meeting center."""
    if direction not in (1, -1):
        raise ValueError("signed orientation required")
    s = 6*direction
    x, z = 0, -2
    yield x, 0, z
    for tx, tz in ((s, -2), (s, 2), (-s, 2), (-s, -2), (0, -2)):
        while (x, z) != (tx, tz):
            x += (x < tx) - (x > tx)
            z += (z < tz) - (z > tz)
            yield x, 0, z


def records(n):
    yield bounds(n)
    yield dict(template=patch())
    yield from levels(n)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("n", type=int)
    cli.add_argument("--emit", action="store_true")
    args = cli.parse_args()
    for record in (records(args.n) if args.emit else [bounds(args.n)]):
        print(json.dumps(record, separators=(",", ":")))
