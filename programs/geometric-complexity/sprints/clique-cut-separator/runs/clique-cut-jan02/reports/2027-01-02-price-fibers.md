# Different measurements of the same losing price

**Supervisor candidate · [slack](../../../../../OBLIGATIONS.md) · 2 January 2027.** Even if each comparison may read a different high-dimensional linear image of the real price, a small joint payment list must make negative word differences at prices indistinguishable from winning points. Here the observer sees **all exact real values** of the chosen image plus a common list of polynomial signs. The winning point can depend on the image. The losing price, vertex and entry can stay fixed.

This combines the [DENSE simultaneous choice](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/spaces.md#a-simultaneous-choice) with the [polynomial restriction](../tickets/cc-parabola-words/degrees.md) and [star comparison](../tickets/cc-parabola-words/returns.md) at `d2b3322505b0534ef09bf89f997c3b17f1e19f0b`. The new step lets different winning prices give exact agreement on different observations without restricting edge directions of the serving polytope. No independent review of this combination or priority claim.

## Quantifiers

Use the [whole real triple table](../tickets/cc-parabola-defect/heights.md#exact-price) on $N$ labels. Write $p=\binom N2$ and $W$ for the pair marginals of a probability law on triples. The common word $\ast$ has zero loss. Every ordinary binary coloring $x$ has loss $`U_W(x)=1-\tfrac12\sum_{i\lt j:x_i\ne x_j}W_{ij}`$. For an arbitrary nonempty polytope $Q$, take any shared nonnegative columns $F_i$ admitting payments
```math
 \sum_i c_i(W)F_i(x,q)=U_W(x)+h_Q(W)-q\cdot W
```
for every genuine price, every word including $\ast$ and every vertex $q$. Keep all admissible nonnegative payment choices per price. Let $k_q$ count the entries varying with the word at $q$.

Fix $J\ge1$ linear maps $B_j$ on pair space. Affine constants are harmless. Also fix $M$ polynomial tests of degree at most $D$, with signs including equality. For integers $u\ge3$, $s\ge2$, $D\ge0$ set
```math
 n=us^D,\qquad L=\lceil 2n\ln(4JN^3)\rceil .
```
Assume $`M\lt u^{s-1}`$ and for **each** $j$ that the row space of $B_j$ together with the all-ones vector has codimension at least $2NL+1$ in pair space. There is no joint rank bound.

There is one vertex $q$ and a list of $`4\binom u3`$ distinct genuine prices $Y$. At **every** such price, for each $j$ there is a genuine $A_j$ where $q$ wins, $B_j A_j=B_j Y$ and all polynomial signs agree with those at $Y$. At least
```math
                     4\binom u3-\tfrac52 k_q
```
of the prices have this additional property for **every** payment at the price. Some index $i$ with $c_i(Y)\gt 0$ satisfies $`F_i(x,q)\lt F_i(\ast,q)`$ at some ordinary word. In particular $q$ strictly loses at each such $Y$, since the star deficit contains a strictly positive term. Every matching $A_j$ forces zero payment on this index. The index and word may depend on the payment, but the matches work simultaneously for all of them.

Thus one cannot always distinguish a paid negative difference from the prices where its vertex wins, even by picking the map **after** seeing the losing example, entry and word, and using arbitrary functions of its readings and the signs. The map must work against all winning prices. Choosing a different map after seeing the opponent would change the claim. Indeed single-edge maps together recover every price.

## A tight point where none of the tests changes sign

Write $t_e$ for the incidence vector of the three edges of triple $e$. Give each physical label a signed copy of one of $n$ free bits, with both signs present for each bit. A triple containing opposite copies is tight, meaning its loss vanishes for every assignment. Apply the simultaneous choice above to the $J$ augmented row spaces. Its hypotheses use exactly the displayed $L$ and codimension. It supplies one labeling for which **no nonzero element of any of these spaces vanishes on every tight triple**. In that proof the annihilator equations with distinct last pivots leave at least $L$ pivots on each of $L$ first indices after discarding the constant direction. The bound on failure per space is $`(Nn+n^2)\exp(-L/(2n))`$, with missing signs costing $`2n\exp(-N/(2n))`$ separately. This uses the linear algebra of that result. We make no assumption that the spaces cover edges of $Q$.

We refine the labeling until there are $u$ free bits, keeping every old tight triple tight. We need that every test nonzero on the unit price hull is nonzero somewhere on the final tight hull. Here are details of this variant of degree descent.

* Homogenize each nontrivial test by the mass $`\sum W_{ij}/3`$. In the space $V_n$ of constants and square-free pair monomials on sign bits, let $H$ take a pair array to four times its restricted loss, using mass for the constant before restriction. The map is onto since all four signed patterns occur on any three bits. The kernel is spanned by tight triples. Indeed a form vanishing there has a common entry $g$ on opposite pairs by comparing two such pairs. The other entries between different axes are $`-g/2+\epsilon_i\epsilon_j d_{ab}`$ for axes $a,b$ and copy signs $\epsilon$. This follows by summing to $-g$ across each opposite pair. Equal copies of one axis have entry $-2g$ by testing them with an opposite copy. Thus the annihilator has dimension at most $`1+\binom n2`$. This argument still applies after refining the labels.
* For each nonzero homogeneous test $P$ choose $a\in\ker H$ so $`P(a+Tz)`$ is a nonzero polynomial on $V_n$, with $T$ a linear right inverse. Such a translate exists by surjectivity and the direct sum decomposition. Keep any nonzero homogeneous part. Nonvanishing of that part somewhere on a linear subspace suffices for the polynomial by rescaling its argument.
* At a stage with $sv$ axes merge them in balanced groups of $s$ with independent sign changes, giving a substitution $R$ onto $V_v$. For each nonconstant retained polynomial fix one nonzero derivative functional at a point. By [the signed restriction estimate](../tickets/cc-parabola-words/degrees.md#one-signed-restriction) the probability this functional vanishes on $\ker R$ is at most $v^{1-s}$. A nonzero column of its symmetric coefficient array must have support a union of blocks, and for full support its signs must agree up to block signs. Since $v\ge u$, one choice avoids every failure.
* For a retained polynomial of degree $d$ and right inverse $S$, the expansion $`P(b+tSz)`$ on $`b\in\ker R`$ has some coefficient of order below $d$ nonzero as a polynomial in $b,z$. Otherwise $P$ factors through $R$, contrary to the derivative. Fix such a $b$ per polynomial and retain that coefficient in $z$. A nonzero value on a later kernel gives a nonzero value on the composite kernel by choosing a scalar $t$. Constants can simply be kept. After $D$ steps evaluate the surviving constants at zero and unwind. Every original nontrivial test is nonzero somewhere on the final kernel.

The final tight triples span that kernel. Positive combinations contain a relatively open set there, and normalization preserves homogeneous nonvanishing. Choose a unit price $Z$ with positive weight on **all** these triples avoiding every nontrivial test zero and every nonidentical vertex tie on their hull. This is possible by avoiding finitely many proper polynomial zero sets. Fix any winner $q$ there. It remains a winner on a relative neighborhood in the tight hull, including when there are persistent ties. All test signs are stable on a neighborhood in the entire genuine hull.

## Matching and charging

For each three free axes take one physical triple for each of the four relative sign patterns. For its vector $t_e$ and each $j$ there is an affine combination $H_{je}$ of final tight triples matching $B_j t_e$. Indeed the augmented map has the same image on the linear span of tight triples as on the full space by the initial annihilator test. The all-ones coordinate fixes mass. Use one sufficiently small $\eta\gt 0$ throughout and set
```math
             Y_e=(1-\eta)Z+\eta t_e,\qquad A_{je}=(1-\eta)Z+\eta H_{je}.
```
Positive tight weights absorb every negative coefficient. The preceding neighborhoods and finiteness give all matches and winners. The restricted losses of $Y_e$ are exactly $\eta$ times the monochromatic bits.

On any row lacking the additional property choose one payment with no paid negative difference. Subtract the star at $q$ and replace every column difference by its positive part. This gives a shared nonnegative factorization on those rows of width at most $k_q$. Each retained row has $2^{u-2}$ positive entries. By the [four-pattern count](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md#the-cubic-charge) a positive rectangle covers at most $`5\cdot2^u/8`$ entries. Indeed each connected component of the triples fixes its relative signs, and $`8\binom v3\le5\cdot2^{v-1}`$ for component sizes $v\ge3$. The resulting row limit is $5k_q/2$.

## Direct scope and limits

Use a fixed core of $r-3$ labels and $N=2r+3$ outsiders in the [checked direct restriction](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-edges/review.md#i-cost-in-both-directions). With the core bits off, mode $01$ gives precisely the indicated losses. Retain the common all-zero word. Scores on the core restriction are affine in the outside pair readings, so the sign degrees do not grow. Measure rank **after** this restriction. The proof works with all original vertices, including coincident restricted scores, because only finiteness and the exact deficits are used. It preserves the one joint witness, all real mixtures on the restriction, winners, ties and strict losers. The binary grid is unchanged.

For polynomial $J,M$, fixed degree and each map missing a fixed fraction of the directions, take fixed sufficiently large $s$ and $`u=\Theta(N/\log N)`$ with sufficiently small constant. Avoiding every collision would cost $`\Omega(N^3/\log^3 N)`$ word-varying products. **There is no requirement that a general lift avoid collisions.** A losing payment can simply vary between points with identical observed values. This is a restriction on a comparison argument. It gives neither a direct lower rate for unrestricted $B$ nor a separator construction. The [single projection in GLUE](../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-glue/fiber.md#common-projected-moments) determines the optimizer list, a different hypothesis.

[Exact checks](price_fibers.py) cover 7,588 separate coordinate matches with a common tied vertex losing on the moving rows, 1,672 pattern tests and 26,439 set partitions. They illustrate the matching step with explicit opposite pairs and three signs, without testing large-parameter existence. [Five Lean statements](PriceFibers.lean) check scalar matching, strict loss, positive-part payment and the count at trust zero. The two selection arguments and the general geometry remain hand proofs. Use `python3 -B` on the script and [the trust-zero invocation](../tickets/cc-adversary-canonical/parity.md#provenance-and-checks) on the report file.
