# Grouping the simultaneous host at a fixed polynomial cap

**ESCAPE · circuit · author deduction.** On the [simultaneous family](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md) at `3b08d31999346ead42f6f26b64432e6cfdf6d510`, the [supervisor's rank construction](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) at `0a2da9124592e0ddc1f568b36a2af4256162a328` gives five saved NOTs on every connected four-regular graph at the cap $`P^8`$. I change the partition of the host. For the cycle completion and fixed constants specified below, at every sufficiently large order, I obtain

```math
\begin{aligned}
K_8(P)&\le\lceil\log_2 P\rceil-6 &&\text{for every request matching},\\[0pt]
K_8(P)&\le\lceil\log_2 P\rceil-11 &&\text{for the ordered matching below}.
\end{aligned}
```

The second estimate states exactly which labeling it uses. Neither bound requires varying the family with the budget or exponent. Both savings are fixed. I give a limit on the explicit recursion in [the return count](returns.md).

## Model, constants and dependencies

Take the packing constants $`\Delta,h,\rho`$ of HOST once, with integer $`\Delta\ge3`$, and the prescribed $`q=2^{32784}`$, $`L=\max(4,\Delta+1)`$ and $`A=(4L+2)q^3`$. Use the cycle construction for the cubic core with **even $`J_0=1000\Delta`$**. This is one admissible constant independent of $v$. Charge the first core vertex and no other vertex. Order the construction labels by the original skeleton vertices, then filler, then core. Within the core use skeleton vertex then cycle position. The guest labels belonging to one skeleton vertex are consecutive, assigning all interiors of a link cell tree to the smaller endpoint. Use fixed local orders to break ties. Take the lexicographically first valid labelled construction using ordered adjacency lists, incidences and labels, before choosing any circuit. The six-gate saving also holds if labels or tree shapes are changed arbitrarily, including when requests are matched with no regard to their order. For a different core constant I give the dependence explicitly below.

There are $v$ vertices, $`2v`$ edges and $`P=16v`$ ports. Each word lists allowed four-bit address tuples at each vertex. Accept every superset of a single global assignment's tuple indicators. Reject every subset of one Bob image, with a common two-entry bit table on each edge and the sum of the addressed bits at a vertex equal to its charge. Exact deterministic answers are required on both closures. Other answers are free. A cap $`P^a`$ counts binary AND, binary OR and unary NOT gates, including input complements and every shared producer, once each. Depth, inputs, wires, constants and fan-out are free. $`K_a(P)`$ is the least number of NOTs at this cap, infinity if impossible.

For the lower comparison I retain [CHECK's three premises](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md). They are the [simultaneous induced packing theorem](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md), McGuire's [fixed-alphabet Index lifting over the rationals](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) with the stated witness, and the [connected rational Tseitin degree bound](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83). For any fixed $`a\gt0`$ their checked implication gives

```math
2^{K_a(P)}\ge\frac{cv}{a\log_2 P+2},\qquad
K_a(P)\ge\log_2 P-\log_2\log_2 P-O_a(1).
```

This follows from $`\log_2(2C_k+1)\ge c(\log_2 v+v/2^k)`$ and applies under arbitrary redesign. The construction below is unconditional given the described graph. It uses no hardness or minor theorem.

## Count edges leaving the groups

Use HOST's $`n=\lfloor v/(10A)\rfloor`$ and let $m$ be the number of edges of the first skeleton. Write $T$ for its number of tuple vertices, $W$ for the total number of tree leaves counted with multiplicity, and $R$ for the number of trees. The guest has $N$ vertices, $M$ edges and $r$ requests before filler. The exact counts are

```math
\begin{aligned}
T&=2m q^3+(Ln-2m)q^2, & R&=q(Ln+m)+n,\\[0pt]
W&=6m q^3+2(Ln-2m)q^2+n(q^2+1),\\[0pt]
N&=T+n+W-2R, & M&=2W-3R, & r&=4N-2M .
\end{aligned}
```

Keep one group per original skeleton vertex, with its socket cycle's tuples, unit tree and anchor, all cycle cell trees, and its assigned link cell interiors. It is connected. A tuple can change one coordinate at a time, keeping at least one cycle coordinate to join the two tuples through its cell tree. The trees join consecutive sockets. An assigned link tree's interior is connected and has leaves at the assigned end. For each link, at each of its $q$ cells just the edges to the $`q^2`$ tuples at the opposite socket can leave. This costs $`m q^3`$ crossing edges in all.

Let $i$ be the number of isolated fillers and $`e\le4`$ the number of independent filler edges. The final core has $`r'=r+4i+6e`$ vertices, and $`v=N+r+5i+8e`$. It has $`\ell=\lfloor r'/(J_0+1)\rfloor`$ cycles of length at most $`J_0+3`$. Group each core cycle with its internal chords. At most $`\Delta\ell/2`$ links join different cycles. For each isolated filler and each endpoint of a filler edge choose any one request and put the vertex with its matched core cycle. Isolates now cost at most three crossings each, and filler edges cost at most five each including the edge itself. Even with unrelated request orders these groups have bounded size because a core vertex serves just one request. All group sizes are bounded by constants depending only on the fixed construction.

Let $D$ count external incidences, twice the number of crossing edges. For any request matching,

```math
D/2\le m q^3+r+3i+5e+\Delta\ell/2.
```

The exact cancellation paying for the guest is

```math
3N-2r-5m q^3
=m(3q^3-6q)+(Ln-2m)(q^2-2q)+n(3q^2-4)\ge e.
```

Here $`2m\le\Delta n`$, $`q\ge2`$ and eventually $`n\ge1`$. Substitution gives

```math
D\le(6/5+\Delta/(J_0+1))v\le1.201v.
\qquad (1)
```

### What the ordered matching adds

Under the consecutive construction labels above the first matching pairs requests in order with consecutive core vertices. With the rest of the construction fixed, any inversion between two requesting vertices could be swapped to decrease the earlier adjacency list. Every bijection is allowed and both core labels exceed the guest and filler labels. Internal order among the requests of a single vertex is immaterial. This argument needs the specified construction labels. It need not hold if taking a canonical relabeling of the final graph instead.

Merge a core cycle into a guest group if **all** its requests come from that group. Each merged cycle attaches to the group and there are only constantly many requests per group. The request interval for each guest group is consecutive. At most $n$ cycles touching that region fail the rule, since each such cycle straddles a distinct boundary between intervals or the end of the guest. Charge at most $`(J_0+3)n`$ crossings there. Each isolated filler now has four consecutive requests, and only a filler straddling a cycle boundary can cost any crossings. Charge at most $`3\ell`$ for these. Retain the bound $`5e`$ for the other fillers. Therefore

```math
D\le 2m q^3+2(J_0+3)n+(6+\Delta)\ell+40\le0.030v
\qquad (2)
```

eventually. Indeed $`2m q^3\le v/40`$, $`2(J_0+3)n\le v/1000`$ using $`q\ge64`$, and $`(6+\Delta)\ell\le3v/1000`$. The remaining $`v/1000`$ absorbs 40. The argument does not use a particular shape for the trivalent trees.

## Separate directly on the boundary

Here is the [supervisor's interval method](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#contract-connected-groups), including the price used in this comparison. Enumerate external address strings admitting coherent internal addresses within each group, by a monotone OR of conjunctions of ports. This costs constant size per group. Call the resulting lists $`Z_j`$. Reject if any is empty by gating the answer with nonemptiness $`N_0`$. This includes empty input rows.

For nonempty lists test whether a single assignment on the crossing edges belongs at each group to $`\mathrm{aff}(Z_j)`$ over the binary field. Every coherent word passes. For a Bob cover write the table at edge $f$ as $`p_f+s_f x_f`$. Summing the local equations in a group cancels each internal contribution twice, hence all listed strings and their affine hull obey the summed equation. Summing over groups would give zero equal to odd total charge. Thus every negative fails, even with idle components or arbitrary tuple deletions. The test can reject a word on which taking affine hulls **before** grouping would accept. For example, pin every address to zero except at a vertex having two internal edges. Permit only the two corresponding unit vectors and their sum there. The three vectors affinely generate zero but no internal assignment works. This word lies in the gap by the same affine cancellation applied at single vertices.

On the lists define rank $`R_0=\sum_j\dim\mathrm{aff}(Z_j)`$, counting empty lists as zero. Each local dimension threshold is a constant-size monotone test for affinely independent points. Prefix thresholds give every sum threshold in $`O(P^2)`$ gates. For every boundary hyperplane $H$ use the positive test $`[Z_j\not\subseteq H]`$. The equations from absent tests define the affine hull. Inserting the $`O(P)`$ enabled equations of length $`O(P)`$ into an echelon basis one pivot at a time costs $`O(P^3)`$ gates, including both signs of each internal wire by De Morgan duality. Only complements of the tests remain to be supplied.

For an interval starting at $u$ of width $w$, intersect $`Z_j`$ with $H$ to supply the corresponding complement by the recursive answer of width $`w-1`$ at the same start. At width zero return $`N_0\land[R_0\ge u]`$. At positive widths AND the same guard with the OR of $`[R_0\ge u+w]`$ and the computation using these substitutions. For true instances within the interval any needed true complement leaves the input unchanged, so its return is one. For false instances any false complement empties a list or drops rank by at least one and preserves falsity. Its return is zero. These two implications suffice by monotonicity in both sets of supplied wires. The only artificial answers imposed in this argument are for the recursive construction.

Select the interval of the **original** rank once, from $`B=\lceil(D+1)/w\rceil`$ consecutive intervals starting at zero. Use a padded binary tree. At one depth OR the conjunctions of each live flag and its split threshold. Invert this one bit and use both signs to form child flags. Exactly one flag is live at each depth. This costs $`O(B)`$ additional gates and $`\lceil\log_2 B\rceil`$ NOTs. Reuse the final flags at every restricted call to select the two thresholds there for the same $u$, in $`O(P^2)`$ including the threshold table. No other NOTs are needed. Each call has $`O(P)`$ children. For fixed $w$ the resulting cost is $`O_w(P^{w+2})`$, including all positive widths and threshold leaves. Constants also depend on the fixed group bound.

## All orders, other caps and rounding

Use $`w=5`$ at $`a=8`$. Even the large group constants in $`O(P^7)`$ fit this cap eventually. In general choose any fixed positive integer $w$ with $`w+2\lt a`$. For $`D\le\beta v`$ any fixed integer saving $s$ with $`2^s\beta\lt16w`$ holds eventually on **all** orders. Indeed $`D+1\le wP/2^s`$ then suffices by rounding up to the next power of two. This gives six for (1) and eleven for (2) at the stated constants. Keeping the same family and changing the cap to $`P^{w+3}`$ allows every fixed saving by choosing $w$ large enough.

Separately, for $`2^{j-1}\lt v\le(3/5)2^j`$ and sufficiently large $j$, each of the two savings at $`P^8`$ increases by one by the same rounding calculation. These subsequences give no further all-orders claim. At any fixed positive exponent the conditional lower comparison above still applies. No conclusion about priority, a growing saving, or unrestricted Boolean complexity follows.
