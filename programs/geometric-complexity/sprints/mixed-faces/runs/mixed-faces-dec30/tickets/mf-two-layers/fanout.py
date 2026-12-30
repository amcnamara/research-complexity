"""Single common hinge at tied and signed table inputs, doubled half flags."""
from itertools import product


def trial():
    checks = common = both = 0
    scale = 4
    for table in product(range(-scale, scale+1), repeat=4):
        if sum(map(abs, table)) != scale:
            continue
        for bits in product(range(3), repeat=4):
            f = scale*(bits[2]-1)//2+table[0]
            if f == 0:
                common += 1
            for j in range(2):
                row = bits[2*j:2*j+2]
                for b in range(2):
                    terms = []
                    for a, q in enumerate(row):
                        base = 16*scale*(q-1)+4*max(0, f)+table[3]
                        plus = base+4*table[2*a+b]
                        both += int(f == 0 and (base == 0 or plus == 0))
                        terms.append(max(0, plus)-max(0, base))
                    if 1 not in row:
                        assert sum(terms) == sum(2*q*table[2*a+b] for a, q in enumerate(row))
                        checks += 1
    assert 0 < both and 0 < common
    print("intact output entries", checks, "first ties", common, "joint tie incidences", both)


if __name__ == "__main__":
    trial()
