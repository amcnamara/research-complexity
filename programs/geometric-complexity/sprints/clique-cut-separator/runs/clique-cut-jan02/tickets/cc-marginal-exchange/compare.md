# What the unknown partition adds, and where it stops

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · comparisons for [the conditional test](counts.md) at `ddb9de090ad290c67d2572e7a4a6ad3bf3b6394b`. Write $L(Y)$ for the pair matrix with the singleton diagonal. The first family is covered by the new construction. The second separates two different coverage requirements. The bounds in this note are on specified methods.

## Three hidden cells against fixed background spaces

There are full-support examples for which **exponentially many fixed spaces** are needed if each input must be a member of some one space plus a residual of small rank. This holds with arbitrary real coefficients in the spaces. Their dimensions and the allowed residual rank can both be $o(k)$. The [earlier repeated-scalar test](../cc-marginal-quadratic/background.md#the-private-test-and-its-physical-price) at `86d26dff56527abc07bdb09de8d8ebb6236d8a82` satisfies this condition when its number of backgrounds and rank cap are sublinear. Even its fresh final weights leave all residual columns in one space of dimension at most the cap. Here a single family of hidden **three-cell** descriptions with logarithmic rank suffices.

### Construction

Use [the positive residual](../cc-marginal-quadratic/background.md#a-full-support-family-where-minimum-subtraction-fails) at that same revision. For clarity take $`n=3^l`$ with $`l\ge2`$, $r=2n$, $k=6n$ and $h=15+3l$. In six groups of $n$ labels take all 15 unions of two groups with mass $`L_0=16\cdot 2^h`$ each. Across the groups take one mask per trit position and value, reading the base-three index within each group. On these $h$ masks together put additional masses given by the successive powers of two starting at one. Call this residual $R$. All its pair entries are at least $`L_0`$, all singleton readings differ by their binary records, and $`\mathrm{rank}\, L(R)\le h`$.

Choose a fixed transversal $T$ of the six groups. Let $S$ range over all $2r$-subsets disjoint from $T$. Let $U$ have all pair entries one, a scaled uniform law. Let $`B_S`$ select one uniform marker of $T$ and an independent uniform $(r-1)$-subset of $S$, at total mass $`12r(2r-1)/(r-1)`$. Its pairs read $`2r-1`$ between $T$ and $S$, $`6(r-2)`$ inside $S$ and zero elsewhere. Take

```math
                         Y_S=K(U+B_S)+R.                           \qquad (1)
```

Use $`K=2^{h+257}`$, or any larger power with $`8rK+31\lt 2^W`$ on the registered fields. All entries are integral and have room for common cancellation. The background is positive on all masks and invariant in the three parts $T,S$ and the remainder. The relative residual mass can be made extremely small. The singleton readings of $`B_S`$ on the three parts are $`2r(2r-1)/(r-1),6(2r-1),0`$. Their gaps after scaling dominate the small binary record. Thus all observed transposition classes are singletons.

The [observed count branch](../cc-rational/counts.md#group-counts-of-the-hidden-mask) at `aabdb159be0572738c121f945943f4ce277dc39d` sees one connected covariance component of rank $k-1$. Indeed a linear statistic constant on every mask must have constant coefficients by swaps. Disconnected covariance would give separate component sums of zero variance since their total is fixed. Subtracting the minimum pair reading first also fails. It removes at least $`K+L_0`$ uniformly. The uniform part of the background is gone and $`B_S`$ has zero loss at $T$. The remaining base of $R$ has value $`4L_0`$ within groups and zero elsewhere. Its mass is $`12(n-1)L_0/(2n-1)`$, its singleton sum on $T$ is twice this, and its internal sum there is zero. The small additions contribute at most $`10(2^h-1)`$ to the unnormalized loss. Further uniform subtraction only lowers it. This is a strict violation on a genuine starting array.

### A dimension bound for each space

Let $`D_S`$ be the diagonal indicator of $S$. There is a common fixed matrix $F$ with

```math
             L(Y_S)=F+6K(r+1)D_S+Z_S,\qquad
                          \mathrm{rank}\,Z_S\le2 .                \qquad (2)
```

Put $L(R)$, $K L(U)$ and the marker diagonal in $F$. The contrast on $S$ is $`6(2r-1)-6(r-2)=6(r+1)`$. The remaining two-block matrix has image in the span of the two set indicators.

Choose sets at mutual distance $`|S\setminus S'|\gt 2w`$ where $w$ is the proposed residual rank cap plus two. For $w=o(k)$ we can take $`\exp(\Omega(k))`$ such sets. There are $`\binom{k-6}{2r}`$ choices to start and each selection excludes at most $`\sum_{j\le 2w}\binom{2r}j\binom{k-6-2r}j=\exp(o(k))`$, by $`\binom kj\le(ek/j)^j`$ for positive $j$.

In any one fixed affine space of dimension $b$, subtract $F$ and divide by $`6K(r+1)`$. Write the resulting matrix as $A(z)$ for $b$ real parameters. For every covered set there must be a point $`z_S`$ with $`\mathrm{rank}(A(z_S)-D_S)\le w`$. On rows and columns in $S$, its own matrix has rank at least $2r-w$. At a point for **any other selected set** the same restriction has rank at most $`|S\cap S'|+w\lt 2r-w`$. Choose one minor of order $2r-w$ nonzero at its own point. The resulting polynomials in $z$ are linearly independent by evaluation. Thus this space covers at most

```math
                       \binom{b+2r-w}{b}=\exp(o(k))
```

selected sets for $b=o(k)$. This proves the claim. It allows arbitrary selection from a predetermined family of spaces and even signed errors of the specified rank. It does not bound a space selected by an unrestricted function of the input, a sum across different spaces with large total dimension, or an arbitrary separator.

## A one-pivot obstruction to a single decomposition

Off-diagonal rank alone cannot give (1) of [the exchange argument](span.md). Take $`C=128k^3`$, $`x_i=C+i`$ for $`0\le i\lt k`$ and $`Y_{ij}=x_ix_j`$ on distinct labels. These positive integers fit the grid for every $`k=3r\ge9`$, even using just $`W\ge\binom k2`$. One off-diagonal pivot leaves no off-diagonal remainder. But

```math
 L(Y)=xx^\top+\mathrm{diag}(\tau),\qquad
            \tau_i=\frac{x_i(\sum_j x_j-rx_i)}{r-1}.
```

All these corrections are distinct, by factoring the difference and using $`\sum_j x_j\gt r(x_i+x_l)`$ for any two indices $i,l$. With a single invariant part, its moment matrix has the form $`E\Theta E^\top+\mathrm{diag}(D)`$ with $D$ constant within each cell, by subtracting the within-cell pair value from its singleton value. For a singleton cell put that pair value zero. It follows that

```math
       k-q\le\mathrm{rank}\,\mathrm{diag}(\tau-D)\le 1+q+h.
```

Thus even one pivot can require $`2q+h\ge k-1`$.

### Genuine, by a short list of two-cell laws

In fact these pairs are covered by adding one view per edge, with two cells consisting of the endpoints and their complement and empty core. Use these views independently of the success of the initial guesses. To prove this, scale the example by $`1/C^2`$, writing $y$ for the scaled pairs. Each differs from one by at most $`\eta=3k/C`$. Write $M$ for the scaled total mass and $`H_i`$ for its singleton readings. The uniform law on masks **containing** a given edge reads $1,a,b$ at edges identical to it, sharing one endpoint or disjoint from it, where

```math
   a=\frac{r-2}{k-2},\qquad b=\frac{a(r-3)}{k-3},\qquad
   D_0=1-2a+b\ge1/3.
```

Set

```math
   s_i=\frac{H_i-aM}{1-a},\qquad
   w_{ij}=\frac{y_{ij}-(a-b)(s_i+s_j)-bM}{D_0}.
```

Then $`\sum_i s_i=2M`$ and $`\sum_{j\ne i}w_{ij}=s_i`$ by summing, using $`(k-2)a=r-2`$ and $`(k-3)b=(r-3)a`$. Thus the edge weights sum to $M$ and mixing the given laws at these weights reproduces $y$.

At flat pairs the weights by symmetry are all $`1/\binom r2`$. The changes in $M$ and each $`H_i`$ are at most $`12\eta`$ and $`4\eta`$, respectively, so those in $`s_i`$ are at most $`12\eta`$. Since $`a\le1/3`$ and $`b\le1/9`$, the weight errors are at most $`3(1+8+12/9)\eta=31\eta\lt1/\binom r2`$. Rescale by $`C^2`$ to get a positive mixture. This proves genuineness as well as a limitation of the obstruction. A sum across many views already escapes it.

## Boundary and common controls

The [control replay](../cc-marginal-selected/edge.py) at `444d1c3faa4b2356e69dde18490cc2284ad648cb` and [the allowance check](counts.py) cover the following cases. Extra views can always be included in the same display. Use $`Q=\max(q,4)`$ in its slice and tolerance bounds when adding the views here. This has the same asymptotic price. Keep these additions even on inputs where every pivot guess fails.

* The equal-pair parity laws have four atoms each, so $h=4$ suffices with zero background. A mixture of two masks needs only $h=2$, even with zero rows, overlapping masks or ratio $`1:(2^{257}-1)`$. Different triples at identical pairs cannot change the result.
* At $r=5$ the endpoint $t=2$ in [the controls](../../../../controls.py) is exactly a two-cell invariant mixture of 1,200 masks. Include that fixed partition as well. The strict perturbation of loss $`-2^{-b}/8`$ through $`b=W-20`$ still gives the same true word in every view. At $`t=5/2`$ the minimum is $`1/16`$ but the implied cell count has zero variance at a noninteger mean. This safe nongenuine point can receive either answer.
* For the [four-bit trade](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks) in (2) at `40d790857fd93590e367000b2fee15cab73212bc`, even the **positive** unit neighbor and all orientation ties are covered by a single polynomial list for a fixed placement with at least three markers and $r+2$ fillers. The negative neighbor has loss $-1$ in unnormalized units on its prescribed cut. No orientation bits have to be recovered.

Here are details for the last assertion. Use the [universal tight base](../cc-marginal-coupling/faces.md#integer-pairs-with-reserves-on-every-tight-mask) with weight $`B^{14}`$ per mask, $`B=2^{r^3}`$. Each such mask hits every orientation of the literals, with all markers selected, once or twice. Its marker count plus the sum over variables of the larger of its two polarity multiplicities is at most two. Thus it uses at most four nonfillers. Split this base according to the **exact** nonfiller subset. Every resulting stratum is uniform over its filler completions. Include the view with cells for the chosen nonfillers, remaining nonfillers and fillers, with empty core.

For each of the at most $m$ literal-marker trades of size $`B^{11}`$ and the optional marker-marker trade of size one write the trade as

```math
             e_{uv}+e_{ft}-e_{ut}-e_{vf},
```

with $f,t$ fillers, $v$ a marker and $u$ a literal or another marker. Choose the first other marker and the first $r-3$ other fillers as a common set $A$. Add the masks obtained by adjoining $`\{u,v\},\{f,t\}`$ to $A$, and subtract those adjoining $`\{u,t\},\{v,f\}`$. Their signed pairs are exactly the trade. Both subtracted masks are universally tight.

For each subtraction allocate that much mass **per mask** of its whole stratum from the base. Even if all allocations use one stratum the cost there is at most $`2mB^{11}+2\le B^{14}`$. Remove the one subtracted mask from this allocation. The rest is invariant on four cells, splitting the fillers by membership in the removed mask. Add this view and the pure two-cell views for both additions. Enumerate all eligible quadruples in advance, with empty cores. There are polynomially many choices, including the initial nonfiller sets. The resulting nonnegative mixture has exactly the desired pairs. This gives covered representatives without requiring the [particular law used for reserves](../cc-marginal-coupling/faces.md). The word with negative loss survives in every view by [the common test](counts.md#the-display-of-moments), however the signed fields are padded.


## What remains for the grid

For the sufficiency argument of [the conditional test](counts.md), a short list **computed from the input** must cover the components of some generating measure jointly, allowing a different view per component. Even if the views are freely given as a fixed catalog, quasipolynomially many with polylogarithmic caps cannot do this for all pure inputs. Indeed a unit pure array determines its measure uniquely. Every positive mask must lie on its support, hence equal the given mask. Invariance of that atom forces it to be a union of actual cells. For a fixed nominal view this permits at most

```math
                    2^Q\sum_{j\le4p}\binom kj
```

possibilities by changing at most $4p$ bits of a nominal union. This remains quasipolynomial after summing over the catalog, whereas there are $`\binom kr=\exp(\Omega(k))`$ masks. Of course pure inputs are easy for the input-dependent construction. The counting argument only limits the proposed proof of completeness via one fixed catalog. A short generating measure alone leaves the cost of selecting its views open. A direct bound on the common quadratic reading without such a cover would also suffice. No unrestricted price lower bound, including for an optimized positive shift, follows here.

## Checks and attribution

[compare.py](compare.py) verifies four layouts each at $k=54,162$, checking the distinct singleton records, positive residual pairs, residual rank bound, negative minimum-subtracted loss and rank-two remainder in (2). It verifies the product example at $k=9,12,15,30,60$ up to 1,770 positive edge weights, expanding the law through $k=15$. It also checks the eight tie and positive repairs at $k=15$ by exact pairs. [Compare.lean](Compare.lean) proves linear independence from separate evaluations in the form of the dimension bound, the rank gap arithmetic, the distinctness implication and the diagonal contrast. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The packing, minor choice, mixture and coverage arguments are manual.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-exchange
python3 -B "$D/compare.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Compare.lean")
```

For the fixed-partition count description see [Fontana and Semeraro, postprint, Theorem 5.1 and Remark 2](https://iris.polito.it/retrieve/2f194e60-a60a-4a7e-996f-357ed563e661/ExchBern_jspi_Rev2.pdf#page=27), [journal version](https://doi.org/10.1016/j.jspi.2022.11.005), [preprint](https://arxiv.org/abs/2101.07693). It gives the count representation when the partition is specified. For missing diagonals see [Anderson and Rubin, 1956, Theorem 5.1 and proof](https://digicoll.lib.berkeley.edu/record/112877/files/math_s3_v5_article-08.pdf#page=8), using disjoint rank witnesses. The present completion may be indefinite, with a residual diagonal after stopping. [The price argument](counts.md#paying-for-the-test-on-the-stated-grid) gives the external bit theorem and its use. The proposed additions are the hidden assignment exchange, confinement of possible errors, common moment test for nearby partitions and the comparisons above.

I checked the shared index by terms including unknown partition, fixed background, binary span and exchangeability, with semantic search, and searched public sources for partially exchangeable Bernoulli laws and unknown partitions. Offline coverage includes S2AG CS v2 of 10 November 2026, Crossref to arXiv of July 2026, selected OpenAlex records and arXiv updates through 29 December 2026. The two Fontana–Semeraro identifiers above gave no local S2AG seed. For arXiv 1507.03549 and DOI 10.1137/15M103114X the S2AG lookup gave 23 incoming links and no outgoing references, with one Crossref incoming preprint link. The [earlier diagonal comparison](../cc-marginal-quadratic/background.md#evidence-and-attribution) found 84 incoming and no outgoing S2AG links for Anderson and Rubin. Only samples were inspected. Citation coverage and edition matching are incomplete. Priority and independent review are open.
