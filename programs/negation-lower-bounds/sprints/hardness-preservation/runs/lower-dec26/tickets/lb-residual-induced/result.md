# Induced edge tests cannot supply a fixed exact K3 subtree at constant losing score

**RESIDUAL · candidate obstruction.** Fix the number of bottom words and the polynomial size bound. At all sufficiently large lengths, if every position of a high word is a constant or a threshold on the number of induced edges in its own simple graph, exact computation of the fixed seed on the full cube forces the root score to vary on losers. The graphs may overlap arbitrarily. Low words may use the entire joint positive computation.

The argument gives **one minimal winner and one maximal loser** with all actual high answers ordered at base score under the constant losing score assumption. It excludes this whole class of local copies. The negation lower budget is unchanged.

## The physical model

Use [Kardeş v1, §3 before (3)](https://arxiv.org/pdf/2612.00464v1#page=6), [Theorem 3.2 and (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at $`\varepsilon=1`$, as in [the fixed subtree model](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/result.md#model). Let $m$ be the least prime at least $`(\log n)^2(\log\log n)^3`$ with binary logs. Keep the prescribed $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ and $`s=\lceil k/2\rceil`$. The one raw word is $`x\subseteq\mathbb F_m`$. The seed $h$ accepts if $x$ contains an image of $`1,\ldots,k`$ under a polynomial over the field of degree below $c$, with at least $s$ distinct values on those arguments.

For fixed $`B=2^\ell`$ take the full subtree with $B$ bottom and $`B-1`$ fresh words, each of length $m$. One nonuniform joint positive binary DAG of size at most $`n^A`$ for fixed $A$ supplies them from the same $x$. Count each distinct AND or OR once, with unrestricted depth, fan-out, sharing and redesign. Constants and wires are free. Each leaf on $y$ answers $`h(y)`$ with score $`[|y|\ge s]`$. Each parent takes the majority of its two child answers and its fresh answer, scoring $`\max(0,s_1+s_2+s_3-1)`$ on the corresponding scores. Call the root answer $T$ and its score $S$.

High leaves are those scoring one at $`x=\varnothing`$. Each of their positions must be constant or have the form

```math
\left[\sum_{\{v,w\}\in E(G)} [v\in x][w\in x]\ge b\right]. \qquad (27)
```

Every position may choose a different simple graph $G$ and threshold $b$. This restricts the computed functions. All supply gates must still be paid for. For example, compute the pair ANDs and maintain unary counts up to the quota. Even computing slots separately costs at most $`O_B(m^5)`$ positive binary gates for all the high words, polynomial in $n$. There is no other restriction on low words.

## From a common comparison to the answer

Suppose $`S(x)=d=S(\varnothing)`$ whenever $`h(x)=0`$. The bit $`g=[S\gt d]`$ is increasing and $`g\le h`$. The original supply DAG plus $`O_B(ms)`$ gates for unary leaf counts and $`O_B(1)`$ for all internal score tests computes it. Scores are bounded by the number of physical leaves. At each internal node a positive score threshold is the OR over triples of input lower bounds whose sum reaches at least the required level plus one. These gates require no seed answers.

Every high word has at least $s$ positions fixed to one by monotonicity. Its actual answer $`F_j`$ is thus an increasing Boolean readout of at most $`m-s`$ signals (27). Apply [the common comparison (19)](comparison.md) with $`\sigma=1/2`$, $`t=2B-1`$, dummy zero answers for low leaves and a polynomial size bound encompassing $g$. It gives one winner and loser with $`g=0`$ and all high answers ordered. Minimize the winner among winning subsets and maximize the loser among losing supersets. By monotonicity and the score assumption on all losers this gives

```math
\begin{aligned}
h(P_*)&=1,\qquad h(N_*)=0,\\[0pt]
S(P_*)&=S(N_*)=d,\qquad
F_j(P_*)\le F_j(N_*)\quad(j\in[t]).
\end{aligned}
\qquad (28)
```

At base score, [erasing every low answer preserves the root answer](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/line.md#applying-it-to-an-arbitrary-fixed-projected-subtree). Each passing node has positive score. In a proof of acceptance selecting two passing inputs at each majority, use of a low leaf would propagate a strict increase over base all the way to the root. At each step one score has increased, another passing score is positive and none has decreased. Thus at both words the root agrees with the same increasing expression on high answers alone. Equation (28) implies $`T(P_*)\le T(N_*)`$, contradicting $`T=h`$ even for $`B=1`$.

## Why the two-clique obstruction to ordering does not suffice

Take two disjoint cliques of size $`r\ge2`$ and quota $`\binom r2`$. In any order, take the entire clique containing the latest of their $`2r`$ vertices. Replacing that vertex by any vertex of the other clique increases or preserves every prefix count. It drops the induced count by $`r-1`$. This refutes the hypothesis of [the earlier ordered comparison (9)](https://github.com/amcnamara/research-complexity/blob/82255e09f501b98cb4c4dfdb3afc3d96d7fcb624/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-weighted/comparison.md) in every order.

Here the quota is half of all edges. [Estimate (2)](density.md#an-orientation-with-small-outdegrees) gives probability $`O(1/(mr))`$ that a given such slot even passes on a relabelled sparse witness for growing $r$. This vanishes after summing over linearly many slots when the minimum such $r$ grows. Ordered prefixes enter only to bound the **upper tail** of the count, by assigning each edge to one endpoint. [The finite test](checks.md#two-cliques-in-actual-words) also uses two triangles at every variable position of three physical high words. Every such slot is pivotal at its seed answer.

The difficulty for a general graph is a low quota with many edges at one vertex. A star with quota one, for example, acts like its center on every witness of size at least two. The proof divides the work as follows.

1. [Protect one maximum-degree vertex](density.md#protecting-a-vertex-when-it-is-nearly-necessary) when passing without it is unlikely and its retention usually suffices. A fall elsewhere would require a background deficit on the active vertices, jointly with a hit of the center by the adaptive witness and a hit of the deleted point by its original sampled row.
2. [Remove large-degree vertices in order](peeling.md). The first one present on either side, if retained, gives enough incident edges to pay for all induced edges remaining on the witness. When deleting the very first vertex is allowed, a separate local test forces enough edges off it. Small terminal graphs use independent list sampling.
3. [Embed one comparison per observer and row](comparison.md#embedding-and-the-control). Color the winning witnesses by all answers and assign different witnesses of the same color to the observers. This yields a single loser working against their common color.

## Scope and next decision

The stronger intermediate theorem allows arbitrary increasing readouts of short vectors of graph tests. It gives a common ordering of answers. [Two star panels](checks.md#two-cliques-in-actual-words) show that ordering all their data on one winner and loser can be impossible. Nonmonotone readouts, arbitrary positive supply functions on high words, growing subtrees and mixed sources remain outside the claim.

A next test would use thresholds on induced triples of a simple three-uniform hypergraph. The outgoing charge still has a natural analogue, but (11) uses distinct neighbors as independent background trials. For triples $`\{p,q,v\}`$ sharing two fixed vertices, conditioning on $p$ leaves the second vertex necessary for **every** contribution. Even arbitrarily large degree at $p$ cannot give (11) by that argument. A comparison that accounts for a shared pair of vertices is the next missing step in this direction. No recurrence for arbitrary overlapping restrictions follows here.

[Verification and attribution](checks.md) distinguish earlier reviewed work, the new hand proof, Lean coverage and finite controls. Independent review and priority for this result remain open.
