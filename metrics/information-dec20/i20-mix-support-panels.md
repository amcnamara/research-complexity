# Three simultaneous replacements can force exponential cost where two fail

MIX · i20-mix-support · Strengthens the [support-only divergence bound](i20-mix-support-leak.md) for a class of pairwise obstructions. There is no internal contrast assumption. The input block may be sparse, and the pair factors may couple any two visible sites.

## Finite test

Fix a law $p$ with support $S$ on a finite block. Take two tables $`A,B`$ of the same size with columns indexed by $`[r]`$. Every entry is a whole block word. The following is a sufficient test.

1. Every entry of $A$ lies in $S$, while some entry of $B$ does not.
2. Within each row, the multiset of letters at each individual site agrees between $A$ and $B$.
3. Over the whole table, the multiset of pairs at each pair of sites agrees.

For **two or three columns**, there is $`c\gt0`$ such that every complete visible pairwise law $Q$ on $n$ blocks, including limits, satisfies

```math
 \mathcal A(p^{\otimes n},Q)\le e^{-cn}
 \qquad\text{for all sufficiently large }n .
 \qquad (1)
```

Consequently every fixed TV error below one or bounded reverse second moment requires exponentially many labels by [the mixture inequalities](i20-mix-order.md#product-lemma). Labels are the only hidden variables. No strength or sparsity bound is imposed.

For a fixed number of columns the test is finite. Enumerate pairs of possible rows satisfying the first condition on $A$ and the second condition. Assign nonnegative multiplicities to row pairs, imposing the third condition linearly and requiring total unsupported output count at least one. A feasible real system admits a rational solution, which can be scaled to integer multiplicities. If $S$ is a maximum set of a pairwise score the test must fail, since the total score is preserved and every input entry maximizes it.

## The combinatorial input

For a general $r$ let $`F_r(l)`$ be the largest size of a subset of $`[r]^l`$ without $r$ distinct words such that each column of the words is constant or a permutation of $`[r]`$. Suppose

```math
 \limsup_{l\to\infty} F_r(l)^{1/l}\lt r .
 \qquad (2)
```

For $`r=2`$ the maximum is one. For $`r=3`$ the desired triples are exactly the nonconstant zero-sum triples over the field of three elements. Thus (2) follows from [Ellenberg and Gijswijt, Corollary 5](https://arxiv.org/pdf/1605.09223#page=3).

Under (2) there are $`\gamma,\beta\gt0`$ such that, for all large $l$, a set of density at least $`e^{-\gamma l}`$ contains such a configuration with at least $`\beta l`$ permutation columns. Greedily pack points at mutual distance at least $`\beta l`$, losing at most the volume of a Hamming ball. This volume has exponential rate at most $`H_2(\beta)+\beta\log(r-1)`$ for small $`\beta`$, where $`H_2`$ is binary entropy in nats. Indeed the binomial probabilities of parameter $`\beta`$ give $`\sum_{j\le\beta l}\binom lj\le e^{lH_2(\beta)}`$. Choose $`\beta`$ and $`\gamma`$ so the packed size exceeds $`F_r(l)`$. Any two of the resulting words differ exactly on the permutation columns.

## Preserving the crossing factors

Expand the two tables by including every column permutation of each row in both. Index the expanded rows by $t$ and write $R$ for their count. Let $`h\ge1`$ be the total number of unsupported entries of the expanded $B$. Use the same letters $`A,B`$ for these expanded tables.

For each of the $n$ block positions make an array of $Rr$ words indexed by $`(t,j)`$. Either use a frozen vector, whose word may depend on $t$ but is repeated across $j$, or use $`A_{t,\sigma(j)}`$ for some permutation $`\sigma`$ allowed to vary with the block. Replace every such $A$ by $B$, using that block's same permutation. All one-site and two-site tables of the $Rr$ global rows are preserved.

Within one block this follows from the test. In a pair involving a frozen block, sum first over $j$ at each $t$ and use the second condition. For two replaced blocks fix $j$. The two column indices are either equal or different. Over all permutations of an original row the equal case samples one uniform column, and the different case samples two ordered distinct columns. For a given pair of letters, the count of ordered distinct draws before normalization is the product of the separate counts within the row minus the same-column count. The products agree row by row and the subtracted counts agree in total. This also works when the same local site index occurs in both blocks. Thus for the input and output global words $`X_{tj},Y_{tj}`$,

```math
 \prod_{t,j}Q(X_{tj})=\prod_{t,j}Q(Y_{tj}).
 \qquad (3)
```

The identity holds with zero factors and passes to limits.

## Obtaining simultaneous high scores

Write $`P=p^{\otimes n}`$, $`s=\min_{x\in S}p(x)`$ and $`G=\{x\in S^n:Q(x)\ge\eta P(x)\}`$. Choose $`m=\lfloor\alpha n\rfloor`$ positions uniformly in order, calling their set $J$. We will fix $`\alpha\gt0`$ small. First generate $R$ independent $P$ words by the following decomposition. Off $J$ use the ordinary law $`p^{\otimes R}`$ per position. At each selected position independently, with probability $`\tau=s^R/2`$ take a uniform column of the expanded $A$ as the $R$ words there. Otherwise draw the normalized residual after subtracting that part of the distribution. This is feasible because every used vector has mass at least $`s^R`$.

Expose everything except the labels of the $l$ active columns. The remaining cube is $`[r]^l`$. The expected density of label strings making all $R$ words lie in $G$ is $`P(G)^R`$. The probability of $`l\lt\tau m/2`$ is exponentially small in $m$ by the binomial tail bound. For larger $l$, either the density is below $`e^{-\gamma l}`$ or the successful strings contain the configuration above with at least $`\beta\tau m/2`$ permutation positions. Reading its $r$ strings gives the input rows in (3), using constant columns and all residual positions as frozen vectors.

Bound this last event for each **fixed** configuration after conditioning on the activation pattern, before sampling the locations and the other words. There are at most $`(r+r!)^m`$ choices. Let $`U_t`$ be the product of probabilities under $p$ of row $t$ outside $J$. Let $`d_{tj}`$ count the unsupported positions in the output row. These numbers are determined by the fixed configuration and

```math
 \sum_{t,j}d_{tj}\ge h\beta\tau m/2.
```

On success, every input probability under $Q$ is at least $`\eta s^m U_t`$. By (3), the indicator of success is bounded by $`(\eta s^m)^{-1}`$ times the geometric mean of the ratios $`Q(Y_{tj})/U_t`$. Each ratio has expectation at most $`(m/n)^{d_{tj}}`$. Indeed averaging off $J$ cancels the denominator, leaving at most the $Q$ mass of words with exactly $`d_{tj}`$ unsupported blocks all lying in $J$. Any fixed set of that size is contained in a uniform $J$ with probability at most $`(m/n)^{d_{tj}}`$. Apply Hölder over all rows to obtain

```math
 P(G)^R\le
 \Pr\{\mathrm{Bin}(m,\tau)\lt \tau m/2\}
 +e^{-\gamma\tau m/2}
 +\frac{(r+r!)^m}{\eta s^m}
   \left(\frac mn\right)^{h\beta\tau m/(2Rr)} .
```

Set $`\eta=e^{-m}`$ and then choose $`\alpha`$ small enough for the last term to decay exponentially in $m$. Since $`\mathcal A(P,Q)\le\sqrt{P(G)}+\sqrt\eta`$, this proves (1).

## A sparse example that needs three columns in this test

Use a triangular lattice with both coordinates modulo six. Color a vertex $`(i,j)`$ by $`i+2j`$ modulo three. Each of three sites holds one vertex of its color. For each lattice location use the two triangles

```math
 \begin{aligned}
 U_{ij}&=\{(i,j),(i+1,j),(i,j+1)\},\\[0pt]
 D_{ij}&=\{(i+1,j+1),(i+1,j),(i,j+1)\}.
 \end{aligned}
```

Read each as a word in color order. Let $S$ consist of the upward triangles $`U_{ij}`$, and give them any positive probabilities summing to one. Every edge occurs exactly once among upward triangles and once among downward triangles. Thus the two lists give a support violation. Each upward triangle is determined by any two of its sites, so every log table on $S$ extends to a pairwise score. There is no internal witness.

Group each list by its vertex of color zero. Each vertex is in three triangles of each kind. Its incident edges give identical multisets on the other sites, so these triples supply the rows of the test with $`r=3`$.

With $`r=2`$, any recombination of two inputs up to exchanging the two outputs swaps at most one site. All output pairs must be lattice edges by the third condition. Each edge has exactly two possible completing vertices, as seen by intersecting the two neighbor lists with offsets $`\pm(1,0),\pm(0,1),\pm(1,-1)`$. Thus a changed vertex must move to the opposite vertex of the other triangle incident to its unchanged edge. From an upward triangle this displacement is one of $`(1,1),(-2,1),(1,-2)`$. None of their negatives belongs to the list modulo six. A swap of two distinct letters would require opposite displacements. Hence every permissible output stays in $S$, ruling out two columns. As a closure control, adding the downward triangles gives exactly the support exposed by requiring all three pairs to be lattice edges. Its uniform law is one pairwise law with zero factors.

The [finite check](i20-mix-support-panels.py) verifies this example and lattice sides nine and twelve. It exhausts 85,779 two-row probes and 972 pair tables including every choice of the two block permutations. Run with `python3.13 -B`.

## Remaining implication

For an arbitrary pairwise support violation with lists of length $r$, take the lists themselves as a single pair of rows. Thus (2) for that particular $r$ suffices for the unrestricted pairwise exponential bound. This reduction requires a base **strictly smaller than the alphabet size** at matching petal count. A bound $`C_r^l`$ with unspecified $`C_r`$ does not supply it. No claim for arbitrary $r$ is made here. Nor do the permutation counts above handle interactions touching three independently permuted blocks. Hand derivation, with separate finite checks. No priority or class claim changes.
