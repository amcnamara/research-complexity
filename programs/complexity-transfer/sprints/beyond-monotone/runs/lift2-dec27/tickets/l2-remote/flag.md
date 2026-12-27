# Forcing the same distant vertices in every odd component

**REVERSE · reuse · unconditional projection.** One path suffices for the whole input, even when which vertices are active can change. The path carries a bit $t$. At $t=1$ the source problem is exposed. At $t=0$ a single address choice works for every possible source word. Forcing $t=1$ at the far end lets a change of address move the only unsatisfied vertex anywhere on the path. In particular the argument constrains **all** witnesses, including witnesses using edges outside the path and the source.

## Model and witnesses

In each connected simple graph fix public bits $`c_u`$ of odd total. There are $`2^{\deg u}`$ input ports at $u$, one per incident binary address tuple. Write $U$ for the upward closure of all indicators of a global edge address and $V$ for the downward closure of all columns. A column chooses arbitrary two-entry bit tables on edges and enables the tuples at which the sum of addressed entries equals $`c_u`$ modulo two. Use independent inputs, zero error and arbitrary answers off the promise.

Write each table as $`p_e+s_e j`$ at address $j$ over the binary field. The [mask description](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#when-does-a-word-have-a-bob-cover) says exactly that a word is in $V$ if there are edge slopes $`s_e`$ and vertex right sides $`r_u`$ satisfying

```math
\sum_u r_u=1,\qquad
\sum_{e\ni u}s_e j_e=r_u
\quad\text{for every enabled tuple at }u. \qquad (1)
```

Indeed $`r_u=c_u+\sum_{e\ni u}p_e`$. Conversely $r+c$ has even sum, so choose offsets on a spanning tree from leaves towards the root, using zero elsewhere. The charge is never changed. A witness means a choice in (1). A component of the spanning subgraph of edges with $`s_e=1`$ is odd when its right sides sum to one. Include isolated vertices.

The target is the [specified four-regular graph](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md) $G$ with $P=16v$ bits, first core vertex alone charged one. Let $`\ell=\log_2 P`$ and $`R=\lceil(\log_2\ell)^2\rceil`$. Use [the preceding residual sets](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/combine.md). In particular $`Y_*`$ consists of the negative words for which **no** odd component of **any** witness lies in any closed host ball of radius $R$. For $`X_*`$ remove from $U$ the words containing any row whose crossing addresses match one of the prescribed patterns on its associated partition into parts of size $`O(\ell)`$. The list can be empty or have $`P^{o(1)}`$ entries. We make no replacement of these residual sets by their closures.

## A sufficient layout

Let $H$ be a connected source subgraph with its own ports on its edges, with $`p=\sum_{u\in H}2^{\deg_H u}`$ bits. Assume each of its vertices has one distinct attachment edge to an exterior tree. The tree has a root $b$ and is disjoint from a simple path $`z_0,\ldots,z_d`$ outside $H$ with one further edge $`z_d b`$. The path and tree use no source vertices. Require

```math
\mathop{\mathrm{dist}}\nolimits_G(z_0,z_d)\gt2R . \qquad (2)
```

All distance comparisons use the **whole** graph, including edges unused in the layout. Additional edges anywhere are allowed. The layout uses the path, the joining edge, the tree and every attachment to carry the same flag. Call their union the flag tree, viewing the source vertices as leaves and $`z_0`$ as its root. We may prune any tree branches leading to no attachment.

Use logical addresses for the description. They can differ from physical addresses by any one fixed public bit per edge outside $H$. Swapping logical zero and one permutes the tuple indices at both endpoints and swaps the two table entries. It preserves (1), slopes and component parities. Indeed right sides change by incidence sums of the switched slopes, which cancel within each component.

## The map on all words

Set every unused edge address to logical zero at both endpoints. In the following recipe enable exactly the listed tuples, keeping all unused positions zero.

* At $`z_0`$ require its outgoing flag to be one. At the other internal vertices of the flag tree allow either common value of their flag incidences.
* At each source vertex allow the all-zero tuple with flag zero. With flag one copy the source word at its corresponding tuple of source-edge addresses.
* Elsewhere require just the fixed zero tuple.

This defines $`\Phi(x)`$ for **every** source word $x$. Each source bit goes to exactly one distinct port. Every other port is constant zero or one. Decoding $`\pi`$ reads the copied ports, so $`\pi\Phi`$ is the identity and $`|\Phi(x)|=|x|+|\Phi(0)|`$. This is one injection into a face, at zero gate cost in either direction. All words in the face have nonempty stars, including images of source words with empty stars.

**Positive equivalence.** Any global source address supported by $x$ extends using flag one. Conversely any global row below $`\Phi(x)`$ must have flag one everywhere by equality starting at $`z_0`$. Restricting it yields a global row below $x$. Thus

```math
\Phi(x)\in U_G\ \Longleftrightarrow\ x\in U_H . \qquad (3)
```

**Negative equivalence.** Given a source witness $(s,r)$, use the same internal slopes, put slope $`r_u`$ on the attachment to $u$, and zero on unused edges. On the flag tree label each edge by the sum of the attachment demands below it. Every internal vertex other than $`z_0`$ has incident sum zero. The path and joining edge have slope one since $`\sum r_u=1`$. Put logical right side one just at $`z_0`$. At a source vertex the equation is now homogeneous,

```math
\sum_{e\ni u,\ e\in E(H)}s_e j_e + r_u t=0.
```

It holds for the flag-zero tuple and for every copied enabled tuple. All other equations hold by the tree labels and the forced flag at $`z_0`$. Equation (1) gives a real column with the fixed physical charge, including after the public address swaps.

Conversely take **any** witness of the image. Evaluate its left sides on the single address $a$ with flag one everywhere, all source addresses zero and all other addresses fixed as prescribed. Add these evaluations to its right sides. Their total is unchanged. The new right sides vanish outside $H$, since $a$ is enabled there. At each source vertex every flag-one tuple differs from $a$ only on the source edges. Thus the internal slopes with these new right sides satisfy (1) on $x$. We have proved

```math
\Phi(x)\in V_G\ \Longleftrightarrow\ x\in V_H . \qquad (4)
```

This proof permits other witnesses with arbitrary available unused-edge slopes. It neither fixes a canonical column nor assumes that a row exists whenever the negative test fails.

## All witnesses have the same compulsory path

For each path vertex $`z_i`$, set the edges $`z_jz_{j+1}`$ with $`j\lt i`$ to logical one and all remaining flags, including all attachments, to zero. Use zero source addresses. Denote this global assignment by $`a_i`$. Every vertex except $`z_i`$ sees an enabled tuple, independently of $x$. For $i=0$ the only failure is the forced one at the start. For $i=d$ it is the transition to zero on the joining edge.

Take any witness of $`\Phi(x)`$. If an odd component omitted $`z_i`$, then (1) evaluated on $`a_i`$ would hold throughout that component. Summing cancels every edge with nonzero slope, contradicting oddness. Thus **every odd component of every witness contains the entire fixed path**. In particular there is exactly one odd component and (2) rules out every ball of radius $R$. Moreover the only failed equation on $`a_i`$ must be at $`z_i`$ by odd total. Since consecutive switch assignments differ only on their joining edge, every path edge must have slope one in every witness. [Forced.lean](Forced.lean) verifies the cancellation, the vertex conclusion for arbitrary sets of switches, and this edge test.

Each unused edge can have its slope toggled independently, adding its fixed physical address to the right sides at its two endpoints. This preserves (1). Each interior path vertex has two unused incidences in the four-regular target. There are exponentially many witnesses in the path length, and the alternative choices cannot shorten the compulsory path. The [optional one-NOT uniqueness test](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#the-producer-of-the-single-negation) also misses these negatives. At a path interior at least two different nonidle local labels occur in actual witnesses by toggling an unused edge. Each such label survives every round of incidence support pruning, since its own global witness supplies all neighbors. All stars are nonempty and uniqueness fails. In fact each covering column has at least eight tuples per nonempty star, so there are at least six deletions per path interior from **every** covering column.

## Removing the tested positives

All edges within the target's cubic core have fixed physical addresses on **every** supported row of the face, provided $H$ is exterior to that core. Flag one is forced on the flag tree, and all unused positions are fixed. By choosing the public swaps we can prescribe those core addresses arbitrarily, consistently at both endpoints.

Write $r$ for the core order and $`\delta\gt0`$ for its edge expansion. With $`r=\Theta(v)`$, each prescribed part meets the core in at most $r/2$ vertices for all large orders. Summing the expansion inequalities over the partition gives at least $`\delta r/2`$ crossing core edges. A uniform core address string matches any one required crossing pattern with probability at most $`2^{-\delta r/2}`$. The union bound gives a string avoiding them all even for a list of size at most $`2^{\delta r/4}`$. Fix such a string before choosing any source input or budget. There is no computational randomness. This proves the inclusion $`\Phi(U_H)\subseteq X_*`$, as well as $`\Phi(V_H)\subseteq Y_*`$. The latter persists for the optional enlargement of the excluded negatives by the uniqueness test. In particular the **same** map works against all positives and against the residual positives.
