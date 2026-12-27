# Exact span restriction and a four-regular control

These are consequences of [the projection](projection.md). The exact identity assumes only the indicated guest minor in a connected host with odd charge. The reverse-region bound uses the same minor premise as (1). The gate conclusions use the same external lifting and degree results as the projection. The constructed control avoids the external minor theorem. The hosts use two addresses and both closures. Sources use the stated alphabet $q$.

## The image misses the gap

Use the projection unchanged, including **all** even tuples at each ordinary tree vertex. Write $`e_*`$ for one target coordinate and $`e_{e,j}`$ for a coordinate per source data cell. A source input $x$ enables precisely the vectors indexed by its ones. Define

```math
w_{u,a}=[u=z]e_*+\sum_{e\ni u}e_{e,a_e},
\qquad
T(x)=\left[e_*\in\mathop{\mathrm{span}}\nolimits_{\mathbb F_2}
\{w_{u,a}:x_{u,a}=1\}\right].
```

Then **every** separator $F$ of the two host closures, regardless of size or negations, obeys the following identity on the full product of source cubes.

```math
F(\pi(x_1,\ldots,x_r))=\bigvee_{i=1}^r T(x_i).
\qquad (4)
```

If $T(x)=0$, a linear functional vanishing on the enabled vectors and equal to one on $`e_*`$ exists by basis extension. Its other entries are Bob's table bits, so $x$ is below that column. Conversely such a column supplies that functional. With every block negative, the simultaneous column construction in the projection therefore applies.

If a block has $T(x)=1$, select an enabled subset summing to $`e_*`$. Mark its centers and no others. Give all three incident edges of a marked center address one, all edges incident to any other center address zero. Within each data tree pair joined at the roots there are evenly many marked attachment links, because the corresponding data coordinate sums to zero. Within the single charge tree there are oddly many, because the target coordinate sums to one. Prescribe the parity on internal edges at each tree vertex to be its charge plus the sum of its attachment bits. This prescription has even total in every tree. Work from leaves toward any root, using the parent edge to meet each prescription. The root follows by summing. Thus every tree tuple is enabled and all marked centers have their port enabled. This is a legal row of the guest. Lifting it through the host paths proves the other direction of (4).

For example, take the all-zero address row, retain its tuples except at $z$, and replace the tuple $00$ there by the three tuples $01,10,11$. This word contains no source row because its two neighboring vertices force those addresses to zero. The three new vectors sum to the old one, so it still satisfies $T$. Its host image contains a row. A proof using only individual matching tuples would miss this case.

Consequently the zero-overhead restriction for one NOT can return a monotone circuit computing this *total* $T$ on one copy. Its zero word is negative. This is exactly the input condition of [Cruz, draft of 5 December 2026, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2), whose indexed primary text was available after the direct site outage. In particular the promise argument can also be replaced by that theorem. The [span function](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Circuit.lean#L83-L168) is McGuire's. Equality and zero-sum constraints are classical [normal graph realizations, Forney, v2, p. 3](https://arxiv.org/pdf/1306.6264v2#page=3). Here the two types of witnesses land in the prescribed opposite host closures for every input.

## A costly reverse region can occur in an actual circuit

Let $D$ be the host upward-closure DNF and take $g$ to test Hamming weight at least $v+1$ on the $P$ host inputs. It has full support. For instance the monotone recurrence for at least $j$ ones in the first $i$ bits ORs the old test with input $i$ AND the old test for $j-1$. Initialize the threshold-zero tests to one and the remaining empty-prefix tests to zero. This uses at most $2P(v+1)$ gates. Use one NOT with

```math
H=D\land g,\qquad J=D\lor g,\qquad
F=H\lor(J\land\neg g)=D.
```

Here $D,g$ are each computed once. Four more binary gates and one NOT suffice. This is deliberately a large circuit. At every raw row $g=0$, and at every negative of weight greater than $v$ we have $g=1$. Across this whole product both continuations agree on the two endpoints, $H=0$ and $J=1$. The meet has fewer than $v$ ones by disjointness, so $J$ drops there. The join contains a row and has more than $v$ ones, so $H$ rises there. Neither comparison gives a directed disagreement at the original pair.

Any monotone circuit repairing just this product has the same asymptotic lower exponent as (1). Indeed take the projection for $r=1$. Even when the source word is zero it enables at least one tuple at every vertex, and at least two at the binary charge root. Thus every projected negative has weight greater than $v$. A repair accepting all raw rows accepts all projected positives by monotonicity. Composing it with this projection gives a monotone source separator. Also, any binary rectangle DAG returning a directed host port on the product pulls back to the source lower bound. For a raw source row use the specific witnessing host row below its projection, and for a source column use its projected word. A directed port must be a variable because its projection differs in the forward direction. Its fixed source coordinate therefore decodes to a defective vertex. This charges the whole product even with reuse. No extra lower bound on a cheap one-NOT circuit is inferred from this deliberately redundant representation.

## A polynomial same-host comparison for a family of controls

For each sufficiently large $v$ one can choose a simple four-regular expander of that order with **one** charged vertex for which

```math
P=16v,\qquad C_1(G)\ge 2^{\Omega(v)},\qquad
C_0(G)+1\le(C_1(G)+1)^{O(1)}.
\qquad (5)
```

Here graph selection is free. More generally, choose the allowance $k$ first and set $`r=2^k`$. When $v/r$ is sufficiently large the construction gives $`C_k(G)\ge2^{\Omega(v/r)}`$. The chosen host can depend on $k$. This does not prove a linear exponent for every four-regular host.

Take $`t=6\lfloor v/(600rq^3)\rfloor`$ with the same fixed $q$ and use the guest $L$ of (2). Subdivide one edge if needed so its order $n$ agrees in parity with $v$. Then $`n\le14rtq^3+1\le0.14v+1`$. Every vertex $u$ needs $`4-d_u\ge1`$ new edges. The total $m$ of these deficits is even and at most $4n$. Add a simple cubic edge expander on $N=v-n$ vertices, and attach each missing edge to a different vertex in it. There are $N-m$ unused new vertices, even and at least twelve for large $v$. Give them a perfect matching avoiding existing edges. Indeed split them into two equal halves of size $a\ge6$. In the bipartite complement each vertex has at least $a-3\ge a/2$ available neighbors. Smaller nonempty sets have at least that many neighbors, and sets larger than half see the whole opposite side. Hall's condition holds.

The result is simple and four-regular. Suppose the cubic core expands by $`\delta`$. Assign each guest vertex to one of its own distinct core neighbors. If a shore has $b$ crossing edges and contains $j$ core vertices, its size is at most $2j+b$, by counting assignments staying inside or crossing. The complement has size at most $2(N-j)+b$. As $`b\ge\delta\min(j,N-j)`$, the resulting expansion is at least $`\delta/(2+\delta)`$. The guest occurs by construction, possibly with one subdivided edge. Thus (3) applies directly with this larger $`t=\Theta(v/r)`$ and any odd total charge, including one charge in the core. For $r=2$, the row DNF costs $`v2^{2v}-1`$, giving (5).

**Existence of the core.** Here are details to avoid an extra spectral assumption. Use the [earlier cycle and matching count](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/check.md#independent-size-check), now at **every** shore size. Fix a matching of $N/2$ pairs and add a uniformly ordered Hamilton cycle. For $`1\le s\le N/2`$ set $`\delta=1/4096`$ and

```math
A_s=\sum_{j\le\delta s}{N\choose j}2^j
\ \le\ (2\mathrm e N/(\delta s))^{\delta s}.
```

For the bound, weight the sum by powers of $`\delta s/(2N)`$ and use the binomial theorem. The number of size-$s$ shores cutting at most $\delta s$ pairs is at most $`A_s{N/2\choose\lfloor s/2\rfloor}`$. Choose split pairs, their orientations and the full pairs. The binomial factor is at most $`\sqrt{{N\choose s}}`$ by splitting $s$ between equal halves as evenly as possible. For each shore the cycle membership string is uniform at weight $s$. At most $2A_s$ strings have at most $\delta s$ transitions. A union bound for bad shores at size $s$ is therefore at most

```math
\frac{2A_s^2}{\sqrt{{N\choose s}}}
\ \le\ 2\left((2\mathrm e/\delta)^{2\delta}
(s/N)^{1/2-2\delta}\right)^s .
```

For each fixed $s$ this tends to zero. The base in parentheses is uniformly less than $3/4$ for $`s/N\le1/2`$, so the sum tends to zero by a geometric tail bound. The probability of no repeated matching edge is bounded away from zero by the [three-term inclusion-exclusion estimate](https://github.com/amcnamara/research-complexity/blob/b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md#check-of-the-pinned-argument). A simple expanding core exists for every sufficiently large even $N$.
