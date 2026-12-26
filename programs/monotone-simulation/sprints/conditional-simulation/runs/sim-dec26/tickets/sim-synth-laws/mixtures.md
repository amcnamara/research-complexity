# Retaining the original marginals in a mixture

A hard law on a shared position can be changed by disintegration. Conditioning all positions separately need not preserve the gaps. The following stronger form of the [moving-window theorem](windows.md) approximates an entire **specified** list by a mixture, with a single mixing variable shared by all positions. Every component passes the directed gap tests on every link. It is the mixture that is close to the original list.

## An arbitrary tree of splits

Keep the domains $`X_i`$ and gap (1) for $m$ positions. The domains may in particular be the supports of the given laws $`P_i`$. Consider any finite tree where a node splits one position into a cover by smaller domains and leaves every other domain unchanged. Different nodes may split different positions, including revisiting one position. Let $L$ bound the number of leaves. No test has to recognize the domains.

For $`0\lt\delta\le1`$ and $`0\lt\eta\le1`$ put

```math
\alpha=\frac{\delta}{m+1},\qquad
R=\left\lceil\frac{8(nm+1)}{\alpha^2\eta^2}\right\rceil,\qquad
S=L(Rs+2R^2+1).
\qquad (9)
```

**Theorem.** Suppose $`d_S(P)\lt\alpha\eta/(14(m-1))`$. There are weights $`\lambda_l`$ summing to one on some leaves, and lists $`Q^l`$ supported on their respective leaf domains with $`d_s(Q^l)\le\delta`$, such that

```math
\sum_{i=0}^{m-1}\mathop{\mathrm{TV}}\left(P_i,\sum_l\lambda_l Q^l_i\right)\le\eta .
\qquad (10)
```

Here $`\mathrm{TV}`$ is half the sum of absolute probability differences. A single list per leaf suffices because its marginal constraints and gap inequalities are convex. The assertion concerns marginals. The original problem specifies no coupling of tuples to preserve.

### A separating reward

Assume (10) fails. The closed convex hull of admissible leaf lists is compact. If nonempty, apply finite-dimensional minimax to its distance from $P$. The sum of total variations from a candidate $Q$ is the maximum over arrays $`0\le f_i(x)\le1`$ of $`\sum_i(\mathbb E_{P_i} f_i-\mathbb E_{Q_i} f_i)`$. Interchanging the minimum and maximum yields one array with

```math
V=\sum_i\mathbb E_{P_i} f_i,\qquad
\sum_i\mathbb E_{Q_i} f_i\le V-\eta
```

for every admissible leaf list. If there are none, take every reward zero. The rewards can be completely arbitrary functions. They never have to be implemented.

At any leaf with nonempty domains and **any** list $Q$ there, we have

```math
d_s(Q)\ge\alpha\left(\sum_i\mathbb E_{Q_i} f_i-V+\eta\right).
\qquad (11)
```

For admissible lists the right side is nonpositive. Otherwise the gap exceeds $`\delta`$, and the parenthesis is at most $`m+1`$. This uniform choice of $`\alpha`$ across leaves makes gluing possible.

### One numerical function per boundary

Apply minimax at that leaf as in [the implication proof](windows.md#positive-tests-and-implications), subtracting the right side of (11) evaluated on a row from every column payoff. A single column mixture has expected drop at least that row's right side on every row. Sample $R$ columns. On a fixed row Hoeffding bounds the chance of undershooting the mean by more than $`\alpha\eta/2`$ by $`\exp(-R\alpha^2\eta^2/8)`$. A union bound over at most $`2^{nm}`$ rows permits a common list.

Let $`H_i(x)`$ be the number of accepting samples assigned to link $i$ divided by **the total** $R$, with $`H_0=H_m=0`$. Write $`\pi_i`$ for the fraction of samples assigned to the link, with zero endpoints. Then $`0\le H_i\le\pi_i`$ and $`\sum\pi_i=1`$. For the leaf domains $`D_i`$ put

```math
a_i=\min_{x\in D_i}\big(H_{i+1}(x)-H_i(x)-\alpha f_i(x)\big),\quad
p_i=\sum_{j\lt i}a_j,\quad b=\alpha(V-\eta/2).
```

Independent minimization at all positions gives $`p_m\ge-b`$. Also $`\sum_i|a_i|\le\sum_i(\pi_i+\pi_{i+1}+\alpha)\le3`$. Use $`J_i=H_i-p_i`$ for $`0\le i\lt m`$, raising the last value $`-p_m`$ to the common endpoint $b$. Thus

```math
J_0=0,\qquad J_m=b,\qquad
J_i(x)+\alpha f_i(x)\le J_{i+1}(x)\quad(x\in D_i),\qquad
-3\le J_i\le4 .
\qquad (12)
```

Every cut of an interior function is a count threshold of price at most $`Rs+2R^2`$, regardless of the real offset. If some $`D_j`$ is empty, take the constants $`i\alpha`$ through boundary $j$ and $`b-(m-i)\alpha`$ afterward. The only unrestricted increment is exactly where needed.

### Gluing and testing

At a split of position $j$ take the minimum of the children through boundary $j$ and their maximum afterward. On a shared position all children have the same required increment $`\alpha f_i(x)`$ and both operations preserve it. At $j$ choose a child containing the word. The incoming minimum and outgoing maximum can only help its inequality. Thus (12) holds on the root domains. Each threshold test is obtained by binary AND or OR of the corresponding child thresholds. Every root threshold has price at most $S$.

For a bounded numerical function the difference of expectations is the integral of the differences of its upper-tail probabilities over its range. Here this is just a finite sum over successive attained values. Each boundary therefore has directed drop at most $`7d_S(P)`$ across its link. Summing (12) against the original laws gives

```math
\alpha V\le b+\sum_{i=1}^{m-1}
\big(\mathbb E_{P_{i-1}}J_i-\mathbb E_{P_i}J_i\big)
\le b+7(m-1)d_S(P)\lt\alpha V .
```

This contradiction proves (10).

## Application to weight windows

Use the tree of (5), stopping just before omission of the changing chunks. Take $`s\ge2n^2`$ and $`\delta\lt1/(m-1)`$. An immediate threshold failure cannot support an admissible list. Indeed the total drop of its separating threshold between the two offending positions is one. Consequently the mixture uses at most $`\binom{B+a-1}a`$ surviving schedules. Each component is hard on all original links, and has at most $`\rho K`$ exceptional pairs where the two positions need not lie in a common bin in the long-list case. For short lists every position already lies in one bin. After omitting changing chunks, a directed drop across a skipped stretch is at most $`(m-1)\delta`$ by summing the **same** test along it. For a desired final gap $`1/b'`$ take $`\delta=1/(2mb')`$ for $`b'\ge1`$. Thus all exponents remain fixed if the two inverse tolerances, target price and list length have fixed polynomial bounds. This stronger result charges a smaller initial gap than (6). For invariant native laws one may symmetrize each component because the domains are invariant, the tests are closed under relabelling, and total variation is convex.

Using (9) with every weight as a bin is valid at its actual tree cost. Enumerating all those profiles need not be polynomial. A short block has a cheaper option. For $r$ positions on an interval of $w$ weights, split each position to a singleton weight and prune every first decrease. This uses at most $`(r+1)\binom{r+w-1}r`$ leaves. In particular if $`r,w=O(\log n)`$, even the full shared list on that interval can be decomposed into singleton-weight lists at polynomial cost. This last statement does not concatenate independently selected block laws across shared endpoints.

## Checks and scope

Run from this directory

```sh
python3 -B potentials.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Potentials.lean
```

[Potentials.lean](Potentials.lean) checks numerical gluing, the cut identity, normalization and telescoping with integer units after clearing denominators. The four axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. [Finite checks](potentials.py) include 3,125 local increments with 1,446 failures of the reversed rule, 16,384 vote and reward tables and 115,200 integrated drop checks. The minimax applications, real-valued arguments, concentration, domain construction and gate accounting are hand proofs. This is a proposed strengthening of the alternating-law criterion. Independent review and priority are open.
