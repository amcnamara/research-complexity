# A one-third vote margin separates binary and real degree in both directions

**Candidate for [mass and alternative](../../../../../../OBLIGATIONS.md).** On the [fixed square](profiles.md#setting), cap positive full faces by $`n\ge1`$. Let $D$ be the signed count on the right and $T$ the actual number of full faces. Require the bit $`[D\gt0]`$ only when $`3|2D-1|\ge T`$. Give $`t=0`$ or $`1`$ arbitrary full faces with addresses and signs first. Measure the worst-case exact degree in all remaining labelled signed indicators. Off the promise, values are free, including real values other than bits.

With no seam reads the [real degree](real.md) is exactly

```math
 \boxed{\displaystyle d_{\mathbb R}=2\left\lfloor\frac{2n-1}{3}\right\rfloor+1-t .}
```

For **each** supply budget the ordering of the two degrees reverses infinitely often. Write $q$ for a power of two.

| Positive cap | Binary degree | Real degree | Comparison |
| --- | --- | --- | --- |
| $`n=2q+1`$, $`q\ge4`$ | $`d_2\ge3q`$ | $`2\lfloor(4q+1)/3\rfloor+1-t`$ | Binary strictly larger |
| $`n=4q`$, $`q\ge2`$ | $`d_2=4q`$ | $`2\lfloor(8q-1)/3\rfloor+1-t`$ | Real strictly larger |

For example at cap nine the real degrees are eleven and ten and both binary degrees are at least twelve. At cap eight the real degrees are also eleven and ten but both binary degrees are eight. The first comparison follows at $`q=4`$ by substitution and for $`q\ge8`$ from $`(8q+5)/3\lt3q`$. The second uses $`\lfloor(8q-1)/3\rfloor\gt2q`$.

The [exact rank formula](profiles.md#formula) classifies **both** degrees at every cap and seam budget. It uses matrices with $`O(n^3)`$ rows and columns, maximized over at most $`n^2`$ winding intervals and the possible types of supplied face. In particular the first row of the table asserts a lower bound, without assuming a closed formula for the intermediate binary values. The proof allows different deterministic adaptive readers for the fields. For each lower test **one transcript** of the chosen reader suffices for all its specified inputs.

## What changes from the complete threshold

The [previous no-gap calculation](https://github.com/amcnamara/research-complexity/blob/52661aaf295961209befaa14e669cd47dd2d9033/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-parity/result.md) costs $`2n-1-t`$ over the reals with no reads. It costs the lesser of that value and the next power of two at least $n$ over the binary field. The one-third margin deletes the middle levels. With $k$ positives there are $`k-1`$ negatives, so the actual population is $`2k-1`$. The ones are right positives and left negatives. A low row has at most $`\lfloor(2k-1)/3\rfloor`$ ones. A high row has at most that many zeros.

* **Real coefficients.** The [new signed test](real.md#a-symmetric-test-entirely-inside-the-margin) uses only forced levels, attaining the exact real degree above. Using only the total votes and the population would cost **one more degree** precisely at multiples of three. The [matching extension](real.md#saving-the-degree-at-multiples-of-three) uses the two sign groups separately. Thus even the restricted obstruction at two neighbouring populations needs care.
* **Binary coefficients.** For $`q\ge2`$ and actual $`k=2q+1`$, with one left positive supplied, fixing one pair of possible locations per remaining vote gives exact degree $`2q`$. The [ordinary symmetric integer test](binary.md#what-a-fixed-vote-cube-misses) is optimal there. Allowing all positions **at that same population** raises the exact degree to $`3q`$. Disjoint pools and an [integral projection](profiles.md#extracting-counts-without-averaging) make six count rows decisive even for position-dependent polynomials. Simply averaging positions in characteristic two is invalid.
* **Varying the population.** At $`k=3q`$ fixed, binary degree is exactly $`2q`$. At cap $`n=3q`$ with $`q\ge2`$ allowing smaller populations forces at least $`3q`$ by the preceding example. For instance [finite rank checks](ranks.py) give exactly six, twelve and twenty-four at caps six, twelve and twenty-four, respectively, for both supply budgets. The [binary proof](binary.md) accounts for opposite-sign pairs in the denominator. There is no use of an unpromised middle row to infer a required output.

## Adaptive seam reads

Use $`H=9L`$, $`8\mid L`$, $`L\ge128n`$ and $r$ seam colour reads after the list. Put $`U=\max(0,H-1-r)`$, $`C=\lceil2U/3\rceil`$ and let $Q$ be the least power of two at least $n$. For all budgets,

```math
 \begin{aligned}
 \min(C,n-t)&\le d_2\le\min(C,Q,2n-1-t),\\[0pt]
 \min(C,n-t)&\le d_{\mathbb R}\le
 \min\!\left(C,2\left\lfloor\frac{2n-1}{3}\right\rfloor+1-t\right).
 \end{aligned}
```

Consecutive seam reads confine the winding to an interval of width $C$ or less. The [previous signed extension](https://github.com/amcnamara/research-complexity/blob/52661aaf295961209befaa14e669cd47dd2d9033/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-parity/lift.md) works on that interval, and one may always ignore the reads. Conversely the [placement construction](profiles.md#independent-positions-for-the-lower-bound) retains any crossing interval of width at most $C$ in the charge range. Thus all no-read answers persist for $`C\ge2n-1`$. The [two parity tests](binary.md#two-parity-tests) already force $`3q`$ at $`n\ge2q+1`$, $`q\ge2`$, $`C\ge4q`$, and $`4q`$ at $`n\ge3q+1`$, $`C\ge5q`$. In particular $`3q\lt n\le4q`$ gives exact binary degree $`4q`$ in the latter regime.

**A different population at every weight.** Let $`w=\min(C,n-t)\gt0`$ and retain $`[0,w]`$. Start with a positive on the left. If $`t=1`$, supply it. Each of $w$ bits adds a right positive and a left negative when set. If $`t=0`$, use one special bit to move the starting positive from left to right instead of adding its pair. Use disjoint slots as in the placement construction. Then $D$ equals the Hamming weight, $`k\le n`$ and $`k\le1+D`$. At zero weight $`k=1`$. At positive weight $`3(2D-1)\ge2D+1\ge2k-1`$. Every assignment is promised. Every indicator is constant or a literal of a single bit. The target is OR, whose full alternating coefficient is $`(-1)^{w+1}`$. This proves both lower bounds. With supply the population is exactly $`1+D`$ at every level.

Consequently both degrees are **exactly** $C$ for $`C\le n-t`$. For a power-of-two cap and no supplied faces the binary degree is $`\min(C,n)`$ throughout. A supply can affect the fields differently. These [exact finite examples](ranks.py) use $`n=4`$.

| $C$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Binary, either supply budget | 1 | 2 | 3 | 4 | 4 | 4 | 4 |
| Real, no supply | 1 | 2 | 3 | 4 | 4 | 4 | 5 |
| Real, one supplied | 1 | 2 | 3 | 3 | 3 | 4 | 4 |

## Which answers reveal the bit

**Literal common-half agreement** forces $`D=0`$ or $`1`$, so this margin also forces $`T\le3`$. Every eligible face then reveals the bit by its side. One supplied face gives degree zero. With no supply the degree over either field is one when $`C\gt0`$ and zero otherwise, using $D$ itself and the two one-face examples. In contrast, under the margin alone the supplied left positive above stays fixed across both answers for $`n\ge2`$. For $`D=1`$ the construction can have a positive in each half and a negative on the left. This is a promised input with $`T=3`$. Neither the half nor the vote of an arbitrary supplied face is decisive. This also distinguishes the [printed margin problem](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/result.md), whose observation is a circuit description and whose counting characterization uses conditional probabilities.

At $`L=\Theta(n^2)`$ the [constructed input circuits](profiles.md#independent-positions-for-the-lower-bound) take $`O(n\log(n+1))`$ bounded fan-in gates. Reading the whole seam is polynomial in $n$. At $`L=4\cdot2^a`$, $`n=\lfloor a/2\rfloor`$ for large $a$, they take $`O(a^2)`$ gates and $`O(a^2\log a)`$ bits with wiring. Polynomially many reads in that length leave the no-read degrees unchanged. These are structural statements on synthetic grids. They give no bound on unrestricted access to the printed circuit, absolute coefficient mass or decision complexity. [Evidence and scope](evidence.md) record the checks and open comparison.
