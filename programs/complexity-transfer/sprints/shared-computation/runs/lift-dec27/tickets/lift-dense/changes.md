# Average changes of the binary selectors

Consider the same [full model](subspace.md). Choose a uniform source row $x$, a uniform source edge $i$ independent of $x$, and change its address to a uniformly random **different** value. Write $y$ for this new row and

```math
L(x,y)=|\{h:\sigma_h(x)\ne \sigma_h(y)\}|.
```

This counts actual flips of host selectors. The set of edges on which changing $i$ could ever affect the selector can be much larger.

**Candidate bound.** There are positive constants $`c_\rho,\delta_\rho`$ depending only on the expansion bound, uniform in $`M\ge3`$, such that for every $`C\ge1`$,

```math
\Pr[L(x,y)\gt Cg]\le\delta_\rho
\quad\Longrightarrow\quad
N\ge c_\rho ng/\log_2(2+C). \qquad (1)
```

In particular when $`u=ng/N`$ is sufficiently large,

```math
\Pr[L(x,y)\gt g\,2^{c_\rho u/2}]\gt\delta_\rho. \qquad (2)
```

Thus saving a growing factor requires exponentially large reuse on **both** sides, in the sense of (2) and [the table occurrence bound](reuse.md#inverting-the-estimate). The locations on the two sides need not coincide. No restriction on the number of table cells per difference is used. The probabilities test a reduction that must still work on every input.

## Components with short selector changes

First use three allowed letters per source edge. They can be different triples. Write $`\delta`$ for the probability in (1) with this experiment. Put an edge between two rows differing at just one address whenever their selector change count is at most $`Cg`$. In a product obtained by fixing some addresses, use the **induced** row graph. A state will have available rows $X$ equal to one connected component in such a product.

Fix a set $F$ of addresses in advance. Draw a uniform hidden row $x$ from the original product of triples. Impose its values on $F$ and use the component containing $x$. Conditional on these fixed letters the name $Z$ of the component is a function of the remaining independent uniform letters. Its entropy in bits equals the conditional expectation of

```math
D=(n-|F|)\log_2 3-\log_2 |X|.
```

For fixed letters on $F$, the chain rule gives

```math
H(Z)\le\sum_{i\notin F} H(Z\mid x_{-i}).
```

Indeed expand $`I(Z;x)`$ in coordinate order. By independence, conditioning on all other coordinates instead of just the predecessors can only increase each conditional mutual information term, which then equals $`H(Z\mid x_{-i})`$. A line in direction $i$ contributes zero if all its rows belong to the same component, and at most $`\log_2 3`$ otherwise. In the latter case at least one unordered pair on the line has change count above $`Cg`$. Averaging over the fixed letters as well gives the uniform estimate

```math
\mathbb E D\le 3(\log_2 3)\,n\delta. \qquad (3)
```

## Charging a space without choosing marks

Use $A$ for the host edges whose selectors are nonconstant on the current $X$. As in [the marked argument](proof.md#a-space-of-coefficient-changes), carry a subspace $`V\subseteq\mathbb F_2^A`$ such that for all rows $`x',y'\in X`$ and $`v\in V`$,

```math
\sum_{h\in A:\,h\ni w} v_h(\sigma_h(x')+\sigma_h(y'))=0
\quad\text{at each host vertex }w.
```

Here there is **no marking requirement**. For any $`S\subseteq A`$ write $`W=V[S]`$ for the vectors in $V$ supported on $S$. Then

```math
\dim W\le 129\,\frac{|S|}{g}\log_2(2+C). \qquad (4)
```

To see this let $`q_h`$ be the coordinate readout on $W$. They vanish outside $S$ and span the dual. Every $`h\in S`$ is flipped by some adjacent pair of rows in $X$ since $X$ is connected and that selector varies. For such a pair let $B$ be the subset of $S$ flipped. The $q$ vectors on $B$ sum to zero at each vertex by the displayed identity, and $`|B|\le Cg`$.

Take these sets successively until they cover $S$. At each step project the readouts modulo the span on all previously covered edges. The projected readouts on just the **new** edges of $B$ still sum to zero at each vertex. Their span has dimension at most the cycle dimension on the new edges. Indeed reading any scalar coordinate of this vector assignment gives an even subgraph, so the row rank of the coordinate matrix is at most that dimension, and column rank equals row rank. The [weighted cycle estimate](reuse.md#cycle-dimension-at-the-scale-of-a-support) bounds the increment by $`129\log_2(2+C)/g`$ times the number of new edges. Summing over disjoint increments proves (4).

## A random order of restrictions

Choose a uniformly random permutation of source edges independent of $x$. Reveal the addresses in this order and, at each prefix $F$, take the component of the hidden row in the product with the revealed addresses fixed. These components are nested, since each new row graph is induced inside its predecessor graph. Begin with the component before any reveals and $`V=0`$. On each reveal project $V$ to the new nonconstant selectors. We may adjoin one column of the original linear differences for a cell made unaddressed by this reveal. This is legal by the original active-star identities, exactly as in [one round](proof.md#one-round). We specify when to do so below.

Write $`\eta=\rho/200`$, $`\lambda=\log_2(6/5)`$, and run $`t=\lfloor\eta n\rfloor`$ steps. Assume $`N\lt ng`$ and sufficiently large $g,n$ as in the earlier proofs. At a prefix call the component good if $`D\le\lambda\eta n`$. By (3) the probability of a good component at each step is at least $`1/2`$ if

```math
\delta\le \frac{\lambda\eta}{6\log_2 3}.
```

This uses the independence of the random prefix **set** from the hidden row. We do not condition the distribution at one step on the goodness of earlier ones.

For a cell $j$ write $`D_j`$ for the column of linear differences restricted to $A$. In a good component there are at least $`4\eta n`$ unrevealed source edges having some cell $j$ with

```math
\min_{v\in V} |\mathrm{supp}(D_j+v)|\ge \alpha_\rho g. \qquad (5)
```

Indeed, temporarily impose the [density repairs](proof.md#keeping-enough-address-choices), without any selector fixings. This fixes at most $`D/\lambda\le\eta n`$ more addresses. Together with the prefix there are at most $`2\eta n`$ fixed. Every cell failing (5) still has a small representative on projecting to the nonconstant selectors of the smaller row set. If fewer than $`4\eta n`$ edges qualified before the repairs, delete those edges too in the proof of equation (6) there. The total deletion budget is at most $`6\eta n\lt\rho n/24`$. On each retained edge all three columns can be corrected to have fewer than $`\alpha_\rho g`$ occurrences each. The same pruned path contradiction applies. The temporary restrictions here only certify (5). They make no change to the random experiment.

To account for concentration of a letter **before** those repairs, use subadditivity of entropy on the uniform distribution in $X$. The sum over unrevealed coordinates of the deficits of their individual entropies from $`\log_2 3`$ is at most $D$. A coordinate with some letter of probability above $`9/10`$ has entropy at most $`H_2(1/10)+1/10\lt1`$, where $`H_2`$ is binary entropy. Its deficit exceeds $`\lambda`$. Discarding these coordinates for the present test removes at most $`\eta n`$ candidates.

Fix a deterministic tie rule for which qualifying cell to use at each remaining candidate. Reveal the next edge and its letter. If it is a candidate in a good component and the revealed letter avoids the chosen cell, count an attempt and adjoin this cell column after projection. Otherwise just project. Given the ordered prefix, its letters and its current component, the earlier components are determined. Each is the unique component containing the current one in the corresponding larger product. Thus the old spaces and candidates are determined too. The hidden row is uniform in the current component and the next edge uniform among unrevealed positions independently of that row. Hence at a good step the conditional probability of an attempt is at least $`3\eta/10`$. By linearity of expectation the expected number of attempts is at least $`3\eta t/20`$.

## Counting successful attempts

In a fixed trajectory let $`S_i`$ be the host edges dropping out of $A$ at reveal $i$. They are disjoint. The old dimension lost at that reveal is precisely $`\dim V[S_i]`$, using the old space on the old component, so (4) applies. At an attempt the newly adjoined column contributes one dimension unless it is in the projected old space. In that case (5) forces $`|S_i|\ge\alpha_\rho g`$. The number of attempts is thus at most

```math
\dim V_{\mathrm{final}}+\sum_i\dim V_{\mathrm{old},i}[S_i]
+\frac{N}{\alpha_\rho g}
\le
129\,\frac{N}{g}\log_2(2+C)+\frac{N}{\alpha_\rho g}.
```

Here the final active edges are also disjoint from every $`S_i`$, so (4) covers the final dimension too. Comparing to the expectation proves (1) on triples. Bounded girth uses $`N\ge n`$, and bounded $n$ with $`N\lt ng`$ bounds $g$ by the cubic tree growth estimate.

Finally choose the triples independently and uniformly from the full alphabet. Averaging the ordered distinct pair chosen within the triple at the changed coordinate gives a uniform ordered distinct pair from the full alphabet. The unchanged row entries are also uniform and independent. Some fixed choice of triples therefore has bad probability no greater than the full experiment, proving (1). Taking $`C=2^{c_\rho u/2}`$ gives (2) for sufficiently large $u$.

The [earlier dependence result](https://github.com/amcnamara/research-complexity/blob/b7347e987b0d03737fdbbf5af34bd0b29707738a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-girth/forest.md#the-baseline-and-an-expansion-bound) counted potential address dependence. Here a constant fraction of **actual** one-address edits must have the stated large effect in the regime of a growing saving. This is a hand proof using the same original fixed decoder throughout.
