# Arbitrarily many hard comparisons joined through a hidden center

TIMING · `rep-dec25/cr-free-range` · 26 December 2026 UTC · [simulation](../../../../../../OBLIGATIONS.md) · candidate branching test

**Conclusion.** A fixed-bond nonnegative Boolean tree can have all the following features simultaneously.

* There are $`\Omega(\sqrt n)`$ disjoint arms. Every link on every arm independently allows either a copy or a fixed positive full-rank interaction. One common hidden state couples all arms.
* Each arm contains a comparison of two extreme scales that would require exponentially many states to resolve by an unambiguous weighted tree on its own bits. Even for the entire output one unambiguous estimate of log distortion polynomial in $n$ requires $`2^{\Omega(\sqrt n)}`$ states on every tree.
* A single compatible signed square list has polynomial total expanded edges. The upper bound works for arbitrary real site strengths of the specified signs, arbitrary choices of the arm trees and any number of arms. It handles **all** switch settings on one target tree.

The lower bound is on an estimator, with no consequence for arbitrary amplitudes. This tests the scope of [the substitution theorem](lift.md) at `f51848f858f5e3d250e74930d5b25159afb0bf6c`. It uses the comparison in [cr-switch](../cr-switch/gap.md) at `b83b72bda1ed9b3e36eb3ee03a75dbde9d2e0f6c`. The distinction from concatenating those examples is structural. Here the arms share one hidden center. On a chain of ambiguous segments, neighboring choices can influence one another through a growing number of independent intermediate states. That chain remains outside this proof.

## Model

Each site of each arm carries a hidden sign $`\sigma_v\in\{+1,-1\}`$ and one observed bit $`x_v`$. Its nonnegative factor is $`2^{\sigma_v d_v(x_v)}`$. Use any finite trees of sites attached by one edge each to the same hidden sign at the center. Pick one marked internal edge in each arm. Its removal leaves a plus side and a minus side. The values of $`d_v`$ at both letters are nonnegative on the plus side and nonpositive on the minus side. Magnitudes are unrestricted. Each edge, including the attachment, has one observed bit selecting a matrix

```math
I\qquad\text{or}\qquad M=\begin{pmatrix}1&1\\1&2\end{pmatrix}
```

on its two signs. The output sums the products of site factors and selected edge entries over all signs, including the center.

This is a tree source of fixed bond. Copies of the same sign at a high-degree site are enforced along a binary tree of equality tensors. Put each switch at a vertex between its two sites with one observed leaf. A local tensor with a bit argument can use a bond-two identity to its observed leaf. Suppress any unused degree-two vertices by contraction, and root on an edge with an equality tensor. These operations preserve the table with linear size and bond at most two. Fixed degree here is about the hidden dimensions. There is no limit on the number of simultaneous switches.

## Upper bound by two pins per arm

Condition on the center $s$. In each arm condition also on the sign $a$ at the plus endpoint of its marked edge. Write $`P_{isa}`$ for the contraction of the arm including the center link with these two boundary values fixed. Then

```math
P=\sum_{s\in\{+1,-1\}}\prod_i(P_{is,+1}+P_{is,-1}). \qquad (1)
```

All four conditional contractions on an arm use the same tree.

To estimate one of them, delete the edges set to $M$ and retain the copy edges. In a copy component, obey any fixed boundary sign. A conflict makes this alternative zero. In an unforced component use the sign of its side. This is well defined since every component meeting both sides contains the pinned site. A zero-strength site follows the appointed side as well. Let $Q$ be the product of the selected site factors, zero on a conflict. With $v$ sites and $e$ edges including the center link,

```math
Q\le P_{isa}\le 2^{v+e}Q . \qquad (2)
```

The selected assignment contributes at least $Q$ since every allowed edge entry is at least one. It maximizes the product of the **site** factors among feasible assignments separately on each component. There are at most $`2^v`$ assignments and each link costs at most a factor two. All signs in this argument are labels for nonnegative values.

Here is an unambiguous estimate on the required tree. Send along both directions of each edge the subset of pinned signs reachable on the sender's side via copies, stopping at the deleted edges. Messages across a deleted edge are empty. Each other outgoing subset is the union of the incoming subsets from the other neighbors with any local pin. These tests determine messages uniquely by recursion from the leaves in each directed component. Each site takes the union from all neighbors and its own pin. Reject a conflict, use the indicated sign if present, otherwise use the appointed side. Multiply the selected site values. This network uses constant state sets even after bundling both directions on each edge. On the binary equality expansions use the same rules with forced copy links and the same side throughout a site. At a switch vertex gate the two directions by its bit. This gives a common binary layout for the estimate and the source. Estimator entries can be much larger or smaller than the distortion in (2).

Apply the substitution theorem to (1). On each arm, for each center value, the outer input consists of **two** alternatives, each represented by a pair of real numbers. Their four entries are the coordinates of a quaternion. Multiply along the chosen outer tree, taking four outputs for each value of the center. Their squared norms give exactly the outer polynomial on all pair assignments. This meets the theorem's uniform requirement with linear outer cost. Only a single arm uses the potentially long correction list in each term of the resulting interpolation. A binary tree of any shape joining the balanced arm subtrees works.

The same argument permits any fixed number of marked edges per arm whose deletion makes each remaining part one-sided. Pin one endpoint of each marked edge. There are constantly many alternatives, and every unforced copy component is again one-sided. The scaled orthogonal matrix rule in [the outer test](lift.md#outer-combinations-that-pass) then applies. The argument also permits extra bounded-range or root-estimated nonnegative factors on the alternatives on the same arm tree. A product of a fixed number of such factors multiplies their bonds, and the corresponding products of estimates remain unambiguous.

## Why one estimate for the product is impossible in general

Use $h$ arms, with $h$ a large multiple of twelve. On each use the [graph digit construction](../cr-switch/gap.md#a-family-with-many-distinct-partial-sums-on-every-tree) from the pinned comparison. Choose a simple graph on $h$ vertices with at most $`24h`$ edges, having an edge between every two disjoint sets of size $`h/4`$. For example take the union of 24 independent permutations as undirected edges and remove duplicates and loops. For a fixed disjoint pair, missing in one permutation has probability at most $`(3/4)^{h/4}`$. The union bound over $`3^h`$ pairs is below one.

Use the vertex bits $`x_u`$ as the plus sites and the two private bits $`y_e,z_e`$ of each edge as the minus sites. With positions numbered from zero put

```math
Z=\sum_{e=uv}8^{j(e)}(x_u+x_v-y_e-2z_e),\qquad L=2^{4h}.
```

Use the corresponding coefficients so the sum of site strengths is $`1+LZ`$, adding the one to a plus site at both bit values. The graph is only used to set the weights. The actual tree inside each arm can be any two trees on the two sides joined by the marked edge. Counting the independent switches too gives $`n=\Theta(h^2)`$ bits.

Fix all arm-internal switches to copies and all center links to $M$. Fix the other arms' data to zero. On the remaining arm the complete output becomes

```math
\alpha 2^{1+LZ}+\beta 2^{-1-LZ}
```

where $`1\le\alpha,\beta\le 2^{3h}`$. Indeed for a fixed center the inactive arms each contribute between one and five, the open link contributes one or two per choice, and there are two center states. For large $h$ this gives the stated bounds. Even on this pin the center interaction need not factor across arms. The two vectors of arm values for different values of $Z$ and the two center choices are nonproportional because $M$ is invertible. Keeping two arms free gives a rank-two flattening between them, with a positive diagonal weight for each center value coming from the other arms.

Consider one unambiguous weighted estimate on **any** binary tree, within factor $`2^{2^h}`$ in both directions. Keep the fixed inputs as constants. An edge splits the chosen arm's vertex bits with at least $`h/3`$ on either side, by descending through the heavier child by those counts. A maximal matching of crossing graph edges has size $`p\ge h/12`$, since otherwise the unmatched vertices would leave two opposite sets of size at least $`h/4`$.

On each matched edge, choose the endpoint on the side opposite $`y_e`$. Vary these chosen bits, set all other vertices to zero, and in **every** edge digit use $`y_e+2z_e=x_u+x_v`$. The complete assignments have $`Z=0`$. Row partial sums on the lower side are integers. In each matched digit the row contribution is the chosen bit up to a fixed sign, and differences of digits everywhere have magnitude at most five. The highest differing digit dominates the others. Hence the $`N=2^p`$ row partial sums $`a_1\lt\cdots\lt a_N`$ are distinct after sorting. Cross the corresponding inside and outside assignments. This gives exactly $`Z=a_i-a_j`$.

For the estimate's base-two logarithm $H$ on this submatrix,

```math
\big|H_{ij}-L\lvert a_i-a_j\rvert\big|\le 2^h+3h+2 .
```

Here the inner bars denote absolute value of the integer difference. Take successive differences in both axes. For the ideal values this gives a diagonal matrix with entries $`-2L(a_{i+1}-a_i)`$. Each new error is at most four times the displayed bound. Since $`4N(2^h+3h+2)\lt 2L`$, strict diagonal dominance gives rank $`N-1`$. Differences cannot increase rank. This is the [mixed difference test](../cr-switch/gap.md#rank-after-multiplicative-perturbations), with [its Lean rank lemma](../cr-switch/Distance.lean) in that revision.

At the cut, each of $w$ states of an unambiguous estimate contributes a positive product on a rectangle. These rectangles are disjoint since two positive contributions would give two accepting runs. On each rectangle the logarithm is a sum of a row function and a column function. Extending this summand by zero outside the rectangle costs rank at most two using the respective support indicators. Consequently $`2w\ge N-1`$. This proves the lower bound even for the stated distortion, which exceeds $`2^{\mathrm{poly}(n)}`$ for every fixed polynomial at large $n$.

For the local comparison just suppress the center coefficient and compare $`2^{1+LZ}`$ to $`2^{-1-LZ}`$ on a single arm. Even allowing a factor of two in choosing the larger gives the same decision, because the ratio between the larger and smaller is always at least four. The indicator on the crossed grid is triangular of rank $N$. An unambiguous selector gives this indicator by retaining a specified decision, replacing positive transition weights by one. Its bond is at least $N$. This test applies separately to every full arm. No such comparison is made by the upper bound.

## Checks and boundary

[Exact Python replay](arms.py) checks 1,024 conditional cases, including 256 infeasible ones, on a four-site arm with a branching vertex, two pins and all switch choices. It verifies a positive two-arm minor. On the complete graph on four vertices it checks 384 placements and 3,456 mixed differences. These are finite checks. The estimates, splicing, growth rates and application of the rank argument are hand proofs. The lifted square computation is tested separately in [the composition replay](lift.py).

This establishes the benefit of conditioning on a common center over obtaining a single unambiguous estimate. It does not exclude a polynomial **sum** of such estimates. In particular, the one-arm log rank calculation requires a disjoint rectangle partition. A logarithm does not distribute through a sum of positive contributions on overlapping rectangles. Independent review and priority remain open.

```sh
python3 -B "$T/arms.py"
node graph/github_math.cjs "$T/arms.md"
```
