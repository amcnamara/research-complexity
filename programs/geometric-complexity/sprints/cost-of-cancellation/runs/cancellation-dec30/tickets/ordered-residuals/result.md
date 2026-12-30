# Ordered scalar gates pay for rank across cuts

**BRIDGE · signed · author candidate.** In every topological order of every signed affine and binary maximum graph for correlation support, the **sum of the ranks from earlier hinge outputs to later comparison gaps is at least quadratic in the input dimension**. At limited width this forces more gates than the face count alone. The unrestricted question remains open.

## Claim and accounting

Let $`D=n(n+1)/2`$ and count $`G`$ physical binary maxima once each. One deterministic graph works on all real prices, with any fixed finite uniform absolute error. Allow arbitrary real affine maps, sharing, depth, bypasses and redesign. Apply the homogeneous limit before examining ties. In the resulting exact graph write the gaps as $`s=Lw+Nh`$, where $`h=[s]_+`$ and $`N`$ is strictly lower triangular. With $`r_k`$ the real rank of the block of $`N`$ from the first $`k`$ gates to the remaining gates, the [cut theorem (7)–(14)](cuts.md) gives

```math
 \sum_{k=0}^{G-1}r_k=\Omega(D^2),\qquad
 G\min\{w_*,\tau,b+1\}=\Omega(D^2).
```

Here $`w_*=\max_k r_k`$, $`\tau`$ minimizes the largest sum of the two directed crossing ranks over subcubic trees with the gates as leaves, and $`b`$ is the treewidth of the undirected **circuit wiring** including internal affine gates after deleting raw inputs and constants. The cut sum is invariant under slot reversals for the fixed order. There is no charge for a high-fan-in linear operation. Each inequality holds after optimizing the allowed layout or redesign with its own parameters.

* If **any one** of these widths is $`o(D/\log D)`$, then $`G=\omega(D\log D)`$ in that class. Width $`O(\sqrt D\log^a D)`$ gives $`G=\Omega(D^{3/2}/\log^a D)`$ for fixed $`a\ge0`$.
* At $`G=O(D\log D)`$ the average crossing rank is $`\Omega(D/\log D)`$ in every order. Counting successive uses of a large rank as distinct gates would be unjustified.
* For polynomial $`G`$, one can witness the window sum on **one actual open continuation**. At the center in its closure there are $`\Theta(D)`$ tied comparison labels with independent forward slopes and independent differences of backward coefficients, chosen together. The static sum for arbitrary size uses a separate reduction through the odd part.

## What the triangular order adds

1. [The two-slot argument (1)–(6)](residuals.md) gives the separated identity $`V_B^\top U_A=M_A-M_B`$ for every order array using actual continuations to adjacent prefix winners. A three-way mark per gate counts the two slots together. At balanced sizes almost every repeated array requires $`\Omega(n^3)`$ gate-direction incidences for every dual pair of right bases. Arbitrary formal choices on a tie can give the wrong gradients.
2. [The second family (9)–(11)](cuts.md#a-repeated-array-with-extra-right-data) keeps every repeated array while allowing independent variation in a larger data block. For a prescribed polynomial list of groups of at most $`H`$ gates each, with $`H`$ as in (9) and its setup, choose the right data once. For almost all arrays, the tied data subspace avoids the raw rows of **every** group on the list. Differentiating within the price family and taking ambient gap slopes serve different purposes. A nonzero minor of the endpoint changes selects the same labels on both sides.
3. Every listed group must import at least as much independent signal as its number of selected labels. Overlapping windows then count each such label at $`\Theta(D)`$ distinct cuts, each cut limited by its own crossing rank. This is a count of rank across cuts. No conditioned losses at different heights are added. The rank and incidence tests can share the same continuations.
4. [The binary split-graph test (15)–(18)](controls.md) has one maximum per dimension, with $`2^{tp}`$ distinct maps and $`\Omega(n^3)`$ incidences when $`t,p,q`$ scale as $`n`$. On each row every shared first-bank label responds in **both** directions for every nonzero right probe. Even the quadratic summed rank survives arbitrary polynomial redesign. Yet at most $`2^p`$ of its masks can give a translate of the repeated maps $`X\mapsto AX`$. Thus the numerical incidence and rank requirements by themselves are compatible with linear cost.

**First gap and decision.** Stop charging these ranks or right directions separately. A putative $`O(D\log D)`$ graph may import many independent signals at once and reuse them. A distinct next test is whether one fixed triangular graph at that budget can realize the entire aligned family of differences while allowing the right data in (9) to vary. For each fixed right data matrix of full row rank, after restriction every fixed probe $`y e_j^\top`$ in the output sees differences supported on just input column $`j`$. The last calculation of [the control](controls.md#common-directions-distinct-maps) uses injectivity of a fixed linear reading of the mask to turn this restriction into a count. General graphs have changing backward readings, dependent raw rows and nonlinear dependence on the mask. No analogous count is proved for them. This proposed test is separate from bounds for unconstrained numerical factors.

## Consequence for a restricted lift pair

Use [triangular cubes (1)–(3)](../uniform-cost/cubes.md) at `4448b49025b64b90868e8493df51e546f64e0346`, with [independent review](../check-triangular/review.md) at `51bd3f021dbd662e7dede1b4febe4adab645cb2a` of the structural conversion. Suppose $`C_n+\pi(T_1)=\pi(T_2)`$ with one common projection, where the systems have $`k`$ variables and

```math
 0\le t_i\le b_i+\sum_{j\gt i}a_{ij}t_j,\qquad b_k=c\quad\text{in }T_c.
```

All other data are common and each upper bound is at least one on every feasible later suffix. Let $`b'`$ be the treewidth of the bipartite incidence graph of the variables and the $`k`$ upper inequalities, counting the diagonal incidences. Then

```math
 k(b'+1)=\Omega(D^2).
```

Indeed the reviewed elimination gives the support difference as the final positive part, with raw row $`\pi(e_j)`$ at gate $`j`$ and $`N_{ji}=a_{ij}`$ for $`i\lt j`$. Implement each gap by one affine gate feeding its own positive part. After deleting raw prices, identify the gap with its variable vertex and the positive part with its upper inequality. Every remaining wire is an incidence, including the wire from a gap to its positive part. Hence (8) applies, and the rank bounds apply directly to $`N`$. The two systems have $`2k`$ inequalities apiece. This deduction uses the special pair and its actual matrix. There is no incidence bound here for unrelated lifts, nor a claim that converting to triangular form preserves small treewidth.

## Comparison and attribution

* [Gradient fibers (5)](../gradient-fibers/fibers.md) at `62128dd487eb4b6660a7ef5fbc253ca7c6578e19` compares formal output and true value with a common gradient. [SLACK (3)](../dense-mixtures/variation.md) and [SLACK (8)](../dense-mixtures/directions.md) at `bcc45c9f1a86fdc5ef9403eb651c5b9d101dba35` give the separated identity and cubic incidence for factor differences. Here subtract two endpoint continuations, use two residuals per physical label and retain the common triangular dependencies. All formulas use the scalar graph itself.
* [Simultaneous execution (5)–(6)](../scalar-records/execution.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` already selects independent projected tight rows avoiding a prescribed list of spaces. In particular its forward selection also suffices for a window argument of the form (12)–(13) at polynomial size. The new parts include charging whole blocks by rank, enforcing the true backward differences on the same selected labels, retaining all repeated maps, removing the size bound for the static sum and allowing arbitrary grouping. [Shared paths](../path-overlap/paths.md) at `d595ed4ce80757cff5f9c23e3901fcc1180b1510` distinguishes upstream labels by a comparison of two prices. Here a fixed price and many incident endpoint continuations control every listed group. The [binary control](../binary-ancestors/control.md) and its [redesign argument](../binary-ancestors/redesign.md) at `f71967663872f154e5793101304ffe06f70b329c` supply the tractable family and fixed-subspace count used in our adverse case.
* For **formulas** the [quartic knot bound](../identified-inputs/formula.md) at `13b87f63e7a4df7221804a25b6b34b52c9f4874b` gives a stronger conclusion directly. Map a word to its integer value $`i`$ in binary and to $`i^2`$, both linear on singles and pair products. In line direction $`(x,-1)`$ the support is the maximum of $`ix-i^2`$ for $`0\le i\lt 2^n`$. Consecutive lines switch at the $`2^n-1`$ odd integers from $`1`$ through $`2^{n+1}-3`$. Thus at least $`(2^n-1)^{1/4}`$ formula occurrences are needed under that theorem. The present treewidth bound allows shared nonlinear outputs.
* [Pernet, v2, Definition 1, equation (1)](https://arxiv.org/pdf/1602.01246v2#page=1) ([ISSAC](https://doi.org/10.1145/2930889.2930915)) gives precisely the lower quasiseparable order used for $`w_*`$. [Kanté and Rao, v5, Definition 4.1](https://arxiv.org/pdf/0709.1433v5#page=29) ([journal](https://doi.org/10.1007/s00224-012-9399-y)) give the bi-cut rank used in $`\tau`$. We use real rank throughout. No finite-field algorithm or width comparison from that work is required. These definitions alone give no lower bound for the matrices of all representations of one function.
* [Gagneux et al., v2, Proposition 6.3 and Lemma 6.8](https://arxiv.org/pdf/2501.03017v2#page=12) ([journal](https://doi.org/10.1007/s10851-025-01253-x)) treat downstream signs at isolated switches in testing convexity. The endpoint subtractions here allow unrelated simultaneous ties throughout the graph. [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) ([journal](https://doi.org/10.1137/25M180130X)) bound virtual extension complexity by four times network complexity. The network-size comparison does not control cut ranks or incidence treewidth.

**Search coverage, 30 December 2026 UTC.** Searched the local program and history index, public semantic search and offline academic graph for signed reuse, switching and cancellation, matrix transfer across cuts, quasiseparability, rank-width, treewidth, superconcentrators and time-space bounds. Checked primary preprints and looked for references and citations under both preprint and publication identifiers. S2AG CS v2 is dated 10 November 2026 with CS-to-CS links, citing years from 2020 and abstracts from 2018. Crossref links run through July 2026 and arXiv snapshot 316 has updates through 29 December. Coverage of outgoing links for the two width references was sparse, and the Hertrich–Loho journal identifier was unresolved in the S2AG slice. Requested missing local PDFs and citation updates for both width papers. Journal and preprint versions need not coincide. Priority remains open.

## Reproduction and coverage

From the checkout root with the pinned sibling Mathlib build, run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
for f in "$d"/*.lean; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f") || exit 1
done
node --test graph/test_markdown_math.cjs
```

[Slots.lean](Slots.lean) checks finite signed pairing and separation by slot. [Windows.lean](Windows.lean) checks the internal triangular span and dimension argument and the window count given its incidence hypotheses. All four declarations passed Lean 4.19.0 at trust zero with `propext`, `Classical.choice` and `Quot.sound`. [Exact finite tests](controls.md#small-replay) cover selected identities, continuations and small graphs. Selection of relative open regions, packing, common minors, arbitrary sizes, tree decompositions, the binary family and the restricted lift deduction are hand arguments. There is no independent verdict on this ticket.
