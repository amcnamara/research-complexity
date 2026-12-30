# What a second trace erases

Use [the common table and edge conventions](grid.md). All tests below lie near a single prescribed joining price. Logs are binary. The asymptotic claims involving trace distinctness assume $`b\le n^A`$ for a fixed $A$. The estimates on the columns of a specified array work without this bound.

**Claim.** There is a family of $`2^{\Omega(D\log D)}`$ different boundary traces on one layout with $`f=\Theta(n)`$ free bits. For each trace and **each** of $`t=\Theta(n)`$ original selectors, at least $`\Omega(D\log D)`$ surviving slots have a nonzero mixed column difference between the free bits and the length of one payload chain, with the selector fixed. This remains true using only translated winners from that trace. At counting width their joint span for each selector has dimension $`\Omega(D\log D)`$, even in the kernel of the visible output.

For each ordered pair of different traces in the family, fix **any one** winning translate in the first. For a linear number of selectors, one further row per selector of the second trace prices positively $`\Omega(D)`$ independent mixed coordinates of the first. These are separate tests on the same slots. A variant gives one unrefined row of the second trace for **all** selectors, over fewer template choices. We quantify the actual reuse required below.

## The layout

Use two ordered blocks as in [the visible chains](../../reports/2026-12-30-100827-visible-chains.md#3-a-face-with-many-independent-chains) at `afe712a79fcef49b23a46c522943143dcc62852c`. There is just one selector block and one payload block, so flags and counts are unnecessary. On the base require exactly one of $t$ selectors by the negative squared discrepancy. Require any unused bits to be zero. Leave $f$ free bits and the following payload.

1. Use one long chain of $m$ anchors and $m$ items. For each selector $i$ choose a permutation $`\sigma_i`$ of $`[m]`$ giving an anchor address per item.
2. Use $h$ shorter chains of $d$ anchors and $d$ items apiece. Choose a tag in $`[d]`$ for every item, separately per chain and selector. Denote this short array by $`\theta`$.

One concrete choice takes $`a=\lfloor(n-2)/10\rfloor`$, $t=m=a$, $f=2a$, $`g=\lceil\log_{3/2}(n^A+2)\rceil`$, $`k=g(g+1)/2`$, $h=2k$, $`d=\lfloor a/h\rfloor`$. Then $`t+2m+f+2hd\le n-2`$ and $`\log d=\Theta(\log n)`$. Work at sufficiently large $n$.

For each chain with $l$ anchors and $l$ items use the outer score with tag list $`\tau`$ in the selected mode. For anchor bits $`A_j`$, item bits $`B_j`$ and length $`s=\sum_j A_j`$, this is

```math
 \sum_j (2s+1-2\tau_j)B_j-\sum_{a=1}^l
       (L(a)-L(a-1)) A_a-(2l^2+1)\sum_{a\lt b}(1-A_a)A_b,
 \qquad L(s)=\sum_j[2s+1-2\tau_j]_+.                              \qquad (7)
```

The common pair terms are sums within the anchors and between anchors and items. Conditional linear terms use the selector products. The strict predecessor penalty and telescoping argument of [the grid test](grid.md#tying-four-columns-at-once) now give precisely all prefixes, with $`B_j=A_{\tau_j}`$. Sum over chains. At this boundary price the target winners are the edge and all those base words with arbitrary free bits. Denote a boundary label by $`\alpha=(\sigma,\theta)`$, its target face by $`S_\alpha`$, its trace by $`T_\alpha`$, its row by $`w_\alpha`$, and its strictly positive slots by $`I_\alpha`$. A generic choice below is understood for all rows.

### Why the short arrays distinguish traces

Here is the specialization of [Sections 4–5 of the visible-chain argument](../../reports/2026-12-30-100827-visible-chains.md#4-why-many-indistinguishable-anchors-would-be-expensive). Move the price within a small open patch of the relative interior of the normal cone of $`S_\alpha`$. Avoid the finitely many hyperplanes given by differences of negative vertices outside $`\mathrm{span}(S_\alpha-S_\alpha)`$. Thus all negative winner differences lie inside that span. The patch can be shrunk to keep the negative face fixed. In particular the selector times an item and the selector times its tagged anchor agree on trace differences.

In each mode fewer than $k$ short chains have two distinct selector-anchor readings whose difference is constant on $`T_\alpha`$. Otherwise take one pair $`u\lt v`$ in each of $k$ such chains. Refine to the mode and fix all other chain lengths and the free bits to zero on the base. Keep lengths $`u-1,u`$ in each chosen chain by pinning the predecessor and next bit when present. The raw anchor at $u$ varies independently. It equals the corresponding selector-anchor difference $X$ on these base words. Use the $k$ raw bits as $g$ inputs and all their pair products, imposing each product $z=xy$ by the zero penalty $xy-2xz-2yz+3z$. These are quadratic restrictions retaining the endpoints. On the remaining base use each nonempty subset $J$ of the $g$ inputs, adding its singles and subtracting twice its internal pairs in the $X$ readings, then subtract height. This gives $`-(1-|J\cap U|)^2`$ at input support $U$ and zero at the endpoints.

Every $X$ is constant on the remaining trace. One member minimizing height there therefore wins for all these further perturbations. A maximizer in that trace exists by the edge argument. Translate all retained base words by that member. The common table, after dividing out the final step, gives the squared slacks at width $b$. One extra term supplies the all-ones empty row. This contradicts $`(3/2)^g\gt b+1`$ by [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Their rectangle bound counts disjoint pairs while excluding singleton intersections.

On every other short chain the tags are determined by the trace, since the anchor readings are distinct on trace differences. Even when the long permutations vary with $`\theta`$, any trace can occur for at most $`d^{t(k-1)d}`$ different short arrays. Thus a list of $`d^{t(h-k+1)d}`$ distinct traces is available at fixed long array. More generally, if assigning distinct long arrays from a list, choose a new short array greedily for each until that bound is reached. Indeed each previously attained trace excludes at most $`d^{t(k-1)d}`$ options at the next long array. This gives entropy of order $`D\log D`$ on the logarithmic scale, with no obligation to construct an explicit code. For uniform independent short tags the same exponent bounds the negative log of the largest trace probability at any fixed long array.

## Two residual grids

At any such trace, all zero lengths in the payload leave all selector choices and all free bits. The categorical test [equations (3)–(6)](grid.md) therefore forces $`\Omega(D\log D)`$ slots mixing the selector and the free bits. One can restrict first by penalizing each payload one, and keep just the required selector categories. Use $`p=\lfloor a/3\rfloor`$, $q=f-p$, $`r=\lfloor a/3\rfloor`$ there.

More importantly fix **one** selector $i$ and set all short chains to length zero. Allow all long lengths $`l=0,\ldots,m`$. Within this face the indicator for a length is the difference of consecutive anchors, adjoining one and zero at the two ends. Its product with any free bit is a linear combination of that bit and anchor products. These are available even with other modes present in the original problem because the selector is fixed first. Keep $r+p$ categories by penalizing the excluded indicators. All these operations can keep the edge by base extension. The same $`r,p,q`$ work.

For any $`v\in T_\alpha`$ let $`J_{\alpha i}(v)`$ be the set of slots with a nonzero difference (2) on this length by free-word grid at $v$, allowing all lengths. Let $`J_{\alpha i}`$ be the union over those $v$. A slot absent from the union can depend on both the free word and the negative translate, or on both length and translate. It is additive between length and free word at each fixed translate. The grid proof gives

```math
 J_{\alpha i}\cap I_\alpha=\varnothing,\qquad
 |J_{\alpha i}|\ge rq\log p .                                         \qquad (8)
```

The dimension conclusion follows directly from (6). In the kernel assertion one can read all moment directions on four-corner differences using rows of (1). Prices from any full-dimensional open set suffice, since constants cancel in the differences. Equivalently the moment map on this span takes the linear part of each sum. For just the tested grid, the visible image of its differences is already determined by the length by free-bit readings, of dimension at most $mf$.

Let $`\rho_\alpha`$ be the maximum over physical slots of the number of selectors whose $`J_{\alpha i}`$ contain that slot. Then

```math
 (b-|I_\alpha|)\rho_\alpha\ \ge\ t rq\log p
                  =\Omega(n^3\log n).                                \qquad (9)
```

In particular a representation with $`\rho_\alpha=o(n)`$ on even **one** trace would need $`b=\omega(D\log D)`$. At counting width, for every trace $`\Omega(D\log D)`$ slots must serve $`\Omega(n)`$ selectors each. Indeed discard slots with frequency below half the average lower bound $`t rq\log p/b`$. The rest still have at least half the required incidences, at most $t$ per slot. Across any distribution of the traces this also forces $`\Omega(D\log D)`$ slots to reach such a threshold on a constant fraction of the traces, by averaging once more. These conclusions concern the chosen common factors and hold at any redesign satisfying the corresponding cost hypothesis.

## Separation on one fixed translate

Use the row $`w_{\mu i}`$ obtained at another boundary $`\mu`$ by fixing selector $i$ and all short lengths zero, keeping the edge, all long lengths and the entire free cube. Let $`I_{\mu i}`$ denote its positive slots. With $`P_{\alpha i}`$ the permutation matrix sending the long anchor vector to the item vector in mode $i$, put $`r_i=\mathrm{rank}(P_{\alpha i}-P_{\mu i})`$. Simultaneously for all ordered pairs, selectors and each $`v\in T_\alpha`$,

```math
 \big|I_{\mu i}\cap J_{\alpha i}(v)\big|\ \ge\ f r_i .               \qquad (10)
```

In fact these include $`fr_i`$ independent functions after taking the mixed differences on this grid. If the long template at $`\mu`$ is common to all its selectors, the same statement holds with $`I_\mu`$ in place of $`I_{\mu i}`$.

To see this, take the small open price patch preserving the indicated target and negative faces, as before. For a generic price the span of the column functions with positive row coefficients contains every slack row on that patch. Indeed on a fixed finite column list the slack row is linear there since a fixed negative winner and endpoint suffice. For every subset of the $b$ functions the inverse image of its span either contains the whole price span or cuts out a proper subspace. Avoid the finitely many proper ones, including them for the union of all column grids and $`v\in V`$. This argument from [the trace-directions report, Section 3](../../reports/2026-12-30-103827-trace-directions.md#3-an-ordered-pair-charges-many-coordinates) at `0e3aa4bcd6daa1762d52dabdaf95ee99537e7a60` imposes no continuity condition on the particular factorization. Prices are chosen after it. Include the full patches in the tests.

For each free index $u$ and long item $j$ the quadratic base reading

```math
             x_u (B_j-(P_{\mu i}A)_j)
```

vanishes on the whole indicated target face, including the endpoints. In the common-template case it vanishes already before the selector fixing. Move prices slightly in that direction in the patch. Subtract rows and divide by the signed step. Taking mixed differences on the first grid, with the **same** $v$ throughout, removes the constant and all negative terms. It recovers the mixed differences of $`x_u ((P_{\alpha i}-P_{\mu i})A)_j`$. Taking free changes from zero to unit vectors and length changes between successive prefixes gives the direct sum of $f$ copies of the matrix difference. The coordinates available for this rank are precisely restricted to $`I_{\mu i}\cap J_{\alpha i}(v)`$, proving (10). The negative trace itself need carry no permutation directions for this argument.

### A single list and its cost

Use a list of long arrays with $`\sum_i r_i\gt tm/2`$ on every two distinct entries. The kernel dimension of a difference of permutations is the number of cycles of the relative permutation. Inserting a new letter either starts a singleton or inserts after an existing letter, in the latter case raising rank by one. Thus the enumerator is $`\prod_{j=0}^{m-1}(1+jz)^t`$. A ball through rank $`\lfloor tm/2\rfloor`$ has size at most $`2^{tm}m^{tm/2}`$. Dividing $`(m!)^t`$ by this upper bound gives $`2^{\Omega(D\log D)}`$ arrays by greedy packing, as in [the earlier permutation count](../../reports/2026-12-30-103827-trace-directions.md#2-choosing-the-tests). Match a sublist of that order to distinct traces by the short-array argument.

For each ordered pair, more than a third of the selectors have $`r_i\gt m/4`$. Even at one fixed $v$ the sum in (10) over $i$ exceeds $`ftm/2`$. If $`\rho`$ is the maximum multiplicity of one slot in those intersections, then $`b\rho\gt ftm/2`$. At counting width this requires $`\Omega(D)`$ different slots each reused for $`\Omega(n/\log n)`$ selectors by the same averaging as in (9). In the common-template variant use the packing with just one permutation, giving $`2^{\Omega(n\log n)}`$ templates and $`2^{\Omega(D\log D)}`$ traces per template. They can all be made distinct across templates by reserving a share of the short-array bound per template. Every ordered pair **across** templates now has $`r_i\gt m/2`$ at all selectors. One unrefined boundary deletes $`\Omega(D)`$ mixed slots for every selector of the other, on every one of its translates.

This is an exclusion of complete reuse and a necessary multiplicity under limited cost. The summed ranks do not give cubic width. Independent functions in (10) can recur elsewhere, and (8) involves a union over translates. Neither forces sublinear multiplicity in (9). The [control](control.md) tests the distinction between selector products and the extra payload products used here.
