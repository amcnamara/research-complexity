# Mixed additions and fractional rectangle covers

**Confirmed under the stated mask hypotheses.** Write $`d=|E|`$. For either the number of lift inequalities or the total weight of a fractional positive-rectangle cover, this check gives the stronger estimate

```math
 B\ \ge\ \frac{2pd}{9(1-2^{-p})}\ \ge\ \frac{2pd}{9\sqrt{\mathrm e}} . \qquad (1)
```

At $`p=m`$ with all pairs present, the lower bound is $`\Omega(D^{3/2})`$. This order is attained for some admissible choices. The estimates apply with no bound on the sizes of the coefficients used to expose the faces.

I pinned the whole `mf-mixed-motion` publication at `d5f7256c7d16d74c5d64d6cd2d4f51a6fd6a374d` for the `slack` obligation. The review concerns the [arbitrary edge set and scalar prices](https://github.com/amcnamara/research-complexity/blob/d5f7256c7d16d74c5d64d6cd2d4f51a6fd6a374d/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-mixed-motion/result.md#a-single-choice-of-scalar-coefficients) and the [prefix argument](https://github.com/amcnamara/research-complexity/blob/d5f7256c7d16d74c5d64d6cd2d4f51a6fd6a374d/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-mixed-motion/prefix.md) under the assumptions below. It takes no position on separate constructions supplying those assumptions.

**Prior exposure.** I reviewed two banks, stability, available slots, paid cells and the improved fixed-section bound in this session. I had seen the brief, related descriptions, search and commit excerpts and the problem of moving optimizers. I recorded this exposure before opening the proof. I tried a simplex with disjoint coordinate minima, repeated price descriptions, points with several decompositions and overlapping rectangle payments. The priority construction and the one-bank estimate overlap the source. My count uses an injection into binary flags and a strict maximum over labels.

## A finite set of prices and points

Let $`p,m\ge1`$. The polytope $A$ contains every atom $`c(j,x,y)`$ with binary words of length $m$, selector $`s=e_j`$, visible entries $`X_{ia}=s_ix_a`$, $`Y_{ib}=s_i y_b`$ and $`V_{ab}=x_a y_b`$. Optional singles and selector pairs are harmless. For each $`(a,b)\in E`$ and $`u\in\{0,1\}^p`$ the assumption is exactly

```math
 f_{ab,u}=V_{ab}-\sum_{i:u_i=0}(X_{ia}+Y_{ib}-s_i)\ge0 .
```

At an atom this equals $`[x_a=y_b=u_j]`$. Let $H$ be a nonempty polytope constant outside the mixed entries. If $`d=0`$, (1) is immediate. Otherwise order just the pairs of $E$ lexicographically, and take one lexicographic minimizer $v$ of their coordinates on $H$.

**Disjoint minimizers.** For example, for $`d\ge2`$ the simplex with vertices zero and $`-L e_t`$ for the ordered mixed coordinates $t$ and $`L\gt0`$ has pairwise distinct unique coordinate minimizers. The first vertex selected by the order still minimizes every price with successively decreasing positive coefficients along a prefix. For general $H$ take $M$ to be the greatest absolute difference on these coordinates between $v$ and a vertex. If positive, let $`\delta`$ be the least positive absolute difference. Use coefficients $`1,\epsilon,\ldots,\epsilon^{d-1}`$ with $`0\lt\epsilon\lt1`$ and $`d\epsilon M\lt\delta`$ when $`M\gt0`$. At the first differing coordinate the positive deficit beats the entire remaining tail, even after any truncation. An agreeing vertex ties. This proves simultaneous minimization at $v$ for every truncated sum on $H$. Changing masks adds only constants there.

Use the distinct points $`z(j,x,y)=c(j,x,y)+v`$ for all prices. Their selector and selector-bank entries distinguish them. We choose just one preimage per point when testing a lift, regardless of how many decompositions it has.

For a target $`(a,b)`$ at position $k$ choose per label prefixes of lengths $`a-1,b-1`$ and a mask bit $`u_j`$. Call a point eligible if its words agree with its two prefixes. Sum the forms through $k$ with the displayed coefficients. At an earlier pair $`(r,s)`$ with $`r\lt a`$ use the complement of the prescribed left bit $r$ at each label. Otherwise $`r=a,\ s\lt b`$ and use the complement of the prescribed right bit $s$. At the target use $u$. Every eligible atom has zero earlier terms. Eligible atoms attaining zero at the target exist because the two current bits remain free. The minimum on $A$ is zero.

Take the **negative** of this linear combination as the maximizing price $w$. Minima on the two summands add. In particular, any nonzero common nonmixed shift of $H$ cancels from the gap. On eligible points the actual price table satisfies

```math
 h_{A+H}(w)-\langle w,z(j,x,y)\rangle
     =\epsilon^{k-1}[x_a=y_b=u_j] . \qquad (2)
```

Neither ineligible points nor missing pairs impose any additional requirement on this proof.

## Put mass on the positive entries

For each target draw independent fair word pairs $`(x^{(j)},y^{(j)})`$ and independent fair bits $`u_j`$ at all labels. Use their prefixes to make the price and count the sampled point at each label satisfying (2) with positive gap. Give each observation its sampling probability. This has mass $`p/4`$ per target, hence $`pd/4`$ in total. Merge masses when the same price and point occur more than once. The resulting weighting is on distinct entries of a finite subtable.

Fix a positive rectangle. Let $`S_j`$ be the set of pairs whose translated point at label $j$ belongs to its column set. Fix the drawn words for the moment. A label is live if some member of $`S_j`$ matches both sampled prefixes. For a price row to belong to the rectangle, **every** such member must have both current bits equal to $`u_j`$. This checks all cross entries. If different mask vectors give rows in the rectangle, they agree on every live label. This remains true when two descriptions name the same row.

Suppose the rectangle receives an observation at label $j$. Then the sampled pair belongs to $`S_j`$ and the label is live. At this pair let $`I_a`$ indicate that bit $`x_a`$ is forced among members of $`S_j`$ with the same entire right word and the same earlier left bits. Define $`J_b`$ by exchanging the banks. Set both to zero off the support. The rectangle requires $`I_a=J_b=1`$, since these more restricted comparisons are among the live matches.

## One strict maximum per bank

For this fixed target, word tuple and contributing label $j$, send every permissible bit vector to a flag vector by turning on the flag at $j$, turning it off at all other live labels and keeping all bits at the remaining labels. This is injective because the live bits were fixed on the permissible set. Thus independent fair flags give an upper bound on the probability of contribution by requiring the flag pattern just described. Both sets of bit vectors have the same finite cardinality. The injection applies separately to each summand of the expected count. By linearity we can use the same uniform flags for every target.

Using the sampled words and flags, define $`D^X_j`$ as the largest index $`a\in[m]`$ for which the flag is on and some member of $`S_j`$ matches the **entire** right word and the first $`a-1`$ left bits. Use zero when there is no such index. Define $`D^Y_j`$ symmetrically. For label $j$ set

```math
 A_j=1+\max_{i\ne j}D^X_i,\qquad
 B_j=1+\max_{i\ne j}D^Y_i,
```

with empty maximum zero. If a different label has $`D^X_i\ge a`$ or $`D^Y_i\ge b`$, it is flagged and live, contradicting the required flag pattern. Thus a contributing pair requires $`a\ge A_j`$ and $`b\ge B_j`$ after the injection.

Write $`N^X_j(t)`$ for the number of forced left bits at indices at least $t$ at the sampled pair, set to zero when its flag is off. Likewise use $`N^Y_j(t)`$. Summing the flag bound over targets and enlarging the nonnegative sum to the full grid bounds the rectangle mass by

```math
 \mathbb E\sum_j N^X_j(A_j)N^Y_j(B_j) . \qquad (3)
```

**One-bank calculation.** For a fixed $`1\le t\le m`$, condition on the label's flag, entire right word and first $`t-1`$ left bits. If the flag is off or no extension exists, the count is zero. Otherwise keep the left suffixes extending to a member. In the binary tree of those suffixes, each leaf with $n$ forced steps has precisely $`m-t+1-n`$ branching steps. Splitting probability equally at the branching steps gives that leaf mass $`2^n/2^{m-t+1}`$. The sum of these masses is one. Under fair suffixes, unsupported leaves contribute zero to the square. The inequality $`n^2\le (9/8)2^n`$ holds because the ratio peaks at three and decreases thereafter. Consequently

```math
 \mathbb E[N^X_j(t)^2]\le \frac98\Pr(D^X_j\ge t).
```

For $`t=m+1`$ both sides vanish. The threshold $`A_j`$ depends only on the other labels. Applying the fixed-threshold estimate conditionally gives

```math
 \sum_j\mathbb E[N^X_j(A_j)^2]
 \le \frac98\sum_j\Pr(D^X_j\ge A_j)
 \le \frac98(1-2^{-p}) .
```

Indeed there is at most one strict positive maximum, and none if all flags are off. Ties for the largest depth give no winner. The same proof holds on the right. Applying $`2rs\le r^2+s^2`$ to (3) proves the rectangle cap $`(9/8)(1-2^{-p})`$. It does not require independence between the two banks' depths. At one label the cap is $`9/16`$.

**Fractional covers.** Multiply each rectangle's cap by its nonnegative weight and sum. Every positive observation is paid at least once, so $`pd/4\le B(9/8)(1-2^{-p})`$, proving (1). Restricting any cover on all prices and all points to the finite subtable suffices. For finite total weight even an infinite family can be summed against the finite observations in either order. Infinite total weight already satisfies the bound.

## From lift inequalities to positive rectangles

Fix one preimage of each chosen point. For each lift inequality take all columns where its chosen slack is positive and all prices where this slack vanishes at **every** lifted optimizer. Their product contains no zero entry.

To see coverage, fix a price and a losing preimage $z$. If no such inequality covers it, every slack positive at $z$ is positive somewhere on the lifted optimal face. This face is nonempty because the image is the polytope and its maximum is attained. Average one such optimizer for each of these finitely many slacks, using any optimizer for an empty list. At the average $x$ each tight slack is also tight at $z$. For sufficiently small $`t\gt0`$ the point $`x+t(x-z)`$ obeys every inequality, by strict slack or by equality on the whole line, and respects the free equations. Its output gives a strictly higher objective. The contradiction proves coverage. This supplies at most one rectangle of unit weight per inequality for any real affine lift, including unbounded fibers.

## Scale and boundary

For $`E=[m]^2`$ and $`p=m`$, we have $`D=(p+2m)(p+2m+1)/2\le 6m^2`$. Thus (1) implies $`B\ge 2D^{3/2}/(9\cdot 6^{3/2})`$.

As a separate check of scale, choose $A$ to be the displayed unit cube intersected with all required masks, and $H$ a point. For every required pair add variables $`z_{iab}`$ with

```math
 z_{iab}\ge0,\qquad z_{iab}\ge X_{ia}+Y_{ib}-s_i,\qquad
 \sum_i z_{iab}\le V_{ab} .
```

The sum of positive parts is exactly the largest subset sum, so this projects onto that $A$ and includes all the atoms. It costs $`2pd+d+O(D)`$ inequalities. The order $`\Theta(D^{3/2})`$ therefore holds for the minimum over admissible choices at balance, for both measures. This example gives no uniform upper bound for individually prescribed sums.

If the added coordinates outside the mixed entries vary, changing a mask can change the restriction of the price to $H$ and lose the fixed translate. For a different outer body, the first missing input may already be validity of the subset inequalities. The verdict does not extend to general cancellation or unrestricted circuit costs.

## Audit of the pinned count

I also checked the author's [sections 3 and 4](https://github.com/amcnamara/research-complexity/blob/d5f7256c7d16d74c5d64d6cd2d4f51a6fd6a374d/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-mixed-motion/prefix.md#3-a-binary-prefix-estimate) directly. With its notation, $`Q_{ab}`$ is the sum of live-prefix probabilities and $`M_{ab}`$ the sum of simultaneous forcing probabilities before flags. All pairs with $`Q_{ab}\le t`$ lie beyond the first left and right thresholds obtained by specifying the entire opposite word. This follows by monotonicity under prolonging each prefix. For an empty set the estimate is trivial. Otherwise the suffix calculation without flags on each axis and the square bound on twice the product give $`\sum_{Q_{ab}\le t}M_{ab}\le 9t/8`$. This applies to any subcollection of targets.

For the sampled label the mask-bit cost is at most $`1/2`$. At each other live label choose a matching column before revealing its mask bit. At most one bit permits it. Independence across labels and removing at most one unit of live probability gives the factor $`\sqrt{\mathrm e}\exp(-Q_{ab}/2)`$ for survival elsewhere. Integrating the threshold bound against $`\exp(-t/2)/2`$ gives $`9/4`$, so the author's cap is $`9\sqrt{\mathrm e}/8`$. This yields the requested constant directly. The strict-maximum proof keeps track of which label is omitted and avoids this exponential relaxation.

## Checks

[Depth.lean](Depth.lean) proves `side` and `both`, including the exchange of one independent draw, omission of the paying label from its threshold, handling of ties and the correction when all flags are off, given the fixed-threshold square estimate. [Cover.lean](Cover.lean) proves `masks` for the injection given agreement at live labels and `fractional` for finite observations with any summable cover. [Lift.lean](Lift.lean) proves `separates` for real affine slacks and an attained affine minimum after parameterizing the equations. All five print only `propext`, `Classical.choice` and `Quot.sound`. These checks are partial. The geometric instantiation, identification of live matches, application of the tree estimate, counting of observations and scale comparison remain hand arguments.

[Exact replay](tables.py) works with a nonzero common shift, a simplex with disjoint coordinate minima, and successive priorities with gaps differing by a factor exceeding $`10^{18}`$. It includes an additional outer point outside the atom hull. When an edge is absent the additions allow two decompositions per chosen point. One two-label singleton has 64 descriptions and only four prices. I merged masses on the actual table and intersected row supports to test maximal positive rectangles in the small cases. This is exhaustive there because adding all common columns and then all compatible rows cannot decrease nonnegative mass. On the full two-label two-bit example the maximum is $`7/32`$ for both additions. The larger three-bit tests cover a star, a sparse extension and the full grid, checking prices and masses only.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-motion
python3 -B "$d/tables.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Depth Cover Lift
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

I separately replayed the author's [verification](https://github.com/amcnamara/research-complexity/blob/d5f7256c7d16d74c5d64d6cd2d4f51a6fd6a374d/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-mixed-motion/result.md#verification) from the pinned bytes. Its fifteen Lean declarations passed with axioms contained in the same list. The 128,000 atom and vertex checks and the two-label maximum agreed.

## Inputs and priority

The [earlier mask construction, section 2](https://github.com/amcnamara/research-complexity/blob/daeb33e9c9659cc222ef1cebf4632d3bac7391f1/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md#2-exact-rectangle-count-after-projection) uses both parities on the original body. [Changing optimizers](https://github.com/amcnamara/research-complexity/blob/8fe07c16c5203e572210159bdb762edbc49b1ff4/programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-switch/result.md#a-count-after-changing-optimizers) controls deficits on chosen translates. [Dense mixtures](https://github.com/amcnamara/research-complexity/blob/25079de5effcb086fa39e8cff71314ca447e56bd/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/dense-mixtures/contrast.md#share-the-cost-across-selectors) uses independent selectors to limit reuse. Here a nested price order needs just the equal-bit masks and permits incompatible original coordinate minimizers.

The general rectangle principle is classical. See [Fiorini, Kaibel, Pashkovich and Theis, equation (2) and Lemma 2.10, v2](https://arxiv.org/pdf/1111.0444v2#page=9) on supports and non-incidence matrices. [Pelleriti and Pokutta, Lemma 4.11 and the following paragraph, v2](https://arxiv.org/pdf/2612.14834v2#page=22) give the weighted bound and fractional interpretation. Their application is to spanning trees. The suffix calculation is the [full binary tree Kraft identity](https://web.mit.edu/6.02/www/f2013/handouts/L02_slides.pdf#page=13) after contracting forced steps. [Brugger, Theorem 3, v2](https://arxiv.org/pdf/1911.01541v2#page=7) bounds hyperplane separation for a particular zonotope slack description. That bound concerns a different matrix and method.

**Priority open.** I searched the program and local indexes for mixed additions, positive rectangles, prefix restrictions and fractional covers. Semantic and external searches covered extension complexity, rectangle bounds and prefix codes. I checked references and citing records for [Fiorini et al.](https://doi.org/10.1016/j.disc.2012.09.015) and [Brugger](https://doi.org/10.1016/j.orl.2021.11.006) by both preprint and journal identifiers, the tree preprint by arXiv identifier and [McMillan](https://doi.org/10.1109/TIT.1956.1056818) by DOI. The snapshots covered arXiv through 29 December 2026, S2AG CS of 10 November 2026 with citing years from 2020 and July 2026 Crossref-to-arXiv links, plus partial updates. Several reference lists were empty. The local Brugger DOI query missed and the tree record had sparse coverage. Comparisons use the linked versions. Other editions and later corrections are not fully reconciled.
