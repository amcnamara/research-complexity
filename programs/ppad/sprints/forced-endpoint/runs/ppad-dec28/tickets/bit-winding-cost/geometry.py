"""Use the pinned pulse construction with each possible supply type."""
from placements import address, sparse
from grid import inspect
from moments import rows
from digits import evaluate
from cost import boundary


def check(q, g, row, offset):
    n = 3*q
    height = 9*128*n
    B, F, W = row
    z = W-4*q
    D = z+1
    counts = (F+D, B, B-z, F)
    assert counts[g] >= 1
    slot = address(height, 0, g)
    occupied = [(0, g)]
    for a, count in enumerate(counts):
        for j in range(count - int(g == a)):
            i = 1+2*n*a+(offset+j) % (2*n)
            occupied.append((i, a))
    marked = {address(height, *entry) for entry in occupied}
    seam = [(-1 if D >= 0 else 1)*min(h, 3*abs(D)) for h in range(height+1)]
    found = inspect(sparse(n, occupied, seam))
    assert found == marked and slot in found and len(found) == 2*(B+F)+1
    right = sum(sign for x, _, _, sign in found if x >= height//2)
    assert right == D and 3*abs(2*right-1) >= len(found)
    assert evaluate(q, B, F, W) == int(right > 0)
    if g == 3:
        assert boundary(q, B, F, W) == (B == q-1 and F == 2*q and W % 2)
    return slot, 2*height**2


def main():
    q = 4
    pts = rows(q)
    # All four groups must occur to allow any of the four supplies.
    choices = [sorted(r for r in pts if (r[2] >= 4*q) == answer and
                      min(r[0], r[1], r[0]-r[2]+4*q, r[1]+r[2]-4*q+1) > 0)
               for answer in (False, True)]
    total = 0
    for g in range(4):
        selected = [items[g % len(items)] for items in choices]
        if g == 3:
            selected += [(q-1, 2*q, 3*q-1), (q-1, 2*q, 3*q-2)]
        slots = set()
        for j, row in enumerate(selected):
            slot, triangles = check(q, g, row, 7*g+3*j)
            total += triangles
            slots.add(slot)
        assert len(slots) == 1
        print(g, slots.pop(), selected)
    print("triangles inspected", total)


if __name__ == "__main__":
    main()
