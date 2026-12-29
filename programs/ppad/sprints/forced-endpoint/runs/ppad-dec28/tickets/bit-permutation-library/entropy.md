# A cost for describing matching constraints at their two ends

**WIDTH · sharing · candidate.** A balanced image query on an even number $k$ of positions is specified by two half-sets $`X,Z\subseteq[k]`$. Its positives are the permutations $`\pi`$ with $`\pi X=Z`$. A library consists of predicates on the permutation, chosen before the query. For **each positive** we may choose a different list. All predicates on that list must hold, and every permutation satisfying the list must be positive for that query. This is the positive certificate model. There is no limit on the number of lists available. Only the length of the chosen list matters.

This file proves an entropy inequality for certificates which can be expressed by forbidding individual matches. It uses a bound on the number of possible *descriptions*, even when a single description permits many different perfect matchings. [The application](rectangles.md) yields a superlinear improvement over $`k/\log k`$ for empty-rectangle tests, with arbitrary aspect ratios and overlaps.

## Local descriptions

Draw $`\pi`$ uniformly, choose $X$ independently and uniformly among the half-sets, and put $`Z=\pi X`$. For each draw select one certificate by any rule, depending on everything. The selection rule can be deterministic by fixing choices. Denote the full description by $W$, with at most $`2^{Ck}`$ possibilities for $`C\ge 0`$. We may include $`X,Z`$ by paying $`2k`$ bits. All entropies are in bits. The constant $C$ may vary with $k$.

Suppose the description gives row labels $`A_i`$ and column labels $`B_j`$. Each label gives a numeric rank $`a_i`$ or $`b_j`$. For each pair there are two fixed local acceptance tests $`R_{ij}(A_i)`$ and $`D_{ij}(B_j)`$. Require the following properties on **every** draw.

1. For an edge $`(i,\pi(i))`$ both tests pass, $`a_i=b_{\pi(i)}`$, and the common integer modulo two is $`1_{i\in X}`$.
2. For any pair $`(i,j)`$ on which both tests pass, $`a_i\le b_j`$.

Write

```math
 u=\frac1k\sum_i H(A_i),\qquad v=\frac1k\sum_j H(B_j).
```

Then for all sufficiently large even $k$,

```math
 (1+u)(1+v)\ \ge\ k\,2^{-32 C-64}.
 \qquad (1)
```

These are average description costs, without any assumption that the different labels are independent. The inequality is also valid if there is a small *set* of global descriptions but no fixed procedure for finding one. We do not sum the costs of verifying the matching clauses.

## Why ranks suffice even for global implications

In the application each list defines a bipartite graph $G$ of allowed row-column edges. The permutations satisfying the list are exactly the perfect matchings of $G$. An edge is in $G$ if and only if both of the local tests pass. A passing edge by itself may violate the desired colours. The only soundness assumption is that **every perfect matching** takes $X$ onto $Z$.

From $G$ choose a canonical perfect matching $`\rho`$, for example the lexicographically least. One exists since $`\pi`$ passes. Form the directed graph on rows with arc $`i\to h`$ when $`(i,\rho(h))`$ is allowed. Along a simple directed cycle, replacing the edges of $`\rho`$ by the cyclically shifted ones gives another perfect matching. Hence consecutive rows of the cycle have the same membership bit in $X$, by soundness of both matchings. Every strongly connected component is monochromatic, since every internal arc between distinct vertices belongs to such a cycle. Every edge used in *any* perfect matching lies inside a component after contraction, by the cycle decomposition relative to $`\rho`$.

Give the components a canonical topological numbering $`\ell`$ and let $`a_i`$ be twice the number of its component plus the bit of $i$ in $X$. Give column $j$ the rank $`b_j=a_{\rho^{-1}(j)}`$. This gives both properties, including on unused edges between components. Ranks need $`O(\log k)`$ bits per label. All ranks are functions of $G$ and the datum. In particular we never put a chosen perfect matching into the global description at a cost of $`\log_2(k!)`$ bits. The canonical choice is only used in the proof.

## Revealing a few column labels

Take

```math
 \epsilon=2^{-16(C+1)-7},\qquad
 \alpha=\epsilon/64,\qquad
 t=\left\lceil(1+u)/\alpha^2\right\rceil .
```

As independent public randomness $U$, draw $t$ column indices $`J_1,\ldots,J_t`$ uniformly with replacement, and a uniform prefix length $`l\in\{0,\ldots,t-1\}`$. Reveal the column labels $`F=(B_{J_1},\ldots,B_{J_l})`$. By subadditivity $`H(F\mid U)\le tv`$. The chain rule gives

```math
 \frac1{k^2}\sum_{i,j} I(A_i\mathbin{;}B_j\mid U,F)\le \frac{u}{t}.
 \qquad (2)
```

Indeed for each fixed $i$ the sum of the information gains on revealing the successive labels, with the indices known, is at most $`H(A_i)`$. At each prefix the next independent index gives the average over $j$. Knowing later independent indices causes no change in that conditional law. Average over the prefix and $i$.

Fix a realization of $`U,F`$ of positive probability. At $`(i,j)`$ let $`h_{ij}`$ be the largest possible integer rank $h$ with conditional probability greater than $`\alpha`$ of $`R_{ij}=1`$ and $`a_i\ge h`$. If no such rank exists take an integer below all ranks. Only finitely many ranks occur. Now

* $`\Pr[R_{ij}=1,\ a_i\gt h_{ij}]\le\alpha`$.
* In the other direction, if the threshold exists, the event $`R_{ij}=1,\ a_i\ge h_{ij}`$ and the event $`D_{ij}=1,\ b_j\lt h_{ij}`$ never occur together. They pertain to different labels. The product of their probabilities is at most $`(\ln 2)`$ times the mutual information of those labels under this conditional law. Indeed if the product measure gives the forbidden rectangle mass $z$, the divergence of the joint law from the product is at least $`-\log_2(1-z)\ge z/\ln 2`$ by grouping the rectangle and its complement. Thus the probability of the second event is at most that mutual information divided by $`\alpha`$. In the no-threshold case the second event is empty.

Let $E$ be the graph of pairs on which either the row passes above threshold or the column passes below threshold. Averaging with (2) gives

```math
 \mathbb E[|E|/k^2]\le \alpha+\frac{u}{t\alpha}\le2\alpha .
 \qquad (3)
```

At any actual matched pair outside $E$ the two ranks are equal and must equal $`h_{ij}`$. Their common bit is therefore predicted from $`U,F`$ and that pair alone.

## From all pairs to actual matches

A small area in (3) does not by itself control the number of errors along $`\pi`$. The global cost enters precisely here. For each fixed public draw there are at most $`2^{Ck}`$ possible graphs $E$. Indeed the label vectors and the revealed prefix are determined by $W$, and the conditional thresholds are fixed functions of the prefix and public draw.

For any one fixed graph of at most $`\epsilon k^2`$ edges, the probability that a uniform permutation hits it in at least $`r=\lceil k/8\rceil`$ places is at most

```math
 \binom{\lfloor\epsilon k^2\rfloor}{r}\frac1{k(k-1)\cdots(k-r+1)}
 \ \le\ (32e\epsilon)^r .
```

Choose $r$ edges. For incompatible choices the probability is zero, and otherwise it is the reciprocal falling factorial. Since $`32e\lt128`$, a union bound over all descriptions gives failure probability at most $`2^{-k}`$ for sufficiently large $k$. This bound uses the uniform permutation *before* the selection and holds for every public draw. There is no conditioning on a particular successful description.

By (3), $`\Pr[|E|\gt\epsilon k^2]\le1/32`$. Predict all $k$ bits by the parities of $`h_{i,\pi(i)}`$. The mean fraction wrong is at most $`1/8+1/32+2^{-k}\lt 1/4`$. The error vector together with $`\pi,U,F`$ reconstructs $X$. By entropy subadditivity and concavity of binary entropy $`h_2`$,

```math
 tv\ge H(F\mid U)\ge I(X\mathbin{;}F\mid\pi,U)
 \ge\log_2\binom{k}{k/2}-k h_2(1/4)\ge k/10 .
```

Here $X$ was independent of $`\pi,U`$. Finally $`t\le2(1+u)/\alpha^2`$, giving (1) with slack. This argument permits complete dependence between the tests and permits an arbitrary choice of description at every positive.
