# Many partial readings at one exact score for two products

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · limit of [retaining profiles](profiles.md) at `312f9ec34ff095f26f7e377115269b4b2e3755d9`. Even on sums of **two individually genuine positive products**, with the true rank-two completion and the exact projected sum of a minimizing cut supplied, retaining every distinct extendible profile can cost $`\exp(\Omega(\sqrt k))`$ at a single boundary. This applies in every order of the whole endpoint pairs below. There is also a polynomial separator on a family including these examples, by extracting and testing product columns directly from the observed pairs.

## A product concentrating the minimum on orientations

Use an even side $p\ge4$, $`m=p^2`$, $r=2m$, $k=3r$. Index the $m$ endpoint pairs in [the geometric example](tiers.md#masks-and-masses) at `df67f2b8aba40f11d42243405a7b66c8bc488557` in row-major order in a square. Retain $`x_i=(4r)^{m-i}`$, $`T_i=\sum_{j\gt i}x_j`$, $`X=\sum_i x_i`$, $`e=1/(r-1)`$ and $`f=2r-1`$ fillers. Write $`A=\sum_i x_i^2`$. A cut selecting the marker, one endpoint of each pair and nothing else is called an orientation. Let $x$ denote the full factor vector, repeating each endpoint weight twice and using marker and filler factors

```math
             rX\le q\le4rX,\qquad c=\frac{(r-3)X+(r-2)q}{f}.
```

Use the first four rows of the cited mass table with this $q$. Their endpoint readings still agree with $`xx^\top`$ on every incident edge. Their total mass with the marker is at most $`2qX`$, by summing $`2qx_i-e x_i^2+x_iT_i`$. If their reading between the marker and any given filler is $b$, add marker-only mass $`f(qc-b)/(r-1)`$, again choosing the remaining fillers uniformly. This exceeds one since $`c\gt 2X`$. Now the only unmatched edges are the filler pairs, by a constant difference.

Every mask used so far meets every orientation once or twice. A uniform filler-only law of unit mass has loss one on every orientation, and supplies constant positive filler pairs only. Thus the exact mass to add to match the product is the unnormalized loss $`F_1(q)`$ of that product on an orientation. For a general product with factor sum $V$, selected sum $t$ and selected sum of squares $s$, the loss is

```math
             \frac{V^2-\sum_i x_i^2}{r(r-1)}-eVt+t^2/2-(1/2-e)s ,
```

where the sum here uses **all** labels. Here $`eV=t=X+q`$, $`s=A+q^2`$, so

```math
      2r(r-1)F_1(q)=(r-1)(r-2)(X^2-A+2qX)-2A-2fc^2 .             \qquad (1)
```

It is positive on the left endpoint and negative on the right. Indeed $`(r-1)(r-2)\ge 7r^2/8`$ and the term $`2fc^2`$ is at most $`1.1r^3X^2`$ on the left and at least $`14r^3X^2`$ on the right for $r\ge32$. Bisect $`B=4k+4(1+\lfloor\log_2 X\rfloor)`$ times retaining a nonnegative left endpoint and a negative right endpoint. Use the final left endpoint. The interval length is $`3rX/2^B`$ and the derivative of $`F_1`$ has magnitude below $`100 k^2 X`$. Hence

```math
                  0\le F_1(q)\lt 2^{-2k},\qquad
                         Lx\text{ integral for } L=f2^B .
```

This proves genuineness. Moreover, every other cut has loss at least $`1/(2(r-1)2^f)`$ on the unscaled product. In fact every individual mask in the first five strata has at least that much mass by $`T_i\lt x_i/(4r-1)`$ and the bound on the marker-only mass. To hit every marker-only mask once or twice forces the marker. Without it at least $r+1$ fillers would be necessary to hit all those masks, allowing a hit of at least three. With it at most one filler is allowed. A selected filler excludes every endpoint by the marker and single-endpoint strata using that filler. Then the two-endpoint stratum avoiding it is missed. With no fillers, the unmarked and marked versions of each endpoint pair force one endpoint exactly. This proves the gap to nonorientations, which exceeds $`2^{-2k}`$ after subtracting the orientation loss.

## A second product for balance

For $`1\le i,j\le p`$ put

```math
     \delta_{ij}=\frac{k^i+k^{p+j}}{k^{2p+13}},\qquad
           v_{ij}^\pm=1\pm\delta_{ij},\qquad
          v_M=1,\quad v_F=\frac{(r-3)m+1}{f}.
```

The two endpoint factors in each pair are indicated by the signs. The marker and each filler use the last two values. The sum is $`V_0=(r-1)m+2`$. This product also has a genuine law for all sufficiently large $p$.

First set the perturbations to zero and subtract the constant pair reading $`\rho=k^{-4}`$. With $`n=r+1`$ nonfillers the remaining mass, nonfiller singleton sum and nonfiller ordered pair sum are

```math
 u=\frac{V_0^2-n-fv_F^2-k(k-1)\rho}{r(r-1)},\qquad
 s=\frac{n(V_0-1-(k-1)\rho)}{r-1},\qquad a=n(n-1)(1-\rho).
```

Use uniform masks conditional on $0,2,4$ nonfillers, with masses

```math
           u-b-c',\qquad b=(3s-a)/4,\qquad c'=(a-s)/8 .
```

Divided by $`r^2`$ their limits are $`1/16,1/8,1/16`$. They match all three readings and hence all pair classes, by fixed mask size and symmetry. Add the perturbation of the product to the reserved constant reading. Its maximum change is at most $`2k k^{-12}+k^{-24}\le\rho/(128 k^2)`$. The [positive edge mixture](../cc-marginal-exchange/compare.md#genuine-by-a-short-list-of-two-cell-laws) at `63d018f987a269c5c91eaf36670ec80cd3d303cc` applies to this remainder after dividing by $\rho$. Its weight error is at most $`31/(128 k^2)\lt1/\binom r2`$, giving full support.

Write $`\sigma_{ij}\in\{-1,1\}`$ for the orientation signs and $`z=\sum_{ij}\sigma_{ij}\delta_{ij}`$. The selected sum and sum of squares on this product are $`m+1+z`$ and $`m+1+\sum_{ij}\delta_{ij}^2+2z`$. Since $`eV_0=m+2e`$, the loss is constant plus $`z^2/2`$. Zero imbalance means exactly that **all row and column sums of signs are zero**. The base $k$ digits in the signed expansion have magnitude at most $p$, so the largest position with a nonzero coefficient dominates all lower ones. The same argument works for differences with coefficients bounded by $2p$.

## One projected value and many profiles

Take the observed entries off the diagonal of

```math
           M=K (Lx)(Lx)^\top+(Qv)(Qv)^\top,\qquad
                     Q=f k^{2p+13},\qquad K=Q^2 k^{12}.           \qquad (2)
```

The entries are integral with $`O(k\log k)`$ bits. Thus they fit with room for cancellation at $`W\ge(\binom k2)^2`$ for large $k$. Each unscaled second-product loss is between zero and $`2k^5`$ by its mass and the maximum of the mask loss. The first-product gap multiplied by $`K L^2`$ exceeds $`2Q^2 k^5`$. So the minima are **exactly** the balanced orientations. They exist by alternating signs in two-by-two blocks. Full support of the second product makes this minimum positive. The ties are between minima, with zero difference, and need no tolerance. All have the same size and the same $`M\mathbf1_S`$ because both selected sums are fixed. The positive diagonal has at least $m$ occupied bins, as the first coordinate dominates at every endpoint and changes by a factor $4r$ between successive levels. A second completion of rank at most $h$ can change at most $h+2$ entries of that diagonal.

Fix the marker and fillers to their common settings. Split the endpoint pairs into a past set $H$ of between $m/3$ and $2m/3$ whole pairs and the rest. The first-product sum in the past is fixed. The profile on remaining labels, as in [the merging rule](profiles.md#filtering-and-retaining-prefixes), distinguishes every distinct $`\sum_{ij\in H}\sigma_{ij}\delta_{ij}`$ because each remaining second factor is positive.

Color cells by membership in $H$. As long as both colors remain, take a cell of each color and enclose them in a two-by-two square, extending within the remaining rows and columns if necessary. Remove those two rows and two columns. Each step removes at most $4p$ cells, so there are at least $p/12$ mixed squares with disjoint row and column sets. Complete these row and column pairs arbitrarily to partitions of the rows and columns, giving a tiling by two-by-two blocks. Choose alternating signs on every block and freely flip each chosen mixed square. All choices are balanced. Restricted to $H$, each mixed square has nonzero signed sum on at least one row or column, since zero on all would force its four membership bits equal. The corresponding digit positions are disjoint across mixed squares. Thus there are at least $`2^{p/12}`$ distinct profiles, all extendible to global minimizers at the very same projected value.

This applies to every ordering in whole-pair groups of size $o(m)$, since it must cross such a boundary. Even fixing a bounded number of initial sites leaves a subfamily with at least $`2^{p/12-O(1)}`$ distinct profiles by pigeonholing on their choices. Their projected sums agree after removing common initial choices. Every site varying on the subfamily is uncertain under the first-order test. Its two settings occur at actual minima with positive deletion cost and nonnegative addition cost. Removing other fixed sites preserves the differences on varying future sites.

For example, consider the implementation listing all choices in each bounded group and using only the [specified score filters, local comparisons and merging](profiles.md#filtering-and-retaining-prefixes). For each boundary profile take the first global minimum giving that profile. An earlier local switch or merge improving the value or the tie order would yield another global minimum or better by keeping the suffix. All minima are balanced. With the suffix unchanged the partial signed sum must be unchanged, contradicting the canonical choice for that boundary profile. The range filters always retain a true continuation. Hence the cap can overflow even with those local comparisons. This is a limitation of retaining these distinct readings. It leaves open other pruning, cuts through pairs, other records of the suffix, general lists of views and unrestricted real lifts.

## Escaping by disjoint contrasts

There is a different polynomial branch when each product can be isolated. Suppose on distinct labels

```math
              Y_{ij}=\sum_l u_{li}u_{lj}
```

with nonnegative factors, each product individually genuine. Suppose for each nonzero summand there are three contrasts with disjoint supports of size at most $g$ each, entries in $`\{-1,0,1\}`$, with nonzero dot product on that factor and zero on all others. These triples can differ between summands. No factor, diagonal, contrast or law is supplied.

List all such support and sign triples, testing only their disjointness and size initially. For each distinct edge $i,j$ choose two different contrasts $a,b$ of the triple, with $i$ outside the support of $a$ and $j$ outside that of $b$. There is always such a choice. Form

```math
                     Z_{ij}=\frac{(Y a)_i (b^\top Y)_j}{b^\top Y a} .
```

Only observed edges occur. Reject the slot for any zero denominator. Use one ordering of each edge and reflect it. For a true isolating triple the denominator is the product of two nonzero projections and the ratio gives the desired product exactly. For **every** slot require the [rank-one branch](prefix.md#observable-procedure) at `1d438a85de3bac4dca4797f5842d0858dc4775db` on these rational readings, invalidating zero slots too. Every surviving column has nonnegative pairs, positive mass and nonnegative loss at every cut. Individual genuineness is only used to guarantee the intended slots pass.

Normalize these columns to mass one and pool across all triples. Require nonnegative weights reproducing the original array. This is sound by linearity and includes every promised sum by taking its component masses. Zero works by zero weights. One can also include arbitrary other valid columns, such as the uniform orbit columns of [the exchange proof](../cc-marginal-exchange/span.md#one-sound-system) at `63d018f987a269c5c91eaf36670ec80cd3d303cc`.

For $`d=\binom k2`$ let $C$ count slots, at most $`(2k+1)^{3g}`$ before additions. Clear each ratio using the product of the positive absolute denominators in its slot, then normalize by its cleared total edge sum and multiply by $`\binom r2`$. Use denominator one and zero readings for invalid slots. A second common denominator, the product of all slot denominators, and every resulting integer coefficient have bit length $`B'=O(1+Cd(W+\log k))`$, enlarging the constant for fixed-size orbit formulas if present. This denominator is computed from the bits. To match the pairs, compute its product with the signed inputs by gates as well. The rational product tests use the first cleared arrays, whose widths are polynomial in $k,W$. With $G$ two-input AND gates for the generation and $`0\le w\le d(2^W-1)`$ times the validity bit for each weight, the cited bit gating costs at most

```math
                       2N+4G+(2+4dB')C
```

inequalities. Generation, gate count and bit lengths are polynomial in $k,W,C$ using padded fixed loops. In particular constant $g$ suffices for polynomial cost and polylogarithmic $g$ for quasipolynomial cost. The only continuous choices needed here are column masses and their gated copies.

In (2) subtract the two endpoints of one pair to kill the geometric factor. To kill the second factor subtract the indicator of one entire pair from that of another. There are three disjoint instances of each, all nonzero on the desired factor. Hence $g=4$ suffices. This example distinguishes the price of keeping every extendible profile from the cost of separating this family. It does not resolve general sums of two nonnegative products, even when both summands are genuine.

## Checks

[balance.py](balance.py) checks the two masses and gap estimates, the integer widths and the exact projection readout with access limited to distinct pairs. It compares both reconstructed products against all 4,560 pairs at side four and 120 sampled pairs at each larger size. The tested triples are the designated successful ones. It checks 40 random splits each at side $4,6,8,12,16$, with minimum exhibited profile counts $2,4,8,32,256$ respectively. It also enumerates all 90 balanced orientations at side four. [Balance.lean](Balance.lean) proves (1) after substitution, cancellation of the linear term in the second loss, the three-stratum identities, the mixed-square test and detection of different partial readings. Lean 4.19 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The full construction, counting and price are hand arguments. Priority and independent review are open.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-diagonal
python3 -B "$D/balance.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Balance.lean")
```
