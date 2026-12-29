# Charge a bank bit by its overlap inside one later test

The global positive coverage hypotheses in this calculation are excluded by the three lower inputs. [Signed controls](control.md) give the revised test and its application. The simulation and the restricted example below do not need global coverage.

**Conditional upper transfer.** Use the [same physical model and residual](closed.md#experiment-and-claim). A single weighted count suffices when the **sum of maximum local multiplicities** below is small. Individual later arguments may depend on large sets, and one later test may depend on the entire earlier bank. There is no hypothesis that the later count can be approximated from the earlier one.

## Convert two layers

Let $z$ be a bank of $n=O(P)$ bits obtained by a positive DAG on the raw input. Include all desired raw bypasses in this bank. Take local increasing predicates on $z$, a positive DAG using them and $z$ to produce a second bank of $m=O(P)$ bits $y$, then local increasing predicates on $y$ and an arbitrary positive output DAG. It may also read earlier signals. Count physical gates, with at most $`P^4`$ gates per positive DAG, at most $`P^2`$ local predicates per layer on at most $`C\ell`$ bits each and ordinary signed size at most $P$ per predicate. Uniform constants multiplying these prices are harmless. More general prices are given below.

For each $j$ let $`S_j`$ be a support of $`y_j`$ in $z$. A signed implementation on that support suffices, e.g. restrict unused bank coordinates to zero in the supplied circuit if these supports are valid on the whole bank cube. For the family $`\mathcal T`$ of sets of argument indices of individual second-layer predicates, take

```math
 d_i=\max\left(\{1\}\cup\{|\{j\in T:i\in S_j\}|:T\in\mathcal T\}\right),\quad
 W=\sum_i d_i,\quad H(z)=\sum_i d_i z_i . \qquad (1)
```

Identify repeated identical indices within each test first. Choose $`w=\lfloor c\ell\rfloor`$ sufficiently small for [both local clippings](selector.md#apply-it-to-the-actual-residual). We can use just $`\lfloor H/w\rfloor`$ for the entire composite circuit. All its outputs are exact. In particular do not select a new bin after running the positive bridge.

**Positive compensation.** For $j$ put $`n_j=|S_j|`$ and $`a_j=\sum_{i\in S_j}z_i`$. Produce the unary list of

```math
 C_j=a_j+1-y_j . \qquad (2)
```

This integer always lies between zero and $`n_j+1`$. A positive circuit for its threshold $k+1$, $`0\le k\le n_j`$, is

```math
 [a_j\ge k+1]\ \lor\ \big([a_j\ge k]\land U_{j,k}\big),
```

where $`U_{j,k}`$ computes the complement of $`y_j`$ on weight $k$ only. For every negative literal of a support bit $`z_i`$ use the positive threshold $`[a_j-z_i\ge k]`$ on the other support bits. Supply both rails at every ordinary gate by De Morgan. On weight $k$ these are the actual signs. Elsewhere the outer guards force the required value. Thus the entire list is positive **before** either stage has been selected, with no physical NOT and no access to a complemented helper. A table for each omitted bit costs $`O((n_j+1)^3)`$ gates altogether. With ordinary size $`s_j`$ for $`y_j`$ in $z$, all the $`U_{j,k}`$ cost $`O((n_j+1)(s_j+n_j+1))`$. This is a use of the classical single-slice simulation, here with the weight of one cone.

**Pad a local clipping.** After the true earlier answers are available, a local predicate $g$ on $T$ has the usual positive unary list of $`|y_T|+wg(y_T)`$. Append the lists (2) for $`j\in T`$, and append $`d_i-|\{j\in T:i\in S_j\}|`$ copies of $`z_i`$ per $i$. These multiplicities are nonnegative by (1). The total number of ones becomes

```math
 |y_T|+wg(y_T)+\sum_{j\in T} C_j+
 \sum_i\big(d_i-|\{j\in T:i\in S_j\}|\big)z_i
 =H(z)+|T|+wg(y_T). \qquad (3)
```

Thus threshold $`(r+1)w+|T|`$ gives $g$ on bin $`r=\lfloor H/w\rfloor`$. For the first predicates simply pad the local support with all unused copies to reach $H$, with no shift by $`|T|`$. Select the bin first, read every first answer, run the bridge, then read every later answer using those **same** flags. The compensation circuits do not depend on these flags. This order is acyclic. A test's padding depends on its support. The selected weight is common across all tests.

**Physical price.** Use a triangular table to count the $W$ wires including repetitions. For (3) the number of input wires to the final counter is $`W+2|T|+w`$ up to optional constant slots. Indeed the sum of $`n_j`$ over $T$ cancels the total multiplicity subtracted. With $`b_f`$ the arity and $`s_f`$ the ordinary size of each local predicate, the binary cost apart from the supplied positive DAGs is bounded by a constant times

```math
 \begin{aligned}
 &(W+1)^2+\sum_j\big((n_j+1)^3+(n_j+1)s_j\big)\\[0pt]
 &\quad+\sum_f\left((W+b_f+w+1)^2+
 (b_f+w+1)(s_f+b_f^2+1)\sum_{i=0}^w\binom{b_f}i\right) .
 \end{aligned}\qquad (4)
```

The first layer's original signed circuits are used to build (2), without prior selection. In particular $`s_j=O(P^4)`$ even if a copy of the entire first stage is needed separately per later argument. There are $O(P)$ such arguments and at most $O(P)$ slices per argument. Thus (4) is $`O(P^6)`$ since $`W=O(P\ell)`$ and the local binomial sum is below $`P^{1/2}`$ eventually. All wires supplying a complemented Boolean value have been charged.

## One answer or a distribution of partial answers

Use $`R_0,m_0,k_0`$ of [the regional pair](selector.md#apply-it-to-the-actual-residual). If the composite answer $G$ covers all $X$ and rejects all $Y$, select $`R_0+\lfloor H/w\rfloor`$ and recover both ranks by lower bounds as in [the selector](selector.md#a-selector-with-two-resolutions). This uses

```math
 K=\left\lceil\log_2(m_0+\lfloor W/w\rfloor)\right\rceil
 \le\left\lceil\log_2(2^{k_0}+\lfloor W/w\rfloor)\right\rceil
```

physical NOTs. Pay $`4(2^K-1)`$ for the padded tree, $`O((m_0+1+\lfloor W/w\rfloor)^2)`$ for sums and splits, the regional $`O(P^{7/2})`$ excluding the old selector, (4), the supplied DAGs and two gates for $`F_-\lor(F_+\land G)`$. The total is $`O(P^6)\le P^8`$ eventually. One can replace the displayed input budgets by any bounds for which these costs together fit the literal cap.

A weaker requirement suffices. For every law on $X$ suppose some such network, possibly depending on the law, accepts mass at least $`\tau`$ and rejects all $Y$. Take uniform bounds on $W$, (4) and the supplied costs. A most populated **covered** bin has mass at least $`\tau/(1+\lfloor W/w\rfloor)`$. At that fixed bin hardwire the flags in both layers. This leaves a positive raw test $`\widehat G`$ correct throughout the bin. Set

```math
 B=[H\ge(r+1)w],\qquad A=B\lor([H\ge rw]\land\widehat G).
```

The difference vanishes elsewhere and on all residual negatives. Use the [two-law conversion, (1) and (2)](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap) with

```math
 M=\left\lceil(1+\lfloor W/w\rfloor)/\tau\right\rceil,\qquad N=256PM .
```

This gives $`\lceil\log_2(m_0+8M)\rceil`$ NOTs and $`2Ns+2N(N+1)+O(P^{7/2}+(m_0+M)^2)`$ gates with $`s=O(P^6)`$ bounding each positive test. Thus $M=o(P)$ gives $`o(P^8)`$ including sampling and fusion. The circuit itself has zero error and uses no random bits.

* The upper midpoint follows for $`(P+W)/\tau=O(P\sqrt\ell)`$, and the endpoint for $`(P+W)/\tau=O(P)`$. More generally the sufficient saving is $`\log_2(P\ell\tau/(P+W))-O(1)`$ whenever unbounded. For example $W=O(P L)$ at constant coverage loses just $`\log_2 L+O(1)`$ from the endpoint.
* At any fixed exponent $`a\ge 2`$ for the **total** test size, the law argument fits $`P^{a+2}`$ for $M=o(P)$. Direct full coverage fits every degree strictly above $`\max(a,7/2)`$, or the same degree with a verified literal price. There is no change of degree with the saving.
* These estimates apply on exactly the orders where the coverage hypothesis holds. No subgroup of orders with the required global coverage is known here. With arbitrary overlap the basic estimate $`W=O(P\ell)`$ gives no unbounded gain. For example broadcasting a conjunction involving every early variable to every argument can cause this bound. [Changing the comparison on the failed inputs](selector.md) avoids that particular cost.

## Test on a genuine two-stage residual

Use [the two-bank physical subcube](closed.md#installation-and-one-block-input). The initial bank $z$ now contains **both** banks of raw permissions. Every late block has the same number $`b=\Theta(\ell)`$ of sockets. Number them in a fixed order in each block, irrespective of their degrees. Partition the $h$ early tasks into $b$ nearly equal nonempty groups. Let $`C_l`$ be the conjunction of the early successes in group $l$. For every late block, feed its local permission predicate the following second bank. Each tuple permission at socket $l$ is ANDed with $`C_l`$. Take the conjunction of all these late tests and the required pinned ones as the residual classifier.

If any early group fails, every late task loses **all** its tuples at a socket. Success requires odd coefficient sum at every socket, by connectivity and agreement of cell sums. Thus every late test fails, even with every raw late permission on. When all groups pass every late test sees its true permissions. Hence this classifier is exactly the conjunction on the installation. Its acceptance on any raw input supplies a successful installation below that input, so it rejects the entire $V$. It covers all positives above successful installations of this fixed layout. Splice it with both regional wires as above. It does not claim coverage of all $X$.

Each late test can read every early group through the bridge. Nevertheless one early bit reaches at most $`q^3`$ argument positions **per test**, all at the corresponding socket, where $`q=2^{32784}`$ is fixed. A raw late permission reaches just its own position. Thus $W=O(P)$, giving the endpoint on this restriction. The full composite including the internal late tests can be realized with the same selector. This example has an algebraic shortcut to an ordinary conjunction as well. It checks dependence of the proposed simulation without asserting that two layers are necessary for this function.

For an adverse test fix half the groups to fail and the remainder to succeed. There are linearly many raw late permissions of each type, since every socket has at least one and at most $`q^3`$ and $`hb=\Theta(P)`$. Turn on a fixed linear number among the suppressed permissions only, then move them one at a time to live positions. The early data, first-bank weight, weighted count (all late coordinates have multiplicity one), physical weight and regional rank stay fixed. The second count varies over a linear interval on actual required negatives in $Z$. Both local layers are still read correctly by (3). The full global unweighted count of this second bank was never required.
