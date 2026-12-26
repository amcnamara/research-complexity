# Mixed nonnegative quadratic thresholds cannot give a fixed exact K3 copy at constant losing score

**RESIDUAL · candidate exclusion.** The answer is **no** at all sufficiently large lengths, for each fixed subtree and polynomial size bound. Each high position may combine arbitrary nonnegative real weights on single vertices and pairs in the same threshold. Neither precision, overlap nor relative weight is restricted. Low words may use the full joint positive circuit.

Under constant losing score we find **one minimal winner and one maximal loser** at base score with all actual high answers ordered from the winner to the loser. This excludes the indicated local copies. It leaves the negation lower budget unchanged.

## The model and the cost

Keep [the assigned subtree and score](https://github.com/amcnamara/research-complexity/blob/164066a6f4476ae4c0beee22177d8315e4620adf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/result.md#the-physical-model). Use the image seed in [Kardeş v1, §3 before (3)](https://arxiv.org/pdf/2612.00464v1#page=6) at the scale of [Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$. For binary logs let $m$ be the least prime at least $`(\log n)^2(\log\log n)^3`$. Use the fixed constants and rounding for $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ and $`s=\lceil k/2\rceil`$. On the raw word $`X\subseteq\mathbb F_m`$ the seed $h$ tests containment of the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ having at least $s$ distinct values there.

Fix $`B=2^\ell`$ bottom words and $`B-1`$ fresh words of length $m$ in a full tree. At each leaf on $Y$ the answer is $`h(Y)`$ and the score is $`[|Y|\ge s]`$. At a parent take the majority of the two child answers and the fresh leaf answer. For the three corresponding scores take $`\max(0,s_1+s_2+s_3-1)`$. Write $`T,S`$ for root answer and score.

One joint nonuniform positive circuit supplies all words from $X$. Count each physical binary AND or OR once, at most $`n^A`$ total for fixed $`A\gt0`$, with arbitrary depth, sharing and redesign, free constants, wires and fan-out. High leaves score one on the empty raw word. A position there is constant or, for its own coefficients and quota, computes

```math
\left[\sum_i a_i x_i+\sum_{i\lt j} b_{ij}x_ix_j\ge u\right],
\qquad x_i=[i\in X],\quad a_i,b_{ij}\ge0,\quad u\in\mathbb R .
\qquad (27)
```

All supply gates implementing (27) count. In particular, they can be implemented in polynomial size. Form the pair ANDs, then use [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) on the resulting features and singleton bits. For a nonconstant threshold on these features, place the quota strictly between the greatest losing and least winning sums on the finite feature cube. Approximate the positive weights and quota by rationals closely enough that the sum of all errors is smaller than half this gap, discard zero weights and clear denominators. This preserves even the originally accepting ties. Converting unbounded fan-in gates to binary trees costs only polynomial overhead after removing duplicate inputs. There are $`O(m^2)`$ features and $`O_B(m)`$ high slots. The comparison itself works directly with the real coefficients and permits any joint implementation within budget.

## Why a dominant pair is different

In [the earlier count estimate](https://github.com/amcnamara/research-complexity/blob/164066a6f4476ae4c0beee22177d8315e4620adf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/links.md#few-induced-edges-on-the-witness), replacing the number of edges by their total weight fails. Give a single pair weight $m$ and distribute another $m$ over other terms. A uniform affine image of a fixed $k$-set contains the pair with probability $`k(k-1)/(m(m-1))=\Theta(1/m)`$, enough to attain half the mass. A denominator growing with the total weight would already fail here.

We use the following substitute.

1. [Split each term's weight](split.md#a-split-at-any-prescribed-scale) using a fractional matching with a variable scale and unit vertex capacities. One portion has bounded weighted degrees relative to its own total. Every remaining term touches a short list of vertices.
2. [Factor one cover vertex out of each remaining term](deletion.md#growing-scales-for-an-exact-decomposition). For a quadratic this leaves only linear forms and constants. A fixed level at each vertex bounds what a sparse witness can obtain from that vertex alone, and what a background containing it can guarantee. Order the vertices by these levels.
3. [Decide whether to protect the first vertex](deletion.md#a-fixed-scale-for-crossing-the-quota-without-one-point). Remove it from the original score and this time set **all** cover vertices of the resulting residual to one. This gives a single lower-degree polynomial. Either a short increasing test forces the quota without the first vertex, or a witness rarely passes without it. This argument handles arbitrarily small margins.
4. [Choose one losing word for the actual answers](comparison.md#one-loser-for-all-the-answers). Different witnesses of the same answer vector can supply the individual comparisons. The [full-cube test](checks.md#three-actual-words) exhibits high words for which a common ordering of all supplied bits is impossible.

## Physical contradiction

Suppose $`S(X)=d=S(\varnothing)`$ on every loser. The increasing control $`g=[S\gt d]`$ then satisfies $`g\le h`$ everywhere. Compute it from the original supply with $`O_B(ms)`$ extra gates for unary leaf counts and $`O_B(1)`$ for the internal scores. Indeed a positive internal threshold at level $a$ is the OR over triples of incoming lower bounds summing to at least $`a+1`$ of the AND of their three threshold bits. Include the trivial level zero. Every score is bounded by the number of leaves below it. This uses no seed answers.

A high word already has at least $s$ ones fixed by monotonicity. Its actual seed answer is therefore increasing in at most $`m-s`$ remaining slots. Apply [the simultaneous comparison (20)](comparison.md) with $`r=2`$, $`t=2B-1`$ and $`\sigma=1/2`$, using dummy zeros for low leaves and increasing the polynomial exponent for the control. It gives a winner and loser at base score with all high answers ordered. Minimize the winner among winning subsets and maximize the loser among losing supersets. Monotonicity and the losing score assumption give

```math
h(P_*)=1,\quad h(N_*)=0,\quad S(P_*)=S(N_*)=d,\quad
F_j(P_*)\le F_j(N_*)\quad(1\le j\le t). \qquad (28)
```

At base score [erasing the low answers preserves the root](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/line.md#applying-it-to-an-arbitrary-fixed-projected-subtree). Every passing node has positive score. In a proof choosing two passing inputs at each majority, a used low leaf would strictly increase its score from zero. At an ancestor with positive sum of base scores that increase persists by monotonicity of all scores and subtraction of one. At zero base sum another passing input also has positive score, so the increase persists there too. Thus acceptance at base score needs only high leaves. This includes $`B=1`$. The same increasing expression on the high answers computes the root at both words, so (28) yields $`T(P_*)\le T(N_*)`$, contradicting exactness.

## A threshold outside both earlier classes

Take two disjoint heavy pairs, each of weight $M$. On disjoint additional positions take $d$ terms alternating between singletons and pairs, of weights $`2^i`$ for $`0\le i\lt d`$. Put $`L=2^d-1`$, take $`M\gt L`$ and set the quota to $`M+L`$. Acceptance requires both heavy pairs or one pair and the entire tail. Every tail position is essential at equality. The same examples can be normalized to quota one.

* In any order take the entire tail and the heavy pair containing the last of the four heavy points. Replace that last point by one of the other pair. All prefix counts weakly increase, but acceptance falls. This violates [the separate-order hypothesis](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/comparison.md).
* The four heavy points pass by themselves. A threshold on counts in any simple unweighted hypergraph with all edges of size at least two must then have quota at most 11, the number of subsets of size at least two on those points. At maximum edge size $r$, each minimal winner would be covered by at most 11 edges, hence have size at most $`11r`$. A single pair with the entire tail is a minimal winner of unbounded size as $d$ grows. Thus no fixed rank in [the unweighted result](https://github.com/amcnamara/research-complexity/blob/164066a6f4476ae4c0beee22177d8315e4620adf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-triples/comparison.md) suffices.
* Giving a new singleton weight $`M+L`$ also produces an accepting singleton, impossible with only pair terms at any positive quota. Without that point the original example remains. In particular tests away from a single vertex really can face the whole weight range.

These are separations of the allowed functions of **one slot**. They make no assertion of a separation after arbitrary recombination of several slots. [The audit](checks.md#two-heavy-pairs-and-a-long-tail) checks the equalities with a 128-term tail.

## Limits and next decision

The proof of (20) gives the same exclusion for nonnegative polynomial thresholds up to **any fixed degree**. The degree must stay fixed in the present estimates. In particular the exceptional set size in (11) grows with the number of levels. The result leaves unrestricted positive positions, growing subtrees and a recurrence for overlapping restrictions open.

A further test would allow a slot that is an increasing Boolean function with a quadratic threshold representation of arbitrary sign. Nonnegative weights are used both to split the mass in (2) and to replace residual cover points by ones in (15). Boolean monotonicity alone does not give those score inequalities. A comparison would have to control the residual score after cancellation or find an equivalent representation to which the present argument applies. [Verification and attribution](checks.md) separate the hand argument, formal coverage, finite controls and earlier independent reviews. Independent review and priority for this result remain open.
