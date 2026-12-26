# Uniform error still forces superpolynomial signed identities

**SHARE · receiving verdict on reuse · candidate.** Reject the polynomial conversion even at uniform error $`1/3`$. In fact there is a sharp constant-error threshold at one. This reverses my initial tentative prediction of an efficient approximation by subsampling.

## Statement

On every tournament on $n$ labels let a column $W$ be a conjunction of comparison literals specifying a vertex beating all others or an oriented cyclic triple, together with **arbitrary** further comparison literals. Use one independent bit per unordered pair, no extra variables and no promise. For arbitrary real coefficients on these columns require

```math
F(x)=\sum_W c_W W(x),\qquad
|1-F(x)|\le\epsilon\quad\text{for every tournament }x .
```

Drop contradictions and repeated literals. Merge equal columns even when they certify different violations. Let $T$ be the number of surviving nonzero coefficients and $M$ their absolute sum. The requirement concerns only the sum. We may change which answer gets credit on every input.

**Theorem.** For every fixed integer $`k\ge1`$ and real $`\eta\gt 0`$ there is a fixed integer $`m=m(k,\eta)`$ such that for $`n\ge8m`$ and $`0\le\epsilon\lt 1/(1+\eta)`$,

```math
T\ge \left(\frac{n}{8m}\right)^{k+1},
\qquad
M\ge \left(\frac1{1+\eta}-\epsilon\right)
       \left(\frac{n}{8m}\right)^{k+1}. \qquad (14)
```

At $`\epsilon=1/3`$ take $`\eta=1/2`$, giving a prefactor of $`1/3`$ for mass. For **each fixed** $`\epsilon\lt 1`$ choose $`\eta`$ first, then take $k$ arbitrarily large. Both costs exceed every fixed polynomial for all sufficiently large $n$. This holds even when the approximation is required only on winnerless inputs. Any sequence with either cost bounded by a polynomial has uniform error at least $`1-o(1)`$. The empty sum attains one.

This proof gives no useful growth rate for $k$ as a function of $n$. The [reviewed exact upper bound](https://github.com/amcnamara/research-complexity/blob/56464b631f16faf61c752bee85b0ce4d15356ea7/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two/review.md) of $`2^{L^2/2+O(L)}`$ for both costs together, with $`L=\log_2 n`$, remains available. The stronger known lower bounds for exact equality have a [tolerance problem](tolerance.md) at constant error.

## The required law

For a signed law let its norm be the sum of the absolute atom masses. We need the following three properties simultaneously on the **internal** $m$ vertices.

1. Total mass one, norm at most $`1+\eta`$.
2. Zero weight at each tournament with a winner.
3. Signed value zero for every column specifying an oriented triangle if some $k$ vertices meet every specified comparison, including all extra literals.

Here is how the pieces of the construction fit together.

* [Sampling (4)–(6)](sampling.md) compares rows of a randomly thinned tournament when a short prefix preempts some sample positions. Keep the right endpoint fixed. A signed random prefix length kills polynomial dependence on this displacement while adding arbitrarily little absolute mass.
* [Induction (7)–(8)](blocks.md) subtracts a stack of components from the sum of their separate laws. Mixed observations are controlled by the previous induction step. Observations concentrated in one component cancel to arbitrary inverse polynomial precision by sampling. Every atom can be required to have many common dominators of each bounded set.
* [Correction (9)–(13)](repair.md) first matches insertion moments by successive Taylor projections in ordinary gap coordinates. A partition of the character indices by matching transcripts then realizes all required corrections on the same space, at polynomial cost for fixed $k$. One extra row allows us to delete winner atoms and normalize. This is where exact zeros, essential for arbitrary coefficients, enter the proof.

Use the resulting law $`\nu`$ for any sufficiently large **fixed** $m$. No choice in its construction depends on the proposed list, its coefficient precision or $n$.

## Price per restriction

Choose a uniform $m$-set $B$ of labels. Require it to beat the complement and fix the complement by an independent uniform linear order, leaving comparisons within $B$ free. This is the [earlier restriction argument](https://github.com/amcnamara/research-complexity/blob/2f928da38e59c1289fb452411836b2be567077dc/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/reports/2026-12-26-052058-hour-one.md#a-large-term-in-each-restriction) with a new local law.

Take **any one** such restriction $R$. A surviving winner must be inside $B$ and its full internal star is still specified. A surviving triangle must be wholly inside $B$. Call a column heavy at $R$ when it survives and its graph of remaining specified comparisons needs at least $`k+1`$ vertices to meet all its edges. Relabel $`\nu`$ onto $B$. By its last two properties every other column integrates to zero. On its support, the whole tournament is winnerless. Thus, writing $`V=\|\nu\|_1`$,

```math
1-\epsilon V\le \nu(F|_R)
 \le V\sum_{W\ \text{heavy at }R}|c_W| .
```

The sum over heavy columns is at least $`1/(1+\eta)-\epsilon\gt 0`$. In particular, every restriction needs at least one such column, no matter how large a single coefficient may be. We count original columns even if several have the same restriction.

## Price per column

Fix a column. Choose a maximal matching on all its specified edges, of size $q$ and with endpoint set $P$. Those endpoints meet all the edges by maximality. For the column to be heavy, $`S=P\cap B`$ must have size $`a\ge k+1`$. The probability of any one exact intersection $S$ is at most $`(m/n)^a`$ by inclusion of its elements. Given $B$, at least $`q-a`$ matched edges are wholly outside and must have the specified orientations. The order of the complement gives independent fair directions on these disjoint pairs, by exchanging their endpoints. A conditional bound $`2^{a-q}`$ larger than one is harmless. Set $`p=m/n`$. As in the [exact comparison (5)](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/transfer.md),

```math
\begin{aligned}
\Pr_R[W\text{ heavy}]
&\le 2^{-q}\sum_{S\subseteq P,\ |S|\ge k+1}(2p)^{|S|}\\[0pt]
&\le (8p)^{k+1}2^{-q}\sum_{S\subseteq P}4^{-|S|}
=(8p)^{k+1}(25/32)^q\le (8p)^{k+1}.
\end{aligned}
```

The second step uses $`8p\le1`$. Take expectations of the **number** of heavy columns of nonzero coefficient and, separately, their **absolute mass**. Their respective upper bounds are $`T(8p)^{k+1}`$ and $`M(8p)^{k+1}`$. The two lower bounds at every restriction give (14). Only the choice of restriction is a probability in this step.

## Comparison with the original circuit

Use the [same deterministic selector and gate accounting](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/selector.md). Choose the largest $j$ beating all earlier labels. If no later vertex beats $j$, it wins. Otherwise take the least $`h\gt j`$ beating $j$ and the least $`t\lt h`$ beating $h$, which exists by maximality of $j$. Then $j$ beats $t$ by the defining choice of $j$ or minimality of $h$. The oriented triangle is $`h\to j\to t\to h`$.

Charge $K$ distinct binary AND and OR gates and unary NOTs including input complements in a nonuniform DAG with free fan-out and constants. The selector is exact on all inputs. Shared column and row prefixes, a suffix over candidate flags and ORs for encoding give $`K=\Theta(n^2)`$ in binary. One bit per witness gives $`K=\Theta(n^3)`$. The ordinary one-hot unfolding costs $`\Theta(n^5)`$ separately. Even unfolding the binary circuit costs at most $`O(n^5\log(n+1))`$ using the displayed choices in the pin. Each output digit uses at most a cubic number of triples of tests, each of unfolded size $`O(n^2)`$.

Thus (14) rules out $`T\le BK`$ and $`M\le BK`$ for every polynomial overhead $B$ in input length and gate count. The same holds charging the indicated formula occurrences in place of $K$. The relation has a polynomial number of labels and a common input space on both sides. No per-answer identity, circuit value as an extra coordinate or fixed choice of tag is needed. This says nothing about hardness of the one-output decision problem in the [reuse register](../../../../../../OBLIGATIONS.md).

## Dropping the worst-case requirement

Keep the identical columns and measure mean absolute error on a uniform tournament. Give each directed triangle coefficient $`4/\binom n3`$ and each star zero. If $Z$ counts cyclic triples and $`D=\binom n3`$, this yields $`F=4Z/D`$, $`T=2D`$, $`M=8`$. Each triple is cyclic with probability $`1/4`$. Distinct triples share at most one edge, and conditioning on the direction of a shared edge leaves each conditional probability $`1/4`$ with the other edges independent. Hence the indicators are pairwise independent, and

```math
\mathbb E F=1,\qquad \mathbb E(1-F)^2=3/D,\qquad
\mathbb E|1-F|\le\sqrt{3/D}\le1/3\quad(n\ge7).
```

Every transitive order gets value zero. The pointwise bound fails even on a single top triangle followed by a transitive tail for large $n$. Separately, dropping just the upper constraint permits pointwise coverage by every bare witness with coefficient one, at cost $`n+2D`$ for both resources. These controls isolate two hypotheses that matter even with no auxiliary bits.
