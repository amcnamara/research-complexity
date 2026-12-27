# Total size forces linear width with a doubled layer budget

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate hand proof · [Exact upper bound](upper.md)

Let $`n\ge2`$, $`h=2^n`$, $L=h+2n$ and $`K=\lceil n/\log_2 n\rceil`$. On every pair of $n$-bit strings $x,i$ and every binary table $V$ indexed by those strings, compute $`[x=i]V_i`$. The input is fixed before the independent public seed. Given the seed, the program is a directed acyclic graph with a single start in layer zero, query gates and Boolean terminals. Each query gate names one wire. Its reply selects a gate in a strictly later layer. Every execution visits $L$ queries and reads every wire exactly once. Count all gates including terminals in the maximum width over layers and seeds. Descriptions, layer numbers and jumps are free. No additional state is available.

**Result.** With layers $`0,\ldots,2L`$ and at most $K$ maximal nonempty runs of table reads on every actual execution, the minimum widths satisfy

```math
W_{\rm pub}=\Theta(n),\qquad W_{\rm ex}=\Theta(n).
```

Here the public guarantee is success at least $2/3$ for each input, and the deterministic guarantee is an exact answer on every input. The upper bound uses a single table run. The lower bound allows any number of runs and only needs average success on a uniform common address $x=i$ and an independent uniform table. The requirement to read every wire still holds on the full input space.

The key estimate is on **total gates**. For $`n\ge32`$, a fixed deterministic graph of $N$ reachable vertices achieving that average success satisfies

```math
nh\le1716N .
\qquad (1)
```

We count actual queries in the proof. The physical layer budget enters only at the end.

## Common read sets

Every reachable vertex $v$ has a well-defined set of previously read wires. Complete any history reaching $v$ by setting its remaining bits to zero. The continuation reads only fresh wires, so it always takes the zero edge. Its wire sequence depends only on $v$ and exhausts exactly the complement of the history. This proves the claim even for histories from different tables. Write $r(v)$ for the number of previous queries, called its rank, and $R(v)$ for the set of table coordinates previously read. A transition increases rank by one, and increases $R$ by at most one element. Always $`N\ge L+1`$.

Fix a table and a diagonal input $i$. Write $`v_i(t)`$ for the vertex after $t$ queries, $`A_i`$ for the $2n$ ranks of the address queries and $`p_i`$ for the rank of the query to $`V_i`$, called its pivot. The first query has rank zero. For comparisons beyond $L$, use one common terminal as $`v_i(t)`$ for $`t\gt L`$. It has all table coordinates in $R$. No output is taken at these extra comparison times. For all $`s\le t`$,

```math
R(v_i(s))\subseteq R(v_i(t)),\quad
\lvert R(v_i(t))\setminus R(v_i(s))\rvert\le t-s,\quad
i\in R(v_i(t))\ \Longleftrightarrow\ p_i\lt t .
\qquad (2)
```

Let $`F=2^{\lfloor n/2\rfloor}`$. Call a pivot early if strictly fewer than $F$ table queries precede it in its own maximal table run. We first bound how many distinct addresses can have early pivots on the same table. Then we bound the prediction score of the other addresses by looking at exits from table runs.

## A weighted count of early pivots

For any set $G$ of addresses with early pivots on this fixed table, we claim

```math
n\lvert G\rvert\le336N.
\qquad (3)
```

**One comparison time.** Suppose several vertices are labeled by sets of coordinates. Give each of some distinct coordinates $i$ a positive weight $`w_i`$ and a pair of vertices whose sets differ on $i$ and on at most $`B/w_i`$ coordinates in total. Then the weight sum is at most $B$ times the number of vertices.

Indeed, choose a heaviest coordinate. Delete all the coordinates on which its endpoints differ. The deleted weight is at most $B$. Identify those endpoints, which now agree on all remaining coordinates. Every remaining pair still distinguishes its coordinate, and the number of differences has only decreased. Induct on the vertex count. This step lets one use the same endpoint at several scales.

**Many comparison times.** For each $`i\in G`$, abbreviate $`p=p_i`$. For every $`d=2^e`$ with $`\lfloor n/2\rfloor\le e\lt n`$, propose one weight $1/d$ at each integer

```math
p+d\lt t\le p+2d .
```

These bands are disjoint for a fixed $i$. Thus at a fixed $t$ a coordinate occurs at most once. Discard a weight if any address query $`a\in A_i`$ satisfies

```math
a+5d-d/16\lt t\le a+5d .
\qquad (4)
```

For a given $a$, intersection of these bands requires $`47d/16\le p-a\lt4d`$. This can hold at just one dyadic scale. At that scale at most $d/16$ weights are lost to $a$. The original weight was at least $n/2$ per pivot. The surviving weight is at least $`n/2-2n/16\ge n/4`$.

For each surviving weight, the right endpoint is $`v_i(t)`$. If $`p\lt4d`$ use the root on the left. In that case $`t\lt6d`$. Otherwise use $`v_i(s)`$ at $s=t-5d$, where $`0\le s\le p-3d`$. In both cases (2) shows that the sets differ on $i$ and in at most $6d$ coordinates. The preceding weighted count therefore applies at each $t$ with $B=6$.

**Endpoint budget.** At a fixed table, every vertex $v$ has a delay $`\delta(v)`$ to the next address query, measured from $v$ in actual queries. Stop at a terminal if no such query remains. Until then the table determines every edge, so this delay depends only on $v$.

For a nonroot left endpoint as above, $`p\ge4d`$ and $`d\ge F`$. Since $p$ is early, some address query lies between $p-F$ and $p-1$. Thus the next address at or after $s$ exists before $p$. Its distance from $s$ is at most $4d$. A delay less than $d/16$ would have discarded this weight by (4). Consequently

```math
d/16\le\delta(v)\le4d,\qquad t=r(v)+5d.
```

There are at most seven such powers of two per vertex, and each fixes $t$. Each vertex also appears as a right endpoint at its own rank. Allow the root and one terminal additionally at every time through $T=L+2h$. The sum of the numbers of available endpoints over these times is at most $`8N+2(T+1)\le14N`$. Applying the weighted count and summing gives $`n\lvert G\rvert/4\le6\cdot14N`$, proving (3). The argument uses no bound on the number of runs.

## The information in the exit from a table run

Choose a residue modulo $F$ containing at most $N/F$ table gates by rank. These are the grid gates, chosen before fixing the table. For each address $i$ whose pivot has a grid gate at or before it in the same run, assign $i$ to the **first** grid gate of that run. All remaining addresses are early, since any $F$ consecutive ranks have a grid rank. Use (3) on this unassigned set, which can depend on $V$.

Fix a grid gate $v$. From $v$, follow the table until the first address gate or terminal $w$. For a given table this exit is independent of which address reached $v$. For each possible exit define its fixed mask

```math
D_w=R(w)\setminus R(v).
```

Only exits reachable from $v$ by table steps need be considered. Use the empty prediction for unused choices. The following menu entry for a proposed $w$ uses only bits of $V$ **outside** $`D_w`$.

* For $`i\in D_w`$, check whether the diagonal path visits $v$ as the first grid gate in its current table run. This is determined by $R(v)$ and the address. Indeed, a history reaching $v$ is preserved by any change outside $R(v)$. The test can fill the other bits arbitrarily. The history also tells whether an earlier grid rank belongs to this run.
* For each qualifying $i$, predict by executing the suffix from $w$ with address $i$. The suffix can only use table bits outside $R(w)$. To see this even for hypothetical exits, take a prefix reaching $w$ and fill its unread wires with the desired suffix values. Freshness and full-domain validity force the same execution from $w$. Predict nothing for the other indices.

No test asks whether the actual table takes $v$ to this proposed $w$. That selection may inspect the whole table. For the **actual** exit, $`D_w`$ consists exactly of the intervening table queries. Thus the selected predictions cover precisely the addresses assigned to $v$, with their original outputs including errors. A different exit may have a different mask and a different set of predictions. The [finite controls](grid.py) vary the mask bits while holding the proposed exit fixed.

**Score.** Give a prediction $5$ for agreement with $`V_i`$, $-7$ for disagreement, and zero for silence. For a fixed exit, condition on all bits outside its mask. The predictions and their locations are fixed. The bits at the predicted locations are still independent and fair. Each nonempty score $Y$ therefore satisfies

```math
\mathbb E\exp(Y/18)
=\tfrac12(e^{5/18}+e^{-7/18})
=e^{-1/18}\cosh(1/3)\le1 ,
```

using $`\cosh u\le e^{u^2/2}`$ by the power series. Multiplication and removal of the conditioning give the same upper bound for the exponential of total score divided by $18$ for this entry. The exponential for the selected entry is bounded by the sum over at most $N$ entries. Jensen's inequality bounds the selected expected score by $`18\ln N`$ per grid gate. No independence across gates is needed.

The average success hypothesis gives expected total score at least $`h(5\cdot2/3-7\cdot1/3)=h`$. The unassigned addresses contribute at most five each. Summing the two bounds yields

```math
h\le 5\cdot336N/n+18(N/F)\ln N.
\qquad (5)
```

If $`N\ge nh`$ we are done. Otherwise $`\ln N\le2n`$. For $`n\ge32`$ we have $`F\ge n^2`$ by checking $32,33$ and increasing $n$ by two. Multiplying (5) by $n$ proves (1).

## Consequences

For public coins the diagonal distribution is independent of the seed. Averaging provides a seed achieving at least $2/3$ on this distribution. All path rules still apply. Since $`N\le(2L+1)W`$ and $`L\le2h`$, (1) gives $`W\ge n/8580`$. Exact computation is a special case. The [deterministic construction](upper.md) gives $`W\le2n+8`$. In particular $`W/(n^2/\log_2 n)\to0`$ in both models. This is a separation from the [checked consecutive-layer order](https://github.com/amcnamara/research-complexity/blob/c78750e20b98cafbc615e085b11dcb850a6199c5/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-intervals/review.md) with the same wire and run rules.

There is a size consequence even without a physical layer bound. Ordinary lookup on one address alone has minimum total size $`\Theta(h\log_2 h)`$ when every path must read every wire. Indeed, prepend $n$ ignored reads of a second address. This retains average diagonal success, the only accuracy used by (1), at an additive cost of $n$ gates. For the upper bound omit all comparisons in the sibling construction. In contrast, allowing unused wires to be skipped permits an exact binary address tree with $h-1$ internal gates, $h$ target gates and two terminals. Thus requiring complete paths costs a logarithmic factor here even with full freedom to reorder. This conclusion concerns branching program size. It gives no lower bound for unrestricted algorithms.
