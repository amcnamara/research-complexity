"""Check the row schedule and count symbol changes, including the final carry."""
if not __debug__:
    raise RuntimeError("enable assertions")


def schedule(n):
    s = (n-1).bit_length()
    b, r = 1 << s, n-s
    m = 1 << r
    k = b+r
    found_b = 1 << ((k-1).bit_length()-1)
    found_r = k-found_b
    assert (found_b, found_r) == (b, r)
    assert found_r + found_b.bit_length()-1 == n

    # At the end of the padding on row 1, the live digits are those of 1.
    bits = [0]*(r-1)+[1]
    cursor = k + b-r
    total = 0
    touched = set()
    for row in range(1, m):
        assert cursor == (row+1)*b
        assert bits == list(map(int, f"{row:0{r}b}"))
        carry = True
        for j in reversed(range(r)):
            if carry:
                bits[j] ^= 1
                touched.add(j)
                total += 1
                carry = bits[j] == 0
        assert carry == (row == m-1)
        if not carry:
            cursor += b
    assert cursor == 1 << n
    assert total == 2*m-3
    assert len(touched) == r and not any(bits)
    return m-1, total


if __name__ == "__main__":
    cases = [schedule(n) for n in range(4, 25)]
    print("lengths", len(cases), "increments", sum(x for x, _ in cases),
          "changes", sum(y for _, y in cases))
