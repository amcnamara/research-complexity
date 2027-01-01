# Paying the missing vertices of the fixed comparison body

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · Author findings under the stated premises.** Polynomial width remains open. The unrestricted bounds on this particular body are

```math
 \begin{aligned}
  \Omega(d^3\log d)\ \le\ b_*(H)
   &=\min_{\gamma\ge1}\mathrm{rank}_+
       \big[G_x(w)+\gamma(h_H(w)-w^\top z)\big]_{w,(x,z)}\\[0pt]
   &\le \exp(O(\sqrt r\log(r+2))),\qquad
   r=\lfloor n/12\rfloor\ge3,\quad k=3r,\quad d=\binom k2 .
 \end{aligned}                                                       \qquad (1)
```

The [lower bound](volume.md) applies at every positive scale and already on the zero word against boundary-only vertices. It persists [in every neighborhood of each pure price](angles.md) on just the boundary vertices tied at that price, restricting the rows to a tight pair facet through it. The [upper bound](terminal.md) uses a single finite real scale per size and a single factorization on **every** row, word and vertex. It includes vertices that lose strictly throughout, ties and simultaneous gaps tending to zero.

## What is fixed

Use the [direct simplex](../../../../MODEL.md) and exactly the uncentered negative [body](../om-switch-local/local.md) and [comparison list](../om-switch-local/checks.md) at `2173c2fce101ebd5ab06d2ebff9d8ccc6a3b61b5`, with reversed label-pair slots. Here $w$ records pair frequencies for the supplied mixture of masks of size $r$. For a word with distinguished bits $s,t$ and $j$ marked hits the pure loss is $`t(1-s)+(s-t)j+\binom j2`$. It is nonnegative, and the zero word wins everywhere. Its mixture average is $`G_x(w)=a_x^\top w`$. All cone vectors and signed contrasts below are tests of these data. The price family never grows.

Both factors may be redesigned over the nonnegative reals. Lift costs count inequalities with equations free, including lifts with unbounded fibers. No prescribed dictionary, precision, optimizer choice, coefficient continuity or random success condition enters (1). The [model checks](payment.md#1-price-and-controls) give only $`B(n)\le V(C_n)`$ and a comparison to the previous display within one term at the specified fixed order. There is no lower bound here after changing $H$ or for the minimum over bodies.

The [regional review](../om-check-local/review.md) at `9f1847f9ed55d239d322a771bdcab9d1b8062e2c` and [full-winner containment](../../reports/2027-01-01-exposed-list.md) give the starting point. The regional claim permits different local column maps. Full winners alone already admit shared payment. For the lower bound use their pointwise genuine residual premise on actual mixtures. The upper bound additionally uses the retained endpoint identities and pointwise genuine copy at geometric contacts. Both use the stipulated zero-function intermediate data of [Black et al., Hexagon v1, (20), (27) and Lemmas 8.1 and 8.3](https://hexagonmath.org/pdf/2612.00451v1#page=16) as detailed in [SWITCH checks](../om-switch-local/checks.md#what-the-external-input-supplies). The prefix and first-digit examples specify their additional signal assumptions separately. This work does not verify that external premise.

## Exact tests of unrestricted payment

1. **One actual column per vertex.** Every pair of direct word losses is weakly ordered throughout each vertex normal cone. [The extreme columns](columns.md) are precisely one least word at each vertex with its actual gap, up to duplicates. Convex combinations on pure rows extend to every mixture because the support correction is common. This preserves exact width at each dilation.
2. **Centered variation.** Select $`x_z`$ once by the ordering on the whole cone $`N_z`$. Write $`U_z=G_{x_z}(w)`$ at the price in question, which can lie outside that cone. In [the centered test](payment.md#4-centered-variations-on-the-vertices-alone) use these columns as in [the exact reduction](columns.md#1-exact-equality-before-any-change-of-scale). After seeing a dictionary on the vertices, take a signed perturbation of mass and vertex moment zero. It must be nonnegative on every dictionary function vanishing on the winning face and have negative pairing with $`U_z`$. A small multiple added to a full-support law on the winners refutes that dictionary at **all** scales, even allowing signed kernel corrections. Conversely, absence on all closed-cell extreme rows gives a joint refit within $`\mathrm{xc}(H)`$ extra width by an affine correction and interpolation. A witness against one dictionary can disappear on redesign.
3. **Contact.** By [cone duality](contact.md#1-an-exact-contact-condition), $`b_*(H)`$ is exactly the least lift cost of a homogeneous cone containing every actual support graph point, contained in the support epigraph and allowing equality only at vectors where all direct losses are nonnegative. One common scale on finitely many rays handles all positive gaps. This statement needs no comparison premise.
4. **Which faces to separate.** Mark $z$ whenever some loss is negative somewhere on its normal cone. Its part with all signs correct is precisely the zero set of one assigned incoming scale $`A_{i(z)}`$ by [the first violating pairing](marked.md). Only polynomially many scale slots occur. For slot $i$ call $`H^w`$ active when $w$ is an actual mixture and $`A_i(w)\gt0`$. The following is the outstanding **equivalent** question from [the two orientations](affine.md).

> For each slot, can a polytope inside $H$ with a polynomial-size real lift contain all assigned vertices and miss every active face?

The reverse orientation keeps all active faces and excludes the assigned vertices. It requires affine choices of preimages on each **entire** active flow face in one common lift per slot. [Independent CHECK](../om-check-orientations/review.md) at `932c82815f2c61df0954ca4087d3d1f07523c9ca` confirmed the four directions between the first three conditions of [the pinned note](affine.md) at `244684f083b371c33f53cc530d9a22de9fe0dc63` under the comparison and guard assumptions. The guard assignment, additional cube condition and quantitative bounds in (1) were outside that verdict.

Equivalently one [positive integer matrix](marked.md#3-a-single-integer-matrix-including-all-ties) counts the strict branch disagreements plus the assigned inactive-scale flag. Its ordinary nonnegative rank is polynomial. The first missing bound there is polynomial rank with **both** factors strictly positive, or an obstruction to it for these particular lists. This distinction uses [Hrubeš, Lemma 3.12 and Theorem 3.16](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=18).

## What the upper bound uses

The supplied terminating data have many admissible representatives. All of them give the same direct signs, even at exact zeros, by [integer leading terms and contraction](conditional.md#3-one-representative-at-termination). A separate representative can therefore certify each family of words. [Terminal activation](terminal.md#activation-without-repeating-a-lift-on-the-cells) charges each lift just once per copy and length. At genuine contacts it forces the full binary test. On actual mixtures it admits inexact copies by a finite allowance and interpolation of whole preimages.

The upper estimate transfers [SWITCH's trace argument](../om-switch-outer/trace.md) at `d1ce277fa2acc517dd8cf9d358d5faa4d649c3df` with [the shorter depth](../om-switch-outer/charges.md) at `59c81672946b11d903fca46c8842c83dd92fe508`. With cap $`s=\lceil\sqrt k\rceil`$ the depth is $`\lceil7k/s\rceil`$, costing $`k^{O(s+k/s)}`$. The [trace review](../om-check-trace/review.md) at `41e5c62236f68588a1cb318c09f50c37ba3776d3` and [depth review](../om-check-depth/review.md) at `38884242a408962919eee6d5a1d405f4110156ae` concern the source argument and depth. The transfer to all negative vertices of the supplied $H$ in (1) is an author derivation. This supersedes the full-table exponential estimates in [conditional frequencies](conditional.md) and [matching discrepancies](matching.md).

A polynomial bound for the [terminal tests](terminal.md#1-a-sufficient-test-on-binary-terminal-data) would suffice. Their necessity has not been proved. [Variable lists](positions.md) cost $`\mathrm{poly}(k)m^{O(\sqrt m)}`$ on $m$ positions. In particular the joint price is polynomial on all vertices with even one normalized incident point where all but $`O((\log r/\log\log r)^2)`$ singleton frequencies are at least $1/9$. A separate [dimension test](dimension.md) pays every vertex with a correct-sign face of dimension at least $`d-O(\log^2 r)`$. Both claims still use every actual row.

## What lower bounds survive

| Test | Conclusion and boundary |
|---|---|
| [First box control](payment.md#1-price-and-controls) and [earlier exposed example](../om-dual/exposed.md) | Failed translations at both a boundary vertex and a strict loser coexist with width 17 in the box. The earlier adverse dictionary admits one more joint factor. |
| [Standalone inward charges](refit.md) | Every such linear repair costs at least $`(3/2)^{r-2}`$ on selected strict losers alone for large sizes. The same vertices, neighboring boundary vertices and full winners admit a polynomial refit together. |
| [Prefix](prefix.md), [subface](subface.md) and [full face](positions.md#3-the-same-face-on-both-sides) | For $`u=\lfloor(\log r/\log\log r)^2\rfloor`$, an extra test seeing raw pairs and all but $`O(u^2)`$ final rounds can need $`2^{\Omega(u)}`$ inequalities on a single exposed face. Height and suffix are excluded as inputs there. The entire face admits polynomial joint width with the full signals. |
| [Tilted laws](tilt.md) | All vertices incident to the specified neighborhoods cost at most $`\mathrm{xc}(H)+d`$ on the full simplex. A separate interval or demand cap can change the answer. |
| [Support changes](oscillation.md) and [positive entries](interior.md) | At polynomial width, both factors on many common coordinates change exponentially often on one genuine segment. Arbitrarily large prescribed multiplicative swings persist even for a strictly positive restricted table and fixed relative tolerances. That restriction uses boundary vertices which can tie outside the smaller simplex. These regularity limits allow small unrestricted factors. |

Thus the [prescribed dictionary obstruction](../../reports/2027-01-01-completion.md) at `32b999167d52346b7a447e7ddc1fa3ed65c632b4` and [residual cost comparison](../../reports/2027-01-01-residual.md) at `d18d2ad76ada49116deded4b2f97bf459647e19c` are consistent with these refits. The latter counterexample omits pure prices. Neither yields a bound against all factorizations here.

## First missing implication on a smaller list

Here is a quantitative way to combine the results. For sufficiently large $r$ take $`s_0=\lfloor\log_2^2 r\rfloor`$, $`u_0=\lfloor(\log r/\log\log r)^2\rfloor`$. Put $`W_z=N_z\cap\{y:a_x^\top y\ge0\ \text{for every word }x\}`$. In slot $i$ keep just the assigned vertices $`Z'_i`$ meeting all three tests.

* $`\dim W_z\lt d-s_0`$.
* Every incident vector of normalized pair mass one has more than $`u_0`$ singleton readings below $1/9$.
* Some such vector satisfies [the Fréchet inequalities](conditional.md#1-bound-and-coverage) and has a negative direct reading.

Take $E$ to be the union of extreme rows of all closed optimizer cells of the original simplex, before restricting any columns. Let $g$ count the retained binary maxima. With empty ranks zero, set

```math
 \begin{aligned}
   b_i'&=\mathrm{rank}_{++}
     [h_H(w)-w^\top z]_{w\in E,\ A_i(w)\gt0,\ z\in Z'_i},\\[0pt]
   \max_i b_i'-2g-1&\le b_*(H)\le\sum_i b_i'+\mathrm{poly}(r).
 \end{aligned}                                                       \qquad (2)
```

The notation $`\mathrm{rank}_{++}`$ requires strictly positive entries of both factors. For the lower inequality use [the shifted comparison and block bounds](marked.md#2-strict-rank-on-genuine-positive-gap-blocks) and restrict columns. For the upper inequality apply the same block argument just to $`Z'_i`$. On the finite positive rows split one strictly positive product to subtract a small common multiple of $`A_i`$, costing one additional term per nonempty block. Inactive rows use at most $2g$ terms per slot, also covering slots with no active rows. Interpolate **all** entries of the shifted system on each closed cell. At any retained winning contact the shifted inequality forces the corresponding scale to vanish. The restricted contact argument then pays these vertices jointly for all words.

The dimension and position bounds cover failures of the first two tests. For failure of the third, impose Fréchet and nonnegative pairs in the comparison epigraph. Every nonzero contact can be normalized and by hypothesis is safe whenever such a vertex wins. This also covers unmarked vertices. The constant number of resulting factorizations can share the largest of their required dilations by adding the difference times the original gap from a common lift of $H$. This makes the total overhead polynomial and proves (2).

**The vertex restriction is nonempty.** Under the additional [first-digit premise](refit.md#1-geometry-of-the-first-comparison-signals), the retained lists together still contain at least $`\binom{3r}r`$ distinct strict losers for large $r$. Use [the strict contrast](refit.md#2-the-vertices-covered) at $`t=\epsilon`$ for every $`|V|=r`$. Every Fréchet slack, including the singleton bounds, is a nontrivial indicator on masks. None is proportional to this word loss, which takes values one and zero and, for $`r\ge4`$, at least three. Thus each slack is positive on some tight basis mask, so its average is at least $`1/(100(d-1))`$ before the contrast and stays positive afterwards. The word loss is $`-\epsilon`$. Every mode $01$ word on a different label set of this same size is strictly positive there, since the negative pair coefficients determine the cut and the complement has size $2r$. Uniform orientation therefore forces distinct vertices.

At each chosen vertex all pair signs are nonnegative on the cone by positivity at the contrast. Normalize nonzero members to maximum entry one. The [diameter estimate](refit.md#1-geometry-of-the-first-comparison-signals) keeps the chosen word strictly negative on the entire normalized cone, so $`W_z=\{0\}`$. At the contrast the $r-1$ unpinned labels in $V$ have frequencies at most $`(1+\epsilon)/100`$. They remain below $1/9$ after returning any cone member to mass one. Here $`K`$ is the first-digit resolution in the diameter estimate. The diameter changes mass and singleton readings by $`O(1/K)`$ in the maximum normalization, whose mass at the contrast is at least $1/2$. Thus all three tests hold. This counts vertices only. These particular columns already have a polynomial refit together by [the first-round proof](refit.md#4-one-polynomial-refit-with-all-words-and-actual-losses).

**Decision.** Test strict rank on these remaining positive gap blocks. A polynomial bound uniform over the slots suffices. A superpolynomial lower bound must survive arbitrary strictly positive factors. The separate-payment and regularity obstructions above do not show it. The [few-scale result](../../reports/2027-01-01-rays.md) at `3f07cd35403b7eb84a91d60d9029fc0744705f45` changes the body and restricts the true rows. Restriction to those rows alone would require a further coverage argument here.

## Checks and priority

The proofs and their source comparisons are in the linked notes. Eighteen Python controls use exact finite fixtures. Eighteen Lean files contain 110 checked declarations with axiom reports limited to `propext`, `Classical.choice` and `Quot.sound` or subsets. They cover algebraic, finite and inequality steps, including the determinant exponents, transfer of signs, threshold counts and activation. The asymptotic counts, physical cone identifications and full factorization assembly are hand arguments. The controls do not instantiate the external comparison graph.

The [source and index record](payment.md#6-verification) and the individual comparisons include preprint and journal citations, partial academic snapshots through December 2026 and a stale historical index. In particular [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) supplies the disjoint rectangle count for the restricted obstructions. Priority is unresolved. Independent confirmation is limited to the named reviews and their own premises.

```sh
set -e
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
for f in "$d"/*.py; do python3 -B "$f"; done
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in ../"$d"/*.lean; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"; done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
