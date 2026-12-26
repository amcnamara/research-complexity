"""Check every signed block and singleton split by dynamic programming."""


def slots(r, w, length, cap, m, j):
    return max(0, r-j*w) + j*m - min(j*cap, max(0, j*w-r)//length)


def closed(r, w, length, cap, m):
    q, tail = divmod(r, w)
    if m*length >= w:
        result = min(slots(r, w, length, cap, m, j)
                     for j in (0, q, q+bool(tail)))
        if cap == (w-1)//length:
            last = min(tail, m-(w-tail)//length) if tail else 0
            assert result == q*min(m, w) + last
        return result
    # Test the two integers around the crossing.
    left = r // (w-cap*length)
    return min(slots(r, w, length, cap, m, j) for j in (left, left+1) if j <= r)


def checks(limit=26):
    detailed = cases = saturated = shortened = 0
    witness = None
    for w in range(1, 14):
        for length in range(1, w+3):
            for cap in range((w-1)//length+1):
                for m in range(cap+1, w+3):
                    charges = [m-min(cap, (w-x)//length) for x in range(1, w+1)]
                    # Row j, column r is optimal cost on r consecutive
                    # weights, using exactly j signed blocks and any
                    # number of singletons. Row zero takes all singletons.
                    previous = list(range(limit+1))
                    best = previous[:]
                    for j in range(1, limit+1):
                        row = [None]*j
                        for r in range(j, limit+1):
                            v = min(previous[r-x]+charges[x-1]
                                    for x in range(1, min(w, r-j+1)+1))
                            assert v == slots(r, w, length, cap, m, j)
                            row.append(v)
                            best[r] = min(best[r], v)
                            detailed += 1
                        previous = row
                    for r in range(1, limit+1):
                        assert closed(r, w, length, cap, m) == best[r], (r,w,length,cap,m,best[r],closed(r,w,length,cap,m))
                        full = (r+w-1)//w
                        if m*length < w:
                            saturated += 1
                            if best[r] < min(slots(r, w, length, cap, m, j)
                                             for j in range(full+1)):
                                shortened += 1
                                if length > 1 and cap > 0 and witness is None:
                                    witness = r, w, length, cap, m, best[r]
                        cases += 1
    # One artificial cap prevents using all slack in the last block.
    assert closed(8, 6, 2, 1, 3) == 4 < 3+min(2, 3-1)
    assert witness is not None
    return detailed, cases, saturated, shortened, witness


if __name__ == "__main__":
    print("fixed counts, minima, small m, extra blocks win, witness", *checks())
