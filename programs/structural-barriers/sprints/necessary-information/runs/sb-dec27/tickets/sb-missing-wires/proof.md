# How much does a missed table wire save?

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate proof · [Upper bounds and examples](upper.md)

For $n$-bit addresses $x,i$ and an arbitrary $`h=2^n`$ bit table $V$, compute $`[x=i]V_i`$ on the full domain. For each public seed use a finite acyclic binary branching program. A nonterminal gate tests one wire and branches on its bit. Descriptions are free. Count all gates including terminals in the worst seed. There is no extra state. Each path reads each address wire once and at least $h-s$ table wires, with no repeated reads. The omitted set can depend on the execution. There is no bound on layers or runs. Require exact deterministic outputs or success at least $2/3$ on each input fixed before independent public coins.

For integers $`0\le s\lt h`$ define

```math
u=\lfloor\log_2(s+1)\rfloor,\qquad m=n-u,\qquad
b=\min\{j\in\mathbb N:n\le 2^j\max(1,m)\}.
```

**The two optima differ.** Uniformly in $n,s$, with absolute constants, the minimum total sizes satisfy

```math
N_{\rm ex}=\Theta\big(h(1+m)\big),\qquad
N_{\rm pub}=\Theta\!\left(h\left(1+\frac{m}{1+b}\right)\right).
\qquad (1)
```

Here $`m=\lceil\log_2(h/(s+1))\rceil`$. For a concrete separation, $`n=2^{4t}`$ and $`s=2^{n-t}-1`$ give exact size of order $ht$ and public size of order $h$ as $t$ grows. The [programs](upper.md) prove both upper bounds. If $n=0$ the whole task is to return the only table bit, at constant size.

The rest proves the lower bounds. We modify the [complete-path argument](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/proof.md). Three changes matter. A gate gets a rank with gaps. A prediction may concern an unqueried bit. When few distance scales remain, exactness constrains how many addresses can reach a gate before their target is read.

## Ranks with gaps

Write $L=h+2n$. Choose a seed with average success at least $2/3$ on a uniform common address $x=i$ and an independent fair table. This is possible by averaging. In the exact case retain the given program and all its off-diagonal guarantees. Let $N$ count its reachable vertices.

A path that skips its requested cell is unchanged on flipping that bit. Hence skipped cases have mean success $1/2$. A fraction at least $1/3$ of the diagonal distribution must query the requested cell. In particular $`N\ge h/3`$ by counting distinct table labels. This proves the required order for $`m\lt32`$, so suppose $`m\ge32`$. We may assume $`N\lt nh`$, else we are done.

For a reachable vertex $v$ let $P(v)$ be the **union** of previous wire sets over all histories reaching it, $R(v)$ its subset of table indices and $`r(v)=\lvert P(v)\rvert`$. Every graph path from the start is feasible. A prefix using fresh wires can be realized by prescribing its replies. A first repetition on an extension would violate the path rule on some completion. Thus any prefix and suffix at $v$ can be concatenated. Every suffix avoids all of $P(v)$. Since every address wire must be read, the previously tested address wires are exactly the same in every prefix at $v$.

For an edge from $v$ to $w$, the union at $w$ contains $P(v)$ and also the queried wire, which is outside $P(v)$. The rank therefore increases strictly. A path with at least $L-s$ queries visits at least $L-s+1$ distinct ranks from zero through $L$, including its terminal. At most $s$ ranks are missing on that path. In particular $`L+1\le2N`$ since $`s\lt2^{u+1}\le h/2`$. A gate need have neither a unique depth nor a unique previous table set. See the [two explicit merges](upper.md#adverse-cases).

Fix a table. For each diagonal index $i$ that queries its target, let $`p_i`$ be the rank of that query, called its pivot. Before the pivot and at its gate, $i$ is outside the table union, because a suffix still tests it. After that query $i$ is in the union. At a visited rank $a$ denote the vertex by $`v_i(a)`$. At ranks above $L$ use one auxiliary endpoint with the full table set for all paths. If $`a\le t`$ are available ranks, then

```math
R(v_i(a))\subseteq R(v_i(t)),\qquad
\lvert R(v_i(t))\setminus R(v_i(a))\rvert\le t-a .
\qquad (2)
```

For the auxiliary endpoint use $`h-\lvert R(v_i(a))\rvert\le L-a`$. These are comparisons of sets, with no change to the program.

## How many targets occur near an address query?

Put $`k=\lfloor m/2\rfloor`$ and $`F=2^{n-k}`$. Then $`s/F\lt 2^{1-\lceil m/2\rceil}\le1/32`$ and $`F\ge n^2`$, the latter by $`n\ge32`$ and doubling every two steps. Let $G$ contain all queried targets whose pivot $p$ either satisfies $`p\lt F`$ or has an address query rank in $`[p-F,p)`$. Set $c=0$ in the exact case, and $c=b$ for public coins. We claim that on **each fixed table**

```math
m\lvert G\rvert\le560(1+c)N.
\qquad (3)
```

**Comparisons.** For each $`i\in G`$ with pivot $p$, take the $k$ scales $`d=F,2F,\ldots,h/2`$. At every integer $`p+d\lt t\le p+2d`$ propose weight $1/d$. Use the endpoint at $t$ on the right and the endpoint at $a=t-5d$ on the left if $`p\ge4d`$. If $`p\lt4d`$ use the root on the left. Drop a weight if either rank is unavailable. This costs at most $2s/d$ per scale by injectivity of the two rank lists. The surviving pairs differ on $i$ and, by (2), in at most $6d$ table coordinates. For each fixed $t$ there is at most one proposal per $i$ because the bands are disjoint.

**Exactness at a merge.** Let $v$ be a gate and let $z$ count the distinct bit positions touched in either address before $v$. Among diagonal inputs reaching $v$ before their requested cell is queried, all indices agree on these $z$ positions if the program is exact.

Indeed suppose two such indices $i,j$ differ at a touched position. Use the same suffix values after both prefixes, filling all remaining address wires from $i$. Compare two completions differing only at cell $i$, which is still available since $`i\notin R(v)`$. The first prefix now has address pair $`(i,i)`$, so its answer changes. With the second prefix, one of the two addresses differs from $i$ at the touched position. Its required answer is independent of that cell. A common suffix computation cannot do both. This argument needs exactness on arbitrary address pairs, even though we are counting diagonal runs.

In the exact case charge directly all comparisons with $`z\ge m`$ at a nonroot left endpoint. Each such vertex is shared by at most $`2^{n-m}=2^u`$ of these indices. For a fixed vertex and index, each scale contributes at most $1/d$, since $`t=r(v)+5d`$ is forced. The sum is at most $2/F$ per index. These direct charges total at most $2N$. In the public case use no direct charges.

**Spoiled comparisons.** Write $`Q=2^{6+c}`$. On the remaining comparisons with a nonroot left endpoint discard a weight if the next address query has rank $y$ with $`a\le y\lt a+d/Q`$. Such a next address always exists before $p$ because $`a\le p-3d`$ and $`d\ge F`$. For fixed $p,y$ a discard requires

```math
y+5d-d/Q\lt t\le y+5d,
\qquad (3-1/Q)d\le p-y\lt4d.
```

At most one dyadic scale satisfies this. It costs at most $1/Q$ in weight, by counting integers in the displayed interval with integer right endpoint. In the exact case fewer than $m$ positions have been touched before the left endpoint. Until the next address query no new position is touched. Thus $y$ is among the first $2m$ address queries. In the public case there are $2n$ queries, with $`n\le2^b m`$. Either way these losses sum to at most $m/32$ per pivot.

Including the direct charges, each pivot still contributes at least

```math
k(1-2s/F)-m/32\ge m/4.
\qquad (4)
```

**Counting vertices at each comparison time.** At a fixed table the rank delay $`\delta(v)`$ from a nonroot left endpoint to the next address query is determined by $v$. Until that query all replies are fixed. After discards, $`d/Q\le\delta(v)\le4d`$. There are at most $`9+c`$ dyadic choices, each specifying one $t$. A right endpoint is used only at its own rank except for the common auxiliary endpoint. Allow the root and auxiliary endpoint additionally at all ranks through $T=L+2h$. Since $`T+1\le3(L+1)\le6N`$, the sum over $t$ of available endpoint counts is at most $`(22+c)N`$.

At fixed $t$ choose a heaviest comparison. If its weight is $1/d$, delete all coordinates on which its endpoints differ. The cost in deleted weight is at most $6$ since there are at most $6d$ such coordinates, each charged at most once. The two vertices can now be identified. All remaining comparisons still distinguish their own coordinates and have no more differences than before. Induction gives weight at most six times the number of endpoints. This is the [weighted contraction lemma](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/Contract.lean). Summing over $t$ and adding the direct charges gives $`m\lvert G\rvert/4\le(6(22+c)+2)N`$, proving (3).

## Predicting the other targets

Choose a phase uniformly from zero through $F-1$, independently of the table. Mark all table gates whose **union rank** has that residue modulo $F$. The expected number of marks is at most $N/F$. For a fixed mark $v$ and table, follow table queries until the next address gate or terminal $w$. This exit depends only on the table and $v$.

For each possible exit $w$, set $`D_w=R(w)\setminus R(v)`$. The proposed predictions at $v$ for this exit are as follows.

* Consider each $`i\in D_w`$. Test whether its diagonal path visits $v$ as the first mark in the current maximal run of table queries. If it does, predict the output obtained from $w$ with this address. Otherwise give no prediction.
* This test is fixed by the table outside $`D_w`$. Indeed a history reaching $v$ is preserved when changing any cells outside $R(v)$. This gives invariance in both directions. A suffix from $w$ avoids $R(w)$ and hence $`D_w`$. Unrealizable exit choices can simply give no predictions.

For the actual exit, all predictions reproduce the graph outputs. Along a path the segments from the first mark of a run to its exit are disjoint. The associated set differences are disjoint too, by monotonicity. Thus each index receives at most one prediction. Each requested cell actually queried after or at the first mark within its run belongs to that segment's difference. **Some omitted cells can belong as well.**

Score a correct prediction by $5$, an incorrect one by $-7$, and silence by zero. Condition on the complement of a proposed exit's mask. Its predictions and their locations are now fixed, so the predicted bits are independent and fair. With $Y$ the score for one prediction,

```math
\mathbb E e^{Y/18}
=e^{-1/18}\cosh(1/3)\le1 .
```

Multiplying these bounds and averaging proves the same bound for the total score of that exit. For the selected exit the exponential is bounded by the sum of the exponentials for at most $N$ choices. Jensen gives expected score at most $`18\ln N`$ at this mark. This [menu bound](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/Mask.lean) allows different masks and arbitrary dependence of the selected exit on the table. Summing and averaging over phase gives at most $`18(N/F)\ln N`$.

For the rest of the score separate the following cases.

1. **Skipped and unassigned.** Flipping the requested bit preserves the entire path, including its visited marks and actual exits. All union labels are properties of the graph. Thus being skipped and unassigned is invariant under the flip. In each paired case the two scores sum to $-2$. Their expected contribution is nonpositive. We need no claim that the skipped set is independent of the whole table.
2. **Queried and in $G$.** Charge at most five for each such unassigned index using (3).
3. **Queried and outside $G$.** Fix the table. The $F$ ranks immediately before the pivot contain no address query. At most $s$ are missing, so all but at most $s$ phases select a preceding table gate in that very run. The probability of no assignment is at most $s/F$. Charge at most $`5hs/F`$ in expectation over phase.

The success assumption gives expected total score at least $`h(5\cdot2/3-7\cdot1/3)=h`$. Combining,

```math
h\le\frac{2800(1+c)N}{m}+\frac{5hs}{F}+\frac{18N\ln N}{F}.
\qquad (5)
```

Here $`5s/F\le1/2`$, $`\ln N\le2n`$ and $`nm\le n^2\le F`$. Thus $`mh\le6000(1+c)N`$. Together with the linear bound this proves (1) for the chosen seed and hence for the worst seed. No comparison of the promised outputs on unequal addresses was needed in the public lower bound. Exactness on those inputs allows the direct charge at gates with many touched positions. This reduces the number of scales to be paid for at any remaining left endpoint.
