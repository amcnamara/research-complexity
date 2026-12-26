# A charge along a path of increasing outputs

## Circuits and the charge

A block is an ordinary circuit producing one bit from raw board edges, constants and outputs of earlier blocks. It has arbitrary internal depth and sharing. The block dependencies form a DAG. Every bit passed between blocks must be increasing as a function of the raw board on **all** inputs. The final block may have arbitrary output. Internal wires of any block can be nonmonotone. The property is semantic and survives restricting raw inputs by constants. No monotonicity as a function of formally independent replies is assumed.

For each block $B$ let $`R_B`$ be a positive integer bounding the number of distinct words attained at the inputs to its NOT gates, in a fixed topological order, on the actual raw cube. One can always take $`R_B=2^{q_B}`$ for its own NOT count $`q_B`$. Define

```math
P(B)=4R_B\max\left(\{1\}\cup\{P(A):A\text{ supplies a bit to }B\}\right).
                                                                         \qquad (10)
```

Thus the maximum product along a dependency path suffices. Size is a separate constraint. Let $S$ be 20 times the sum of $`1+n^2`$, the number of blocks, all their ordinary gate counts and their input port counts. Count one copy per block, with fan-out free. If implementations share internal gates, giving each block its own copy inside its local description suffices. Do not copy the implementations of earlier blocks into each caller. Every single positive comparison used below has at most $S$ nodes including sources. The factor 20 is inessential.

Fix a nonnegative integer $D$, possibly depending on $n$, bounding the number of **nonfinal** blocks on a path. This is not ordinary circuit depth. Use the following hypotheses for sufficiently large $n$, with $`k\to\infty`$, $`k\le n^{1/16}`$ as in [the closure estimate](labels.md).

```math
b_j=10^{-6-5j}\quad(0\le j\le D),\qquad
S\le n^{b_D k/10},\qquad P(\text{final})\le n^{19/50}.             \qquad (11)
```

Only blocks used by the output matter. We may take $D$ to be the actual maximum so $`D=O(\log n)`$ by (10). The size assumption implies $`b_D k\ge20`$. In particular the small coefficients used below still give nonempty error margins. Write $`s_0=\lceil n^{33/64}\rceil`$ as in [the label argument](labels.md). All row counts needed on a single descent fit since

```math
s_0 P(\text{final})\le \lceil n^{33/64}\rceil n^{19/50}
=o(n^{9/10}).                                                       \qquad (12)
```

The theorem will exclude a final answer correct on both closures defined in [the first test](first.md#the-promise-changes-at-one). We first prove a statement with a positive outer circuit. The outermost use on the final block is in [the application](decode.md).

## Induction statement

For $`1\le j\le D`$ use

```math
x_j=10^4 b_j=b_{j-1}/10,\qquad \lambda_j=6\cdot10^6 b_j,\qquad
a_j=\sum_{i=1}^j\lambda_i,\qquad e_j=3-6a_j .
```

Use $`a_0=0`$, $`e_0=3`$. Then $`a_j\lt10^{-3}`$, $`e_j\gt2.99`$. At level $j$ consider a positive AND/OR circuit $C$ on raw variables and extra inputs supplied by increasing blocks, with at most $j$ blocks along any dependency path below $C$. Include all its immediate sources in $`G\le S`$ nodes. Let $`P_*`$ be the maximum of one and the charges of the blocks directly feeding it. Assume $`P_*\le n^{19/50}`$. Restrictions and smaller hierarchies with the same upper bounds are allowed.

The raw variables available at this instance are all cells in $r$ designated rows into $m$ columns of a square, with

```math
s_0 P_*\le r\le m,\qquad n/2+j n^{91/100}\le m\le n,\qquad
(1/2+a_j)k\le h\le k .                                               \qquad (13)
```

Use the uniform injection and the independent uniform negative shores $`U,V`$ of sizes $`h,h-1`$ within these rows and all columns, as in [the tree argument](labels.md#trees-on-a-rectangle). The columns of the square are all available for the injection. The unobserved rows serve only to complete it.

**Assertion at level $j$.** There are closed zero labels of width $`w=\lfloor k/2\rfloor`$ for $C$ with both properties below.

1. For a uniform full permutation $`\pi`$, the output label represents it with probability at most $`\Pr[C(\pi)=0]+n^{-e_j k}`$. In particular an output label containing the empty record implies $`\Pr[C(\pi)=1]\le n^{-e_j k}`$.
2. Outside shores of probability at most $`n^{-b_j k}`$, the trees for all nodes succeed and every node which is zero on the negative has only membership leaves. Use cutoff $`l_j=\lceil1000 b_j k\rceil`$, with depth $`d_j=2(l_j-1)\lt2000 b_j k\le k/500`$.

These estimates imply

```math
\Pr_{\rm inj}[C=1]-\Pr_{\rm neg}[C=1]
\le n^{-e_j k}+n^{-b_j k}+\frac{d_j}{h-2d_j}\lt1/12                \qquad (14)
```

by the common completion argument. The estimates hold separately at every fixed history. We will use the two assertions themselves inside the induction. Just the constant difference (14) would be insufficient.

**Base.** At level zero there are no additional inputs. Use (3) and (4) of [the label proof](labels.md) with $`l_0`$. We have $`G n^{-7w}\le n^{-3k}`$ eventually, and at every level $`2G n^{-l_j/100}\le2G n^{-10 b_j k}`$. These bounds and ordinary steering prove the base. In all applications $`3d_j\le w`$ and $`3d_j\lt h-1`$.

## The conditional statement at an increasing block

Suppose $`j\ge1`$ and the assertion at level $`j-1`$ is available. Consider a block $B$ directly supplying $C$, with output $f$. Let $`R=R_B`$ and let $`P'`$ be the maximum of one and the charges of direct suppliers to $B$. We have $`4RP'\le P_*`$. Choose

```math
t=R,\qquad s=s_0 P'.
```

In particular $`4ts\le r`$ and $`ts\le n^{9/10}`$ by (12)–(13). We will show the following version of a [conditional zero](https://github.com/amcnamara/research-complexity/blob/bd80e350219281af35ee57a924a27eae6c8fc5b8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/spread.md).

Suppose $P$ is a record of size at most $`d_j`$ on active rows. A family of rejected negatives including $P$ on their two shores has conditional probability at least $`n^{-x_jk}`$ given this inclusion. Then there is an extension $`J\supseteq P`$, inside the two shores of some member of that family, with

```math
|J|\le\lambda_j k,\qquad
\Pr[f(\pi)=1\mid J\subseteq\pi]\le n^{-(e_{j-1}-\lambda_j)k}.      \qquad (15)
```

Apply [the disjoint panel construction](retain.md) with $`x=x_j`$. Its cost is allowed since

```math
d_j+x_jk/\eta\le(2000+512\cdot10^4)b_j k\le\lambda_j k,\qquad
h-\lambda_j k\ge (1/2+a_{j-1})k .
```

Fix the resulting $J$ and all $t$ good panels. Give each row of $J$ just its prescribed edge. Leave all other active rows complete to the remaining columns. In succession assign each chosen panel to a uniform injection into the still free columns, giving it just those edges and deleting the used columns from later free rows. Any free rows outside the panels are treated the same way as future rows. The inputs decrease. This procedure is exposure of a uniform full permutation extending $J$. At every stage the unseen bijection is uniform.

### Why an odd comparison almost never passes

Fix any history before one assignment. The current number of free columns is $`m'=m-|J|-is`$ after $i$ panels. In particular $`m'\ge n/2+(j-1)n^{91/100}`$, since $`|J|+ts\le k+n^{9/10}\le n^{91/100}`$ eventually. Restrict all active rows except the current panel to their present values. Let $c$ be the current rank of the word of $B$ among its attained words. On the variable panel, take the [odd comparison](first.md#freezing-only-the-decoder) at $c$ of this one block. Call the resulting positive circuit $A$. Its inputs include the increasing blocks supplying $B$, now restricted by the same constants. The past values used to set $c$ are fixed for this argument. The comparison makes no assumption that lower outputs can be toggled independently.

This is an instance of level $`j-1`$ on $s$ rows of the $`m'`$ square with negative size $`h'=h-|J|`$. The lower hierarchy has the required height and charge by (10), and the row requirement holds by definition of $s$. Restriction preserves rank bounds, size and monotonicity. Thus both assertions apply to $A$.

Use the law $`\nu`$ of [equation (9)](retain.md#keep-the-panels-through-every-history) on this panel, avoiding earlier occupied columns. Every test negative from this law gives $A$ value zero. In fact the tested board is contained in a rejected original negative. Each anchor row has just its paired column, all remaining deficient rows are in this panel, and the other rows are unrestricted by the original negative. Thus $f$ vanishes by monotonicity and the rank is at most $c$.

By (9) the mass of bad shores for $A$ under $`\nu`$ is at most $`4n^{x_jk-b_{j-1}k}\lt1/2`$. On each good pair choose a membership leaf of the output inside the two shores. Retain leaves of a common size $u$, on mass at least $`1/(2(d_{j-1}+1))`$. If $`u=0`$ the empty record is in the label. Otherwise the chosen records under this conditional law form a distribution on $u$-matchings with, for any fixed $a$-matching $M$ and $`1\le a\le u`$,

```math
\Pr[M\text{ is contained in the chosen record}]
\le 8(d_{j-1}+1)n^{-4a/3}\le n^{-5a/4}.                            \qquad (16)
```

Indeed its two endpoint sets must be present. Use (9) and $`d_{j-1}+1=O(k)=O(n^{1/16})`$ with $`4/3-5/4=1/12\gt1/16`$. The [permutation estimate](labels.md#permutation-estimate) on the current square puts the empty record into the closed label in this case too. By assertion 1, the odd comparison passes a uniform injection with probability at most $`n^{-e_{j-1}k}`$.

### From one comparison to the initial label

If the final uniform permutation extending $J$ is accepted by $f$, every actual board during exposure is accepted by monotonicity. The rank of $B$ is nonincreasing along this sequence. There are at most $`R-1`$ strict falls in $R$ steps. At some step the rank stays fixed. The actual next board has output one there, so the odd comparison passes the test injection, which dominates that board. Taking a union bound over the steps, with the conditional estimate valid at every history, gives

```math
\Pr[f(\pi)=1\mid J\subseteq\pi]\le R n^{-e_{j-1}k}
\le n^{-(e_{j-1}-\lambda_j)k}.
```

Here $`R\le n`$, $`\lambda_j k\ge1`$. This proves (15). All chosen panels and even the family of negatives in this proof may depend on the one block and the fixed prescription. No simultaneous choice across different blocks is required.

## Complete the induction at the positive circuit

For each extra input $f$ start its label with **all** active records $J$ satisfying the size and conditional probability bounds in (15). Close as in (3). There are at most $`n^{3\lambda_j k}`$ generators per input by counting lists of cells. Each contributes unconditional positive error at most $`n^{-(e_{j-1}-\lambda_j)k}`$. Hence

```math
G n^{-7w}+G n^{3\lambda_j k} n^{-(e_{j-1}-\lambda_j)k}
\le n^{-e_j k} .
```

Indeed $`G\le n^{b_j k/10}`$, $`e_j=e_{j-1}-6\lambda_j`$ and $`e_{j-1}\le3`$. This gives assertion 1 at level $j$.

For a given extra input, suppose that on mass at least $`n^{-2 b_j k}`$ it is zero on the negative but its successful tree has a nonmembership leaf. There are at most $`n^{3d_j}`$ possible leaf records. Fix one $P$ witnessing this event on a family of mass at least

```math
n^{-2b_j k-3d_j}\ge n^{-x_jk}.
```

Every member includes $P$ on its two shores, so the conditional mass is at least as large. By (15) some member has an extension $J$ of $P$ inside its shores in the initial label. At that member the leaf $P$ asserted there was no extension there. This is impossible. Thus all such failures together with (4) have mass at most

```math
G n^{-2b_j k}+2G n^{-10 b_j k}\le n^{-b_j k}.
```

Ordinary steering through the positive circuit proves assertion 2 and finishes the induction. The error estimates use the number of nodes of each **one** positive circuit with its actual sources. Applying an estimate on a restriction never expands the full dependency DAG into a formula.
