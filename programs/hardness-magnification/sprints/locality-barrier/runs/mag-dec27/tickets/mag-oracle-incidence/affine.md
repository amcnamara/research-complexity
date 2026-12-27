# From shared affine circuits to incidence

**Extension of the incidence obstruction.** Require the [fixed local projection lists](incidence.md) of total width $`d=o(N)`$. Allow $`S\le 2N+o(N)`$ ordinary binary gates, of which all but $`o(N)`$ are affine over $`\mathbb F_2`$. These gates can have arbitrary depth and sharing. Allow $Q$ additional arbitrary one-bit gates with unrestricted inputs, fan-out and nesting. Then

```math
 Q/T\longrightarrow\infty .
 \qquad (16)
```

In particular $`Q=O(T)`$ in the full problem at this ordinary size would require $`\Omega(N)`$ non-affine ordinary gates. The [upper bound (1)](incidence.md) uses only affine ordinary gates and can approach $T$ up to any prescribed diverging factor. This comparison allows intermediate parities to be reused anywhere. It is a claim about the required lists. Exact decision is provided by the upper construction and unnecessary for the obstruction.

## Overlapping position constraints

We first give the precise variation of the [colored tour bound](trails.md). Suppose $`\alpha N\le M\le N`$ labeled edges have $`v=o(N)`$ vertices. Each edge belongs to at least one and at most three of $L$ groups, each of size at most $`K B`$, where $`K\ge1`$ and $`\alpha\gt0`$ are fixed. Say a set is allowed when at most $`t_0=\lfloor t/3\rfloor`$ of its edges belong to each group. Put $`T_0=t_0 L`$. For $`D\to\infty`$ with $`D\le\min(M/v,B/t)`$, some incidence class of allowed sets still has logarithmic size $`\Omega_{\alpha,K}(T\log D)`$.

Here are all the changes to (9)–(15). Write $`r=\lfloor D^{1/3}\rfloor`$. Use allowed batches in (9), dropping a group and its remaining edges once $`rt_0`$ of its edges have been collected. Stop at $`P\ge\eta rT_0`$ collected edges for $`\eta=\alpha/(16K)`$, or when no batch exists. On reaching the threshold we have $`P\le\eta rT_0+T_0`$ since every edge belongs to some group. The union touches at most $`P/r`$ vertices, and contains at most $`(r+1)t_0`$ edges of each group.

Choose each collected edge independently with probability $`1/(8r)`$. With probability tending to one the size is at least $`P/(16r)`$ by the variance bound. For the chosen count $X$ of any group, $`\mathbb E 2^X\le\exp(t_0/4)`$. The chance any group exceeds its cap is at most $`L\exp(t_0/4)2^{-t_0}=o(1)`$. Each individual outcome of the required size has probability at most $`(8r)^{-P/(16r)}`$. Hence at least $`(8r)^{P/(16r)}/2`$ allowed sets exist for large $n$, with at most $`2^{P/r}`$ different parities. This gives the claimed bound.

Below the threshold at most $`3P/(rt_0)\le 3\eta L`$ groups have been dropped. They cost at most $`3\eta K N\le 3M/16`$ edges and the collected edges cost $`o(M)`$. For the remaining proof use $`b=\lfloor t_0/(4n)\rfloor`$ and $`p=\lceil8KB/t_0\rceil`$. Components with fewer than $b$ edges are allowed. In the coloring calculation the total weight per group is at most $`KB`$, so the same bound $`e^{-2n}`$ holds for each group and color. No independence between groups is used. There are still $`Lp=O_K(N/t)`$ events. All subsets of any color are allowed, exactly what (13) requires. The remainder of (11)–(15) is unchanged. This proves the variation.

## Isolate the affine network

Suppose $`Q/T`$ is bounded along an infinite sequence. Disconnect each oracle, making its answer a formal source. Also disconnect each non-affine ordinary gate, making its value a formal source and listing **both its input pins** as extra terminals. With the original lists this gives $`d'=o(N)`$ terminals. No oracle input pins are listed. The following suffices to contradict recovery.

Find a family of more than $`2^Q`$ distinct block-capped raw words whose terminal vectors coincide **for every common setting of the formal sources**. Within that family two words give the same actual oracle answer string. In topological order the disconnected ordinary gates then have equal actual inputs and results, because their pins were listed and can depend only on earlier formal sources. Later formal sources can be filled arbitrarily in this induction. The original lists are therefore equal on the two words, contradicting recovery as in [the reduction to class size](trails.md#from-a-large-class-to-an-answer-count). In particular we did not pay for the disconnected ordinary gates with additional answer bits.

Consider differences with formal inputs fixed. Each useful ordinary gate remaining computes XOR of the differences on its relevant pins. Delete pins of zero coefficient and prune unused vertices. Attach a separate sink for each terminal. Keep all branching vertices and sinks and compress paths of single exits as in [CHARGE's owner count](../mag-charge-semantic/cost.md#one-batch-on-a-specified-set-of-eligible-inputs) at `6a77fd1c472b5dbd5d38664a2181e9cd90818d19`. Here **only raw inputs and remaining affine gates** are counted as branching vertices. Formal sources may have arbitrary fan-out, but have zero difference. A useful raw input is assigned to its first kept vertex, called its owner. This may be the input itself. Every exit of a branching vertex goes to a first kept successor, with multiplicity.

At a kept vertex the difference is the XOR of the raw differences assigned there and the incoming differences from kept predecessors, with repeated arcs counted. Expand its incoming single-exit paths backwards to verify this formula. Any branching predecessor is stopped at its own exit. Single-exit vertices can merge paths but cannot duplicate a difference. At a branching raw input the formula just returns its assigned bit.

## Two exits for almost every owner

Let $U$ count unused raw inputs plus excess assigned inputs beyond one at each owner. If $`U=\Omega(N)`$ on a subsequence, form disjoint variables, one per unused input and one per pair in disjoint pairings of inputs at the same owner. There are at least $`U/2`$ variables. A variable flips its singleton or both members of its pair and has zero terminal effect. It touches at most two blocks, with at most $B$ variables touching each block. Use the overlapping bound with each variable a loop on a single vertex and $`D=B/t`$. Allowed sets give distinct capped inputs by disjointness and give identical terminal values. Their logarithmic count exceeds any constant times $T$, a contradiction. Hence $`U=o(N)`$ on the sequence under consideration.

There are $`N-o(N)`$ distinct owners of a single raw input, of which at most $`d'`$ are sinks. If there are $`N'`$ useful raw inputs and $`S'`$ remaining affine gates, total exits from these vertices are at most $`2S'+d'`$. Each has at least one exit. Thus

```math
 \#\{\text{branching vertices}\}
 +\sum_{\text{branching }x}(\deg^+(x)-2)
 \ \le\ S'+d'-N'\le N+o(N).
 \qquad (17)
```

In particular $`N-o(N)`$ kept vertices are **single-input owners with two exits**, denoted by $P$. All kept vertices outside $P$ number $`o(N)`$. These counts include gates only once. They use binary pins after oracle disconnection.

## Keep raw changes bounded per block

For a kept vertex $x$ let $`j(x)`$ count incoming compressed arcs from $P$. The sum of these numbers is $`2|P|`$. We need many two-exit owners whose successors either receive boundedly many such arcs or belong to a set of $`o(N)`$ vertices.

Pass to a subsequence on which the functions

```math
 f_n(k)=N^{-1}\sum_{x:j(x)\le k}j(x)
```

converge for every fixed positive integer $k$ by diagonal selection in $`[0,2]`$. Their pointwise limit $f$ is nondecreasing and bounded by two. Choose a constant $k$ with $`\sup_h f(h)-f(k)\lt 1/8`$. For every fixed $`h\gt k`$ eventually $`f_n(h)-f_n(k)\lt1/4`$. Therefore one can choose $`h_n\to\infty`$ slowly enough that the same inequality holds with $`h=h_n`$. For example advance the threshold by one after the corresponding eventual bound holds for all later terms.

Call every vertex outside $P$ and every vertex with $`j(x)\gt h_n`$ exceptional. They number $`o(N)`$ since the latter count is at most $`2N/h_n`$. Write $W$ for the remaining owners. Choose as variables the owners $`i\in W`$ neither of whose exits goes to a vertex with $`k\lt j(x)\le h_n`$. At most $`N/4`$ owners are lost to these exits, leaving $`M\ge N/2`$ variables eventually. In particular any vertex of $W$ receiving a selected exit receives at most $k$ exits from $P$.

## The triangular change of variables

Extend a vector $y$ of variable bits by zero on all other kept vertices. Write $`A y`$ for XOR along incoming compressed arcs. Assign actual raw bits as follows, starting from zero.

```math
 x_{\mathrm{raw}(i)}(y)=y_i+(Ay)_i\quad (i\in W),
 \qquad
 x_j(y)=0\quad\text{for every other raw position }j .
 \qquad (18)
```

Here $`\mathrm{raw}(i)`$ is the unique input assigned to $i$. Addition is binary. This assignment is injective by triangularity. At the first differing selected owner, the incoming terms agree.

Record only the parity vector $`Ry=(Ay)|_{W^c}`$ at exceptional vertices. Each variable has two exits, so each column of $R$ has at most two ones. Add a dummy vertex as in [the incidence lemma](trails.md). There are $`o(N)`$ vertices. When $`Ry=Ry'`$, the kept differences on raw words from (18) with any common setting of formal sources are exactly $`y+y'`$. To see this, process the kept vertices in order. In $W$ the incoming difference cancels the incoming term in (18). Outside $W$ no assigned raw bit changes and the incoming difference is zero by the record. Every terminal is exceptional, so all terminal differences vanish.

Each variable appears in at most three raw expressions, its own and at most two successors. Each raw expression has at most $`k+1`$ variables, by the choice of successors. Group the variables by the blocks touched by their raw expressions. Every variable belongs to between one and three groups and each group has size at most $`(k+1)B`$. When at most $`t_0`$ variables per group are set, each block has at most $`3t_0\le t`$ nonzero raw bits. The overlapping bound, with $`K=k+1`$ fixed, supplies a single record class of logarithmic size $`\Omega_K(T\log D)`$ for some $`D\to\infty`$. In fact choose $`D=\min(M/v,B/t)`$ with $v$ the number of exceptional vertices plus one. By injectivity these give more than $`2^Q`$ distinct admissible raw words, a contradiction. This proves (16).

The proof uses the incidence of the **changed variables** only after controlling both exit counts and the number of changes in each raw block. Counting just the total number of changes would leave the local projection argument unjustified. In an arbitrary binary DAG with linearly many non-affine gates, listing their pins could introduce linearly many terminals, and (17) would no longer give the required two-exit structure.
