# Repeated classes mixed with an arbitrary partial matching

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author extension of [the tree construction](trees.md) at `69919e1d112886c28b83a9d12c2c33b32cb283e2`. Work with [the same physical prices and contacts](order.md#1-prices-and-contacts). Fix an integer $`0\le K\le\sqrt N`$ and a graph $G$ with $g$ edges on the labels. Neither the matching nor any exceptional label locations are specified to the body, apart from $G$.

**Theorem.** A single body of cost

```math
                       O(2^K(K+1)N^2\log N+Ng)
```

has at most $`O((K+1)N^2+Ng+Nh^2)`$ patterns at any one point for every labeling satisfying the following rule. Regard both constants as the two signs of one additional class. A class is opposed if both signs occur. Partition the opposed classes in any way into these three types.

* **Graph.** All opposite pairs in each such class belong to $G$. There are at most $h$ free bits of this type. Multiplicities can be unbalanced and arbitrarily large.
* **Root.** At most $K$ physical labels in total belong to these classes. There is no requirement that any of their opposite pairs lie in $G$.
* **Ordinary.** The remaining opposed classes have just one copy of each sign. Their matching is arbitrary.

All unopposed copies are unrestricted and will also be called ordinary. The labeling and partition are common to the patterns counted. The laws can have unrelated tight masses, arbitrarily small positive pattern masses and arbitrary choices of representatives. In particular, with fixed $K$, $`g=O(N\log N)`$ and $`h=O(\sqrt{N\log N})`$, both costs are of the requested order. For $`G=\varnothing`$ this permits any bounded number of arbitrarily located additional labels in repeated opposed classes. For example, one unknown class with two copies of each sign works with $`K=4`$. With $G$ a star and $`h=1`$ this also allows a class with an arbitrary subset of its leaves opposite the center, alongside the unknown matching. No split is imposed in either example.

## 1. One hull with some edge bounds removed

Use complete binary trees as in [the tree lift](trees.md#1-a-tree-with-only-quadratically-many-inequalities), now with $D$ leaves for $D$ the first power of two at least $`8N`$. Take the convex hull of $L$ such bodies, where

```math
               L=\left\lceil 2^{K+40}(K+1)\ln(2N)\right\rceil .
```

Use the same homogeneous formulation with $L$ nonnegative weights summing to one. Write $Q$ for its aggregate readings. For the final readings $q$ enforce

```math
 \begin{aligned}
           -1\le q_{ij}&\le1,\qquad q_{ij}\le Q_{ij} &&(ij\notin G
                    \text{ for the latter bound}),\\[0pt]
              q(t)&\le1 &&(t\text{ contains an edge of }G),\\[0pt]
     \sum_{i\lt j}(q_{ij}-\eta)_+&\le (K+2)N+g,\qquad\eta=1/256 .
 \end{aligned}
```

Every other triangle bound follows by monotonicity from the tree inequalities. These constraints, including upper variables for positive parts, give the asserted cost. The convex hull allows a different collection of trees and weights at different winning points or competitors, with no freedom to choose the physical placements again. All upper bounds hold on the full lift.

## 2. Many usable choices within one list

Draw the placements uniformly and independently. For any specified set of at most $K$ labels require a prescribed side of the root at each. Call a tree eligible when all these requirements hold. Its probability of eligibility is at least
```math
     2^{-K}(1-2K/D)^K\ge 2^{-K}(1-2K^2/D)\ge (3/4)2^{-K}.
```
Indeed each exposure leaves at least $`D/2-K`$ acceptable leaves. The same estimates are valid for $`K=0`$. For one fixed prescription the number of eligible trees has mean $`\lambda\ge (3/4)2^{-K}L`$. The probability of fewer than $`\lambda/2`$ is at most $`e^{-\lambda/8}`$, by applying Markov to two to the negative count and using $`\ln 2\lt3/4`$.

Use $`J=\lceil2^{24}(K+1)\ln(2N)\rceil`$ pairs of eligible trees in increasing order of index, failing the test if too few exist. We have $`2J\le\lambda/2`$. Conditional on **which** trees are eligible, the eligible placements are independent with the individual conditional distribution. On labels outside the prescription, any specified arrangement of at most four labels between the two root sides has probability at least $`(3/8)^4`$. Indeed even conditioning on all exact placements of the prescribed labels leaves at least $`D/2-N`$ available leaves per side at every exposure of other labels.

Use the prescription to send all positive root labels to the left and all negative ones to the right. In each eligible tree mark every root label at the root. Leave every graph label idle. On the ordinary labels use [the same competitor rules](trees.md#3-a-simultaneous-choice-of-the-placements) for a desired product between two ordinary bits, including all ordinary matched marks.

* With two paired targets, the probability $p$ of the desired interaction being one in a single tree is at least $`2(3/8)^4\gt1/32`$ by the two prescribed root configurations. Swapping a mate pair preserves the conditional distribution. The probability of minus one is also $p$, so the better tree has expected reading $`2p(1-p)\ge1/32`$.
* With an unpaired target use the first tree in each pair. Requiring the correct root sides on at most three labels has probability at least $`(3/8)^3\gt1/32`$. The target entry is nonnegative in every case.
* All other interactions across distinct ordinary classes still have zero mean by the same swaps and idle choices. This statement excludes interactions between the two target classes. No estimate involving a root label is needed.

Take the equal mixture of the $J$ chosen trees. Each of these entry tests fails to be within $`\eta`$ of its conditional mean with probability at most $`2e^{-J\eta^2/2}`$ by [the bounded-variable calculation](trees.md#3-a-simultaneous-choice-of-the-placements). For each prescription there are fewer than $`10^6(2N)^8`$ local tests as before. Membership of every graph class need not be recorded, since idle marks have no effect on the tested entries. There are at most $`(2N+1)^K`$ prescriptions by listing signed labels and padding as needed. The sum of the two failure bounds over all prescriptions and entry tests is below one for sufficiently large $N$. Fix a successful list. This proves simultaneous availability even for a partition chosen after inspecting the list.

## 3. Completing the competitor and counting contacts

Keep the resulting aggregate readings on all pairs without graph labels. On pairs within a graph class set the reading to one for opposites and minus one for the same sign. Set the remaining pairs involving graph labels to zero. The only increases above the tree readings are permitted by $G$. Triangles without graph labels obey the tree bound. With one graph label at most the edge on the other two contributes. With two or three graph labels there is at most one nonzero edge unless all three use the same class, in which case the reading is one or minus three. Thus all the explicit inequalities hold too.

Each opposite pair gives reading one and has cancelling readings to every third label. For graph labels this follows by the replacement, and for root and ordinary matched labels it follows from marking them in opposite children of their common node. Consequently the competitor saturates every tight triple.

When the two ordinary target bits $a,b$ have multiplicities $`t_a t_b\le N`$, the positive budget is sufficient. At most $g$ positive graph entries, $`KN`$ entries involving root labels, $`N/2`$ ordinary matched entries and $N$ target entries can contribute. Within one unpaired bit the entries are nonpositive. Each contribution is at most one.

Consider patterns **without** root bits and **with at least two** ordinary bits. For an eligible ordinary target pair as above, every pattern representative receives reading at least $`1/32-3\eta=5/256`$, since any graph label in the remaining position contributes zero. Hence at the common winning point some physical edge in that pattern must have value at least $`5/768`$. This exceeds $`\eta`$ by more than $`1/512`$. The same budget at that point and the bound of $`2N`$ patterns per edge give $`O((K+1)N^2+Ng)`$ patterns.

Those with two ordinary bits but no eligible ordinary pair also cost $`O(N^2)`$. There are at most $N$ pairs with $`t_a t_b\gt N`$, by summing all products, and at most $`4N`$ patterns per such pair. This argument includes three ordinary bits by choosing any two. Patterns with a root bit cost $`O(KN^2)`$ and patterns with at least two graph bits cost $`O(Nh^2)`$. This proves the assertion.

## 4. Why the conditions still matter

For fixed $K$ and $`g=O(N\log N)`$ this same construction has unrestricted count at least $`\Omega(N^3/\log^3 N)`$. Take an independent set of $G$ of size at least $`N^2/(N+2g)`$. For example, retaining a label when it precedes all its neighbors in a random order gives expected size $`\sum_i 1/(1+\deg i)`$, with the claimed lower bound by Cauchy. Use a multiple of four labels in this set. The projection to their pairs is exactly the tree hull with independent downward bounds and the displayed global budget on the retained pairs. For extension to all labels keep the same tree weights, make all other labels idle and put minus one on every edge touching them. The explicit triangle constraints then hold, and no extra positive budget is spent.

At positive distinct retained pair frequencies, the [tree dimension proof](trees.md#6-why-the-tree-body-fails-with-repetitions) applies. At an edge attaining the aggregate cap, its added downward inequality is tight too. Otherwise the same threshold and transfer argument allows at most one extra free coordinate. The winning face has dimension $`O_K(N\log^2 N)`$, which is little-oh of the retained size to the power $`3/2`$. A generic positive matched law on these labels has strictly ordered positive frequencies. [The two-copy theorem](pairs.md) gives the asserted count. If $`g=O(N)`$ the count is cubic. Thus the improvement concerns the protected labelings only, with no unrestricted verdict.

The proof uses [the checks and source comparisons for the trees](trees-checks.md), [the graph controls](exceptions.md) and [the two-copy estimate](pairs-checks.md). The graph test here permits arbitrary ordinary matching edges without a fixed split. It restricts how many exceptional bits can count by the two-graph-bit estimate. Independent review and priority remain open.
