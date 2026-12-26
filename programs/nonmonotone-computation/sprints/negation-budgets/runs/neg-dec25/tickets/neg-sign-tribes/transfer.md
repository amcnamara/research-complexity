# Transferring a single guard to independent ports

**Two results for reuse.** Full recovery is possible precisely for projections of the new guard, allowing spare data inputs. This transfers an unrestricted size lower bound with a fixed power saving to square guards on entirely essential inputs. The transfer criterion is unconditional. The power bound uses the same external sparse matching premise as the [reviewed pair separation](../neg-check-pairs/review.md). A fixed power saving is compatible with polynomial elimination.

## When can the guard itself be recovered?

Let $G$ be a nonconstant increasing guard on $n$ bits and $C$ an increasing guard on $t$ independent ports. Allow extra bits ignored by $C$. A full transfer consists of increasing maps $E,D$ satisfying

```math
D(E(x))=x\quad\text{for all }x,\qquad
G(D(z))=C(z)\quad\text{for all }z. \qquad (1)
```

**Criterion.** Such maps exist if and only if $`G=C\circ P`$ for a projection $P$ labeling each port by one original variable or a constant. At most $n$ extra bits suffice. None are needed if every original variable occurs in $P$.

*Necessity.* Suppose (1) holds with arbitrary maps satisfying the stated monotonicity. Call $i$ a supplier of port $j$ when $`E(\{i\})_j=1`$, identifying a word with its support. Put zero at a port with no supplier, the variable $`x_i`$ at a port with unique supplier $i$, and one at a port with several suppliers. Apply this rule also to any extra coordinates when feeding $D$.

For $`i\in x`$ we have $`E(\{i\})\subseteq P(x)`$. For $`i\notin x`$ we have $`P(x)\subseteq E([n]\setminus\{i\})`$, since any positive projected port has a supplier other than $i$. Apply $D$ to each bound. This gives $`D(P(x))=x`$, which proves the claim using the second equality in (1).

*Sufficiency.* Add an ignored raw copy for each absent variable. Take $`E=P`$ including those copies. Let $`L_i(z)`$ test that every position labeled $i$ and every position labeled constant one is present. Let $`U_i(z)`$ test whether some position labeled $i$ or some position labeled constant zero is present. Define

```math
D_i(z)=L_i(z)\lor(C(z)\land U_i(z)).
```

Both tests equal $`x_i`$ on the projection. Also $`L\le U`$ since every variable occurs. When $`C=0`$, the decoder gives $L$. If any required constant one is missing, $L$ is zero. Otherwise $`P(L)\le z`$, so $`G(L)=0`$ as well. When $`C=1`$, the decoder gives $U$. If any constant-zero port is present, $U$ is all ones. Otherwise $`P(U)\ge z`$, so $`G(U)=1`$. This proves (1). [Projection.lean](Projection.lean) checks both directions, including the cases of constant labels.

Aggregate the constant tests once, and compute the AND and OR for each variable from disjoint lists of occurrences. Apart from $C$ the cost is $`O(n+t)`$ binary gates. For a size $s$ source with one NOT on $G$, evaluate its positive gates on $D$ in topological order, replacing the complemented signal by $`\neg C`$ at **all** uses. This computes the old output composed with $D$ on the full cube, hence is increasing if the old output was increasing. Computing $C$ once and feeding its value both to the decoder and to the sole NOT is acyclic. The whole cost is $`s+O(n+t)+\mathrm{size}(C)`$. Substituting $P$ in any positive simulation adds no gates and preserves pointwise success. Thus polynomial elimination for disjoint rows is equivalent to polynomial elimination for rows with arbitrary repeated labels and constants. To insist on growing dimensions one can repeat rows and clauses polynomially before applying the transfer.

### Threshold control

For $`G=[|x|\ge a]`$, $`1\le a\lt n`$, write $`r=n-a`$ and $`s=n\bmod r`$. Define

```math
P(n,r)=\lfloor n/r\rfloor^{r-s}\lceil n/r\rceil^s,\qquad
K=\binom n r/P(n,r).
```

Here $`P(n,r)`$ denotes a number. For an OR of rows of two-port clauses the minimum number of rows allowing (1) lies between $K$ and $`\lceil(n+1)K\rceil`$, with polynomially many columns per row sufficient for the upper bound.

In a projection, discard identically false rows and true clauses. Replace unit clauses by loops. In the graph of a remaining row, an input satisfies the row exactly when the complement of its support is independent. Independence number above $r$ would give false acceptance. Thus every accepted support of size $a$ corresponds to a maximum independent set of size $r$.

By [Zykov's bound as stated in Mohr and Rautenbach, Corollary 2](https://arxiv.org/pdf/1805.02519#page=2), at most $`P(n,r)`$ such sets are possible. A short proof deletes looped vertices, which cannot occur in any independent set. On at most $n$ remaining vertices, the case $`r=1`$ is immediate. Otherwise take a vertex of minimum closed neighborhood size $d$. Every maximum set meets its closed neighborhood. Through any particular neighbor or the vertex itself, there are at most $`P(n-d,r-1)`$ choices by induction after deleting that member's closed neighborhood. If a choice is possible the remaining independence number is exactly $`r-1`$. The sum is at most $`dP(n-d,r-1)\le P(n,r)`$, since balancing positive integer parts of fixed sum maximizes their product. Fewer than $n$ vertices only decreases the bound.

A union of $r$ balanced disjoint cliques realizes equality. Uniformly permuting the vertices hits any particular size $a$ support with probability $`1/K`$. The stated number of independent permutations misses any fixed support with probability at most $`e^{-n-1}`$. A union bound gives a fixed list, and larger supports follow by monotonicity. This is the standard row-count comparison for majority in [Amano, ISAAC 2023, §4.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol283-isaac2023/LIPIcs.ISAAC.2023.7/LIPIcs.ISAAC.2023.7.pdf#page=7). For even $n$ at $`a=n/2`$ one needs at least $`2^{n/2}/(n+1)`$ rows. The use here is to rule out arbitrary increasing encoder and decoder pairs satisfying (1) at polynomial cost. Recovery of an individual output can evade that condition.

## A power lower bound with any fixed aspect exponent

Fix any real $`0\lt\alpha\lt1`$. Under the premise below, for some $`\delta_\alpha\gt0`$ there are infinitely many $N$ with an increasing total function on $N$ essential bits satisfying both properties.

* There is an exact binary DAG of size $`O(N)`$ whose single NOT is on $m$ disjoint rows of width $w$, with $`N=2mw`$, $`m=\Theta(N^\alpha)`$ and $`w=\Theta(N^{1-\alpha})`$. Every input is a port of the guard. For $`\alpha=1/2`$ take $`m=w`$ exactly.
* An input-independent distribution of positive binary DAGs correct with probability at least $`2/3`$ separately at each input needs size cap greater than $`N^{1+\delta_\alpha}`$. This includes exact positive circuits of arbitrary depth and fan-out with arbitrary redesign.

**Premise.** At every sufficiently large multiple $n$ of three assume a total increasing bit $`h_n`$ with ordinary polynomial size and positive size at least $`2^{cn}`$ for fixed $`0\lt c\lt1`$. Use the same [degree-three matching input](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) and three slots per left vertex as in the [pair review](../neg-check-pairs/review.md#external-input) at `9d546129ebf3c11539b34d0194ca490a6ce52d2f`. This external step has not been rebuilt for the present result.

**Change the budget before selecting the split.** Use the [pair proof through (6)](../neg-sign-pairs/saving.md#one-split) at `77c773cf3b3473c8a9b6161e58d933cd1cc54521`, before its final padding. The change is needed because widening every pair of an already padded linear source can exhaust its power saving. Here are the parameters and the full effect on that argument.

Choose fixed integers $`k,L\ge3`$ with $`2/(k\alpha)\lt c/4`$ and $`2H_2(1/L)\lt c/4`$, with $`H_2`$ binary entropy. Let $n$ grow through multiples of $`3kL`$ and set $`b=n/k`$, $`d=b/L`$, $`\gamma=c/(4kL)`$. At each split replace the overhead in the pair proof by

```math
Z=\left\lceil 100(n+1)^{4/\alpha}4^{b/\alpha}\right\rceil,\qquad
S=Z+M(U)+\sum_{r=a}^{a+d-1}c_r M(L_r).
```

Here $M$ is minimum exact positive size. The same clipped children $`U,L_r`$, cells and labels apply. In particular, the parent $Q$ is recovered by a positive encoding into a total increasing function $F$ with one NOT on $`J\le4^b+2^b`$ disjoint pairs, besides $n$ raw inputs. The circuit for $F$ costs at most $S$, and the encoding costs at most $Z$. The multiplicities satisfy $`c_r\le D_b\le b2^{2bH_2(1/L)}`$. All these estimates continue to hold since only the overhead bound increased.

Write $R$ for the minimum randomized cap in the second bullet. If $`R(F)\le 2^{\gamma n}S`$ at every split, positive substitution and a majority of $`O(n)`$ draws fixed simultaneously correct on the **original** $`2^n`$ inputs give $`M(Q)\le n^{O(1)}2^{\gamma n} S`$. Indeed the error probability of the majority falls exponentially in the number of draws and a positive counting DAG costs $`O(n^2)`$. The clipped tree has polynomially many terms and depth at most $`kL`$. Along each path at most one lower step per block incurs a color count. The leaves have polynomial size by simulating both literals on each fixed block weight and then applying the clippings. The same expansion as in the pair proof gives

```math
\log_2 M(h_n)
\le \big(kL\gamma+2H_2(1/L)+2/(k\alpha)\big)n+O(\log n)
\lt cn.
```

This contradicts the premise. Some split therefore satisfies $`R(F)\gt 2^{\gamma n}S\ge S^{1+\gamma/2}`$. The last inequality uses $`S\le2^{2n}`$ eventually, since the new $Z$ has log rate below $`c/4`$, there are at most $`2^b`$ cells and any increasing child has positive DNF cost $`O(n2^n)`$.

### Essential ports and actual gate count

Set $`m=\lceil S^\alpha\rceil`$ and $`w=\lceil S^{1-\alpha}\rceil`$. Since $`S^\alpha\ge Z^\alpha`$, we have $`m-J-n-2\ge1`$ eventually. Use exactly that many fresh bits $p$ in the [pair padding](../neg-sign-pairs/saving.md#linear-sources-with-every-input-paired-and-essential). For clarity, with $z$ the old inputs, introduce selectors $u,v$ and give every unpaired bit its own new partner. This includes the selectors, raw bits and fresh bits. There are exactly $m$ pairs in total. Extend the guard by their new conflicts and OR every new partner into the output. With all new partners zero compute

```math
(u\land F(z))\lor
\left(v\land\left(\bigvee_i z_i\lor\bigvee_j p_j\right)\right).
```

If any partner is one the output is one, so the extended guard has no unwanted effect. This is increasing. The setting $`u=0,v=1`$ exposes every old and fresh input with partners zero. Both selectors zero expose every new partner. A true input of the nonconstant $F$ exposes $u$ at $`v=0`$, and a fresh one exposes $v$ at $`u=0`$. The cost is $`S+O(m)`$ at most.

Now project each row onto its old pair by labeling each column twice by the same member of the pair. Use at least one column for each member. Thus the projected row is their AND, and the disjunction is the old paired guard. Lift by (1). No raw copies or constant labels are needed. The $`2mw`$ ports are independent variables in the lifted circuit. It uses one shared guard costing $`2mw-1`$ binary gates, a single NOT, all copy aggregations and switches costing $`O(mw)`$, and the old positive gates. This is $`O(N)`$ since $`2S\le N=2mw\le8S`$.

Each port remains essential. Take an old influence edge for its label and keep every other label diagonal. If the old guard stays low, varying the port with all sibling copies one leaves the guard low by comparison with the upper diagonal. The decoder on that label is AND. If the guard stays high, set all sibling copies to zero and use OR by comparison with the lower diagonal. In the remaining case the guard rises. Set the mate in the port's column to zero and all other copies of that label to one. This row is the only one that can turn full, and it does so precisely when the port rises. The decoder for the label changes from zero to one. In all cases the other decoded bits stay fixed.

Finally substitute the diagonal projection and fix partners and fresh bits to zero with $`u=1,v=0`$. Every positive draw restricts without size increase to a draw for $F$ with the same pointwise guarantee. Thus $`\delta_\alpha=\gamma/4`$ works for large lengths in this sequence. The growth of $Z$ ensures the lengths are unbounded. The construction selects a split nonuniformly and makes no all-lengths assertion.

The earlier review applies to the paired argument at its pin. The changed budget and the independent rows above require their own review. See [verification](checks.md).
