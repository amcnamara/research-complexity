"""Three-row example for the failure of the unit rejection budget.
An edge word has three internal bits then three pairs of exterior bits.
At vertex i the incident internal bits are i and (i+1) mod 3.
"""
from collections import Counter

def star(i):
    return (1<<i) | (1<<((i+1)%3)) | (3<<(3+2*i))

def label(b):
    return sum((((b>>i)^b)&1)<<(i-1) for i in (1,2,3)) + 8*((b^(b>>4)^(b>>5))&1)

def check():
    assert Counter(label(x) for x in range(64)) == {i:4 for i in range(16)}
    kernel = [b for b in range(64) if label(b)==0]
    assert kernel == [0,31,47,48]
    assert all(label(a^b)==label(a)^label(b) for a in range(64) for b in range(64))
    # Translate the coherent labels to zero. All assignments still giving
    # the selected output are precisely these 32 words.
    changes = [a+8*b for a in range(8) for b in kernel]
    counts = Counter()
    for mask in range(512):
        # Each possible change gives a three-bit parity difference. Look
        # for each single-bit difference among these 32 possibilities.
        possible = {sum((((mask & a & star(i)).bit_count())%2)<<i for i in range(3))
                    for a in changes}
        for i in range(3):
            w = (mask & star(i)).bit_count()
            if w>=2 and 1<<i not in possible:
                counts[i,w] += 1
    result = [[counts[i,j] for j in (2,3,4)] for i in range(3)]
    assert result == [[88,40,8],[88,40,8],[36,40,16]]
    assert sum(counts.values()) == 364 > 352
    print("patterns", len(changes), "counts", result, "total", sum(counts.values()))

if __name__ == "__main__":
    check()
