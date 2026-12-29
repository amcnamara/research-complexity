# How far binary degree can exceed real degree

**Candidate for [mass and alternative](../../../../../../OBLIGATIONS.md).** Supply one arbitrary signed full face, allow no seam reads and require the sign bit only at relative vote margin at least one third. For positive cap $n$ let $`b_n`$ and $`r_n`$ denote the worst exact degrees over the two-element field and the reals in the remaining labelled signed indicators. For $`n\ge2`$ the ratio has

```math
 \boxed{\displaystyle
 \liminf_{n\to\infty}\frac{b_n}{r_n}=\frac34,\qquad
 \limsup_{n\to\infty}\frac{b_n}{r_n}=\frac98.}
```

Every intermediate value is also a subsequential limit. The **finite maximum** is $`6/5`$, attained only at cap nine. The ordering of the fields can be determined at every cap.

## Exact comparisons

For $`n\ge9`$ take the unique power of two $q$ with $`2q\lt n\le4q`$. Then

```math
 \begin{aligned}
 b_n\gt r_n &\iff 2q\lt n\le 9q/4,\\[0pt]
 b_n=r_n &\iff n=9q/4+1\quad\text{or}\quad n=3q+1 .
 \end{aligned}
```

All other such caps have $`b_n\lt r_n`$. Below nine the two degrees agree through seven and the binary degree is smaller at eight.

| Cap $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Binary | 0 | 2 | 2 | 4 | 6 | 6 | 8 | 8 | 12 | 12 | 12 | 12 | 16 |
| Real | 0 | 2 | 2 | 4 | 6 | 6 | 8 | 10 | 10 | 12 | 14 | 14 | 16 |

The quantitative bounds behind the comparison are

```math
 r_n=2\left\lfloor\frac{2n-1}{3}\right\rfloor,\qquad
 \begin{cases}
 b_n=3q & 2q\lt n\le11q/4,\\[0pt]
 3q\le b_n\le7q/2 & 11q/4\lt n\le3q,\\[0pt]
 b_n=4q & 3q\lt n\le4q .
 \end{cases}
```

The real formula is [prior work](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/real.md). The new upper bounds use polynomials that work **simultaneously** at all populations up to the cap. A general closed formula for $`b_n`$ in the short middle interval remains open. The comparison uses only bounds there, plus the value at twelve.

## Grid, observations and promise

Use the [same fixed square](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#setting) of side $`H=9L`$, $`8\mid L`$, $`L\ge128n`$. Split at the vertical midline, use the upper-left to lower-right diagonal, and assign a triangle to the half containing its interior. The left exterior is colour one through height three and zero above. Other exterior vertices are colour two. A full face has all three colours. Its sign is positive in cyclic order $0,1,2$ counterclockwise, negative for the reverse. Write

```math
 (A,B,E,F)=(R_+,L_-,L_+,R_-),\qquad D=A-F.
```

The oriented boundary sum is one in winding units. Hence $`k=A+E`$ positives imply $`B+F=k-1`$ negatives, with $`1\le k\le n`$. There are $`T=2k-1`$ actual full faces. Right positives and left negatives vote one, so $`A+B=D+k-1`$. Require $`[D\gt0]`$ precisely when $`3|2D-1|\ge T`$. Off that promise polynomial values are free, even real nonbits. Cancelling pairs change $T$.

For every legal address and sign of one supplied face, choose a polynomial in the remaining labelled indicators, with separate coordinates for the two signs of every triangle. It must work on all compatible promised grids. Charge the largest multilinear degree, minimizing over those choices. The parameters, address and sign are available before choosing coefficients. The actual population, individual labels, circuit contents, extra witnesses and seam colours are unavailable. There is no randomness and no charge for support size or coefficients. The population can vary across inputs to a **single** chosen polynomial.

## Why the lower tests apply to arbitrary positions

Here is the input to the proof from the [previous parity tests](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/binary.md#two-parity-tests). At $`k=dq+1`$ for $`d=2,3`$ fix one left positive as the supplied face. For the remaining $`dq`$ slots of each sign, take $`A=xq`$, $`B=yq`$. The tests sum over the following pairs modulo two.

| $d$ | Pairs forcing zero | Pairs forcing one | Lower degree |
| --- | --- | --- | --- |
| $2$ | $`(0,0),(1,0),(0,1)`$ | $`(2,1),(1,2),(2,2)`$ | $`3q`$ |
| $3$ | $`(1,0),(0,1),(2,0),(0,2),(1,1)`$ | $`(3,2),(2,3),(3,3)`$ | $`4q`$ |

The first requires $`q\ge2`$ and the second works also at one. Each listed row obeys the margin. The important point is the scope of the sum. Use the [independent position construction](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#independent-positions-for-the-lower-bound) with the same supplied address on all rows. It has four disjoint pools of $`2n`$ possible positions. In each choose **any** subset of the required size. The pulse at height $`6+3i`$ for slot $i$ produces a single selected face at the fixed address and the joined strips produce none. The residue of the seam is unobserved. Thus all products of slices used below occur on actual grids. Every signed indicator restricts to a constant or one membership bit.

Apply the [integral slice projection](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#extracting-counts-without-averaging) in each pool. The coefficient of the empty element of the Bier basis fixes constants and sends a containment monomial of order $j$ on the $s$-slice to a scalar times $`\binom{s}{j}`$, with the scalar independent of $s$. This follows by expanding on the $j$-slice and summing over all $j$-subsets of an $s$-set. The product projection preserves the target on each row. At fixed $k$ the other two counts are affine in $A,B$, so a polynomial of degree $p$ gives products $`C_i(A)C_j(B)`$ of total order at most $p$, where $`C_j(v)=\binom vj\bmod2`$. No division by the size of a slice occurs.

On these rows only multiples of $q$ survive in each order. Dividing both by $q$, the first test sums every product of total order below three to zero and the second does so below four. In both cases three target ones survive. The [earlier Lean proof](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/Parity.lean) checks these last parity assertions. Thus these bounds concern all positions, even though the tables are small.

## Upper estimates and ratios

Write the positive one of $`D,1-D`$ as $`z+1`$. Use $x$ for the number of negatives on the opposite side and $y$ for those on the winning side. Then $`z\le x`$ and the margin gives $`x+y\le3z+1`$. The [inclusive rounding argument](rounded.md#including-the-endpoints) divides all three quantities into blocks of size $h$ and keeps a finite table of the resulting triples. Scaling the binomial orders by the power of two $h$ implements that table on the raw counts. Each order costs at most its value by the [signed indicator lift](cover.md#paying-for-the-observations). The actual formulas use $`B,F,D-1`$ in a fixed order on both sides. The analysis by winning side gives no additional input.

1. With $`h=q/4`$, the [63-term table](tables.md#certificates) costs $`12h=3q`$ for all $`k\le11h`$. This matches the first lower test.
2. With $`h=q/2`$, the [second short polynomial](cover.md#evaluating-the-polynomials) on the negative counts costs $`7h=7q/2`$ up to $`k=6h=3q`$. It reduces the earlier ceiling $`4q`$ even where the exact degree is unknown.
3. For $`k\le4q`$, the bit $`C_{4q}(D-1+4q)`$ already equals the answer, as $`1-4q\le D\le4q`$. The second lower test proves equality when $`n\gt3q`$. [Small-cap certificates](tables.md#remaining-small-values) give the initial cases.

In the first interval compare $`3q`$ with $`2\lfloor(2n-1)/3\rfloor`$. The crossing equality occurs at exactly $`9q/4+1`$. In the middle interval $`2n-1\ge11q/2+1`$, so for $`q\ge8`$ the real degree is at least $`7q/2+2`$. For $`q=4`$ only cap twelve occurs there, with binary degree twelve. In the last interval the real degree starts at $`4q`$ and increases strictly above it from $`3q+2`$ onwards.

For every $`n\ge2`$ the bounds give $`3r_n\lt4b_n`$, $`8b_n\le9r_n+6`$ and $`5b_n\le6r_n`$, with equality in the last only at nine. [Ratio.lean](Ratio.lean) checks the arithmetic from the estimates above for $`n\ge9`$. Since $`r_n`$ diverges, the first two inequalities bound the limiting ratios. Taking $`n=2q+1`$ and $`n=4q`$ realizes the upper and lower limits. More generally let $`n/q`$ tend to $u$ through either exact interval. In the first, $`2\le u\le11/4`$ gives limits $`9/(4u)`$ covering $`[9/11,9/8]`$. In the last, $`3\le u\le4`$ gives $`3/u`$ covering $`[3/4,1]`$. Integer rounding within each interval changes the normalized cap by at most $`1/q`$. The two ranges overlap.

## What the comparison excludes

* A [vote cube with one fixed pair of locations per slot](tails.md) has exact binary degree $`2q`$ throughout $`2q\lt n\le3q`$ when the actual population is known and the worst population is taken. Binary degree on such a cube cannot exceed real degree. Even at **one** population $`k=2q+1`$, freely placed faces raise binary degree to $`3q`$. Insisting instead on a symmetric *completion* of the vote cube costs $`4q`$ there. These are distinct quantifiers.
* The [eight-row obstruction](rounded.md#an-eight-row-obstruction-at-every-scale) gives a sharp test of the coarse formulas. Keeping only winding orders divisible by $`q/2`$ in the stated count coordinates costs exactly $`7q/2`$ for $`5q/2\lt n\le3q`$. The finer unrestricted upper is strictly cheaper through $`11q/4`$. At cap $`3q`$, a simultaneous order-$`3q`$ extension would need some odd winding order under a supplied right negative.
* Literal common-half agreement gives the bit from the supplied address in degree zero. The current margin permits votes and sides to disagree. The same supplied face occurs with opposite answers. No conclusion about all-output search follows.

For $`p=\lceil\log_2(H+1)\rceil`$ the [grid realizations](https://github.com/amcnamara/research-complexity/blob/f21bc0bcdb19fe811e8040e6a709c96f6edc8edd/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gap-degree/profiles.md#independent-positions-for-the-lower-bound) use $`O((n+p)p)`$ bounded fan-in gates and $`O((n+p)p\log(n+p+1))`$ printed bits with wiring, plus $`O(p)`$ bits for the supply. This gives $`O(n\log(n+1))`$ gates at $`L=\Theta(n^2)`$, and $`O(a^2)`$ at $`L=4\cdot2^a`$, $`n=\lfloor a/2\rfloor`$ for large $a$. A decision procedure reading the printed input can inspect and reuse its gates. It can read a complete polynomial-height seam in polynomial time. Neither operation is provided to the polynomial model. The ratio gives no lower bound on coefficient mass or unrestricted input access. [Evidence and next decision](evidence.md) record the verification boundaries.
