/* Exact return lengths for further widths of the fixed rule in four.md.
   The register stores each letter in two bits, oldest at the high end. */
#include <assert.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>

/* From the exit, rotate backwards by decoding the most recent nonzero
   in the unaltered prefix. This needs no stored control from the run. */
static void reverse_check(uint64_t scale, uint64_t steps)
{
    uint64_t w = 2 * scale;
    for (uint64_t i = 0; i < steps; ++i) {
        uint64_t z = w / 4, t = z;
        assert(t != 0);
        while (t % 4 == 0)
            t /= 4;
        uint64_t a = (w % 4 + (t % 4 == 2)) % 4;
        w = a * scale + z;
    }
    assert(w == 2);
}

int main(void)
{
    puts("width steps bits passes");
    for (unsigned n = 2; n <= 19; ++n) {
        const uint64_t threshold = UINT64_C(1) << (2 * (n - 1));
        const uint64_t mask = threshold - 1;
        uint64_t w = 2, j = 0;
        unsigned active = 1;  /* last nonzero was two */
        while ((w & mask) != 0) {
            const unsigned first = (unsigned)(w / threshold);
            const unsigned b = (4 + first - active) % 4;
            active = b == 0 ? active : b == 2;
            w = 4 * (w & mask) + b;
            ++j;
        }
        assert(w == 2 * threshold);
        assert(j + 1 <= 4 * threshold - 1 - 2 * n);
        if (n <= 12 || n == 19)
            reverse_check(threshold, j);
        printf("%2u %" PRIu64 " %" PRIu64 " %u\n", n, j,
               2 * (n + j), (unsigned)(n + j >= threshold));
        fflush(stdout);
    }
    return 0;
}
