# One dense law against both monotone comparisons

**Result.** Fix a simple two-vertex-connected graph $G$ of order $v$, maximum degree at most $`\Delta`$ and edge expansion at least $`\alpha\gt0`$. There is a single law on dense, pairwise overlapping connected supports, with uniform odd demands given the support, having the following property.

Feed an arbitrary monotone function $F$ of the original ports through a monotone substitution $`\pi`$. At each output vertex the whole table may be any monotone function of the table at one input vertex. The chosen input vertices may repeat. There is no promise requirement on $`\pi`$. If $`F\circ\pi`$ accepts every raw row and rejects mass $`p\gt0`$, then at all but at most

```math
K_{\alpha,\Delta}\log(1/p)
```

vertices the substitution sends the singleton tuples bijectively to singleton tuples. On larger inputs it must contain the permuted input. Logs in this proof are natural. This is a hand proof about the **fraction actually rejected**, with no assumption of rejecting all demands of even one support.

Consequently a single quadratic-size producer obstructs the lower and upper comparisons with a shared NOT, for **any** choice of their other monotone logic. Explicit conjunctions with polynomially many such tests in $`N=C_1(G)+1`$ cannot give inverse-polynomial mass in $N$ on this family unless $`\log N=\Omega_{\alpha,\Delta}(v)`$ for fixed polynomial degrees. This restricts the construction of the test. The unrestricted mass question remains open.

## The law

In the [sprint model](../../../../SPRINT.md), at vertex $w$ a table is a set of tuples in $`\mathbb F_2^{d_w}`$. A raw row comes from consistent edge addresses $x$. A column with slopes $`D\subseteq E`$ and odd demands $r$ enables all tuples satisfying the parity $`d\cdot a=r_w`$ with $d$ the incident part of the indicator of $D$. Such a column exists for **each fixed odd public charge** $c$. Use tables $`b_e(j)=u_e+[e\in D]j`$ with incidence sums of $u$ equal to $`c+r`$, possible by leaf elimination because the total is even. See [the slope normalization](../l2-escape/bob.md) at `81ca684437dcee60f68899beb7a4d36e749f06ec`. The test is deterministic. The law is used only for measuring its rejection.

Choose an integer $`L\gt\max\{\Delta/\alpha+2,2\Delta+2\}`$, put $`R=2L+4`$, and let $`B_j=1+\sum_{a=1}^j\Delta^a`$ bound a radius-$`j`$ ball. Independently mark each vertex with probability one half. Select $w$ if marked and all its other radius-$`R`$ neighbors are unmarked. The selected set $S$ is pairwise at distance greater than $R$. Independently at each selected vertex retain a uniform nonempty subset of its incident edges. Elsewhere keep every edge not affected by these choices. The remaining edge set is $D$.

The graph on $`V\setminus S`$ stays connected. Otherwise a component $A$ of size at most $`v/2`$ has all its neighbors in $S$, say $k$ of them, and $`\alpha|A|\le\Delta k`$. One such neighbor would be an articulation vertex. With at least two, pick a vertex of $A$ adjacent to each. In the connected graph on $A$ these $k$ vertices have disjoint radius-$`L`$ balls, each containing at least $`L+1`$ vertices by a path to another center. This contradicts the size bound. There are vertices left because the graph has edges. Every selected vertex reattaches by at least one edge, so $D$ is spanning and connected. Deleting any one selected vertex from the active graph still leaves it connected.

Use an independent uniform odd vector on **all** $v$ vertices. Its restriction to any proper vertex subset consists of independent fair bits. Since the support spans, this is uniform odd demand conditional on the support.

For $`|S|\ge2`$, the radius-$`L`$ balls around selected vertices are disjoint. Each contains all $`d_w`$ incident edges and at least $`L-1`$ more edges along a shortest path to another center. At most $`d_w-1`$ edges disappear per ball, less than one third of that edge count. For $`|S|\le1`$ the same fractional bound holds on the entire graph for large $v$. Thus every support retains at least two thirds of the edges and any two share at least $`|E|/3`$.

## What a successful test must see

Let $Q$ be the event of rejection by the composed test, of probability $p$. For each vertex $w$ and each nonzero incident mask $d$ and bit $b$, ask whether $Q$ contains a sample with $w$ selected and local data $`(d,b)`$. Call $w$ exceptional if some such pair is missing. This concerns events of positive probability in a finite sample space.

For each exceptional vertex choose one missing pair. Greedily select exceptional vertices more than $`2R`$ apart, taking at least a $`1/B_{2R}`$ fraction. This subset is proper since the graph has edges. On this subset the selected-star events with their prescribed data are mutually independent. They use disjoint balls, independent mask choices and the proper marginal of the demand vector. Each event has probability at least

```math
q=\frac{2^{-B_R}}{2(2^\Delta-1)}.
```

Rejection avoids all of them. With $a$ exceptional vertices, $`p\le(1-q)^{a/B_{2R}}`$. In particular $`a\le B_{2R}\log(1/p)/q`$. The same packing shows there is no heavy individual support. At each separated vertex choose a selected-star pattern different from the proposed restriction. A fixed support has probability at most $`(1-q)^{v/B_{2R}}`$.

Each input vertex must be read. For a rejected column, toggle its demand at a missing vertex. The even demands on connected $D$ have a solution using active addresses. This raw row is contained in the column everywhere except possibly at the unread vertex. Monotonicity would force acceptance there. There are exactly $v$ output vertices, so the reading map is a permutation. Write $u$ for the output vertex reading $w$.

At a nonexceptional $w$, let $`p_x`$ be the set of ports output at $u$ on singleton tuple $x$ and let $`q_H`$ be that set on affine hyperplane $`H=\{x:d\cdot x=b\}`$. We have

```math
p_x\subseteq q_H\quad\Longleftrightarrow\quad x\in H .
```

The forward implication needs proof. If $`x\notin H`$, choose a rejected column witnessing the required pair with $w$ selected. Prescribe the entire star of $w$ by $x$. The remaining incidence demands have even sum because the prescribed active parity is opposite to $b$ and the old total is odd. The active graph with $w$ deleted is connected, so a row extending $x$ satisfies the column at every other vertex. If $`p_x\subseteq q_H`$, the whole image of this row is below the column image. That contradicts the two outputs of $F$. The reverse implication follows by monotonicity.

## Counting and rigidity

Use the point and hyperplane count from [the previous interface proof](../l2-same-host/interface.md) at `72dc226a251f243d061c39d56b994baff7cd64f8`. Here the comparisons come from **partial rejection under a law** and hold at individual vertices, with no prescribed cut.

Put $`k=d_w`$. A port at $u$ gives a rectangle of nonincidences, with that port present at the point and absent at the hyperplane. A nonempty point set of affine dimension $j$ has at most $`2^j`$ points. The normal must annihilate every difference, leaving at most $`2^{k-j}-1`$ nonzero choices, each with a unique opposite offset. The area is at most $`2^k-2^j\le 2^k-1`$. All $`2^k(2^k-1)`$ pairs need coverage. Thus $`d_u\ge d_w`$. At equality every rectangle must use exactly one point and every opposite hyperplane, with one distinct port per point. Hence the singleton images are precisely singletons in some permutation. Monotonicity gives the stated containment on larger tables.

The sum of degree changes over the reading permutation is zero. The exceptional inputs can pay at most $`\Delta a`$ units of decrease, so at most that many nonexceptional inputs can gain degree strictly. We can take $`K_{\alpha,\Delta}=(1+\Delta)B_{2R}/q`$, or omit the factor $`1+\Delta`$ on regular graphs.

## An explicit obstruction for a shared producer

Let $g$ test whether strictly more than half the vertex tables contain at least two tuples. Each local test is an OR of pairwise ANDs. To count them, maintain the test for at least $j$ successes after $i$ inputs by OR of the old test and the previous $`j-1`$ test AND the next bit. Initialize the zero threshold to true and the other thresholds to false. This uses $`O_\Delta(v^2)`$ physical binary gates. The port length is $`P=\sum_w2^{d_w}=\Theta_\Delta(v)`$.

If $`p\gt\exp(-v/(2K_{\alpha,\Delta}))`$, more than half the output vertices have the permutation property. Every raw row is then sent to $`g=0`$. Every sampled column is sent to $`g=1`$, since each local hyperplane has at least two tuples by minimum degree two. Thus the composed test cannot have **either** $`F\le g`$ or $`F\ge g`$. The first would miss all rows and the second would accept all sampled columns.

For a one-NOT circuit with producer $g$, cut its NOT output everywhere to zero and one, giving monotone continuations $`H\le J`$. The two monotone comparisons $`g\land H`$ and $`g\lor J`$ have precisely these bounds. Each costs at most the original circuit, since a binary gate replaces the removed NOT and all producers can be shared. The first always rejects the legal negatives, the second always accepts the legal positives. This is a possible producer in a correct circuit. For example, take the row DNF $C$, using $`v2^{|E|}-1`$ gates, and implement

```math
(g\land C)\lor((g\lor C)\land\neg g)=C
```

with shared $g,C$, four further binary gates and one NOT. Its unguarded continuations also obey the two bounds. This example is expensive and its internal $C$ already solves the problem. It does not say that an optimum must have this producer.

Consider even a conjunction of individually substituted tests with **arbitrary** monotone functions $`F_i`$ on the indicated side of $g$ and arbitrary reading maps. If the conjunction accepts every row, each test must. By the union bound the total rejection mass is at most

```math
r\exp(-v/(2K_{\alpha,\Delta}))
```

for $r$ distinct test outputs. Identical signals need only be counted once, so a literal circuit of size $s$ with arbitrary shared producers has $`r\le s+P+2`$. No charge for the substitution itself is needed in this lower bound. Reaching $`N^{-b}`$ mass with $`s\le N^a`$ for fixed positive $a,b$ forces $`\log N=\Omega_{\alpha,\Delta,a,b}(v)`$, using $`N\ge P`$ by [port sensitivity](../l2-same-host/overlap.md). The comparison remains valid for circuits required to be correct on both closures since the tests are monotone.

This is an obstruction to **this** use of the shared NOT on the same physical host. It allows partial success on demands, arbitrary nonlinear vertex substitutions and any choice of conjunctions. It leaves open maps combining several source vertices, outer logic using tests that individually miss rows, other producers and general monotone redesign. It gives no upper bound on rejection by every monotone test.
