# Refining all bounded integer shifts of a list of scores

**Author lemma for the slack test.** Suppose the $N\ge2$ scores $`s_i`$ and the extra price $\mu$ are homogeneous linear forms of the price $w$, or outputs of an earlier homogeneous graph. For a positive integer $m$, a common subdivision using $O(N\log(2Nm))$ additional physical binary maxima and linear gates fixes the weak side of **every** comparison

```math
s_i-s_j-b\mu\ \ \text{against zero},\qquad |b|\le m,\quad b\in\mathbb Z.       \qquad (1)
```

On each closed cone one of the two weak inequalities holds throughout, allowing equality on its boundary or everywhere. A single positive polytope of at most two lift inequalities per physical maximum, including the earlier graph, realizes such a refinement by its normal fan. It can have more walls than (1). The integers actually used on a cone can depend on the order established by the earlier graph.

For independent scores at $\mu=1$ these are the hyperplanes of the extended Catalan arrangement of type $`A_{N-1}`$, modulo a common translation. See [Fishel, Kallipoliti and Tzanaki, p. 1](https://arxiv.org/pdf/1302.2441#page=1) for the arrangement. Here we want a small lift refining it, with the spacing itself variable down to zero.

## A polytope retaining every comparison

Use a finite acyclic graph of signed linear combinations and binary maxima. Write each gate as a difference of two convex homogeneous piecewise linear functions. Linear inputs start as a linear form minus zero. A signed linear gate uses the corresponding nonnegative weights on the two sides, interchanging the sides of negatively weighted arguments. For a maximum use

```math
\max(a^+-a^-,c^+-c^-)
 = \max(a^++c^-,c^++a^-)-(a^-+c^-).
```

Thus there is still just one maximum per physical comparison. Sum the **positive outputs of every maximum** in this new graph, including intermediate ones, to get $`h_K`$. Each is a support function by Minkowski addition, nonnegative scaling and hull of a union. Here $K$ is their Minkowski sum.

Replace each new maximum by a variable bounded below by its two arguments. Minimize the sum of these variables. After free linear equations, every dependence on earlier such variables is nonnegative. Induction gives the true minimum at exact evaluation. In matrix form the constraints are $Ay\ge Bw$ with objective $`\mathbf1^\top y`$. By LP duality

```math
K=\{B^\top v:A^\top v=\mathbf1,\ v\ge0\}.
```

The dual set is feasible even at $w=0$ and its image is bounded since the support is finite everywhere. This costs $2G$ inequalities for $G$ physical maxima including shared and reused gates. The sign split and positive lift are standard, compare [Hertrich and Loho, Propositions 3.3, 3.5, 4.2 and Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) and the [local conversion comparison](../count-prior/conversion.md). The choice of what to sum matters here.

On each vertex normal cone of $K$, $`h_K`$ is linear. Every convex summand is then affine there, since its nonnegative convexity gap is bounded by the gap of the sum. Hence both inputs and the result of each original maximum are affine there by induction. One of its inputs wins weakly throughout the cone. Strict wins for opposite sides at two points would contradict affinity of the maximum on their segment. We may therefore fix one weak branch at every gate on the whole cone. In a sorting network this gives one fixed permutation valid also on all boundaries. No external rule selecting one of several optimizers is imposed.

## Refinement by folding

Use one maximum to get $`\tau=|\mu|`$ and hence a fixed weak sign of $\mu$. Sort the scores increasingly as $`x_1,\ldots,x_N`$ by a fixed network. Obtain the lower comparator output from the sum minus the higher. Define

```math
v_1=0,\qquad
v_{i+1}=v_i+\min(x_{i+1}-x_i,(m+1)\tau).
```

For each pair $i\lt j$, either some intervening gap is weakly on the capped side throughout the cone, or $`v_j-v_i=x_j-x_i`$ throughout. In the first case $`x_j-x_i\ge(m+1)\tau`$ settles every comparison in (1). This use of **successive** gaps allows arbitrarily large common offsets and distant clusters. Clipping the original scores separately can destroy the order within a distant cluster.

Choose $B$ least with $`2^B\ge(N-1)(m+1)`$. Each $`v_i`$ lies between zero and $`2^B\tau`$. Starting at $`y=v_i`$, replace

```math
y\ \longleftarrow\ \min(y,2^a\tau-y)
\qquad\text{for }a=B,B-1,\ldots,0 .
```

At stage $a$ the interval $`[0,2^a\tau]`$ folds into its left half. Each step preserves distance to the lattice $\tau\mathbb Z$ for $\tau\gt0$ and the last answer $`f_i`$ lies in $[0,\tau/2]$. At $\tau=0$ every answer is zero. This is an iterated triangular wave, compare [Telgarsky, Section 3](https://proceedings.mlr.press/v49/telgarsky16.pdf#page=8). Sort all $`f_i`$ with a second fixed network.

The **choices** of reflection carry more information than the final distance. On the entire cone, undoing the folds in reverse order gives fixed $`n_i\in\mathbb Z`$ and $`\sigma_i\in\{-1,1\}`$ such that

```math
v_i=n_i\tau+\sigma_i f_i,\qquad 0\le 2f_i\le\tau.
```

Indeed each inverse branch is the identity or subtraction from an integer multiple of $\tau$. For an uncapped pair compare

```math
v_j-v_i-b\tau=(n_j-n_i-b)\tau+\sigma_j f_j-\sigma_i f_i.
```

A nonzero integer coefficient controls the weak sign since the remainder has magnitude at most $\tau$. For a zero coefficient and opposite signs the sum of two nonnegative distances controls it. For a zero coefficient and equal signs use the second sort. Together with the fixed sign of $\mu$ this proves (1). Two [AKS sorts](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4), the caps and $B+1$ folds per entry give the claimed bound. Equalities at zero spacing, at a cap and at a reflection were allowed at every step.

## A local version of the summand comparison

Let $P,K$ be polytopes in the same real coordinates, and let $\mathcal W$ be a nonempty open set of prices. Suppose **each whole closed vertex normal cone of** $K$ **meeting** $\mathcal W$ admits a fixed maximizer $`p_r\in P`$ for every price in that cone, where $r$ is the vertex. The maximizer need not be unique. Then there are a single positive scale $a$ and a polytope $Q$ with

```math
P+Q\subseteq aK,\qquad F_{P+Q}(w)=F_{aK}(w)\quad (w\in\mathcal W).       \qquad (2)
```

The same conclusion holds for every sufficiently large $a$, with $Q$ chosen after $a$. This is a local variant of the [weak Minkowski summand criterion, Ardila et al., Theorem 2.3](https://fardila.com/Articles/deformations.pdf#page=4). The global criterion assumes fan refinement everywhere. We need containment everywhere and equality only on the price tests.

For each such $r$, seek $`q_r=ar-p_r`$. The global test for $`P+q_r\subseteq aK`$ is

```math
h_P(w)-w\cdot p_r\ \le\ a(h_K(w)-w\cdot r)
\quad\text{for all } w.
```

Use the finite-generator scaling argument of [paired-slack](../paired-slack/cone.md), with the positive side now scaled. On each vertex normal cone of $K$ the right deficit is linear, and the left deficit is sublinear. Take finite generators including both directions of any lineality. Where the right deficit is zero, $r$ wins, so the left deficit is zero by hypothesis. Otherwise take the ratio. A single $a\gt0$ above all ratios, across all generators and all selected $r$, suffices by subadditivity. Now take $Q$ to be the hull of these $`q_r`$. This proves global containment. Each vertex of the exposed face of $aK$ at any test is a sum $`p_r+q_r`$, which proves equality of whole faces even at ties.

For rational data of polynomial bit length in a polynomial-size graph, the scale can have polynomial bit length if the vertices of $P$ have polynomial bit length and we select vertices for $`p_r`$. The true gate forms on any fixed branch have polynomial bit length by triangular substitution, or determinants. This bounds vertex lengths of $K$. Intersect each normal cone with the unit infinity box and take its vertices as generators, using the differences of vertices of $K$ as defining rows. Determinants bound the bit lengths of generators, ratios and a sufficient integer $a$. The number of vertices of $Q$ need not be small. This is an existence statement with the negative term free.

**Adverse case.** Agreement just on the intersection of each cone with the tested prices would not justify the ratio step. In two dimensions take $`K=[0,1]^2`$, $`P=\mathrm{conv}\{(0,0),(1,-1)\}`$ and test a small ball about $(2,1)$. The unique vertex $(1,1)$ wins on the ball and $(1,-1)$ wins in $P$ there. Yet at $(1,2)$ the same vertex of $K$ wins while $(1,-1)$ loses. No translate placing that endpoint at $a(1,1)$ fits the other endpoint in $aK$. This is why the application includes comparisons guarding the entire cone.
