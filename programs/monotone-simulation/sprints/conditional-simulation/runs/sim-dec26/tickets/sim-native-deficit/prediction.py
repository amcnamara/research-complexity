"""Exact fair list sizes and screening probabilities in the adaptive example."""
from math import comb


def lower(n, threshold, den):
    # Bin(n,1/den) lower tail, scaled by den**n.
    return sum(comb(n,j)*(den-1)**(n-j) for j in range(threshold+1))


def test(b):
    # Worst case with up to floor(b/16) fixed zero bits.
    fair = b-b//16
    expected_extra = (b//4)*lower(fair,b//3,2)
    if b >= 129:
        assert expected_extra <= 2**fair
    probability = lower(b,b//12,32)
    assert 8*probability >= 5*32**b
    assert b//4+b//12 <= b//3
    return round(expected_extra/2**fair,7),round(probability/32**b,7)


if __name__ == "__main__":
    for size in range(3,1024,2):
        result = test(size)
        if size in (9,33,65,129,257,513,1023):
            print("block size, extra tests and lower success bound",size,*result)
