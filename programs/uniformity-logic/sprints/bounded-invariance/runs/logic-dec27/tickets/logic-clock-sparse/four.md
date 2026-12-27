# A finite permutation question sufficient at the unit logarithm

CLOCK · [clock register](../../../../../../OBLIGATIONS.md) · reduction, with the asymptotic estimate open

Here is an explicit binary automaton with exactly one raw accepting word per chosen width. It has no infinite progression of **eligible** lengths, unconditionally. Infinitude of those lengths reduces to the following question about ordinary rotations of four-letter strings. It is important to separate a long cycle from a long path that cannot be continued to another accepted word.

## A permutation with three cuts

Fix $`n\ge2`$. Work on all nonzero strings of length $n$ in $`\{0,1,2,3\}`$. On $az$ with $`z\ne0^{n-1}`$ let $p$ be the last nonzero letter of $z$ and use

```math
az\longmapsto z\big((a-[p=2])\bmod 4\big).
```

If $`z=0^{n-1}`$, use $`az\mapsto za`$ instead. This is a permutation. For each fixed $z$ the map on the first letter is a permutation of its allowed alphabet, and $z$ appears unchanged as the output prefix. The strings containing just one nonzero letter equal to one form a cycle of rotations, and likewise for three. In particular neither cycle meets the orbit of

```math
I_n=0^{n-1}2 .
```

The predecessor of $`I_n`$ is $`E_n=20^{n-1}`$. Let $`J_n`$ count the steps from $`I_n`$ up to the first visit to $`E_n`$. This visit must occur. No earlier queue has zero suffix of length $`n-1`$. The length of this cycle is $`J_n+1`$ and lies between $2$ and $`4^n-1-2n`$.

## The binary automaton breaks exactly the return it needs

Encode each letter by its two bits, high bit first. Advance both heads to the first bit. Have the leader alone read a positive number of zero letters followed by the letter two. This uniquely chooses $n$. Every other header rejects. Hold in control the most recent nonzero letter $p$, initially two at the end of that header.

Until the leader sees EOF, read old and new letters in paired bits. If the old letter is $a$, require the new one to be $`(a-[p=2])\bmod 4`$ and update $p$ when it is nonzero. Reject incomplete letters. On leader EOF at a letter boundary, keep the leader still and check the **entire** trailer remainder through EOF for the pattern two followed by zeros. Accept exactly then. The control never tests a head position or guesses a boundary. Its peak is $`2n`$ on a completed header and never grows afterward.

The queue of $n$ letters already passed by the leader and still ahead of or under the trailer evolves by the permutation until $`E_n`$, because its last nonzero letter is then the last nonzero read by the leader. At $`E_n`$ the real control still uses $`p=2`$. The next forced letter is **one**, so the new queue becomes $`0^{n-1}1`$. From there the actual control forever copies the rotating queue with one single one. No further EOF can pass. Every extension that departs from those letters or stops between letters rejects too. This proves exactness on all words, with no bound on rejected prefixes assumed.

## Whole spectrum and missing estimate

The unique word for width $n$ consists of $`I_n`$ followed by the $`J_n`$ appended letters before the cut. Write $`m_n=2(n+J_n)`$. Distinct widths have different headers even if lengths coincide. The raw length set is all $`m_n`$. At $`L(m)=\lceil\log_2(m+2)\rceil`$ the eligible set is exactly

```math
\{\,2(n+J_n):n\ge2,\ n+J_n\ge4^{n-1}\,\}.
```

Indeed $`2n\le L(m_n)`$ iff $`m_n\ge 2^{2n-1}-1`$ and $`m_n`$ is even. The other raw words fail the cap on that word alone. Only $`O(\log(M+2))`$ eligible lengths are at most $M$, so no positive-step progression is possible. An infinite set here would be nonperiodic and [an exact source could use the identity](return.md).

Even

```math
\limsup_{n\to\infty} J_n/4^n\gt0
```

would suffice for a variant. For any fixed $`k\ge1`$, handle $`n\ge k+2`$ and cache $k$ letters in finite control by reading the first $k$ zero letters synchronously into a first-in first-out buffer. Force at least one further zero before the two. In each paired step use the old front of this buffer and enqueue the physical rear letter. On leader EOF check the buffer first and then the physical remainder. This realizes exactly the same raw test on these widths with peak $`2(n-k)`$. The threshold becomes $`n+J_n\ge4^{n-k-1}`$. A fixed $k$ suffices for a positive upper limit. Conversely if the ratio tends to zero, every fixed cache version has only finitely many eligible lengths.

## Finite checks

[four.py](four.py) implements the bit control using the clipped-motion harness in [timer.py](timer.py). It compares an explicit queue with an integer encoding of the recurrence at widths two through seven. It checks the generated words and selected proper extensions, and all 131,071 binary words through length 16. Run `python3 -B four.py` in this directory.

| $n$ | $`J_n`$ | $`m_n`$ | $`L(m_n)`$ | Eligible without cache |
|---:|---:|---:|---:|:---|
| 2 | 6 | 16 | 5 | yes |
| 3 | 29 | 64 | 7 | yes |
| 4 | 58 | 124 | 7 | no |
| 5 | 707 | 1,424 | 11 | yes |
| 6 | 1,663 | 3,338 | 12 | yes |
| 7 | 6,465 | 12,944 | 14 | yes |
| 8 | 45,012 | 90,040 | 17 | yes |
| 9 | 168,791 | 337,600 | 19 | yes |
| 10 | 380,263 | 760,546 | 20 | yes |
| 11 | 3,459,768 | 6,919,558 | 23 | yes |
| 12 | 9,485,257 | 18,970,538 | 25 | yes |

This example was selected after small tests of several permutations. Neither the table nor the mere fact of bijectivity proves the required upper limit. Bijectivity by itself would also allow the identity permutation on the letters for every suffix, leaving a rotation cycle of length only $n$.


## Further widths and an adverse return

[sample.c](sample.c) counts the exact return using a single fixed-width integer and a test for the last nonzero being two. It also checks the path **backwards** directly from the exit for widths through twelve and at width nineteen. For a nonzero prefix $z$ in $`zb`$, its last nonzero is available from $z$ itself. Add the corresponding decrement back into $b$ modulo four and prepend the result to $z$. The reverse check demands a nonzero prefix before each step and exact return to $`I_n`$.

| $n$ | $`J_n`$ | $`m_n`$ | $`L(m_n)`$ | Eligible without cache |
|---:|---:|---:|---:|:---|
| 13 | 61,083,402 | 122,166,830 | 27 | yes |
| 14 | 192,660,398 | 385,320,824 | 29 | yes |
| 15 | 559,201,739 | 1,118,403,508 | 31 | yes |
| 16 | 4,106,324,536 | 8,212,649,104 | 33 | yes |
| 17 | 4,496,257,006 | 8,992,514,046 | 34 | yes |
| 18 | 47,195,163,200 | 94,390,326,436 | 37 | yes |
| 19 | 2,836,372,519 | 5,672,745,076 | 33 | no |

Thus the streak from five through eighteen ends sharply. Width nineteen needs 38 bits and gets 33. The ratio $`J_{19}/4^{19}`$ is just over one percent. The raw lengths need not even be increasing with width. The example requires only infinitely many qualifying widths, which the finite checks neither prove nor disprove.

To reproduce from this directory, allow for 59,460,610,819 forward updates plus the reverse checks. No files containing the long words are needed.

```sh
file=$(mktemp)
cc -std=c11 -O3 -Wall -Wextra -Werror sample.c -o "$file" && "$file"
rm -f "$file"
```
