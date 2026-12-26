# A balanced guard with row and column obligations

Use precisely [the fixed family](https://github.com/amcnamara/research-complexity/blob/e23916a23cecb8b0796afe7f01c464d26b33e0fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-readonce/balanced.md) where $`C_0`$ is a bit and $`C_{j+1}`$ an AND of two ORs of two independent copies each of $`C_j`$. The model, taps and root duties $U,V$ are those of [the partial separator test](votes.md).

For $`t\ge2`$ let $`k=2^t`$ and $`j=t+4`$. Use

```math
G=C_{t+j}=H(g_1,\ldots,g_m),\qquad H=C_t,\qquad
m=4^t=k^2,\qquad g_i=C_j,\qquad N=4^{t+j}=256k^4 .
\qquad (4)
```

There are no other input bits. Every input will be essential to the output.

## Actual wires

Inside each $`g_i=(L\lor L')\land(P\lor Q)`$ take all four displayed children to be copies of $`C_{j-1}`$. In $Q$ designate $`k(k+1)`$ distinct bottom $`C_2`$ subtrees. In each, use the first $`C_1`$ child of its first OR as a data gate $`D_{irc}`$. Index them by a grid of $`k+1`$ rows $r$ and $k$ columns $c$. These gates already exist in the guard.

For definiteness put all gates of row one inside the first $`C_{j-2}`$ child of the first OR of $Q$, and row two inside the other child of that OR. Each child contains $`4^{j-4}=k^2`$ bottom $`C_2`$ subtrees. The rest fit in the two other children of $Q$. This placement allows a pivotal guard input to leave a row empty.

Build two positive branches with these **orders of operations**.

* Form $`g_i\lor D_{irc}`$ separately at every cell. OR the masked cells in each row, then AND all resulting row outputs to obtain $R$.
* Form $`g_i\land D_{irc}`$ separately at every cell. In each column detect at least two masked ones. Use an OR prefix of its masked bits and, for each next bit, AND it with the preceding prefix. OR these collision flags inside columns and then across columns and grids to obtain $S$.

Set

```math
A=G\land S,\qquad B=G\lor R,\qquad F=A\lor(B\land\neg G).
\qquad (5)
```

This uses ordered branches and exactly one NOT. Freezing it to one at every use gives $`A\lor B=B`$. Use a single copy of each guard gate, including all grid gates. Prefixes are shared. The source has $`N-1`$ guard gates, $`O(mk^2)`$ additional binary gates and one NOT. Repeated uses of a partial product or a leaf's Boolean value are unrestricted. In particular $`D_{irc}`$ feeds its own ancestor $`g_i`$ and also both cofactor circuits. There is no assumption that the supports at a product are disjoint.

## Why partial separators work

On $`X_i=U\cap\{g_i=0\}`$ each row of grid $i$ is occupied. On $`Y_i=V\cap\{g_i=1\}`$ each column has at most one occupied cell. Thus

```math
J_i=\left[\sum_{r,c}D_{irc}\ge k+1\right]
\qquad\text{separates }X_i,Y_i. \qquad (6)
```

This is a state passing (1) with unit weights, since the two expectations of the count are separated by at least one. A positive sorter per grid and $`H^*(J_1,\ldots,J_m)`$ suffice in $`O(N\log^2 N)`$ binary gates including both cofactors. There is also a linear implementation. Use as $`J_i`$ the AND of the **unmasked** row occupancies in that grid. The column bound still forces its failure on $`Y_i`$ by counting. These newly computed gates are paid once and absent from the original library. This costs $`O(mk^2)`$ extra gates plus $`m-1`$ for $`H^*`$. The final answer costs $`O(N)`$ gates by (5) with $`\neg G`$ replaced by this separator. This argument proves monotonicity on **all** words. No condition on assignments inside the grid gates was imposed.

## Realizing words and checking essentiality

On a useful set of test words one can prescribe every $`g_i=\delta_i`$ and every grid bit independently. In block $i$ set $L,L'$ uniformly to $`\delta_i`$, $P$ uniformly to one, and all bits of $Q$ outside the data gates to one. Set the four leaves of each data gate uniformly to its desired bit. Its OR sibling is one, so every gate above these sibling pairs within $Q$ is fixed to one. The guard values and the data bits have the prescribed values.

Given a vector $`\delta`$, let $`w(\delta)`$ denote this word with the same fixed one-per-row grid in every zero block, and empty grids in one blocks. Then $`R=1,S=0`$. Hence

```math
w(\delta)\in U\quad\text{if }H(\delta)=0,\qquad
w(\delta)\in V\quad\text{if }H(\delta)=1. \qquad (7)
```

To expose an arbitrary input of block $i$, choose a minimal one of $`g_i`$ containing it. Such a word is obtained by taking both children at AND, selecting one child at OR, and following the specified input on its own path. At least one of the first two grid rows is empty, since the two subtrees containing them are alternatives at one OR. Switching the specified bit off makes $`g_i=0`$ with that row still empty. In all other blocks use zero guard values and occupied rows as above. The opposite half at the root AND keeps $`G=0`$ even with the bit on. Thus the output changes from zero to one by the row condition alone. The guard itself is read-once and all its inputs are essential as well.

## Lower bounds for unstructured votes at the root

Any separator that is an OR of nonnegative weighted thresholds of the **original taps** requires at least $`2^{k/2}`$ thresholds. The same is true for an AND of such thresholds. These are bounds even with free real weights, unlimited fan-in and all positive gates from both frozen circuits available. They concern the two indicated forms for the separator, including the special case of a single vote. In particular the root distribution test on original gates alone can fail.

**OR of thresholds.** Regard $H$ as an upper tree on its bottom $`C_1`$ blocks, each of four $`\delta`$ positions. In the upper tree take a minimal zero certificate, meaning a minimal set of positions whose zero values force zero. It has size $`2^{t-1}=k/2`$, since one descends one child at AND and both at OR. Keep other blocks all one. At each selected block independently choose one of the two zero patterns

```math
0011,\qquad 1100.
```

This gives $`2^{k/2}`$ low words by (7). For any two distinct ones $x,x'$ choose a block where they differ. In that block change the two patterns to $`0101,1010`$ respectively, leaving their other patterns alone. The changed block is now one on both words. Minimality of the certificate makes both new words $`y,y'`$ high. Use (7) on the new patterns as well.

For every original tap $a$,

```math
a(x)+a(x')\le a(y)+a(y'). \qquad (8)
```

Indeed each individual $`\delta_i`$ retains its multiset of two values. This preserves the sums of **every** gate local to block $i$ in (4), including the data, masks and all within-grid computations. All row tests used by $R$ are true and collision flags for $S$ false on all four words. Inside the changed four-position block of $H$ the two ORs both become true, so none of those upper gates or ancestors decreases. The remaining positive cofactor gates preserve (8) because $`R=1,S=0`$ throughout. This exhausts the tap library.

A nonnegative threshold rejecting all of $V$ cannot accept both $x,x'$ by summing its two score inequalities and using (8). Every summand of the proposed OR must reject all of $V$, proving the bound.

**AND of thresholds.** Now cut $H$ just above its bottom three levels. Each such block is an OR of two ANDs on four two-bit OR values. Realize each of the four values by setting its pair equal. The upper skeleton has a minimal one certificate of size $`2^{t-1}`$, since it starts with AND and has $`t-1`$ AND levels. Keep all unselected blocks zero. On each selected block use the four values $`0011`$ or $`1100`$, independently. Every resulting word is high. In a differing block of two words change these values to $`0101,1010`$, making both low by minimality. Each bottom pair still has the same value multiset across the two runs. Both ANDs in the changed block become zero, so all upper gate sums can only decrease. The same verification gives (8) with the new low pair on the left. A threshold accepting all of $U$ cannot reject both original high words. This proves the second bound.

These trades expose the failure of one global linear decision. A different question is whether binary AND and OR with arbitrary sharing can always realize the same separation **while naming each partial domain by existing gate conditions**.
