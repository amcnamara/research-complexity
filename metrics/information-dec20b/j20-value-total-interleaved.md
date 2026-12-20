# The total reply cost survives arbitrary returns to observers

**VALUE · j20-value-total · 20 December 2026 · companion to [`f8a5dc796`](j20-value-total.md).** With $n$ fresh words per observer, learning the hidden-count law requires $`\Theta_d(n^2\log n)`$ **total reply bits** in the worst case, even if the referee can return to any observer in any order. This resolves the missing case of the one-visit argument. The proof does not simulate revisits by storing the original observations.

## A finite transfer for shared hidden parameters

There are $J$ equally likely parameters. Each observer sees its own independent group from $P_i$ given the common parameter $i$. The whole group is the input here. Let $Q$ dominate all these laws, and put $`L_i=P_i/Q`$. Given an integer $`t\ge2`$ and $`1\le r\le J`$, suppose

```math
\left\|\frac1r\sum_{i\in S} L_i\right\|_{L^t(Q)}\le A
\quad\text{for every }S\text{ of size }r. \qquad (1)
```

The smallest $A$ in (1) is invariant under relabeling inputs or parameters and nonincreasing under a common stochastic map, by conditional expectation. It is computed from the observation laws alone. It may be expensive to enumerate. We give a sufficient bound from single-record inner products below.

A referee sees only replies, chooses the next speaker and question using previous replies and independent randomness, and identifies the parameter after at most $B$ answer bits total. Each observer can retain its input and all prior state. All signaling is charged, including any information in stopping. Questions and independent random tapes are free. Then

```math
\Pr(\text{correct})\le
\frac{1+2B(r-1)}{J}\, A^B 2^{B/t}. \qquad (2)
```

There is no factor for the size of the observer pool. The same bound holds for learning whenever one output can succeed for at most one parameter.

### Charge the first violation to the parent transcript

Hölder and (1) show that for any local event $E$ there are at most $`r-1`$ indices $i$ with

```math
P_i(E)\gt A Q(E)^{1-1/t}. \qquad (3)
```

Otherwise average over $r$ of them. This is an assertion about each fixed event before addressing any adaptive choices.

Fix all random tapes, reducing to a binary tree. Pad shorter executions with fixed dummy bits. At any node $v$ the event of its transcript prefix is a rectangle with one factor $`E_l(v)`$ per observer $l$. Indeed each previous answer along this fixed prefix is a restriction only on the speaker's input. Revisiting that speaker intersects its previous restriction. Write $`q_v=\prod_l Q(E_l(v))`$.

Call a prefix regular for $i$ if no local factor on the path so far has violated (3)'s upper bound. At depth $j$ at most $j$ factors have been touched. Since $`A\ge1`$, under parameter $i$ the probability of reaching a regular prefix is at most

```math
A^j q_v^{1-1/t}.
```

Only one local factor changes on a child edge. For a particular child, at most $`r-1`$ parameters make this the first violation. For those parameters we upper bound the probability of the child by that of its **regular parent**, so no estimate on the violating conditional likelihood is needed. Averaging over the prior, the cost on all edges leaving depth $j$ is at most

```math
\frac{2(r-1)}{J}A^j \sum_{v:\,\mathrm{depth}(v)=j} q_v^{1-1/t}
\le \frac{2(r-1)}{J} A^j 2^{j/t}.
```

The reference probabilities sum to one over at most $`2^j`$ nodes. At the final depth, regular successful paths have at most one correct parameter per leaf and hence contribute at most $`A^B2^{B/t}/J`$. Sum and restore the tapes to obtain (2).

The prefix qualification is essential to this proof. A direct sum over exceptional indices at leaves would pay one for each exceptional probability and lose a factor as large as $`2^B`$. Conditioning each observer independently on its transcript without charging the first violation would also miss the selection of rare local events.

## Composing independent observations within one group

Use a single-record probability law $U$ and densities $`p_i`$ with

```math
0\le p_i\le M,\quad \mathbb E_U p_i=1,\quad
|\langle p_i-1,p_j-1\rangle_U|\le \rho\quad(i\ne j).
```

Assume $`M\ge1`$ and $`\rho\ge0`$. In each group use $h$ independent records with the same parameter. Thus $`Q=U^{\otimes h}`$ and $`L_i=p_i^{\otimes h}`$. For any $`\delta\gt0`$ satisfying $`2M^{2t}\rho\le\delta^2`$, condition (1) holds with

```math
A=(1+\delta)^h+\frac{2M^{2t+1+h}}{r\delta^2}. \qquad (4)
```

This bound uses only pairwise centered correlations and a pointwise upper bound. It does not assume that the densities are bounded below.

**Proof.** For a fixed set $S$ of size $r$ draw $`i_1,\ldots,i_t`$ independently and uniformly from $S$, allowing repeats. Write $`W_j=\prod_{a=1}^j p_{i_a}`$ on a **single** record and $`C_j=\mathbb E_U W_j`$. Empty products are one. Expanding the integer moment in (1) and using independence of the records gives

```math
\mathbb E_Q\left(\frac1r\sum_{i\in S} L_i\right)^t
=\mathbb E_{i_1,\ldots,i_t} C_t^h. \qquad (5)
```

Fix a tuple up to $`j\lt t`$. For all but at most $`2M^{2t+1}/\delta^2`$ choices of the next index from the **whole** family,

```math
\langle W_j,p_i-1\rangle_U\le\delta.
```

To see this take just the exceptional set of size $u$, assumed positive. The squared norm of the sum of its centered densities is at most $`uM+u^2\rho`$, using $`\mathbb E_U p_i^2\le M`$. By Cauchy–Schwarz,

```math
u^2\delta^2\le M^{2t}(uM+u^2\rho).
```

The assumed inequality absorbs the second term. Using the Gram estimate on the exceptional subset itself makes its **cardinality** small even when the full collection is much larger than $`1/\rho`$.

For ordinary continuations $`C_{j+1}\le C_j+\delta`$. For every continuation $`C_{j+1}\le M C_j`$. Consequently the conditional mean of $`\max(1,C_{j+1})^h`$ is at most $`A\max(1,C_j)^h`$. The maximum with one avoids dividing by small intermediate means. Iterating yields an upper bound $`A^t`$ in (5), proving (4). Groups of unequal size at most $h$ can be padded independently and the unused records ignored.

Compare [Dagan and Shamir, COLT 2018, Theorem 4](https://proceedings.mlr.press/v75/dagan18a/dagan18a.pdf#page=7) on distributed identification. Their stated centered-family conditions require small relative bias shrinking with the group size and number of hypotheses, and a bound involving products over subsets. The constant-separation family below does not satisfy the shrinking-bias premise. Equations (2) and (4) are direct arguments. The second-moment comparisons in [`1779787cb`](j20-value-hidden-count.md#a-different-obstruction-for-bounded-expectations) and [`f8a5dc796`](j20-value-total.md#from-weighted-second-moments-to-interactive-transcripts) motivated testing higher moments on **every large subset**.

## Hidden counts

Use the same separated permutation family, uniform word reference and fixed accuracy as in [`f8a5dc796`](j20-value-total.md#applying-the-bound). Let $`H=\log_2 J=\Theta_d(n\log n)`$. The densities have $`M=2`$ and $`\rho\le2^{-a_d n}`$ for some $`a_d\gt0`$. Set

```math
r=\lceil J^{1/4}\rceil,\qquad
t=\lfloor c n\rfloor,\qquad
\delta=2^{-c n},\qquad 1\le h\le H/8
```

for a fixed $`0\lt c\lt a_d/8`$. For large $n$ the absorption condition holds and

```math
A\le (1+2^{-cn})^h+2^{4cn+1-H/8}
=1+2^{-\Omega_d(n)}.
```

If $`B\le t H/4`$, the bound (2) is at most $`2^{-H/2+O(\log H)}`$ since $`A^B=1+o(1)`$. A learned law within word TV $`1/16`$ identifies at most one hidden parameter by separation. Thus a guarantee of success $`3/4`$ on every input forces

```math
B=\Omega_d(n^2\log n).
```

This proof even gives the order for expected total traffic on the hard prior, by truncating at four times the expectation and losing at most $`1/4`$ success. It does not force a large expected contribution from each observer separately.

### What changes with group size

- For every group size from one up to $`c'_d n\log n`$, worst-case **total communication** is $`\Theta_d(n^2\log n)`$ with a polynomially large pool. The upper bound is the forwarding construction of `f8a5dc796`. The lower bound holds for any finite pool, allowing arbitrary revisits. At $`h=n`$ this simultaneously matches the earlier linear per-observer maximum and the one-visit total bound.
- At $`C_d n\log n`$ records per group for large enough $`C_d`$, total communication drops to $`\Theta_d(n\log n)`$ by [`5deea4ead`](j20-value-offline.md), even with just one independent reply bit each. This bounds a genuine change of scale and leaves the constants between the two ranges open.

The common task uses full fresh words, a hidden partition, arbitrary unknown count masses and no informative reading. It permits independent public and private coins. The bounds charge replies, allowing unbounded local work. Both upper bounds use exponential work somewhere and produce a model of $`O_d(n\log n)`$ bits at fixed accuracy. Later adaptive inspections of one sample retain the same joint TV guarantee. The lower bound concerns the communication needed to learn this representation.

**Verification.** [Python](j20-value-total-interleaved.py) checks 480 tuple moment identities, all 256 local events of an eight-point example including 35 violations, and 217 adaptive prefix nodes with nonzero probabilities of both regular and exceptional paths. [Lean](j20-value-total-interleaved.lean) verifies the scalar exceptional-set bound, the moment update, the parent charge for a finite set and the rectangle multiplication step at trust zero with standard axioms. The complete argument is a hand proof. Independent review and priority remain open.
