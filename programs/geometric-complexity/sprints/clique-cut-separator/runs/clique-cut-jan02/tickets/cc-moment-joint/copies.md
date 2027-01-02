# A joint direction is necessary even with the negative objective localized

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate method obstruction.** The [one-copy examples](local.md#an-explicit-escape-by-localizing-the-objective) at `ebce4a91eb796188daf5aa7e129117a5fdd7c80d` admit a constant-degree contradiction once the negative objective inequality is imposed on squares. Here are genuine mixtures where that escape fails. Arbitrary generated counts may combine all the copies in one inequality. A short list still needs a direction that is expensive across every balanced split of the varying input bundles. There is also a polynomial construction with enough joint computation.

## Statement

Write $R$ for the [registered mask size](../../../../MODEL.md#the-registered-test) in this note, so the input has $`3R`$ labels. For all sufficiently large $R$ put

```math
 r=\lfloor(R/2)^{1/4}\rfloor,\quad C=r^3,\quad t=\lfloor r^{1/7}\rfloor,
 \quad h=\lfloor r/(12\cdot4096)\rfloor,\quad m=12h,\quad\tau=2^{-50}.
```

On the family below every physical input bit is constant, a source bit or its complement. There are $m$ independent source bits. The inputs may have positive weight on **every** mask. Write $`F_*`$ for the normalized loss. Generate $P$ counts $`a_s`$ from the input, with arbitrary nonnegative integer coefficients on the word bits and an optional nonnegative integer constant. One count may be shared by any number of tests.

Try to exclude a normalized Boolean reading $T$ through degree $`2t+2`$ satisfying

```math
 \begin{aligned}
      T(f^2)&\ge0 &&(\deg f\le t+1),\\[0pt]
      T((-F_*-\delta)q^2)&\ge0 &&(\deg q\le t),\\[0pt]
      T(g(a_s)q^2)&\ge0 &&(\deg q\le t,\ 1\le s\le P),
                       \qquad 0\lt\delta\le\tau/2.                     \qquad (1)
 \end{aligned}
```

This includes the much smaller registered gap. For sound use on the whole grid take $`\delta`$ small enough to retain every strict violation, for example $`1/(4R(R-1)\binom{3R}2\,2^{w})`$ for field width $w$. All such word evaluations survive, by integrality of the counts and the [grid sign bound](../../../../MODEL.md#the-registered-test). Require even the extra four [matrix tests](zero.md#claim) on each count if desired. A count can be chosen after any earlier ones, with complete knowledge of all input fields.

If no reading survives on any family member, split the $m$ sources into two sides of at least $`m/3`$ each, **separately for each slot and copy**, fixed across inputs. As in [the parity price](rank.md#price-statement) at `4987c732cfa54e7ef1f02b5c4abd151c565078c3`, let $`c_{s,b}`$ be a communication bound to produce the record parities of slot $s$ restricted to copy $b$, as two local shares added modulo two. Then

```math
                \log_2 P+\tfrac12\max_{s,b}c_{s,b}\ \ge\ h/16-\log_2 C. \qquad (2)
```

Thus for a polynomial or quasipolynomial list some generated count needs $`\Omega(R^{1/4})`$ communication across **every** balanced split, even for the indicated output parities. A shared protocol for the whole list pays its communication once. Grouping all copies of a given source bit is essential. The square bases grow as $`\Theta(R^{1/28})`$. The communication restriction is compatible with polynomial-size circuits. This gives no lower bound of that kind for an unrestricted lift.

## Genuine arrays

Use $C$ disjoint copies of the clean [array of overlapping groups](probe.md#the-arrays) at `658cdd05704324de0ca5196ceff43f0242de809d` with the **same** graph and source bits. Allocate $`3r`$ labels per copy. Choose one copy uniformly, draw a mask there, and adjoin $`R-r`$ always present labels outside all copies. There is room since $`3rC+R-r\le3R`$. Leave remaining labels unused. Optionally add the uniform law on all $R$-sets at weight

```math
                       \epsilon=1/(1+2^{60}R^2).
```

All singleton probabilities within a clean copy are independent of the bits. Thus each varying field still depends on just one bit. Integer pairs are obtained by scaling the normalized pairs by

```math
                 2^{5m}C(1+2^{60}R^2)\binom{3R}{R},
```

using $`O(R)`$ bits. Use zero second fields for the communication test. With the padding and unused labels set off in the word, the clean loss becomes the average of the $C$ separate losses. Setting bits off is used only to build a surviving reading on a required input.

## Counts that cross the copies

Suppose on one input none of the $`PC`$ restrictions of the generated counts to single copies is [accurate](zero.md#claim). Take the single reading $L$ there for the combined list on the common copy coordinates. Use its tensor product over the copies, restricted to the required degrees. This is normalized and positive on squares since products of positive forms are positive on the full tensor space. The ordinary degree bound embeds in the space with that same bound **per copy**.

The four forms in [the zero-count lemma](zero.md#claim) compose. Write $`M,A,G,W`$ for the unweighted, count, hit and auxiliary forms of one part and $`N,B,H,V`$ for another. The forms for the sum of counts can be taken as

```math
 M\otimes N,\quad A\otimes N+M\otimes B,\quad
 G\otimes N+M\otimes H-M\otimes N+A\otimes B,\quad W\otimes V .
```

Indeed $`g(a+b)=g(a)+g(b)-1+ab`$. Write $`D=M-W`$, $`E=N-V`$, $`J=A-D`$, $`K=B-E`$. The complementary, hit-minus-zero and excess forms of the sum are respectively

```math
 \begin{aligned}
      &D\otimes N+W\otimes E,\\[0pt]
      &(G-W)\otimes N+M\otimes(H-V)+J\otimes B+D\otimes K,\\[0pt]
      &J\otimes N+M\otimes K+D\otimes E .
 \end{aligned}
```

Each is positive by (1) of the lemma. Iterate over all copies and treat a constant as an additional one-point count with its actual zero indicator. Restrict all forms to the monomials of total degree at most $t$. This proves the last line of (1) and even the four-form version. No assumption about the number of copies touched by one test was used.

## Why the objective stays negative on every square

On one copy consider the form for $`F+1/8`$ on polynomials of degree at most $t$, using the inner product from $L$. It lies between zero and $`2r^2`$ times that inner product. Indeed $`g(j)+1/8=(j-3/2)^2/2`$. Use the true clean mask law to average these expressions. Each multiplication by a bit on such a polynomial contracts the norm, since the two complementary parts are orthogonal in degree through $`t+1`$. Thus multiplication by a mask count minus $`3/2`$ has norm at most $`r+3/2`$. All bounds descend through the null space of the form. On the constant unit vector the shifted reading is at most $`1/8-\tau`$.

Take a unit polynomial $q$ of total degree at most $t$ in the product norm. Split it for each copy $b$ into the part constant on that copy and the orthogonal part of norm $`\beta_b`$. Then $`\sum_b\beta_b^2\le t`$. Indeed a product of monomials of total degree through $t$ uses at most $t$ nonconstant factors after orthogonally splitting off the constants. The subspaces prescribed by different sets of nonconstant factors are mutually orthogonal. Their squared weights sum to one.

Use Cauchy for the shifted positive form on each copy tensored with the identity elsewhere. Its value on the constant part is at most $`1/8-\tau`$, and on the orthogonal part at most $`2r^2\beta_b^2`$. The cross contribution is at most $`r\beta_b`$. Averaging, the **unshifted** clean reading on this square is at most

```math
               -\tau+2r^2 t/C + r\sqrt{t/C}\le -3\tau/4                 \qquad (3)
```

eventually. This uses $`C=r^3`$ and $`t=o(r)`$. The same contraction bound gives an upper estimate of $`2R^2`$ on the uniform part. Thus the mixed reading on every such square is at most $`-\tau/2`$. The estimates scale by the squared norm and hold also on null vectors. This proves the middle line of (1).

Consequently nonexistence of a reading implies an accurate restriction for some slot and copy. Apply [the rank proof](rank.md#an-interaction-graph-for-all-splits) to all $`PC`$ outputs. In the notation there $`\sum_{s,b}\sqrt{R_{s,b}}\ge 2^{h/16}`$, which gives (2). Counting restrictions this way **weakens** the bound by $`\log_2 C`$. It does not assume those restrictions were computed as separate gates.

## A polynomial branch on the same inputs

Use the [ordered product rule](overlap.md) at `b2c23059446aac620cb812358bb6dc5762b5322d` after arbitrary relabeling. Decode and test signs and zero first. Subtract the common minimum entry, which recovers the uniform part because a pair in different copies has zero clean entry. On nonzero remainder, remove labels of singleton probability one and ignore those of probability zero. Within the rest take connected components of **positive** pairs. There is one per copy because each copy includes a local always-selected label conditional on choosing that copy, and different copies are never chosen together. Normalize the pairs of each component with mask size $r$. The product rule recovers the law needed in each component from the observed pairs. Absent labels can be appended at zero mass to make $`3r`$ positions per component, then removed from every positive output.

For safety on arbitrary inputs, require $C$ components, check all sizes and laws and compare all regenerated pairs including the common padding. A failed guess may abstain. Each copy uses at most $`1+3r+\binom{3r}2`$ retained masks for its clean part. Adjoin the padding and add the common uniform part via its separate compression to at most $`1+3R+\binom{3R}2`$ masks. The resulting weighted hits reproduce the loss on **every** word. This contradicts (1) already on the constant square. All proposals use exact operations of the [priced construction](overlap.md#physical-costs-and-explicit-inequalities) with $C$ calls at size $`3r`$, one uniform compression at size $`3R`$ and polynomial scans of at most $`3R`$ labels. Input bit lengths after normalization grow by at most $`O(\log R)`$ beyond the field width for the singleton and pair numerators and denominators. Writing the columns costs $`O(R^2)`$ bits per mask and the [weight lift](recover.md#one-lift-and-its-cost) costs $`O(R^2)`$ inequalities per column beyond the generating circuit and cube, with $`O(w+\log R)`$-bit bounds. This is a uniform polynomial branch for the examples. The lower calculation does not assume the generator uses it.

## Verification and comparisons

[Cross.lean](Cross.lean) proves positivity of tensor products from outer products and verifies the full matrix composition, the scalar mixed difference and a scalar monotonicity step. Use [the replay command](probe.md#verification) with `Cross.lean`. The four reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [The finite checks](cross.py), run with `python3 -B cross.py` here, include 3,552 pooled row identities, 225 three-copy tests of the matrix formulas with noncommuting summands, 256 scalar count pairs and 48 parameter checks. These leave the existence of the one-copy reading, the norm estimates, the rank bound and cost claims as hand proofs.

[Earlier stability](../cc-moment/stability.md) at `cf4a3655a3227a1c79067dd0273096eb80b8b154` used independent readings, but required a margin for additional quadratic implications. Here exact square localization can use any generated nonnegative integer count with no margin. The obstruction concerns these counts and the negative objective separately. It permits repeated use of the resulting constraints. It does not cover products between those inequalities, general additional moment implications, arbitrary word branching or an unrestricted separator. Compare separately the [product estimate](local.md) without negative objective localization.

For background [Lee and Mittal, Theorem 2](https://www.cs.columbia.edu/~tl2383/product.pdf#page=6) and [publication](https://doi.org/10.1007/978-3-540-70575-8_55) concern a product rule with bipartite structure and a positive span hypothesis. Here the copies enter a sum of counts and an averaged loss. The proof uses the displayed four-form identity directly. I checked the primary theorem, searched the local index for tensor positivity and products of readings, and inspected limited S2AG and Crossref results under both the publication and preprint identifiers. There was one indexed citation and no references in those results. The [snapshot limits](face.md#verification-and-comparison) apply. I did not reconcile the editions or exhaust the literature. No independent verdict or priority is claimed.
