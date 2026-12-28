# Every ordinary window from the mixed rank

**LOSS · [gadget](../../../../../../OBLIGATIONS.md) · candidate.** Yes in both directions, with a change of graph in one direction only. For the actual NOT inputs of [(13)](https://github.com/amcnamara/research-complexity/blob/8a17fe959c6f8cf832384ddae398d45ac0ae9cda/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-coupled-groups/spread.md), one separator of size $s$ gives a monotone separator of size at most $s-k$ on **every** interval of $w$ consecutive weights on **one** large induced instance. [Conversely](converse.md), on the whole host one circuit per ordinary interval suffices. If one monotone circuit takes the requested interval as an extra input, only $`O(\log v)`$ copies suffice. These reductions are unconditional. See [checks and prior work](checks.md) for the verification boundary.

## Common instance and costs

Fix a sufficiently large simple graph $H$ of order $v$, maximum degree at most a constant $`\Delta`$, edge expansion at least $`\alpha\gt0`$ and one odd-total charge vector before choosing budgets. A port at vertex $u$ is indexed by a binary tuple on its incident edges. A raw Alice row enables the local tuple of a common choice of one address bit per edge. A raw Bob column enables exactly the tuples at which the addressed entries from common two-bit edge tables sum to the local charge modulo two. Separate the full upward closure of rows from the full downward closure of columns, allowing arbitrary answers elsewhere. Odd charge makes the two signs disjoint. Count every physical binary AND, binary OR and unary NOT once, including all shared producers and complements at inputs. Wires, fan-out, constants, inputs and depth are free. Answers are exact and deterministic.

Use the [starting direction count](https://github.com/amcnamara/research-complexity/blob/8a17fe959c6f8cf832384ddae398d45ac0ae9cda/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-coupled-groups/selector.md#counting-connections-from-triples) $T$. A directed edge starts if some enabled triple at its tail includes the edge. At the head it succeeds on the enabled singleton of the entering edge or two different enabled pairs containing that edge. It can continue along any enabled pair containing that edge, exiting on the other one. Count each starting direction reaching success once. Tuple indices specify subsets of incident edges, the addresses set to one. The tests read enabled bits positively. Write

```math
\begin{aligned}
 P&=\sum_u 2^{\deg_H u},\quad g=\log_2 v,\quad c=\lceil g\rceil,\quad
 r=2^k\asymp v/g^2,\\[0pt]
 m(Z)&=\min(T(Z),W_0),\quad S(Z)=|Z|+cm(Z),\\[0pt]
 w&=\left\lceil (P+cW_0+1)/r\right\rceil,\qquad J(Z)=\lfloor S(Z)/w\rfloor .
\end{aligned}
```

Use the given nonnegative integer cap $`W_0=O(v/g)`$ of (13). Only this bound is needed. Thus $`w=\Theta(g^2)`$ and $`S\lt rw`$. Write $`D_H`$ for minimum full size with exactly $k$ NOTs whose **input** bits in a fixed topological order are the digits of $J$, most significant first. The forward proof only needs agreement on promised words. The construction realizes the rank everywhere.

For an instance $F$ of port length $p$, let $`M_F(w)`$ be the maximum over $`0\le a\le p+1-w`$ of the minimum zero-NOT cost on the two signs inside $`a\le |Z|\lt a+w`$. Let $`U_F(w)`$ be the minimum size of a single zero-NOT circuit with additional one-hot start inputs, correct on each corresponding window. On invalid start vectors there is no prescription. A fixed start costs nothing to substitute, so $`M_F(w)\le U_F(w)`$.

## One exterior for every offset

There are linearly many vertices of degree at least three. Indeed a centroid of a spanning tree has a branch of size between $`(v-1)/\Delta`$ and $v/2$. Its single tree boundary edge leaves at least $`\alpha(v-1)/\Delta-1`$ other edges required by expansion. The degree sum exceeds $2v$ by a linear amount and degrees are bounded. This is the [earlier saturation argument](https://github.com/amcnamara/research-complexity/blob/8a17fe959c6f8cf832384ddae398d45ac0ae9cda/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-coupled-groups/outside.md#a-necessary-continuation-cost).

Choose $`W_0`$ such vertices and let $A$ be their union with all their neighbors. Reserve $w-1$ more distinct vertices outside $A$ in a list $L$. Write $`X=A\cup L`$, of size $`O(v/g)`$. Use [pruning](https://github.com/amcnamara/research-complexity/blob/8a17fe959c6f8cf832384ddae398d45ac0ae9cda/programs/complexity-transfer/sprints/beyond-monotone/CONTROL.md#keep-a-large-connected-graph) after deleting $X$, removing sets of at most half the remaining graph with boundary there smaller than $`\alpha/2`$ times their size. If $R$ denotes these additional removals so far, its original boundary is at most $`\Delta |X|+\alpha|R|/2`$. Thus while $`|R|\le v/2`$,

```math
 |R|\le 2\Delta|X|/\alpha\le v/8 .
```

Here $`|X|\le\alpha v/(16\Delta)`$ eventually. A first step past half would end at most at $9v/16$, requiring boundary at least $`7\alpha v/16`$ whereas the upper bound is then at most $`11\alpha v/32`$. The surviving induced graph $F$ is connected with expansion at least $`\alpha/2`$ and order at least $`v-(1+2\Delta/\alpha)|X|`$. Its port count $p$ satisfies $`0\le P-p=O(v/g)`$ since at most $`\Delta(|X|+|R|)`$ retained vertices lose incident edges. If a range of budgets is specified with common scale constants, take the maxima of the caps and widths for the reservations. This fixes $F$ even across that range.

For every $`0\le d\lt w`$ use the following substitution on the entire smaller cube.

* Extend every internal port index by crossing addresses zero. Wire in its bit once, setting all remaining ports at retained vertices to zero.
* Enable every port on $A$. Each chosen start vertex supplies a triple and a neighboring singleton, so $`T\ge W_0`$ irrespective of the live word or padding.
* At every other exterior vertex enable the empty tuple. On the first $d$ vertices of $L$ enable also one predetermined nonempty tuple each. No further ports are enabled. Such a tuple exists by connectivity. These extra bits vary the weight by exactly $d$.

An internal row extends by address zero on every other edge. Its exterior tuples are enabled even at zero padding. To extend columns, **once** per exterior component choose a spanning tree and an edge from its root into $F$. Use constant two-entry tables on all edges outside the induced graph. Set non-tree edges other than the chosen crossings to zero, and solve each tree from leaves to root using its chosen crossing last. Every exterior equation holds at **every** tuple. Subtract the incident crossing bits from the surviving charges. Summing the exterior equations counts each internal edge of each exterior component twice, so the crossing sum equals the exterior charge sum modulo two. The adjusted total on $F$ is therefore odd. Any column for that fixed adjusted charge extends to cover the substituted negative. Monotonicity of the substitution now proves both full closure claims. The original host and charge never change.

## Aligning the endpoints

Let $B$ be $`cW_0`$ plus the number of enabled exterior ports at zero padding. On an internal word of weight $x$ the score is $B+d+x$. Since the largest padding and all internal ones coexist,

```math
 B+p+w-1\le P+cW_0\lt rw.
```

For each full start $a$ choose the least nonnegative $`d\equiv-(B+a)\pmod w`$. Then $`j=(B+a+d)/w`$ is an integer in $`[0,r)`$, and

```math
 jw\le B+d+x\lt jw+w\quad\Longleftrightarrow\quad a\le x\lt a+w .
```

This works at $a=0$ and $a=p+1-w$. Even the last requested weight has score at most $`P+cW_0`$. A globally truncated or unused last bin causes no exception. A shorter intersection can always be enlarged inside the feasible range since $`w\le p+1`$ eventually.

Replace each NOT output at all its uses by the complement of the corresponding **constant** digit of $j$. Induction through the original gates preserves their values on the promised window. This proves $`M_F(w)\le D_H-k`$. There is also a single shared implementation. Given the one-hot start, produce the $w-1$ padding bits by grouping starts by $d$ and taking suffix ORs. Separately OR starts by $j$ and build a complete binary tree over those $r$ flags, ORing children upwards. At each depth OR together all left children to supply the complement of that digit of $j$. There are $r-1$ left children in total. The two groupings cost at most twice the number of starts, and the remaining work costs $`O(w+r)`$ binary gates. All gates are positive. Thus

```math
 U_F(w)\le D_H-k+O(P).
```

In particular, [the converse](converse.md) can use the joint price explicitly. The forward bound supplies this price on $F$ alone.
