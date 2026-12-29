# Paying for irregular intervals and all terminal assignments

Use the [coarse cover](tradeoff.md) and the [pinned WINDOW argument](https://github.com/amcnamara/research-complexity/blob/eeb35dde75116c6810c5b5b0054146a5b5e6c319/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window/proof.md). **Reviewed input.** See the [independent review](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) of those exact source bytes. Take its split graph of unions at gap seven, its exterior projection invariant and its bin combination theorem for nonempty affine hulls of uniformly bounded dimensions. In particular, with fixed lower target $a$ and input wires $`[a\le t]`$ at the root, the root answer at index $a$ must accept if $F=1,r=a$ and reject if $F=0$ and $`a\le r\le a+7`$. The inner computation is positive. The root equations compare the two incidences of each crossing edge. We price one unpruned implementation of that premise and the outer construction separately. All counts below are physical gates including operations on constants.

## The selector and its offsets

There are $K$ ordered leaves before padding, indexed from zero, with fixed strictly increasing base ranks $`c_l`$ from zero through at most $D-2$. In the ordinary case these are the interval starts. More generally we only need increasing-in-index cut **positions** for each input, monotone split tests, and this guarantee for the selected leaf $l$ on $`r\lt D-1`$,

```math
 c_l\le r\le c_l+7.
```

Put $`Q=2^{\lceil\log_2 K\rceil}`$. Pad to $Q$ by false split tests. With $h$ parents at a depth, compute the OR of parent flags ANDed with their right-child split tests. This costs $2h-1$ binary gates. Negate it once and use $2h$ ANDs for the children. Starting at one, exactly one flag stays active. The sum is $4(Q-1)$ gates including $`\log_2 Q`$ NOTs. Let $J$ count any extra binary gates preparing split tests beyond the global rank table. Here $J=0$ for ordinary starts.

For each $`0\le i\le7`$ take one copy of the inner graph. The lower target is the selected $`c_l+i`$. Give every root index $t$ the prefix OR of real flags with $`c_l+i\le t`$. All prefixes together cost $K-1$ ORs per offset. Empty prefixes are constant zero. With the actual flags fixed these are exactly the wires for one fixed target. If the target exceeds $D$ no answer at that offset is needed.

For each $`(l,i)`$ with $`t=c_l+i\le D-2`$, AND the leaf flag, $`[r\ge t]`$ and the root answer for offset $i$ at index $t$. OR these terms together with $`[r\ge D-1]`$ to obtain $G$. The term count and gate cost are

```math
 L=\sum_{l=0}^{K-1}\min(8,D-1-c_l),\qquad 2L+L=3L .
```

A selected true live word below the high bypass uses $`i=r-c_l`$. For a false live word every unmasked term satisfies $`t\le r\le c_l+7\le t+7`$ and hence fails. This includes offset zero and the last partial window. On the last two ranks the bypass is exact on live words, even if an earlier target has gone out of range. There is no additional leaf. A dead word is killed by the live test at both outputs. The two selected release bits cost $2(2K-1)$ total using the real flags only. The outputs and their AND cost five more gates.

## Exact inner ledger

Let $n$ be the group count and $`d_j\ge1`$ their boundary dimensions, positive by connectivity at large orders. For a set $U$ of groups write $`D_U=\sum_{j\in U}d_j`$ and $`M_U=D_U+1`$. Put $`h_j=2(2^{d_j}-1)`$ and $`h_U=\sum_{j\in U}h_j`$. The symbol $`I_j`$ counts nonemptiness and unary dimension tests on one list. With $`A_{ju}`$ the number of affinely independent subsets of size $u+1$ in the full local space, it is

```math
 I_j=2^{d_j}-1+\sum_{u=1}^{d_j}((u+1)A_{ju}-1).
```

Use the [list builder](https://github.com/amcnamara/research-complexity/blob/95e67e5ee017522b5050f4a5e3c2be0f5a16888e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/gates.md#local-lists-ranks-and-signed-consistency) $`X=\sum_j2^{d_j}(s_j2^{t_j}-1)`$ for $`s_j`$ vertices and $`t_j`$ internal edges per group. Count any sum of $q$ unary bits with the full $q$ by $q$ prefix threshold table, two gates per cell. The shared local price is

```math
 C_0=X+n-1+2D^2+
 \sum_j\big((1+h_j)I_j+h_j(2^{d_j-1}-1)+2^{d_j}(2^{d_j}-2)\big).
```

The $n-1$ gates combine nonemptiness tests. Build each hyperplane's outside bit by OR on the raw list. A point is in the affine hull exactly when every hyperplane missing it has a listed point outside, by affine separation. AND those $`2^{d_j}-1`$ bits per point. The copies of $`I_j`$ cover the original list and each intersection of its **hull** with a hyperplane. Those intersections wire the other point flags to zero.

Use the pinned split schedule starting with seven bins. At each split of an active union $U$ there are eight children $`V=U\setminus Y`$, one per omitted bin $Y$. Call this an edge $`(U,Y,V)`$. All edges are used for upward answers. Select just one incoming edge per nonroot union for downward projection. The terminals are all seven-group unions. Use the following prices.

* **Every edge, once across offsets.** Spend $`2D_Y^2`$ on bin thresholds. On a selected edge also spend $`h_Y(2D_Y^2+D_Y+1)`$ to prepare the missing signs for all guessed bin ranks. For each hyperplane count the unaffected dimensions plus the intersection dimension and AND each threshold, including zero, with intersection nonemptiness. At the actual bin rank this tests containment exactly.
* **Each selected edge per offset.** Put $`M=M_U`$ and $`q=D_Y+1`$. For each child index $t$ form $q$ guards by ANDing the parent exterior threshold at $t+j$ with $`[r(Y)\ge j]`$, for $`0\le j\lt q`$. OR the guards for the new exterior threshold. On the matched exterior equality only the actual rank passes. Select the parent matrix's $`2M^2`$ rails and $`h_Y`$ missing signs by these same guards. Replace inactive local equations with zero via the selected signs and their positive partners. The elimination cost below gives a total

```math
 M_V\big((1+2M^2+h_Y)(2q-1)+(M+h_Y)M(4+16M)\big).
```

There are $M$ incoming augmented rows and $`h_Y`$ appended rows, each with $M$ coordinates. Eliminate bin positions first. At each pivot, use the [two-sign insertion rule](https://github.com/amcnamara/research-complexity/blob/95e67e5ee017522b5050f4a5e3c2be0f5a16888e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-merge/gates.md#local-lists-ranks-and-signed-consistency) costing four gates for store and reduce signals plus six to multiplex and ten to reduce per coordinate. Here scan the augmented position too, retaining a possible contradiction. Delete the eliminated pivot slots and columns. This leaves exactly $`M_V`$ slots including any zero rows. All complementary wires are computed by dual gates or already paired constants.

* **Each internal union per offset.** For each index $t$ and each child form $`D_Y+1`$ conjunctions of $`[r(Y)\ge j]`$ with the child's answer at $t-j$, using zero for an invalid index. Use $`D_Y`$ suffix ORs to encode one plus the maximum passing guess in unary, zero if none pass. Count the resulting $`D_U+8`$ bits and read threshold $t+8$. This costs

```math
 M_U\big(2D_U+8+2(D_U+8)^2\big).
```

* **Each terminal.** Put $`M=M_U`$ and $`H=2^{D_U}`$. Spend $6H$ once across offsets on conjunctions of seven local point flags. For each offset and each of the $M$ indices, test the projected rows on **every** assignment. Per row start with the right side at assignment zero. For each nonzero mask XOR the coefficient at its highest bit with the previously computed value at the mask without that bit. Dual XOR costs six binary gates. Use its zero rail for satisfaction. At each mask AND the shared membership with the $M$ satisfactions, then OR over masks. This costs per offset

```math
 M\big(6M(H-1)+MH+H-1\big).
```

Let $S$ sum $`C_0`$, all shared edge costs and all shared terminal memberships. Let $W$ sum the three per-offset charges over the selected edges, internal unions and terminals respectively. Exactly the following slack remains for this layout, with no pruning,

```math
 P^8-\big[S+8W+4(Q-1)+J+8(K-1)+3L+2(2K-1)+5\big].
```

There are $`\binom n7`$ terminals, each bounded in size by a fixed constant. At $p$ bins there are $`\binom{p-1}6`$ splits, each of dimension $`O(n/p)`$ by balanced largest-bin splitting. All work at a split costs $`O((n/p)^4)`$. Thus the split sum is bounded by a constant times $`n^4\sum_{p=7}^{n-1}p^2=O(n^7)`$. Prefixes, release logic, selection and aggregation add $O(P)$ for the stated cases. Slack is eventually positive at the literal cap, uniformly over allowed choices of joins.

## Replay

Run `python3 -B window.py` here. [The script](window.py) implements these gates including dual-rail elimination. It starts at local list inputs ($X=0$). Eight one-dimensional groups used 8 terminals, 10 unmasked candidate positions before flag evaluation and 11,510,780 gates including one NOT. All 65,536 list inputs agreed with direct feasibility. A moving first join on one two-dimensional and eight one-dimensional groups used 36 terminals, 14 candidate positions and 106,371,066 gates including one NOT. The deterministic sample of 256 list inputs passed. The additional split test in this case costs $J=2$. These are controls on the implementation. The asymptotic calculation uses the reviewed general group result. The review used a four-gate dual update of the stored bit when the old pivot is empty. This layout pays the full six-gate multiplexer instead.
