# A candidate lifting lemma for bundles of ternary comparisons

## Statement and proof plan

Use rational polynomial calculus from the [degree comparison](../lift-synth/degree.md). For a total search relation $R$ on $n$ bits, take as axioms the literal-product indicators of every subcube on which one fixed answer is valid. Allow linear combinations and multiplication by one variable. Write $`D_{\mathbb Q}(R)`$ for the least degree cap allowing a derivation of one. No Boolean quotient rule is assumed.

**Claim.** For each fixed $`0\lt\alpha\lt1`$ there is a fixed integer $M$ such that for every $`n\ge1`$ and every $R$ with $`D_{\mathbb Q}(R)\gt\lfloor\alpha n\rfloor`$, the [ternary bundle game](ternary.md) with $M$ cells per logical bit requires more than $`2^n`$ physical rectangle-DAG nodes. On all-passing inputs the logical bit is the XOR of the $M$ common bits. On other inputs there is **no correctness condition** in this lemma. The root and both-child covers are still required on the full product. All maps and inferences below are exact. Randomness proves existence of a common restriction, with no error in the game.

This adapts the two-stage proof of [ChatGPT, December 19 draft, §§3–6](https://shmcg.github.io/papers/explicit-monotone-lower-bounds.pdf#page=7) on [McGuire's site](https://shmcg.github.io/#explicit-monotone-lower-bounds) and entropy recoupling from the [December 23 extension](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/AllDegrees.md) at the December 26 pin. Those theorems apply to full Index. The changes below concern a different gadget with incompatible pairs.

Let $`s\le2^n`$, $`D=\lfloor\alpha n\rfloor`$, $`r=\lfloor\alpha n/8\rfloor`$, $q=kn$ and $M=km$. First choose the constant $k$ large in terms of $`\alpha`$, then $m$ large in terms of $`k,\alpha`$. Regard the cells as $q$ blocks of $m$ cells each, $k$ blocks per logical bit.

1. Expose one cell per block. Fix Alice at every unexposed cell to a binary bit. Require Bob to be compatible there, meaning the same bit or a wildcard. After one restriction common to the DAG, every remaining Bob set is a union of ternary subcubes fixing at most $r$ exposed positions. Each unexposed cell contributes a known logical offset. Reverse the names zero and one on both sides of one exposed cell in each affected row to absorb this offset. This permutation preserves ternary subcubes and covers.
2. Choose Alice's remaining $k$ letters per logical bit to have exactly one wildcard and $k-1$ binary letters. The compatible Bob words give complete freedom at the wildcard, and the other common bits are known. A matrix calculation for edges of a Boolean cube allows an overlapping cover to be read as an inference of degree $D$ simultaneously throughout the graph.
3. Derive one at the full root, a contradiction. Both stages process each vertex just once for the relevant restriction or inference list. The estimates depend on the number of physical vertices, including sinks, with no unfolding.

The application to Tseitin uses only the [external rational degree premise](positive.md) on simple cubic expanders. Its linear middle cuts allow a fixed positive $`\alpha`$ small enough for $n=3t/2$ logical edges. The parallel source and host consequence, including their degree limitation, are in [ternary.md](ternary.md).

## 1. A common projection to small ternary subcubes

Let $`\mathcal A=\{0,1,*\}`$. Choose a small fixed number $`0\lt p\lt1/2`$, specified by the channel bound below. Let $`\nu`$ give probability $1-p$ to $`*`$ and $p/2$ to each bit. For a bit $a$, let $`Q_a`$ give probability $p$ to $a$ and $1-p$ to $`*`$. A uniform bit followed by $Q$ has law $`\nu`$.

A selector $g$ specifies, independently in each block, a uniform position and independent fair binary Alice letters at every other position. For a Bob set $B$ define $`B_g`$ to be the set of exposed words of length $q$ having a representative in $B$ compatible with all unexposed letters. Let $`U_g(B)`$ be the union of the subcubes of $`\mathcal A^q`$ of width at most $r$ contained in $`B_g`$, where width counts fixed positions.

**Sampling estimate.** Given $g$, draw Bob $y$ independently by $`\nu`$ on exposed positions and by $`Q_a`$ on unexposed positions with Alice letter $a$. Write $`y_g`$ for the exposed word. For a constant $C$ depending only on $p$, for $`m\ge C`$,

```math
\Pr[y\in B,\ y_g\notin U_g(B)]\le
\Delta=2^q(C/m)^{(r+1)/2}.
```

### The one-block estimate

Take a nonnegative function $f$ of one block with law $`\nu^m`$. At exposed position $j$, for an unexposed background $a$ of $m-1$ fair bits write

```math
F_b(a)=\mathbb E_{Q_a}[f(y_{-j},y_j=b)],\qquad
A(a)=\sum_{b\in\mathcal A}\nu(b)F_b(a),
```

where $`Q_a`$ here means the product on the other cells. Then

```math
\sum_{j=1}^m \mathbb E_a
\left[\mathbf1_{\min_b F_b(a)=0}A(a)^2\right]
\le C\,\mathop{\mathrm{Var}}\nolimits_{\nu^m} f.
```

Indeed the expression at a missing letter is bounded by $`\sum_b(F_b-A)^2`$. Expand $`f=\sum_S f_S`$ in the orthogonal product decomposition into constants and mean-zero one-cell spaces, with $S$ the set of mean-zero coordinates. In $`F_b-A`$ only $S$ containing $j$ survive. In coordinate $j$ the functional is inner product with $`\mathbf1_b/\nu(b)-1`$, of squared norm $`1/\nu(b)-1`$. At any other mean-zero coordinate the averaging map $`h\mapsto(a\mapsto\mathbb E_{Q_a}h)`$ has squared norm at most $p$. Its two outputs have mean zero and difference $p(h(0)-h(1))$, so the mean square is at most $`p\,\mathbb E_\nu h^2`$. Constants are preserved. Distinct $S$ containing $j$ therefore remain orthogonal on the remaining coordinates. Summing the squared bounds gives at most

```math
\left(\sum_b (1/\nu(b)-1)\right)
\sum_{S\ne\varnothing}|S|p^{|S|-1}\lVert f_S\rVert_2^2.
```

One can use $`C=(1-p)^{-2}\sum_b(1/\nu(b)-1)`$. Also $`\mathbb E_{j,a} A(a)^2\le(\mathbb E_{\nu^m} f)^2+p\mathop{\mathrm{Var}}\nolimits f`$. Indeed the exposed coordinate is averaged completely and every surviving nonconstant support gains at least one factor $p$ in squared norm. Consequently, giving weight $m/C'$ to a step with a missing letter and one to other steps, the expected weighted square is at most $`\mathbb E_{\nu^m} f^2`$ for $C'=C/(1-p)$ and $`m\ge C'`$. Use this enlarged constant in $`\Delta`$.

### Sequential histories

Process blocks in a fixed order. For a fixed unprocessed Bob suffix $w$ and each history $h$ of preceding exposed letters or free positions, maintain the probability $`f_h(w)`$ of prefixes assigned that history under the sampled conditional law. Start with $`f_\emptyset(y)=\mathbf1_B(y)`$. Positive mass at a history guarantees that its full indicated subcube can be realized by prefixes of that history at that suffix.

For an old history and fixed suffix beyond the next block apply the one-block estimate to $`f=f_h(\cdot,w)`$. If every $`F_b`$ is positive, append a free position with mass $A$. Otherwise append the respective actual letters with masses $`\nu(b)F_b`$ separately. This preserves the realization statement. In the free case choose any prefix extension giving the desired new letter and use the old realization property at that block word. In the other case the sum of the new squared masses is at most $`A^2`$. The weighted potential

```math
\sum_h (m/C')^{\mathrm{width}(h)}\mathbb E_{w} f_h(w)^2
```

has nonincreasing expectation, using independent $`\nu`$ letters on the unprocessed suffix and averaging over the next selector. It starts at most one. At the end there are at most $`4^q`$ histories. By Cauchy–Schwarz and averaging, histories of width above $r$ have expected total mass at most $`2^q(C'/m)^{(r+1)/2}`$. This gives the estimate. The mass at a split is measured under the conditional law of compatible Bob cells, which is essential to the argument.

### Covering all exceptional pairs

A small average is insufficient when the DAG may select a representative adaptively. The following converts the estimate to a cover by exceptional individual inputs. Use natural logarithms and write $`D(P\Vert Q)`$ for relative entropy in this subsection. All spaces are finite.

Independently at every cell mark it active with probability $1/m$. The row datum $X$ is either an active marker with an exposed letter drawn from $`\nu`$, or a passive marker with a fair bit $a$. The column datum $Y$ is the exposed letter in the former case and a draw from $`Q_a`$ in the latter. Its unconditional law is $`\nu`$. Write $`\lambda`$ for this product law of pairs over all cells, with marginals $`\mu`$ on rows and $`\sigma=\nu^{mq}`$ on columns.

We need a local extra variable $W$ such that $X,Y$ are conditionally independent given $W$. In addition, given $X$, the channel from $Y$ to $W$ must contract relative entropy to the reference law by a factor at most $1/4$. Given $Y$, require the analogous bound from $X$ to $W$. In other words, for each fixed first datum and any distribution $P$ supported on the conditional reference law $Q$ of the second, with the conditional channel $K$, require

```math
D(PK\Vert QK)\le\tfrac14 D(P\Vert Q).
```

Here are details of a construction. Fix $`\epsilon=\theta=1/16`$. Use symbols for forcing the column to a specified letter or for a flexible bit. On an active row set $W$ to force the exposed letter. On a passive row with bit $a$, with probability $`\epsilon`$ force the actual column. Otherwise, for a column equal to $a$ use the flexible symbol for $a$. For a wildcard column use that flexible symbol with probability $`\theta`$ and force the wildcard otherwise. A force symbol determines the column, and a flexible symbol determines the passive row. Thus conditional independence holds.

We use two elementary channel bounds.

* A channel with a common output atom of probability at least $1-u$ on all inputs contracts by at least the factor expressed as $`D(PK\Vert QK)\le uD(P\Vert Q)`$. Split off the common constant channel, retain the independent branch indicator, apply data processing and discard the indicator.
* For fixed $`0\lt v\lt1`$, take a binary input of reference probability $w$ for one. Output one surely on one and with probability $v$ on zero. Its relative entropy contraction coefficient is at most $1/8$ for all sufficiently small $w$. Indeed for a competing probability $z$ write $d$ for binary relative entropy. For $`w,z\le\tau`$ the numerator $`d(v+(1-v)z\Vert v+(1-v)w)`$ is at most $`(z-w)^2/[v(1-w)]`$ by the chi-square bound, and $`d(z\Vert w)\ge (z-w)^2/(2\tau)`$ by its second derivative. Take $`\tau\lt v/32`$. For $`z\gt\tau`$ the numerator stays bounded for $`w\le1/2`$ while the denominator is at least $`\tau\log(1/w)-\log 2`$. These estimates are uniform. Zero denominator is trivial.

Given an active row there is no column choice. Given a passive row the force branch costs at most $`\epsilon`$ and the remaining branch uses the second bound with $`v=\theta`$ and $w=p$, taking the flexible output as one. Choose $p$ sufficiently small once and for all. Conversely given a wildcard column, forcing that wildcard has probability at least $`1-\theta`$ for every possible row. Given a binary column, the only row choices are active with that letter or passive with the same bit. The conditional active probability is $1/m$ since both marker cases have the same column marginal. The force output is the second channel with $`v=\epsilon`$ and $w=1/m$. Thus for large $m$ the required coefficients hold.

The bounds tensorize for each fixed row or column vector. For a product reference law and product channel, expand output divergence by the chain rule, condition on previous outputs and apply the one-cell bound at each coordinate. The expected input divergences conditioned on earlier outputs are no larger than those conditioned on the earlier inputs by convexity, since earlier outputs use just these inputs and independent randomness. Sum by the input chain rule.

Let $U$ be the row event that exactly one cell in each block is active, defining $g$, and the indicated exposed word is outside $`U_g(B)`$. Take the column event $`Y\in B`$. Under $`\lambda`$ their intersection has probability at most $`\Delta`$ by the sampling estimate conditional on the marker counts. We claim that all pairs in the support of this intersection can be covered by exceptional rows and columns of total marginal mass at most $`\Delta^{1/4}`$.

To prove the claim, use the weighted bipartite vertex-cover and fractional matching equality, equivalently the finite max-flow min-cut theorem with marginal capacities. If the maximum packed mass is $`b\gt0`$, normalize a maximum packing to a probability $`\pi`$. Its marginals are bounded by $`\mu/b,\sigma/b`$. Among distributions on the allowed pairs with these marginals take one minimizing $`D(\pi\Vert\lambda)`$. It exists by compactness. Extend by the reference conditional law of $W$ given both inputs, using the product of the cell constructions. Recouple the two inputs independently conditional on $W$, retaining their separate joint laws with $W$. Denote this new joint law by $`\pi'`$. It is still supported on $`U\times B`$ and on the reference support by conditional independence under the reference. Its input marginals are unchanged. With extended reference $`\lambda^+`$, the chain rule, minimality and the two contraction estimates give

```math
\begin{aligned}
D(\pi\Vert\lambda)
&\le D(\pi'\Vert\lambda^+)\\[0pt]
&=D(\pi_{XW}\Vert\lambda^+_{XW})+
D(\pi_{YW}\Vert\lambda^+_{YW})-D(\pi_W\Vert\lambda^+_W)\\[0pt]
&\le 2\log(1/b)+\tfrac12 D(\pi\Vert\lambda).
\end{aligned}
```

For example the first positive joint divergence is bounded by the row divergence, at most $`\log(1/b)`$, plus one quarter of the conditional column divergence. Hence $`\log(1/\Delta)\le D(\pi\Vert\lambda)\le4\log(1/b)`$. This proves the claim, including the trivial zero-mass case. This step adapts the [conditional bridge argument](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCBridge.lean#L83) with a new cell law.

### One selector for the DAG

Process vertices in order with children first. Start with all Bob words available. At vertex $v$ let $B$ be its Bob set intersected with the words still available. Apply the exceptional cover to this $B$. Record the exceptional rows and delete the exceptional columns permanently. At this vertex the new Bob set for selector $g$ will be $`U_g(B)`$ with $B$ taken **before** this deletion.

There is a single selector with both of the following properties.

1. No exposed word with this selector is an exceptional row at any vertex. Indeed the probability of exactly one active per block is at least $`e^{-q}`$, using $`(1-1/m)^{m-1}\ge e^{-1}`$. Conditional on the counts the selector is uniform and every exposed word has probability at least $`(p/2)^q`$. The probability of a selector excluded here is at most $`s(2e/p)^q\Delta^{1/4}`$.
2. Every exposed word has a compatible representative remaining after all deletions. Average over uniform selectors and the conditional Bob law of the sampling estimate. The marginal of Bob is $`\sigma`$, so the deletion probability is at most $`s\Delta^{1/4}`$. Failure for any one exposed word costs at least $`(p/2)^q`$ at that selector. Thus the additional exclusion probability is at most $`s(2/p)^q\Delta^{1/4}`$.

The sum is below one for $m$ sufficiently large solely in terms of $`k,\alpha,p`$. Indeed $`s\le2^n`$, $q=kn$ and $`r+1\gt\alpha n/8`$ in the bound on $`\Delta`$.

Use the preimage of each Alice set by padding with the fixed unexposed letters. The two properties imply a full root since every final representative was present after processing that root. For a pair in a projected parent choose any witness in its pre-deletion $B$ with the required unexposed compatibility. It was still available after every child was processed. The original cover places the pair in a child. At that child the same representative has its projection in the recorded union of narrow subcubes, since the exceptional row is avoided and the column survived that step. This proves the full cover even for incompatible exposed letters. At a sink with passing exposed letters the witness is compatible everywhere. Thus the required output is valid. Absorb the known parity offsets as in the proof plan.

## 2. One low-degree inference from an overlapping cover

For each logical row choose Alice's $k$ letters to have one wildcard, at address $j$, and arbitrary binary background elsewhere. This is an edge $E$ of the binary $k$-cube. There are $`k2^{k-1}`$ equally likely choices, independently per row. A compatible Bob row has a binary letter at $j$, and either a wildcard or the background bit elsewhere. The logical bit $z$ is Bob's bit at $j$ plus the parity of Alice's background, modulo two.

At a fixed Alice choice a ternary Bob subcube $C$ has a logical image $`C_x`$ under the compatibility requirement. The image is empty if any prescribed letter conflicts. Otherwise it is a Boolean subcube fixing at most as many rows as $C$ fixes cells. Each unforced active bit is free, since compatibility is a coordinate condition.

### A diagonal matrix from a partial identity

For $l$ logical rows consider a rational matrix $H$ whose rows are some set $`\mathcal E`$ of $l$-tuples of cube edges and whose columns are all ternary Bob words of length $kl$. At row $x$, on compatible words suppose its value equals $`P_x(z)`$ for a multilinear polynomial of the $l$ logical bits, with **nonzero coefficient of the product of all bits**. Values elsewhere may be arbitrary. Then

```math
\lvert\mathcal E\rvert\le 2^{kl}\mathop{\mathrm{rank}}\nolimits H.
```

To prove this, tensor $H$ with an identity indexed by $l$ binary words of length $k$, called anchors. Take linear combinations as follows, performed independently per logical row.

* At cube edge $E$ take the two anchor copies of the row with signs plus for its endpoint with active bit one and minus for active bit zero.
* For column index an edge $F$, sum over its two endpoints $a$. At anchor $a$ take the column of binary word $a$ minus the column of $a$ with the varying coordinate of $F$ erased to a wildcard.

For a pair $E,F$ the identity tensor retains only common anchors. Disjoint edges give zero. For distinct intersecting edges there is one common endpoint. Its difference with the erased word varies only an inactive letter for $E$. Both words are compatible and have the same logical bit. For $F=E$ the erased terms cancel **as identical columns with opposite signs**. The resulting functional takes the difference at the two binary endpoints. These are statements about the signed column weights for each pair, before evaluation on $H$. Their tensor product is therefore supported entirely on compatible words even when some coordinates agree and others differ. A distinct pair of tuples gives zero. A diagonal pair takes the full difference of $`P_x`$, nonzero up to the signs of the background offsets. Restrict the new columns to $`\mathcal E`$. The resulting diagonal matrix proves the rank bound.

This argument is needed because ordinary Index finite differences at a common binary table need not be supported on compatible pairs.

### Recovering low-degree polynomials

On $l$ free rows consider any fixed partition of **all** ternary Bob words into $J$ parts with indicator functions $`H_j`$. For Alice choice $x$ let $z$ denote the logical word on compatible inputs. Seek rational weights on compatible words so that

* above each $z$ their sum is one, and
* for each part the sum of weights in that part above $z$, as a function of $z$, has multilinear degree at most $d$.

Assume $`0\le d\le l`$. The fraction of Alice choices for which the weights fail to exist is at most

```math
4^l J k^{-d}.
```

If $d=l$ arbitrary representatives suffice. Otherwise use characters $`\chi_T(z)=\prod_{i\in T}(1-2z_i)`$. The second condition is exactly that the weighted sums of $`H_j\chi_T`$ vanish for every $`\lvert T\rvert\gt d`$. For each failed choice, inconsistency of these finite linear equations gives a linear combination of their left sides vanishing at each compatible column with nonzero right side. In particular some function $`f_x(z)`$ with $`\sum_z f_x(z)\ne0`$ agrees on compatible columns with a linear combination of the $`H_j\chi_T`$ for $`\lvert T\rvert\gt d`$. Here $`f_x`$ is given by the coefficients of the first set of equations, one per $z$. Multiply by $`\chi_{[l]}`$. The left becomes a function whose multilinear representative has nonzero full coefficient, since the full character coefficient is $`2^{-l}\sum_z f_x(z)`$. The right uses terms $`H_j\chi_S`$ with $`\lvert S\rvert\lt l-d`$.

Extend each right side to every column by reading the indicated Bob address with an arbitrary fixed value for wildcard, retaining the same signs for background parities. The rows of the resulting matrix lie in the span of at most

```math
J\sum_{i\lt l-d}\binom li k^i \le J2^l k^{l-d}
```

functions of the column. For each product of characters the background contributes only a row-dependent sign. Apply the diagonal bound to this completion and divide by $`(k2^{k-1})^l`$ to obtain the fraction asserted.

### The parent and child cubes

Suppose a width-at-most-$r$ ternary cube $C$ is covered by $J$ ternary cubes $`C_j`$ of width at most $r$. Let $I$ be the set of logical rows touched by fixed cells of $C$, of size $`i\le r`$. Condition on Alice's choices in $I$. If $`C_x`$ is empty there is no inference to make. For each possible logical assignment on $I$ in the image, choose once and for all a compatible Bob representative there satisfying $C$. This leaves $l=n-i$ free whole rows. Assign every remaining Bob word to its first covering cube. This partition does **not** depend on the Alice choices in the free rows.

Apply the weight result with $d=D-i$. Except for a fraction at most $`2^r4^n J k^{-(D-r)}`$ of choices, it works for every one of the at most $`2^i`$ assignments considered, by a union bound. The conditional estimate is uniform in the Alice choices already fixed. For each assignment to $I$, the $J$ resulting polynomials sum to one in the free variables. Multiply each by the literal-product indicator of that assignment to obtain multilinear polynomials of degree at most $D$. Each summand indexed by $j$ is supported on $`(C_j)_x`$ since weights used only compatible words in that covering cube. Summing over the assignments and parts gives the indicator of $`C_x`$. Identities hold as polynomials by uniqueness of multilinear representatives.

A multilinear polynomial of degree at most $D$ supported on a Boolean cube is derivable from its indicator at that same cap. Substitute the prescribed values in the polynomial and multiply the result in the remaining variables by the indicator. This equals the original by multilinear uniqueness. For a nonzero result the degrees add because the variable sets are disjoint. Derive the products monomial by monomial from the indicator. Empty child images have zero summands and may be omitted. Thus the required inference uses ordinary polynomial calculus without Boolean reductions.

## 3. Sharing the choices

List all subcubes of width at most $r$ contained in each remaining Bob set. They cover that set by step 1. There are at most

```math
B=\sum_{j=0}^r\binom{kn}j3^j\le k^r(1+3/k)^{kn}\le k^r e^{3n}
```

possible cubes in total. For each pair of child vertices and each such parent cube covered by the union of their Bob sets, use the two child lists as the cover. Allow the two children to coincide. This covers also the case that only one child contains Alice's choice. The number of requests is at most $`s^2B`$, each with $`J\le2B`$. The preceding failure bound and a union bound give total failure probability at most

```math
s^2 B\,2^r4^n(2B)k^{-(D-r)}
\le 2 e^{6n} 2^{4n+r} k^{3r-D}.
```

For all sufficiently large $n$ depending on $`\alpha`$ this is below one for a sufficiently large constant $k$, since $`3r-D\le-5\alpha n/8+1`$. For the statement including small $n$, use the sharper rank count $`J2^l k^{l-d-1}`$ in the free-row argument when $`d\lt l`$. It follows immediately from the strict summation limit. When $d=l$ there is no failure. Thus one may insert a further factor $1/k$ in the failure bound, giving at most $`2(32 e^6 k^{-5\alpha/8})^n`$. Take the base below $1/2$ and then choose $m$ as in step 1.

Fix a successful Alice choice for the entire DAG. Process all vertices containing it, children first. Derive the indicator of every nonempty projected cube on that vertex's list. At a terminal this is an axiom because a fixed answer works throughout the compatible image. At an internal vertex retain only children containing Alice's choice. The full covers guarantee that the retained Bob sets cover each listed parent cube. For a nonempty parent at least one child is retained. The simultaneous inference above applies to exactly this request. A full-root list includes the unrestricted cube, with image the full Boolean cube. Its indicator is one. This proves the claim.

**Scope of verification.** The inference, restriction and probability estimates are hand deductions. The [external degree result](positive.md) enters only when choosing a hard relation. This is a candidate synthesis, without independent review or formal verification of the global proof.

## Local checks

[Cube.lean](Cube.lean) proves the one-row diagonal and off-diagonal identities with arbitrary incompatible entries, over integers, which suffice after clearing denominators. The free value at the erased active position cancels. Run `(cd lean && ~/.elan/bin/lean ../programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/Cube.lean)` from the checkout root. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B cells.py` in this directory. [The finite check](cells.py) enumerates all nine ternary pairs, 25,248 ordered pairs of tuples of cube edges for $(k,l)=(2,1),(2,2),(2,3),(3,1),(3,2)$, and all 512 two-cell supports at two rational choices of $p$. It tests cancellation of terms at incompatible columns **before** projecting onto logical bits. It also checks the conditional independence and column marginal of one small bridge. The small parameters in these tests do not purport to meet the entropy or final union bounds.
