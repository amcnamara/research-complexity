# Reuse across many physical edges

## A stronger sufficient condition

Keep [the same graph problem (1)](unions.md). On the common cube left by the tree charge suppose each edge has the form

```math
g_e(x)=f_e(x)\lor \bigvee_{T\in\mathcal T_e}[T\subseteq x] . \qquad (6)
```

Here $`f_e`$ is an increasing function with some fixed order of the $`bm`$ coordinates in which moving a one to an earlier vacancy preserves acceptance. Each edge may use a different order. A threshold with nonnegative weights is an example. The extra terms can be chosen from a common list with **unlimited reuse**. All positive circuit costs still apply.

The bound $`bm\le Q/4+o(Q)`$ holds if the number of **distinct** internal extra supports of sizes from two to $k$ across the entire graph is

```math
o(Qk/\log m). \qquad (7)
```

Absorb any singleton terms into $`f_e`$ by putting their positions first in the order. Indeed moving to such a position makes the disjunction true, and otherwise the swap has the old direction. Empty terms give a constant one. Extra terms spanning different words or larger than $k$ cannot be responsible for acceptance on an isolated sparse input. They are unrestricted. Thus a pure DNF can have any number of singleton terms even when using (7).

This allows more than any fixed number of conjunctions. For example start each edge with its own threshold and compute a common OR of $Q$ distinct internal pairs. Feed this common bit into every edge by OR. The shared computation uses linear additional gate count and gives quadratically many term occurrences. Condition (7) still holds. The proof must address the possibility that the same positive term lights up the whole graph.

## Two kinds of edges already true on the negative

Use the same contradiction subsequence, density $p$, cutoff $`u=\lceil 12\log_2 m\rceil`$ and [comparison probes](unions.md#the-comparison-used-here). Write

```math
L=\lceil4k/p\rceil,\qquad M=\lceil m^2p^{-u}\rceil .
```

Both are polynomial in $m$. For each edge mark the first $L$ coordinates of its order, which exist for large $n$. Set aside the edge under either condition below.

1. The ordered part $`f_e`$ accepts some set of at most $k$ ones outside its marked coordinates. Then any input containing $k$ marked hits passes, by moving those ones into distinct marked positions and using monotonicity.
2. At least $M$ different words have an internal extra term of size at most $u$ on this edge. Pick one from each of $M$ words. Their events on a product mask are independent because their words differ. Each has probability at least $`p^u`$.

For any fixed word $i$ to be transformed, with probability $`1-o(1)`$ every set-aside edge accepts $`R^\phi`$ for **every** affine map. Indeed for the first kind the binomial mean is at least $`4k`$, and for the second the probability of missing all the chosen terms is at most $`\exp(-Mp^u)`$. Sum over at most $`Qm^2`$ edge and map pairs, using $`k/\log n\to\infty`$. Thus these edges pass on $`N\supseteq R^\phi`$. No independence across edges or maps is required.

## Which cliques to count

Do not pin the exceptional words in this proof. They can still supply hits in the negative. Restrict the choice of **positive probes** as follows.

* Use words with at most $`m^3`$ distinct internal extra terms of sizes from two to $k$. By (7) this omits $`o(Q)`$ positions.
* For each edge still in consideration, list the words containing any marked position or an internal extra term of size at most $u$. Each list has size at most $`L+M`$. Use words appearing on at most $`D_0=m^2(L+M)`$ lists. By counting incidences, this omits at most $`Q/m`$ additional positions.
* Use only inputs of size at most $k$ supported in a single such word, containing no internal extra term of size strictly between $u$ and $`k+1`$. This last filter is fixed before sampling. For any chosen such word the [long-term estimate (4)](unions.md#excluding-long-terms) guarantees it for all comparison positives with probability $`1-o(1)`$.

If a remaining edge passes on one of these inputs, its list contains the active word. For the ordered part, a passing input needs a marked position by the first set-aside rule. For an extra term this follows from the last filter. Thus at most $`D_0=o(w)`$ remaining edges pass on this probe. Declare a remaining edge usable if it lies in a passing clique on one of these inputs. The same [deletion and permutation argument](unions.md#common-restriction-and-physical-count) gives

```math
|\mathcal E|\le \binom{w-K+D_0+2}2=(1/4+o(1))Q.
```

## Charging an ordered part and avoiding exceptions

Exclude the first position of each usable edge's order. There remain at least $`\delta Q-o(Q)`$ eligible positions. At a position count incidences among **distinct** internal extra terms of sizes two through $u$. The sum of these counts is at most $u$ times (7), hence $`o(Qk)`$. By averaging we can drop another $`o(Q)`$ positions and have $`o(k)`$ incidences at each remaining position. For example if the total is $`\epsilon Qk`$, discard positions of count greater than $`\sqrt{\epsilon}\,k`$.

Choose a position $`(i,j)`$ from the rest by the [rank count](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/capacity.md#choosing-one-lost-coordinate) on usable orders. For clarity, its sets of earlier positions $T$ must satisfy [the three bounds (3)](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/compensation.md). In one order each positive size $t$ occurs at most once. Hence per order the log cost is at most $`\sum_{t\ge1}-\ln(1-(1-p)^t)\lt\infty`$, and counts below any cutoff are at most that cutoff. Divide each of the two count costs by its cutoff, add the log cost and average over the remaining positions. This supplies all three bounds at once. Choose one other position from each short internal extra term containing $`(i,j)`$, giving a set $H$ of size $`o(k)`$.

Use [the joint choice for the ordered tests](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/compensation.md#joint-choice). Its proof gives a positive probability of masks and image admitting $`S,a`$ with a **constant fraction** of the multipliers $`\phi_s(t)=j+s(t-a)`$ gaining a member of every earlier set on $N$ outside $P$. This fraction follows from the small-set variance estimate and the $`o(1)`$ fractions excluded by the larger sets. Require also the two high probability conditions above on set-aside edges and long terms. The fraction of multipliers with $P$ meeting $H$ is at most $`k|H|/(m-1)=o(1)`$ since $`k^2/m=O(1)`$. Thus one common multiplier meets all requirements.

On a passing clique of $P$, each set-aside edge passes on $N$. Every other edge is usable. If its ordered part accepted, the lost position can move to an earlier gain. Any accepting extra term persists, since the only ones that might be lost were excluded from $P$. This contradicts the rejection at $N$ and proves the bound.

**Limits.** The extra supports in (7) are counted on the actual functions after the common restriction. A gate count does not imply (7). For example, a single threshold of two out of a word can have $`\binom m2`$ minimal supports despite its small positive circuit. Here a threshold itself belongs in the ordered part. A large DNF of incomparable terms need not have such an order. [The earlier shared-list estimate](https://github.com/amcnamara/research-complexity/blob/7282e15e7f9949bcabc789fb1b057d1cb02dc5c1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/lists.md#local-estimate) counts terms in a conditional law for a comparison gate. Here a common graph input has to preserve every edge of an entire clique, and the minimizing support need not have that law.
