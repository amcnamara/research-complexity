# Redesign at identical rank capacity

**GLOBAL · candidate.** For native HALF-CLIQUE on all sufficiently large orders, the existence of a polynomial-price rank at a given polynomial capacity schedule implies the existence of a **vertex-invariant** rank at exactly that capacity bound. The implication runs through an ordinary circuit selecting one representative of each orbit. We pay for all its gates in positive logic. The other ingredient is a threshold that decreases slightly with input weight. This allows every layer to use the same representative circuit without any error leaking to other layers.

## Finite statement for any action

Use a group $`\Gamma`$ of permutations of $n$ input coordinates and a Boolean output $F$ invariant under this group. The proof works in particular for increasing $F$. Write $`1\le K`$ for the available number of ranks and $t=2K-1$. The hypothesis is **one** rank $`R(x)\in\{0,\ldots,K-1\}`$ with all the positive cuts

```math
C_i(x)=[2R(x)+F(x)\ge i],\qquad 1\le i\le t .
```

Let $B$ bound their joint binary AND and OR gate count. If priced separately at $s$, take $`B=ts`$. Assume an **ordinary** binary AND, OR and unary NOT circuit of total size $A$ for a representative map $c$, meaning

```math
c(x)\in\Gamma x,\qquad c(\pi x)=c(x)\quad(\pi\in\Gamma).
```

This is an $n$-output map. A label for the orbit that need not lie in the orbit does not suffice for the construction as stated. Gates are charged once, wires, constants and fan-out are free, and depth is unrestricted. Invariance refers only to functions, without any group action required on the gates.

Put

```math
a=n+1,\qquad b=n+\lceil\log_2(t+1)\rceil+1,\qquad
D=32ab,\qquad m=16aD,\qquad h=10aD .
```

There exists a rank $S$ invariant under $`\Gamma`$ with $`0\le S\lt K`$. **All** cuts of $2S+F$ on the entire cube have a joint positive circuit of size at most

```math
2(n+1)n^2+(n+2)(mB+2tm^2)+2(n+1)A+3t(n+1).
\qquad (1)
```

There is no need to enlarge $K$ or round it to a power of two. The number of distinct ranks attained can decrease. The price of the ordinary representative map is additive up to the displayed factor.

## Taking one sample for every graph and every cut

Write $`p_i(x)=\Pr_{\pi\in\Gamma}[C_i(\pi x)=1]`$ under the uniform distribution. This number is constant on each orbit. Take $m$ independent uniform permutations and let

```math
U_i(x)=\sum_{j=1}^m C_i(\pi_j x),\qquad V_i(x)=U_i(c(x)).
```

There exists a single list for which $`|U_i(x)-mp_i(x)|\le D`$ simultaneously on all $2^n$ words and all $t$ cuts. Indeed, by [Hoeffding's inequality, Theorem 2.2](https://people.eecs.berkeley.edu/~bartlett/courses/281b-sp08/13.pdf#page=2), failure has probability at most

```math
2^{n+1}t\exp(-2D^2/m)=2^{n+1}t\exp(-4b)\lt1 .
```

Fix this list as wiring. In particular

```math
|U_i(x)-V_i(x)|\le 2D
\qquad (2)
```

even at an exact tie of the orbit mean with any threshold. Only this diameter bound is needed from sampling. Evaluating $V_i$ directly could require NOTs through $c$.

For weight $w$ take the **same** level $`h_w=h-4Dw`$ for every address $i$. These levels are between one and $m$. Define

```math
L_i(x)=[V_i(x)\ge h_{|x|}].
\qquad (3)
```

The underlying score is the $`h_{|x|}`$-th largest among the $m$ scores evaluated on the representative. Every one of those scores has parity $F(x)$. Hence the selected score is $2S(x)+F(x)$ for a rank $S$ of the desired capacity, and (3) gives exactly its cuts. Equivalently, the cuts are nested, start at one for $i=0$ and end at zero for $i=2K$. They cannot change from $i$ to $i+1$ if $i$ has parity opposite to $F(x)$. Both $c(x)$ and the weight are invariant, so the new rank is invariant. This definition uses no invariance of $R$.

## Positive implementation of the invariant cuts

For each weight $w$, replace a complemented input $`\neg x_j`$ by

```math
\left[\sum_{\ell\ne j} x_\ell\ge w\right].
```

This is correct at weight $w$ including the endpoint layers. Propagate both signs through $c$ by De Morgan duality. A NOT trades the two wires, and each binary gate costs at most two positive gates. Feed the positive outputs into the permuted old cut circuits and their counters. Let $`Q_{i,w}`$ be the result at threshold $`h_w`$. At weight $w$ it agrees with (3). Elsewhere we assume **nothing** about its accuracy. This is the usual [slice simulation attributed to Berkowitz](https://pages.cs.wisc.edu/~dieter/Papers/r-monotone.pdf#page=5).

Use the following circuit on the raw inputs, including a separate count $`U_i`$ evaluated without the representative map.

```math
\bigvee_{w=0}^n
\left([|x|\ge w]\ \land\space
[U_i(x)\ge h_w-2D]\ \land\ Q_{i,w}(x)\right).
\qquad (4)
```

To verify it fix $`k=|x|`$. If $L_i=1$, then (2) makes the middle test pass for $w=k$, and the slice computation is exact there. Conversely, any accepting term has $`w\le k`$. For $w=k$ use slice exactness. For $`w\lt k`$ use

```math
V_i(x)\ge U_i(x)-2D\ge h_w-4D=h_{w+1}\ge h_k .
```

This is the step that permits **arbitrary** values of the slice computations off their intended layers. It proves (4) equals (3) everywhere. Each component of (4) is positive, so even the monotonicity of the new rank follows without assuming any compatibility between representatives of comparable inputs.

For (1), all thresholds of any count of $r$ bits cost at most $`2r^2`$ gates via prefix updates with one AND and one OR per entry. Use $n+1$ such tables of length at most $n$ for the full weight and all counts omitting a single input. Use one list of $m$ copies of the old cut table and $t$ count tables directly, then another set for each of the $n+1$ layer copies of $c$. The two-rail representative logic costs at most $`2(n+1)A`$. Allow three gates per weight and cut for (4), including the OR. No copy of a group of factorial size is required.

If one wants an exact one-output DAG, take $`q=\lceil\log_2 K\rceil`$. Pad the threshold array above its range by zeros. Split active prefixes at the midpoint of each rank interval. At each depth take the OR of active flags AND their even midpoint cuts, complement this one bit, and form the two child flags. The unique active leaf selects its odd cut. The $q$ actual NOT inputs encode $S$, and a binary tree with $`2^q\lt2K`$ leaves uses $O(K)$ more binary gates. The case $K=1$ returns the odd cut directly.

## Why native HALF-CLIQUE supplies its own representative map

Use [the shared target](../../../../../../../negation-bounds.md) on $v$ vertices, $`n=N=\binom v2`$ bits and clique threshold $`\lceil v/2\rceil`$. Take the group induced by all vertex permutations. In addition to the cut table on this order, suppose we have **only ordinary** exact HC size $Z$ at graph order

```math
V=2v^2-2v=4N .
\qquad (5)
```

Then for $`v\ge2`$ one can take

```math
A\le N(Z+5v^4+1).
\qquad (6)
```

Here are the circuit details. Order the $N$ labelled edge positions once. We need the lexicographically least adjacency string in the orbit with zero before one. For a partial assignment of the first $j$ edge positions test its feasibility with a graph on $`v^2`$ vertices $`(a,z)`$. The intended meaning is that position $a$ is assigned original vertex $z$. Vertices $`(a,z),(b,y)`$ are adjacent just if the first coordinates differ, the second coordinates differ, and the following test passes. When the position $`\{a,b\}`$ is prescribed, require edge bit $`x_{\{z,y\}}`$ equal to that prescription. At unprescribed positions impose no equality. This is the [association graph construction, Pelillo, Theorem 2.1](https://proceedings.neurips.cc/paper_files/paper/1998/file/0f3d014eead934bbdbacb62a01dc4831-Paper.pdf#page=2) with some requirements omitted.

A $v$-clique chooses every first coordinate and every second coordinate exactly once, hence a permutation meeting every prescribed bit. The converse follows by taking the pairs of a feasible permutation. Join $`v^2-2v`$ more universal vertices to this graph. The native threshold at order $V$ is $`v^2-v`$. Even using every new vertex requires $v$ old ones, and all of them may be used with any old clique. This is an exact reduction to the specified native length.

Wire $N$ ordinary blocks in sequence. In block $j$ prescribe the earlier output bits and a zero in position $j$. The block's output bit is the complement of the HC answer for the padded graph. Each earlier prefix is feasible, so a zero is selected precisely when a completion with zero exists. By induction this produces the least string and belongs to the orbit. It depends only on that orbit. The equality tests cost at most five ordinary gates for each of fewer than $`v^4`$ pairs per block. Other edge settings are wires or constants. One further NOT per answer proves (6). These are **ordinary** gates inside the map $c$. They are paid for in (1) via the layer simulation. They are never available free in a positive cut.

For a family of ranks of polynomial capacity $K(v)$ and polynomial price $s(v)$ at every sufficiently large order, the required size $Z$ follows from the family at $V$. Write $`K'=K(V)`$. One can take $`Z\le (2K'-1)s(V)+3K'`$ by OR over the odd cuts, each ANDed with the complement of the next even cut. Since $`\binom V2\lt8N^2`$, this has one polynomial bound in $N$. Equations (1) and (6) give an invariant family with the **original** $K(v)$ and one polynomial price. The converse is immediate by dropping invariance.

Thus at every prescribed polynomial schedule, including $`K(v)=O(N/\log N)`$, the two existence statements are equivalent. There is no new assumption of ordinary polynomial size in the family implication. For a single order or sparse set, (5) is an additional dependency. The proof works wherever (6) or another sufficiently cheap representative map is available. An isolated cheap rank at $v$ by itself is not asserted to give the same polynomial bound at $v$.

## Why the shift and the guard matter

Take three bits $(x,y,z)$ and the group swapping $x,y$. Let $F=z$ and $R=x$, whose score cuts are positive. Use the representative with the first two bits sorted decreasingly at $z=0$ and increasingly at $z=1$. Of $m=64D$ permutations take $m/2+1$ identities and the rest swaps. The count at the even cut differs from its uniform mean by at most one. Yet a fixed level $m/2$ on the representative accepts $(1,0,0)$ and rejects $(1,0,1)$. The inputs are comparable. Canonical evaluation at a fixed threshold can lose monotonicity even with arbitrarily accurate sampling. A varying level alone would still leave the use of a possibly nonpositive representative map to be justified. Formula (4) handles both issues.

## Verification

Run `python3 -B lift.py` in this directory. The [finite controls](lift.py) test 32,410 layer cases with both extreme off-layer behaviours. Removing the raw guard gives 6,636 false positives in this test. They check 10,650 prefix decisions for all labelled graphs at orders two through five against direct orbit minima, four unshifted threshold failures, and all 448 interior score comparisons on 64 four-vertex graphs using a triangle output, a labelled star-degree rank, a biased permutation list and an explicit representative truth table on the slice rails. The prefix test compares the constrained permutation tuples directly. It does not assume availability of large HC circuits.

From the root run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-redesign/Lift.lean)
```

[Lean](Lift.lean) checks (4) from the two count inequalities and exactness on the intended layer, the endpoint arithmetic, existence and parity of the last passing score address under nesting and paired cuts, and uniqueness of the resulting rank. Lean 4.19.0 reports subsets of `propext`, `Classical.choice` and `Quot.sound`. The concentration bound, graph encoding, implementation by gates and resource estimates are hand proofs. The finite argument assumes only the stated circuits and the standard concentration inequality. Independent verification and priority are open.
