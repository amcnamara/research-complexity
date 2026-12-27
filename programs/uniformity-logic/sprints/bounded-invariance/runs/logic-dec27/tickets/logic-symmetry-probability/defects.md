# Paying for every failure at an irrational boundary

Count starts on the same labelled graph, including all components. Let $n$ be the number of vertices and $b$ the number of true starts. Put

```math
 \alpha=\frac{2-\sqrt 2}{4},\qquad
 \delta=29\sqrt 2-41,\qquad
 \mu=3-2\sqrt 2 .
```

We use $`0\lt\delta\lt1/80`$, $`1/8\lt\alpha\lt1/2`$ and $`0\lt\mu\lt1/5`$, all by squaring rational bounds. The construction ensures $`4b\le n`$. For $`n\gt0`$ the test $`8b(n-b)\ge n^2`$ is then equivalent to **strictly positive** margin $`b-\alpha n`$. Factor the difference as $`8(b-\alpha n)((1-\alpha)n-b)`$. The second factor in parentheses is positive and the first cannot vanish by irrationality.

## Data allowed in a damaged graph

The [local rule](hierarchy.md) and its [graph implementation](ports.md) will supply these hypotheses.

* Checked cells are disjoint vertex sets. Each has a letter $A$ or $B$ and an activity bit. The good cells $G$ pass an additional local test. Write $d$ for the number of remaining checked cells and $r$ for the number of good roots. Roots are designated by a field, and good roots have letter $A$.
* For one positive integer $K$, use the following numbers of vertices and upper bounds on true starts in each cell, multiplied by $K$ and doubled if active. Only **good** cells contribute true starts. Other vertices, including all vertices outside checked cells, still count in $n$.

| Letter | Vertices | Allowed votes | Weight $w$ |
|---|---:|---:|---:|
| $A$ | 116 | 17 | $1$ |
| $B$ | 164 | 24 | $`-\sqrt 2`$ |

The first two numbers in each row give exactly $`\delta w`$ for votes minus $`\alpha`$ times vertices before scaling. The substitution

```math
 \sigma(A)=AAABB,\qquad \sigma(B)=AAAABBB
```

has the complementary property that the sum of weights in the output word is $`\mu`$ times the input weight. These identities are direct expansions using $`(\sqrt 2)^2=2`$. A whole substituted word has small signed weight, but summing only complete levels would assume too much.

* Horizontal edges $H$ between good cells form a partial injection. Both activity and the choice between expansion and stopping are preserved along these edges.
* Each good expanded cell has two horizontal rows of children, each spelling its substituted word. All these slots across all good expanded cells are distinct checked nonroots, possibly failing. Within a row consecutive children are joined by $H$ when good. If two adjacent good expanded parents have all children good, the last child of each row of the first parent links by $H$ to the first child of the corresponding row of the second.
* At most $14d$ good nonroots have no good expanded parent. They can be charged to slots at failed checked parents.

No bound on the number or shape of components is needed. In particular the child relation need not be well founded away from roots.

## Two projections on subsets

Call a good expanded parent complete if all its children are good. At most $d$ good expanded parents are incomplete by disjointness of the slots. Thus at most $28d$ good nonroots lie outside complete blocks, counting at most fourteen children of each incomplete parent as well.

For any subset $S$ of $G$, write $`W(S)`$ for the sum of weights, and $`V(S)`$ for the number of directed good-to-good horizontal edges with exactly one end in $S$. For $`j=0,1`$ let $`P_j(S)`$ consist of the complete parents whose **first** child in row $j$ belongs to $S$. We claim

```math
\begin{aligned}
 V(P_0(S))+V(P_1(S)) &\le V(S)+4d,\\[0pt]
 W(S) &\le r+56d+14V(S)+\mu\big(W(P_0(S))+W(P_1(S))\big).
\end{aligned}
```

For the first inequality, a crossing between complete parents forces a crossing on the horizontal path between the two corresponding first children. Those paths are edge disjoint, even across both projections. All edge sources in such a path are children in the specified row of the source parent. Each parent has at most one outgoing edge. Any other crossing in a projection must touch an incomplete good expanded parent, since expansion agrees across the edge. There are at most two incident edges per such parent in each projection.

For the second inequality, roots contribute at most $r$ and ungrouped good nonroots at most $`2\cdot28d`$. In every complete row replace the membership indicators by that of the first child. This gives exactly the two terms with coefficient $`\mu`$. A row that changes has an internal crossing edge, distinct for different rows. Its replacement error is at most $`7\cdot2`$ since each absolute weight is less than two.

Take the finite maximum $`M=\max_{S\subseteq G}(W(S)-20V(S))`$, which is nonnegative by using the empty set. At a maximizer $S$, insert the two inequalities and the definition of $M$ to get

```math
\begin{aligned}
 M &\le r+56d-6V(S)+\mu\big(2M+20(V(S)+4d)\big)\\[0pt]
   &\le r+72d-2V(S)+2M/5.
\end{aligned}
```

In particular $`M\le 2r+120d`$. This uses no iteration to an assumed base case. Cyclic projections are possible under the stated hypotheses.

## A clean root survives

Let $T$ be the active good cells. Both $G$ and $T$ have zero variation. Activity therefore permits a second copy of the bound without a charge per time boundary. The total margin satisfies

```math
 b-\alpha n\le K\big(\delta(W(G)+W(T))-116\alpha d\big).
```

If $`r\le d`$, the sum of weights is at most $244d$. Since $`244/80\lt116/8`$, even this much favorable discrepancy cannot pay for the failures. The margin is nonpositive, also when $`r=d=0`$. A passing graph must have $`r\gt d`$.

Follow children of good expanded cells from every good root, stopping at failures. Each reached nonroot has a unique generating slot among all good expanded parents. Reversing that slot takes a reached cell back to its unique root, with no repeated cell possible since a root is never an output. In more detail, two paths to the same cell must have equal last slots and parents until one has length zero. Then both have length zero. This also rules out cycles reached from roots. Distinct roots thus encounter disjoint sets of failures. At least one root has **all** descendants good. This implication allows damaged components on the same graph as a genuine history.

[Lean](Defects.lean) verifies the scalar identities, criterion, maximum argument given the two projection inequalities and the final comparison given its caps. [Finite tests](masks.py) check both projections on partial rows, including abstract cycles. The incidence and ancestry arguments above are mathematical proofs.
