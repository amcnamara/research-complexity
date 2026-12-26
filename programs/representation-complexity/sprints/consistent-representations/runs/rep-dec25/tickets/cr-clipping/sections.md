# What the outside hits control

SYNTH · `cr-clipping` · `reuse` · candidate hand proof

For $m$ disjoint blocks of $n$ signs let $C$ prescribe one parity per block. Let $`S=\{q\gt0\}`$ for one real quadratic $q$ on all the signs. Count an **outside hit** for each word of $`S\setminus C`$. Define

```math
 B_r=\binom r{\lfloor r/2\rfloor},\qquad b_r=2^{-r}B_r,\qquad
 D=2^{-mn}\big(|C\cap S|-|S\setminus C|\big) .
```

## A transfer at arbitrary interactions

Fix $m$ and let $n$ tend to infinity. If the number $L$ of outside hits satisfies $`L\le 2^{(1-\delta)mn}`$ for fixed $`0\lt\delta\le1`$, then

```math
 D\le \big(\delta^{-m/2}+o(1)\big)b_n^m . \qquad (1)
```

For $`\log(1+L)=o(n)`$ the factor can be taken to be $`1+o(1)`$. At zero outside hits one has the exact bound $`D\le b_n^m`$ at every length. The ratio in the subexponential regime is sharp by the central count penalties. No bound on the coefficients, graph or number of cross terms is needed.

**Proof.** With no outside hits, subtract a sufficiently small positive constant to remove all ties while preserving the event. Apply [the one-cell bound (11)](../cr-two-marks/product.md) to the exponential of the shifted score times a scale tending to positive infinity, with unit cap. Every outside weight tends to zero. The capped inside weights tend to their event indicators. This is a use of the [reviewed full-outside result](../cr-pairing/review.md) at `25c4fde753344fcd173c3b4d536c6317efa3e761`.

Now fix any $k$ coordinates per block with $`0\le k\lt n`$ and write $`r=n-k`$. Among their $`2^{mk}`$ joint assignments, let $h$ occur on at least one outside hit. The proof gives the finite statement

```math
 D\le (1-\theta)b_r^m+\theta\,2^{1-m}b_r,\qquad
 \theta=h\,2^{-mk}\le\min(1,L\,2^{-mk}). \qquad (2)
```

Condition the fair cube on the chosen coordinates. The remaining score stays quadratic, and the parity targets change only by fixed signs. In sections with no outside hit use the previous paragraph. In the other sections fix all but one remaining block. If any fixed parity is wrong the contribution is nonpositive. Otherwise use the [single-parity threshold theorem](../cr-reuse/reuse.md#how-to-compute-a-threshold-bound), giving at most $`b_r`$ in normalized units. The fixed parities are correct on a fraction $`2^{1-m}`$. This proves (2). The same proof for unequal residual lengths $`r_i\ge1`$ uses $`\prod_i b_{r_i}`$ and $`2^{1-m}\min_i b_{r_i}`$, and divides $h$ by the actual number of sections.

For (1) choose

```math
 k=\left\lceil\frac{\log_2\max(1,L)+((m+1)/2)\log_2 n}{m}\right\rceil .
```

Then $`r\ge\delta n-O_m(\log n)`$ and $`\theta\le n^{-(m+1)/2}`$. Since $`b_r\sim \sqrt{2/(\pi r)}`$, the second term in (2) is $`O_{m,\delta}(b_n^m/n)`$. The first term gives (1). Subexponentially many outside hits allow $`r=n-o(n)`$ by the very same choice.

The finite bound uses the projection size $h$ and may be informative even when $L$ is large. The hypothesis on $L$ alone is not automatic. For example, in two blocks with negative counts $i,j$ and odd length $`n=2a+1`$, take

```math
 q=n-2j-2n(i-a)^2 .
```

This selects $`i=a,\ j\le a`$. Prescribe the parities of $`(a,a)`$. The excess in word counts is $`B_n\binom{n-1}{a}`$ by Pascal's identity, a positive constant fraction of $`B_n^2`$ asymptotically. Yet $`L=B_n(2^{n-1}-\binom{n-1}{a})/2`$ has logarithm $`2n-O(\log n)`$ in bits. On this example the [additive case](../cr-two-marks/rectangles.md) works directly. No deduction of the exact bound for unrestricted dense events follows from (2).

## Why a product estimate on each cut fails

The two-draw argument for exponentials uses [a product of weights on opposite sides of a cut](../cr-pairing/induction.md#the-product-step-from-a-row-estimate). A parity split across the cut asks for the **product** of two signs. This differs from specifying two separate parities. Even with exact invariance under the cut flip, strict thresholds can exceed the product of the two local central budgets by an unbounded factor.

Take one block of $`2d`$ spins for even $`d\ge2`$, and flip the first $d$ as a set. Define

```math
 z=(x_1 x_2,\ldots,x_1 x_d,x_{d+1},\ldots,x_{2d}),\qquad
 q=\sum_{i=1}^{2d-1} z_i .
```

The score is additive across the cut, has no field on the flipped side, and is unchanged by the flip. Thus asking for two positive scores in the matched pair, for a positive sum, or just for the first positive score gives the same event. The map to $z$ is two-to-one and preserves whole parity because $d$ is even. Ask for negative whole parity. The event has at most $`d-1`$ negatives in $z$. Its signed excess in word counts is

```math
 2\sum_{j=0}^{d-1}(-1)^{j+1}\binom{2d-1}{j}
 =2\binom{2d-2}{d-1}=\frac{d}{2d-1}B_{2d} . \qquad (3)
```

Each side separately satisfies all single-parity threshold tests at budget $`B_d`$. But (3) divided by $`B_d^2`$ is $`\Theta(\sqrt d)`$. At $`d=4`$ this is 40 words against a local budget of 36. The unsplit budget is 70. To keep a second whole block of $`2d`$ signs, subtract $`2d(j-d)^2`$ where $j$ is its count, prescribing its central parity. This multiplies the three quantities by $`B_{2d}`$. There is no failure of the global inequality on these examples.

The [other failed step](reflection.md#why-the-pairing-step-still-needs-care) concerns replacing two indicators by a threshold on their summed score. It fails even before estimating separate cuts. The two examples isolate different losses.

## A table separating the inequalities alone

There is a finite distinction between an actual quadratic and a table passing a proposed collection of necessary tests. On two triples, list the four even words as $`v_0,\ldots,v_3`$ and the odd words as $`-v_i`$. Write $C$ for even-even. Make an **abstract** table $u$ equal to one on $`(v_i,v_j)`$ except for the four diagonal positions and $`(v_0,v_1)`$. Set it to two at $`(-v_0,-v_0)`$, and zero everywhere else.

* Every strict score threshold passes the ordinary single-parity discrepancy bounds after fixing any coordinates. For a face with $r$ free coordinates, the only nontrivial events are the positive support and the singleton of value two. At $`r\le2`$ the bound is trivial. Freeing one full triple with the other fixed selects at most three words. When both sides have free coordinates there are at most $`2^{r-2}+1\le B_r`$ selected words for $`3\le r\le6`$. Complementation preserves absolute discrepancy for nonempty sets of free coordinates. Testing a smaller subset of free coordinates follows by fixing the rest and averaging.
* All unnormalized weights $`\exp(\lambda u+c)`$ satisfy the full-outside bound (11) for all cells and caps. Ignore the common scale and put $`z=\exp(\lambda)`$. It suffices to discard the nine largest weights of the cell and compare the remaining inside mass with the outside mass. For $`z\ge1`$ and even-even this requires $`5+2z\le47+z^2`$. The other cells retain seven ones, with outside mass at least 48. For $`z\le1`$ every residual mass is at most seven while the outside has at least 36 ones. The full bound also holds after fixing coordinates. On every proper face at most one triple is intact. Sum the integrated single-parity bounds over the prescribed assignments of the smaller block, or use the cell size if neither triple is intact.
* The strict positive set has excess $`11-1=10\gt9`$. At cap one the weight $`64^{2u-1}`$ gives excess $`10-42/64=299/32\gt9`$ when both sides are capped. The full outside term instead subtracts the entire weight $`64^3`$ of the exceptional outside word.

This proves a nonimplication between those test families. It is **not a quadratic counterexample**. The permutation taking the four indices to $`(2,0,3,1)`$ exhibits a perfect parity prediction along a signed coordinate identification, impossible by [the diagonal argument](triples.md). Fixing coordinates alone misses that test.

Run `python3 -B -W error table.py` here. [The exact script](table.py) enumerates the cut examples for half-lengths 4, 6 and 8 and checks 2,660 face and threshold combinations, both cap values and the identifying permutation. The all-scales statement and asymptotic estimates above are hand proofs.
