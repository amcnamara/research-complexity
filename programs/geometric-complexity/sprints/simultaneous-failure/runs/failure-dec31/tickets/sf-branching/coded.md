# Boundary losses outside a shared set of slack coordinates

**MINIMA · Hand argument on actual faces.** One coded face works against every set of $`cN^2/\log n`$ physical coordinates shared between proposed motions. After that set is specified, a list of prices forces almost every motion from any common starting translation to change more than $`c' N/\log n`$ **additional** coordinates on each lift. Even linear combinations of motions individually using few additional coordinates cannot explain a strict improvement at these prices. The list can depend on the shared set. This distinction is essential for the [open cubic decision](../../../../SPRINT.md).

## 1. Quantifiers and charges

Use the [full lift model and losses](persistence.md#1-which-prices-and-which-choices) at `49f00ab2410ec4ae835df61cadaee682dc661c1f`. Suppose $`a+b=o(n^3)`$ for lifts of $Q$ and $`R=C_n+Q`$. Set $`N=\lfloor n/6\rfloor`$. Use the [three coded one-hot banks](../../reports/2026-12-31-103034-coded.md) at `30b7d940e4fe8671704bf25182d850ebc7869a84`. Denote the target face by $F$, the other faces by $`K`$ and $`K+F`$, and the target direction space by $`V=\mathrm{span}(F-F)`$. There is one target column for every triple of anchor labels. All claims concern prices on these whole faces.

Fix $`0\lt\delta\lt1/2`$. On one such face the following holds. Set

```math
 s=\left\lfloor\frac{2^{-30} N^2}{\log_2(n+1)}\right\rfloor,\qquad
 t_0=\left\lfloor\frac{N}{80\log_2(n+1)}\right\rfloor.
```

Choose **any** set $I$ of at most $s$ physical positions across both original lifts. There is a list of $`N^2`$ prices with target minimum zero. For every $`q\in K`$, at all but $`o(N^2)`$ positions its negative gap exceeds $`\delta`$. At each such position the following applies to **all** representatives.

* From $q$ to any negative point with gap at most $`\delta`$, more than $`t_0`$ negative slacks outside $I$ change.
* From $`q+c`$ for any $`c\in F`$ to any positive point with gap at most $`\delta`$, more than $`t_0`$ positive slacks outside $I$ change.
* For either motion the same exclusion holds for the span of all changes each using $I$ and at most $`t_0`$ other slots, even allowing the other slots to vary. More precisely the price is zero on the image of that whole span of differences.

The point $q$ and the exceptional positions can be chosen after the list. Neither the set $I$ nor the list depends on $q$. All lists can be fixed before play, one per possible $I$. The span statement also treats joint differences with cancellation between the two outputs. It concerns the **net** price change in that case.

There is a second assertion about **integral** signs in Section 3. Without requiring the price to annihilate a prescribed span, $`N^2`$ independent triples can force at least $`\Omega_\delta(N/\log N)`$ different near-minimizing negative points. Only $`b=o(N^3)`$ is used for this counting implication on such a face.

## 2. Testing signs on the three banks

Use three vectors $`u,v,w\in[-1,1]^N`$. At a target triple $`(i,j,k)`$ read the cost

```math
 B(i,j,k)=\frac{1+u_i v_j+u_i w_k+v_j w_k}{4}.                          \qquad (1)
```

It is a linear price on the three cross blocks. Use the sum of one entire block for the constant one on the target. The value lies in $`[0,1]`$ by multi-affinity, since on signs it is the indicator of three equal signs. In particular two opposite signs suffice for a target zero. Write $`d_B(q)=B(q)-\min_K B`$.

Assume that in each bank all sign patterns on $l$ designated labels are available, with $`l=\Theta(N)`$. Fix one completion in the cube for each pattern in each bank. One can hold a further label in the first bank at sign one and a further label in the second at sign minus one. Then all triples have a common target zero, regardless of the third label. With no further labels, omit the two patterns constant with the same sign across all three designated sets. Every retained price then has a target zero. Other values of the completions are unrestricted. The original lift supplies the positive table $`B(i,j,k)+d_B(q)`$ on every translated column with the same multipliers and the same preimages across prices, as in [equation (1)](persistence.md#1-which-prices-and-which-choices).

**Trace bound.** At any fixed $`q\in K`$ and fixed $`0\le\eta\lt1/2`$, the number of designated triples of sign patterns with $`d_B(q)\le\eta`$ is at most

```math
                         2^{2l+o(l)}.                                 \qquad (2)
```

The error is uniform in $q$ and the completions. To see this, a family of such triples cannot shatter a set containing $`\rho l`$ labels in **each** bank for any fixed $`\rho\gt0`$ along a subsequence. Suppose it did. Use the first bank's shattered subset as selectors. In each other shattered subset take the largest power of two fitting inside and index those anchors by binary strings $z$. Use the nonconstant signs $`(-1)^{r\cdot z}`$ over nonzero binary $r$, with dot product modulo two. They are unbiased and orthonormal under uniform choice of anchor, by pairing strings differing in a coordinate where the corresponding character is nonconstant.

For every pair of these characters and every selector sign pattern retain one completion in the family. At the tested anchors this is precisely the indicator that both tested signs equal the selector sign. In [the signed score proof](persistence.md#2-charge-on-an-arbitrary-trace) replace the two binary words by independently uniform anchors. Each tested pair is still fair and independent across the two banks. Their products are orthonormal over distinct pairs. The selector signs are uniform and independent for each pair. These are all the orthogonality and frequency hypotheses in (3) there. Thus if $P$ selector labels and $T$ character pairs are used, that inequality gives

```math
 b\ge\frac{(1-2\eta)^2 PT}{16(1/4+\eta/2+\eta^2)}.
```

Here $`PT=\Omega_\rho(N^3)`$, a contradiction. Only the selected anchor columns were scored. Every other column and both negative and positive readings remain fixed.

By [Pajor's strengthening of the shattering lemma](https://web.math.princeton.edu/~nalon/PDFS/shatter2.pdf#page=1), the number of members is at most the number of shattered sets. Indeed split a family by one bit. Every set shattered by the union of the two sections is shattered without the bit, and those shattered by their intersection are also shattered with the bit. Induction and inclusion-exclusion prove the assertion. Here every shattered set has $`o(l)`$ labels in some bank. Counting gives $`3\cdot 2^{2l}\sum_{j\le o(l)}\binom lj`$, proving (2).

This argument also explains which part of the test transfers to [REPLACE's coded parent with free controls](../sf-erasures/coded.md) at `04c96cd3eb5f848fba300d21059a4644eca9c773`. Use actual free control signs, independent under the uniform law on remaining words, and Walsh signs on the one-hot payload bank. This gives [the independent mask conclusion](persistence.md#4-consequences-for-a-branch-and-the-remaining-gap) throughout its prescribed mask histories. Only the three one-hot parent is used in the symmetric triple count.

## 3. From a fixed point to motions chosen after the list

Draw $`N^2`$ independently uniform retained triples from Section 2. At each fixed $q$ the probability of passing $`d_B(q)\le\eta`$ on a draw is at most $`2^{-l+o(l)}`$. Put $`\eta=(\delta+1/2)/2`$ and $`\lambda=1-\delta/\eta\gt0`$. If some adaptive point has gap at most $`\delta`$ throughout a selected sublist of length $M$, any minimizer of the **sum** of its prices has average gap there at most $`\delta`$. Thus it passes the threshold $`\eta`$ on at least $`\lambda M`$ positions.

For arbitrary real completions one can take a vertex of $K$ minimizing that sum. There are at most $`2^a`$ vertices, because their distinct full preimages are faces of the lift restricted by an equation, each specified by tight indices. By a union bound, the probability any such sublist and point exist is at most

```math
                2^{a+N^2-\lambda M(l-o(l))}.                           \qquad (3)
```

For $`M=\lceil\alpha N^2\rceil`$ with any fixed $`\alpha\gt0`$ this tends to zero exponentially in $`N^3`$. This proves the asserted uniform vanishing fraction by taking the best list at each size.

For full sign patterns on all $`l=N`$ anchors, the sum of a sublist has at most $`(4N^2+1)^{3N^2}`$ possible coefficient arrays after scaling by four. Each coefficient is integral and bounded by $`2N^2`$ in absolute value. One fixed minimizer per array suffices in place of vertices. Replacing $a$ in (3) by $`3N^2\log_2(4N^2+1)`$ now permits $`M=\lceil C_\delta N\log_2 N\rceil`$ with $`C_\delta`$ sufficiently large. Dividing $`N^2`$ by $M$ gives the stated lower bound on the number of different points. This part does not require the negative cost to be small. The conclusion counts points. It gives no direct sum of their support sizes.

## 4. A span of motions with a common set of coordinates

Take the visible linear map $P$ from joint slack differences to positive output difference minus negative output difference, extended to the whole coordinate space before the face is chosen. A zero slack difference on equation directions maps to zero since a line has bounded projected image. Taking one input zero tests the other lift alone.

We use the rank estimate of [REPLACE, equations (1)–(4)](../sf-erasures/coded.md#counting-proof) at `04c96cd3eb5f848fba300d21059a4644eca9c773` on the three coded banks of the [supervisor's face](../../reports/2026-12-31-103034-coded.md#1-choosing-the-face). For each bank the anchor rows consist of singles and products against the other anchors. Write $X$ for that matrix on output differences. The spare rows are $`ZX`$ on $V$, for the random binary subset matrix $Z$ of this bank. We can fix the face once so that for all three banks and all $`Pz\in V`$,

```math
 \mathrm{rank}\, X(Pz)\le d|\mathrm{supp}(z)|,\qquad
 d=\frac{40\log_2(n+1)}{N}.                                             \qquad (4)
```

To check the change of parent, fix a support of size at most $`d_k=\lfloor k/d\rfloor`$ and a nonsingular $`k\times k`$ minor on rows $A$ of $X$. Condition on columns of $Z$ outside $A$. The spare equations solve for $`Nk`$ remaining bits as rational functions of at most $`d_k`$ real parameters with common denominator and numerator degrees at most $k$, using the adjugate. One polynomial per attainable string multiplies the appropriate numerator or its difference from the denominator at each bit. Evaluation on one witness per string is diagonal with nonzero diagonal. Thus at most $`\binom{d_k+Nk^2}{d_k}`$ strings occur. All columns of the two slack maps were fixed before drawing $Z$. Over supports, minors and banks the failure probability for rank $k$ is at most

```math
 3(n+1)^{2k+6d_k}2^{-Nk}.
```

Indeed the support choices with dummy padding cost at most $`(n^3+1)^{d_k}`$ and the binomial at most $`(n+1)^{3d_k}`$ for large $n$. Summing tends to zero. The supervisor's avoidance of a prescribed list of at most $`2^{N-1}`$ nonzero directions can still be required, since its failure probability is at most half. Generic exposure subsequently places both actual direction spaces in $V$.

Fix $I$ as in Section 1 and take the following **linear span**, allowing the extra support to vary with each summand.

```math
 W=\mathrm{span}\{Pz\in V:|\mathrm{supp}(z)\setminus I|\le t_0\}.
```

Every cross block of $W$ has maximum rank $`k\le 2ds`$. Indeed a nonzero minor of maximum order $k$ on a linear combination is a nonzero polynomial of degree $k$ in its coefficients. A nonzero monomial involves at most $k$ coefficients. Setting the others to zero preserves that monomial, so some combination of at most $k$ generators has rank at least $k$ on the block. Its support before applying $P$ has size at most $`s+kt_0`$. By (4)

```math
                      k\le d(s+kt_0)\le ds+k/2.
```

For each block there are two subspaces of the corresponding banks, each of codimension at most $k$, on whose product every matrix of the block vanishes bilinearly. As in [the surviving readings argument](../sf-erasures/coded.md#what-an-observer-can-still-read), put a maximum rank matrix in identity block form. Border that block by any other row and column. The determinant after adding a variable times another member vanishes identically, and its linear coefficient is the corresponding new corner entry. All lower right entries thus vanish. The rank-zero case is immediate.

Intersect the two required subspaces per bank. Each resulting space has codimension at most $`4ds\le2^{-20}N`$. Choosing the three signs of (1) inside the respective spaces annihilates **every** element of $W$. The total of a cross block is constant on $F$, so the constant reading in (1) annihilates $V$ as well.

## 5. Exact binary traces after the intersections

We give the detail that permits testing the actual boundary. For a linear subspace $`U\subseteq\mathbb R^N`$ of codimension $`r\le2^{-20}N`$, the section $`U\cap[-1,1]^N`$ realizes all sign patterns on at least $`\lfloor N/16\rfloor`$ coordinates, for large $N$.

For a uniform sign word $a$, simultaneously on every set $`A=\{i:z_i\gt t\}`$ for $`z\in U^\perp`$ and real $t$, we have with probability tending to one

```math
                        \left|\sum_{i\in A}a_i\right|\le N/32.
```

Indeed the sets are positive supports in a space of dimension at most $`r+1`$. A linear dependence of coordinate functionals excludes a pattern on any larger set, by requiring strict positivity on the positive coefficients of a dependence and nonpositivity on the negative ones, reversing its sign if necessary. Hence there are at most $`\sum_{j\le r+1}\binom Nj\le2^{N/10000}`$ patterns by Sauer–Shelah. Each tail probability is at most $`2\exp(-N/2048)`$ by the fair-sign exponential moment bound. Integrating the two threshold indicators for $z$ and $`-z`$ over $`0\le t\le1`$ gives $`a\cdot\mathrm{clip}(z)\le N/16`$, where clipping confines each entry to the interval $`[-1,1]`$. Therefore

```math
 \max_{u\in U\cap[-1,1]^N} a\cdot u
 =\min_{z\in U^\perp}\|a-z\|_1
 \ \ge\ \inf_{z\in U^\perp}\big(N-a\cdot\mathrm{clip}(z)\big)
 \ \ge\ 15N/16 .
```

The equality is finite-dimensional norm duality by extending the linear functional from $U$. The inequality holds in each coordinate for either sign.

A maximizing vertex has at most $r$ unsaturated coordinates, since more would allow a nonzero two-sided perturbation in their support. At most $`N/32`$ saturated signs disagree with $a$. Record the unsaturated set and fill its entries with ones. The resulting binary word is within Hamming distance $`N/16`$ of $a$. There are at most $`2^{N/10000}`$ possible sets of unsaturated coordinates, and each Hamming ball has size at most $`(16\mathrm e)^{N/16}\lt2^{0.35N}`$. For one common unsaturated set the remaining patterns therefore number at least $`2^{0.6N}`$ for large $N$. Another application of Sauer–Shelah gives the claimed trace entirely among saturated coordinates.

Apply this to each bank in Section 4. Reserve opposite signs on one extra coordinate in the first two banks and take $`l=\lfloor N/16\rfloor-1`$ free coordinates in each. Fix arbitrary feasible completions separately for each pattern. These are real and may differ between patterns, precisely the setting of (3). All prices share a target zero. The surviving signed score forces gaps as in Section 1. A move to smaller gap changes the price strictly, so its output difference cannot be in $W$. The positive starting gap is $`d_B(q)+B(c)\ge d_B(q)`$ and the negative one is $`d_B(q)`$. Setting the other input of $P$ to zero proves both individual conclusions for actual slacks.

## 6. Scope, priority and verification

This gives an adversary against one proposed shared set. The protected budget is $`a+b=o(n^3)`$, or $`a+2b=o(n^3)`$ after ordinary padding. Any replacement of either lift is allowed before selecting the face. A cubic charge on the padded pair would imply a cubic charge on the original pair up to a factor two. This argument does not force the new changes to remain disjoint. The test family in Section 5 can depend on $I$, and a coordinate that changes need not become tight. In particular a large mandatory union of changing coordinates on one parent cannot be multiplied by the number of parents.

The role of a fixed point differs from [SHARE's weighted loss on varying translations](../sf-load/boundary.md) at `1552015e1255257964382ed334058d3121de0278`. Here a point is selected after the entire price list and stays fixed across its tested positions. For the geometry compare [Mendelson and Vershynin, Definition 1.1 and Theorem 2.1](https://arxiv.org/pdf/math/0306314) on coordinate projections and shattering at a scale. Section 5 needs full endpoint signs and supplies its own argument. Alongside [the first search](persistence.md#5-evidence-and-replay), I checked the program history and semantic index for cube sections and coordinate shattering. The same local snapshots resolved the preprint but no S2AG corpus ID for it or [the published DOI](https://doi.org/10.1007/BF02786632), leaving reference and citation coverage incomplete. No priority or independent verification claim.

[Coded.lean](Coded.lean) checks the nonnegative fractional loss, two opposite-sign zeros, the union arithmetic for varying supports, the scalar rank absorption, strict price change and the clipping inequality. Six axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The geometric inputs, polynomial rank witnesses, attainable traces, orthogonality and counting deductions are hand proofs. Replay with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-branching
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Coded.lean")
node graph/github_math.cjs "$d/coded.md"
```
