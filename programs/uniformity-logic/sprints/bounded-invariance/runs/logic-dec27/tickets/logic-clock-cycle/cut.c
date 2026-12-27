/* Actual elapsed length from the increment and the gap rotation.
   Run only the short controls and the designated adverse width. */
#include <assert.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>

static void check(unsigned n, uint64_t expected)
{
    const unsigned h = n-1;
    const uint64_t N = UINT64_C(1) << (2*h);
    uint64_t z = 0, elapsed = 0, cuts = 0;
    do {
        const uint64_t y = (z+1) % N;
        const uint64_t flags = (y >> 1) & ~y & UINT64_C(0x5555555555555555);
        if (!flags) {
            z = y;
            elapsed += n;
        } else {
            /* Split y = u 2 v with low-order u. Return v 2 u. */
            unsigned i = (unsigned)__builtin_ctzll(flags);
            uint64_t u = y & ((UINT64_C(1) << i)-1);
            uint64_t v = y >> (i+2);
            z = v + ((2+4*u) << (2*h-2-i));
            elapsed += i/2+1;
        }
        assert(z < N);
        ++cuts;
        assert(cuts <= N);
        assert(z != 0 || y == 0);
    } while (z);
    assert(cuts % 3 == 1);
    assert(elapsed == expected+1);
    unsigned k = 0;
    while (expected+n < (N >> (2*k)))
        ++k;
    printf("%u %" PRIu64 " %" PRIu64 " %" PRIu64 " %u\n",
           n, N, cuts, elapsed, k);
}

int main(void)
{
    puts("width N cuts moves_including_closure minimum_cache_letters");
    check(2, 6);
    check(3, 29);
    check(4, 58);
    check(5, 707);
    check(8, 45012);
    check(19, UINT64_C(2836372519));
}
