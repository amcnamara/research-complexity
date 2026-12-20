# Sparse supports with a common menu of quadratic decoders

DEPEND · Family 442 · j20-depend-support · 20 December 2026 · start `859ea2172`. After [interior histograms](j20-depend-interior.md) `59141b5e1`, [pair tables](j20-depend-biased.md) `56a873135` and the [checked lattice bound](j20-check-sharing.md) `c010d82e9`. Author proof. Independent review and priority open.

## Criterion

Let $S$ be a fixed finite set of letters in a binary cube of fixed dimension. Assume $S$ is exactly the maximizing set of some quadratic score. Write

```math
 \Lambda=\{z\in\mathbb Z^S:\ \sum_s z_s=0,\ \sum_s z_s s=0\}.
```

A rectangle is a quadruple of distinct letters $`a,b,c,d`$ with $`a+d=b+c`$ coordinatewise. Write $`e_s`$ for the unit vector of a letter. Our condition is

```math
 \Lambda=\mathrm{span}_{\mathbb Z}\{e_a+e_d-e_b-e_c:\ a+d=b+c,\quad a,b,c,d\in S\}. \qquad (1)
```

Allowing repeats adds only zero moves. This is a finite integer matrix test by a lattice basis and integer elimination. It suffices even when two-row moves do not connect every nonnegative fiber.

For each size $n$ and one of any finite number of inputs $x$, prescribe an arbitrary histogram distribution on $n$ letters from $S$, then a uniform word at the sampled histogram. Assume $`\Pr_x(\min_{s\in S}t_s\ge\eta n)=1-o(1)`$ uniformly for some fixed $`\eta\gt 0`$. All rows use the same block positions and support. Allow visible quadratic laws on the entire binary word, including limits and any cross interactions. Only the component index is hidden. Strengths, precision, computation and sampling randomness are unrestricted.

At worst-row whole-word TV at most $`\epsilon_n+o(1)`$, under (1) the following are equivalent.

1. Each row admits $`\exp(o(n))`$ components, uniformly in $x$, even if chosen separately.
2. A common sublinear budget $`b_n`$ in the rational LP below gives $`\max_x L_{n,x}(b_n)\le\epsilon_n+o(1)`$.
3. One menu of $`\exp(o(n))`$ components serves all inputs.
4. After observing $x$ an encoder can simulate the row by sending $`o(n)`$ fixed-length bits to a decoder whose word law given a message must be visible quadratic. Coins are private and independent, without side information or a common seed.

The fourth task charges message length only. A menu of size $M$ takes $`\lceil\log_2 M\rceil`$ bits by drawing its index using the row weights. Conversely condition on each message to recover the menu with at most $`2^b`$ entries for $b$ bits. This is the [shared decoder conversion](j20-transfer.md#three-models-and-two-error-criteria), with no TV change. The substantive implication is that even separate subexponential fits give **one** such menu, without charging the number of inputs. If the maximum over rows of $`\min_b\{b/n+(L_{n,x}(b)-\epsilon_n)_+\}`$ stays positive bounded away from zero, the price is exponential in labels and linear in bits even with a small fixed increase of tolerance, by subsequence selection. Listing all words always suffices. No assertion at exact limiting equality is needed.

## LP and the constructive direction

On the finite set $S$, let $`\phi_j`$ be the unary and pair monomials of the visible bits. Use a grid of letter tables

```math
 p(s)\ \propto\ \prod_j r_j^{\phi_j(s)},\qquad r_j\in\{k/n:1\le k\le n^2\}.
```

These tables are realized on $S$ by quadratic scores in closure using the exposing penalty. On compact subsets of the positive pairwise family the grid approximates every table uniformly to $`o(1)`$. Indeed one may use a fixed linear right inverse on the span of the log scores including constants, so all required log parameters stay bounded.

For each center $t$ of size $n$, budget $`m\le b`$ and grid table $p$, round $`(n-m)p`$ to a table $u$ of the same total by flooring and distributing units in fixed order, with errors at most one. When $`u\le t`$, form the column consisting of type $`t-u`$ plus the histogram of $`n-m`$ iid letters from $p$ conditioned on the same bit totals as $u$. Its weights for the added histogram $z$ are proportional to $`\prod_s p(s)^{z_s}/z_s!`$ on those margins. Include an iid uniform fallback on $S$. Minimize TV over mixtures of these columns against the given type law. The resulting LP has polynomial size and rational columns of polynomial bit length at fixed support. An input histogram error $`\delta`$ in TV changes its value by at most $`\delta`$.

At a fixed placement of the $m$ letters of $`t-u`$, pins and remaining bit sums are affine constraints. Penalize their squares and expose $S$ on every remaining block, then weight the admissible words by the product of $p$. This gives one quadratic component in closure because the hard constraints have a common solution. Random placement gives uniformity on each type. This realizes the column simultaneously for all rows with a menu of size at most

```math
 N_n\sum_{j=0}^b\binom n j |S|^j,
```

where $`N_n`$ counts all available columns. This proves 2 to 3. When $`\Lambda=0`$ the bit totals uniquely specify a type. All type laws then have polynomial menus by direct affine constraints, and uniform row costs in the LP are zero at $`b=0`$ if one includes those deterministic types as columns. **In this rank-zero case use exactly that convention.** Assume below that $`\Lambda`$ has positive rank.

## Detecting the letter law by a finite replica split

Call a positive letter table pairwise when its log lies in the span of constants and the $`\phi_j`$ on $S$. To discard types separated from these tables we cannot presume that $S$ contains the three-bit faces used for the full cube.

Choose a finite integer basis spanning over the reals the kernel of the moment matrix with rows $`1,\phi_j`$. It exists by rational elimination. Fix any nonzero basis element $w$. By (1) it is a sum of rectangle moves with signs absorbed into the ordering, counting multiplicity. Regard each rectangle as a row with four outcomes

```math
 a,\quad b=a+u,\quad c=a+v,\quad d=a+u+v .
```

For every row also include a second row interchanging $`u,v`$. Stack these $l$ rows. With matrices $`A,U,V`$ of the stacked $`a,u,v`$, the four letters of the new grid are the arrays $`A+iU+jV`$ with $`i,j\in\{0,1\}`$. They are distinct. We have the exact ordered matrix identity

```math
 U^\top V=\sum_{\rm original\ rows}(uv^\top+vu^\top)  =\sum_s w_s ss^\top=0 . \qquad (2)
```

The middle equality expands the signed second moment on each rectangle. Diagonal entries use the first moments of binary letters. Including transposes matters since a skew part might otherwise survive.

Take $l$ independent replicas given one original proposal label. At each block record whether its tuple of replica letters is on this four-array grid. If outside, record that tuple entirely. The remaining active blocks display bits $`(i_b,j_b)`$ for block index $b$. Conditional on the record, the two strings of bits are independent. In fact each bilinear interaction between coordinates of any two active blocks, summed over the replicas, has mixed coefficients from $`U^\top V`$ or its transpose. Both vanish by (2). Terms touching frozen positions are at most affine, and within-block terms obey the same calculation. The conditional log weight therefore separates. Independence persists by continuity on every positive record in closure.

In contrast, for doubled or higher replicated iid letter law $f$ on $S$, the log odds ratio at one active grid equals $`2\langle w,\log f\rangle`$. Its activation probability is positive. Use blanks for both strings at frozen blocks. The resulting one-block conditional mutual information given the record is continuous in positive $f$ and strictly positive whenever that log contrast is nonzero. Taking the maximum over the finite basis detects every failure of pairwise form. If the kernel is zero, every positive table is already pairwise.

Here is why this finite test eliminates overlap with nonpairwise limits. A positive total overlap on a compact set separated from the pairwise family implies at least inverse-polynomial common mass on one type $t$. Put $`f=t/n`$. The uniform law at that type is dominated by $`(n+1)^{|S|} f^{\otimes n}`$ by the type mode bound. Lift normalized common mass there with the original proposal posterior label. The mean conditional divergence to the original components is $`O(\log n)`$ by domination and the chain rule. The mean conditional divergence to the independent letters is $`o(n)`$ by the type bound and label entropy. Taking $l$ copies conditionally multiplies both bounds by $l$, fixed independently of $n$.

Thus the global conditional mutual information given record and label is at most $`O(\log n)`$ by the independent-side comparison. Yet it equals $n$ times the one-block information plus $`o(n)`$. To see this, apply the $`o(n)`$ divergence bound to each coordinatewise projection used in the four-entropy identity. It bounds both total correlation and the sum of marginal divergences, averaged over labels. Finite-alphabet entropy continuity gives the comparison, as in [the checked two-copy proof](j20-check-sharing.md#spending-the-overlap-once). On the compact set the maximum over the finitely many tests has a positive lower bound, a contradiction. This comparison makes no assumption on a proposal conditioned to an exact histogram.

## Full conditional covariance on the sparse lattice

We give the changes needed in [the interior proof](j20-depend-interior.md). They apply uniformly over compact subsets of the positive letter simplex. Only the later transfer of a density needs a pairwise reference.

**Coordinates.** In the zero-sum integer lattice on $S$, take the margin map $`z\mapsto\sum_s z_s s`$. Choose an integer basis of its image and lift that basis to zero-sum vectors. Together with a lattice basis of $`\Lambda`$ these lifts form an integer basis of the zero-sum lattice, by subtraction and uniqueness. Use its coordinates on $`e_s-e_{s_0}`$ for a fixed reference letter $`s_0`$, writing $`A(s)`$ for the image coordinates and $`B(s)`$ for the kernel coordinates. The sums of $A$ are equivalent to the physical bit totals at fixed length. The $A$ entries extend to affine functions of the bits by linear extension from the image span. Each $B$ is just an integer letter function. Together the one-letter vectors include zero and an integer basis of the full coordinate lattice.

**Conditional reference law.** Under iid letters of law $p$, write $`A_L,B_L`$ for the totals in $L$ blocks, and put

```math
 \Gamma=\mathrm{Cov}_p(B,A)\mathrm{Var}_p(A)^{-1},\quad  \Sigma=\mathrm{Var}_p(B-\Gamma A),\quad  c=L\mathbb E_p B+\Gamma(A_L-L\mathbb E_p A).
```

By the integer basis, the joint and marginal covariance matrices are positive definite and the characteristic moduli are strictly below one away from the origin on their respective tori. Thus for every fixed $C$ and margins within $`C\sqrt L`$ of their mean, the conditional $`B_L`$ law is within $`o(1)`$ TV of the rounded normal $`N(c,L\Sigma)`$. As in [the joint conditional limit](j20-depend-interior.md#the-covariance-that-remains-after-fixing-margins), the local errors follow by Taylor expansion and Gaussian domination near zero in Fourier inversion. Divide by the marginal mass of order $`L^{-\dim(A)/2}`$ and sum on fixed multiples of $`\sqrt L`$, using total mass one to control the remaining tails.

**Shared exchange.** At given margins couple the conditional law $`\mu`$ of $`B_L`$ to its reflection about $`\mathrm{round}(2c)/2`$. More precisely send from $z$ to $`\mathrm{round}(2c)-z`$ the minimum of their two masses and keep the leftover at $z$. Both endpoints have law $`\mu`$. The unmatched probability is $`o(1)`$ in mean by the conditional normal comparison and tight margin tails. Their midpoint differs from $c$ by $`o(\sqrt L)`$ in root mean square by bounded normalized fourth moments of the iid regression residual sums. Consequently their difference $`\Delta`$ has

```math
 \mathbb E[\Delta\Delta^\top]/(4L)=\Sigma+o(1).
```

Indeed the average of the two outer products centered at $c$ equals the centered midpoint outer product plus $`\Delta\Delta^\top/4`$.

Invert to two tables with the same margins. Their difference is an integer combination of at most $`O_S(\|\Delta\|_1)`$ rectangle moves counting multiplicity. To see this fix an expression under (1) for each kernel basis vector and use the coordinates of the difference. Each move consumes two input letters and supplies two replacements. Use disjoint actual slots for **all** moves. This is possible except with vanishing probability because both minimum cell counts are linear with high probability while $`\|\Delta\|_1=O_{\Pr}(\sqrt L)`$. On failure freeze a uniformly chosen endpoint and set $`\Delta=0`$, preserving the second moment comparison by uniform integrability.

Use the same two fair bits $`i,j`$ for every move. For a move between diagonals of $`a,b,c,d`$, place $`a+iu+jv`$ in one slot and $`a+(1-i)u+(1-j)v`$ in the other. Their unordered pair is one diagonal at equality and the other at inequality. Orient so all moves switch in the same direction. Each actual bit is affine since the four letters form a coordinatewise rectangle. Freeze all unused slots and permute uniformly. This realizes precisely $`p^{\otimes L}`$. Its contribution to $`B_L`$ about the midpoint is $`\pm\Delta/2`$ with sign the product of the two fair input signs. This preserves covariances across different moves even if no sequential path was chosen.

**Repairing all residues.** Reserve one extra letter per group. With a small fixed positive probability for each distinct rectangle generate this letter uniformly on its four corners via the affine map above with fresh fair bits. Otherwise draw a frozen letter from the normalized residual distribution. Since $p$ is in a compact interior and the list finite, the probabilities $`\beta_j`$ can be chosen constant so the mixture gives exactly $p$. Let $`b_j`$ be the mixed difference of $B$ on rectangle $j$. These integer vectors generate the entire kernel coordinate lattice by (1). Thus for every $`\theta\in[-\pi,\pi]^{\dim B}`$ some $`\theta^\top b_j`$ is at distance at least $`c_S\|\theta\|`$ from $`2\pi\mathbb Z`$, by writing each coordinate unit as a fixed integral combination. Mere real spanning would not give this torus bound.

### Transport to visible components

By exposure one may condition each rival component of positive mass on $`S^n`$ by adding a diverging letterwise exposing penalty. Replace a zero-mass component by a fixed admissible one. This only increases probabilities on the target support. The argument works for components in closure by first approximating each positive-mass component.

Let $q$ be such a component supported on $`S^n`$ with $`D(q\Vert p^{\otimes n})=o(n)`$ for positive pairwise $p$ in a compact interior of the letter simplex. Construct independent reference groups of $`L+1`$ with the encodings above, freezing incomplete groups. Keep all auxiliary choices except the fair input bits as the environment. Multiply this reference by $`q/p^{\otimes n}`$ at the physical word. Word law and joint divergence are then exactly $q$ and its specified divergence. Given the environment the input log law is still quadratic in closure because each output bit is affine and $p$ is pairwise on $S$. This is a proof experiment, with no auxiliary variables supplied to the decoder.

At fixed $L$ the free input pairs have conditional deficit $`o(n)`$ in mean from fair bits. The frequencies of activated rectangle types and the average of the bounded matrices $`\Delta\Delta^\top`$ track their reference expectations in probability by exponential concentration under the reference and binary divergence transfer. As in [the weighted pair argument](j20-depend-biased.md#lattice-converse-near-a-product), there is a record fixing physical margins such that in mean TV the conditional $`B_n`$ law is within $`o(1)`$ of a rounded normal about its conditional mean, with covariance

```math
 n V_L,\qquad  V_L=\frac{\mathbb E[\Delta\Delta^\top]/4+\sum_j\beta_j b_j b_j^\top/16}{L+1}.
```

For specificity the steps are as follows.

1. Use repeated fair-reference disagreement masks on the lifted inputs, freezing input pairs whose ends stay in a single final group. The deficit recursion of [MIX](j20-mix-fluctuation.md#repeated-conditional-draws) permits a slowly diverging number of groups with $`o(n)`$ expected frozen pairs. Record within groups the linear terms of all totals, with fixed bounded denominators, and refine to bounded conditional covariance as in the parent. Physical margins are now known.
2. On each crossed input pair the nonlinear contribution in signs is the product times the vector $`\Delta/2`$ or $`b_j/4`$, up to orientation. These coefficients are bounded at fixed $L$. The [coupling bound](j20-mix-fluctuation.md#the-terms-between-different-groups) applies coordinatewise since the input pairs are disjoint. Conditional centering gives mean-square error $`o(n)`$ relative to independent fair products. The group coefficient frequencies then give the displayed covariance and the conditional central characteristic functions in mean by Taylor expansion.
3. For the Fourier tails use just the extra letters whose toggle endpoints cross the first split. Every rectangle has linearly many of these except with vanishing probability by the fair mask and divergence comparison. After revealing other bits for this estimate, the two endpoint strings are independent across sides with $`o(n)`$ expected deficit. The preceding torus bound supplies linearly many large mixed angles in every direction. Thus the [checked frequency-independent trimming and phase estimate](j20-check-sharing.md) gives $`C_L\exp(-c_L n\|\theta\|^2)`$ after $`o(1)`$ mean TV modification. Invert on the full lattice, summing first on bounded multiples of $`\sqrt n`$ about the center. The $`O_L(n)`$ second moment about that center handles the tails. Undo the trim in TV.

Round the conditional mean of $`B_n`$ and invert with the recorded margins. These frequencies approach $p$ in probability by divergence transfer of product concentration and boundedness. With high probability this gives a positive center $t$. Choose a grid table $`p'`$ approaching $p$, and use

```math
 m=\left\lceil\frac{\|t-np'\|_\infty+1}{\min_s p'_s}\right\rceil .
```

This is $`o_{\Pr}(n)`$, and rounding $`(n-m)p'`$ gives $`u\le t`$. The corresponding LP column has the same margins, center within $`O_S(1)`$ of the conditional mean (with constants also depending on the compact set), and covariance parameter $`(n-m)\Sigma(p')`$ in the conditional local limit. Rounding contracts TV and nonsingular Gaussian laws are continuous in their parameters. As $L$ tends to infinity **after** the length limit, $`V_L-\Sigma(p)`$ tends to zero uniformly by the midpoint identity. Discarding negligible mass and diagonalizing gives the column comparison with a deterministic sublinear budget. This conclusion is uniform under a prescribed vanishing normalized divergence bound by the violating-sequence argument.

### Returning to arbitrary rows

Take any sequence of rows with subexponential mixtures. By the replica test ignore $`o(1)`$ common mass so the remaining empirical letter tables stay in a compact interior and approach the pairwise family uniformly. Expose $`\lfloor\sqrt n\rfloor`$ raw letters. On all but $`o(1)`$ target mass their histogram frequencies approach the full frequencies uniformly by sampling without replacement. Select a nearby positive pairwise letter law from these pins alone (for instance a closest grid table). The references stay uniformly positive on contributing events. Their product densities dominate the corresponding individual target masses up to $`\exp(o(n))`$ by the multinomial mode bound and continuity of divergence.

For clarity, use the pin and original label as a joint index $i$ with probabilities $`\lambda_i`$ and conditional components $`q_i`$ including the fixed pins. Let $`U_i`$ be the selected product reference. Use [unnormalized geometric interpolation](j20-depend-interior.md#localizing-all-components-with-one-budget) on contributing indices. In $`\lambda_i q_i^{1-\delta}U_i^\delta`$ take $`\delta\to0`$, $`n\delta\to\infty`$ and $`\delta`$ times the sum of the log index count and the preceding log domination bound tending to zero. Splitting retained common mass by proposal posterior then costs $`o(1)`$ overlap, since the loss per unit is at most $`\delta`$ times the log domination bound plus $`\delta\log(1/\lambda_i)`$. Total mass is at most one by Hölder. The weighted divergence of the new normalized components to their references is at most $`1/\delta=o(n)`$ by the power identity. These remain quadratic on $`S^n`$ and exposure gives visible implementations in closure. Discard negligible mass to bound the individual divergences uniformly by $`o(n)`$. Apply the transport argument, project overlap to histogram space and fill unused probability with the fallback.

This proves 1 to 2 for a sequence of single rows. If the maximum of the combined LP test over rows failed to vanish, select maximizing rows along the violating subsequence. This contradicts the single-row result. Taking the largest of the required budgets now works by monotonicity, completing the common-menu proof.

## What composes

The LP budget test is unchanged under coordinate permutations when transporting the support, output labels and rounding order too. Removing input rows cannot increase its worst-row value. The support and single-menu comparisons were known in this investigation before the revised structural prediction protocol. The fixed parallel test below was recorded separately before checking its reverse implication.

Take a fixed number of arrays growing on the same length scale, each satisfying the theorem, with a common input or arbitrary reachable tuples of inputs. The target outputs are independent **conditional on that input**. A single message still selects a quadratic decoder, now allowed to couple different output arrays. At vanishing uniform TV error, sublinear message length for the joint task is equivalent to the condition for each output on its reachable rows. In the forward construction take products of the menus and use independent private draws conditional on the input. Log counts add and errors cost at most the sum by coupling.

For the converse, marginalization alone fails. For example summing out a bit $z$ in a law proportional to $`2^{z(x_1+x_2+x_3)}`$ gives third contrast $`\log(243/250)`$. Instead fix one input and look at one array. Denote the other arrays' marginal masses at word $y$ by $`a_y`$ in the target and $`b_y`$ in the fitted law. At $`b_y\gt 0`$ let $`h_y`$ be TV between the desired array law and the fitted conditional there. That conditional is still a mixture with the original count by pinning. The target is independent across the split, so if joint TV is $`\epsilon\lt 1`$,

```math
 1-\epsilon\le\sum_{y:b_y\gt 0}\max(a_y,b_y)(1-h_y)  \le(1+\epsilon)(1-\min_{y:b_y\gt 0}h_y).
```

The first inequality follows by bounding each overlap with both factors scaled to the larger mass. The second uses marginal TV at most $`\epsilon`$. One pin therefore gives row error at most $`2\epsilon/(1+\epsilon)`$. Its choice may vary across inputs. The separate-to-common implication above supplies a common menu at this enlarged tolerance up to $`o(1)`$ without a factor for the input alphabet. This proves the prediction at vanishing error, with explicit losses at fixed error. It makes no assertion of an additive lower bound on bits for a growing number of arrays.

## Geometric controls

Use two one-hot vectors for a row index and a column index, with allowed letters the edges of a fixed bipartite graph. Squared penalties on the one-hot sums and penalties on forbidden edge products expose this support. The margins are the named row and column totals. Legal rectangles are precisely the graph four-cycles up to ordering.

* **Full rectangle.** Fix a reference row and column. Each cell outside them can be eliminated by its rectangle with the references. The remaining signed array with zero margins vanishes. This proves integer generation. With at least two rows and columns, one exact type rounded from the strictly positive uniform table costs exponentially many labels at any fixed TV below one. Indeed an LP column with sublinear budget that could place nonvanishing mass there would need its bulk parameter to approach that table. To see this, a separated product has exponentially small mass there and conditioning on the rounded margins costs at most polynomial probability loss. The rounded bulk type has divergence from its product parameter multiplied by bulk size at most $`O_S(\log n)`$ since counts change by at most one and grid probabilities are inverse polynomial or larger. Apply the type mode bound. At the positive limit, the conditional local limit on a kernel of positive rank makes individual point masses vanish, proving the claim by (1) and the criterion. The iid uniform law, in contrast, uses one label with the same limiting frequencies.
* **Chordless six-cycle.** Use rows and columns modulo three with edges $`(i,i),(i,i+1)`$. The signed zero-margin lattice has rank one, generated by the difference of the diagonal and shifted matchings. No rectangle exists. In particular on any binary affine encoding into this support the collective type is affine in the input bits. Every two-bit face would give a rectangle or a zero move, so every second difference of every letter indicator vanishes. The simultaneous lift cannot supply any noise in the cycle direction. This is a failure of the proof mechanism. It does not settle the cost of one exact interior cycle table.
* **A genuine cheap family on that cycle.** Uniform words at prescribed row and column totals use one limiting quadratic per choice by affine penalties. A common menu over these choices takes $`O(\log n)`$ bits. This order is necessary even for unrestricted decoders at any fixed error $`\epsilon\lt 1`$ for a family of linearly many distinct margin choices. The disjoint correct events require at least $`(1-\epsilon)`$ times their number of messages, by summing each row's success bound by its best decoder entry. For explicit interior rows take $`6\mid n`$, start all edge counts at $`n/6`$, and move $j$ units from $`(0,0)`$ to $`(0,1)`$ for $`0\le j\le c n`$ with sufficiently small fixed $`c\gt 0`$, prescribing only the resulting margins. The uniform fiber law maximizes its type weight near the entropy maximizer. More explicitly the feasible frequencies form the segment obtained by adding multiples of the alternating cycle vector. At zero perturbation its entropy has a unique maximum at uniform, so by compactness there is a uniform positive gap near the boundary for small perturbations. Rounding the segment parameter to the lattice costs $`o(1)`$ in entropy. Multinomial type bounds and polynomially many types then give the required uniform interior concentration.
* **Lattice generation versus connectivity.** Add a hub row joined to every column. Each old row now has one rectangle with the hub. Subtract its signed coefficient to clear that old row, and column sums clear the hub. Thus (1) holds. Yet for hub count zero the fiber with all old margins one contains exactly two matchings and no usable rectangle. Integer generation suffices here without a Markov basis on all fibers. Compare [the Diaconis–Sturmfels connectivity criterion, Theorem 1.1 as restated here](https://arxiv.org/pdf/1907.10268#page=4). Our lift uses separate stocks of letters in the interior.

For the exact interior table of the full rectangle, the quadratic decoder can require linear bits while an unrestricted generator draws uniformly without replacement from known multiplicities using $`O_S(\log n)`$ working bits and expected $`O_S(n\log(n+1))`$ fair bits. This separates the decoder restriction from mutable generation space. We do not infer a learning bound, a necessity theorem for (1) or a result for general vanishing support frequencies.

[Python](j20-depend-support.py) checks 1,024 dense-score separations on a five-bit sparse support, where the untransposed cross matrix is nonzero, and 729 signed hub arrays plus the boundary matchings. [Lean](j20-depend-support.lean) checks (2), cross-term separation and hub cancellation at trust zero with standard axioms. The information and lattice steps, menu theorem and parallel conversion are handwritten. Review should particularly test the activation of entire replica grids, period aliases and the cost of retrieving a common menu from input-dependent pins.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-support.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-support.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
