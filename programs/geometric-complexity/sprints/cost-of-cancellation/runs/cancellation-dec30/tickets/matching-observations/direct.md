# One matching edge for each original price

**BUILD · candidate for `two`.** The [two-port hull](../../../../../cancellation-boundary/EXPERIMENT.md) admits a coordinate projection from the perfect matching polytope of one simple graph. Each input coordinate labels **exactly one** edge and every other edge has weight zero. The projection is bijective on vertices. Thus a single matching support call suffices on every signed real price vector, with no compensating cube, extra comparisons or output adjustment. This is a redesign of the [cube control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/control.md), whose fixed numerator still needs its correction.

## What is being priced

Fix $m$ a positive multiple of four and $N=9m/2$. A configuration consists of $m$ independent bits, a partial matching of $N$ rows, and one of $m$ exit labels chosen at each unpaired row. Labels may repeat. For bit $i$, two disjoint designated rows have special exits to $i$. Write $s_i,t_i$ for their indicators. Label $i$ elsewhere is ordinary. Use the original display of bits, every actual pair, every row-label exit and the products $x_i s_i,x_i t_i$. Write $P$ for its hull. Choose all labels and the graph before receiving any prices. The [generator](triangles.py) uses rows $2i,2i+1$ with zero-based indexing after a fixed permutation.

There are $D=\binom N2+Nm+3m$ input prices. Every coordinate can be one, so changing only its price from zero to one changes the support. Thus $D$ nonzero input connections are also necessary in this direct copy-or-zero model. This counts raw price wires. Row equations can reduce rank when affine combinations and an output shift are allowed.

## A three-triangle replacement

In a triangle record one bit per corner, equal to one when covered by an edge **inside** that triangle. The possible triples have even parity, each with a unique internal matching. The edge between two corners is used exactly when both bits are one. Join two corners of different triangles by an edge as their only external option. This forces their bits equal. A path of length three in place of that edge has the same effect and selects its middle edge exactly when their common bit is one.

For each bit use fresh triangles with corner names

```math
(s,x,a),\qquad (t,x,b),\qquad (a,b,h).
```

Join like names as just described, using the length-three path for $x$ only. Connect the remaining corners $s,t,h$ by separate paths of length two to the first row, second row and one shared outlet for this bit, respectively. Each such path consumes its outside endpoint exactly when its corner bit is one. Label the outside edges for the first two paths by the corresponding special exits. Label the middle edge on the $x$ path by the bit, and the internal edges between $s,x$ and $t,x$ by the two products. Every other edge in this replacement has price zero.

Given $s,t,x$, parity forces

```math
a=s\oplus x,\qquad b=t\oplus x,\qquad h=s\oplus t .
```

All local edges are now determined. Conversely either bit is feasible at each pair of flags. In particular the bit and both products each have a single designated edge even when their coefficients have opposite signs. This bypasses the [earlier private-edge test](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/result.md#can-the-cube-be-dropped). No edge has to identify one private flag pattern to encode the entire bit-dependent score.

## Assembly and ties

Keep the ordinary menu paths and outlet chain of the cube control at `3e493a41da93a353bd049315c7d321267a191113`. Give each actual pair its own edge between rows. Each row also has a private outlet and a menu of $k$ ordinary exit labels between it and the row. To keep the graph simple, extend the two endpoints into paths on $2p-1,2q-1$ vertices including their initial vertices, where $p=\lceil\sqrt{k}\rceil$ and $q=\lceil k/p\rceil$. Put one crossing for each label on a distinct pair of odd positions, counting from one. Two crossings leave an odd gap. Using one initial vertex outside this menu excludes all crossings and forces the other initial vertex outside as well. With one crossing both endpoints are taken by this menu. All remaining paths in either case have unique completions.

Order the $K=N+m$ outlets with row outlets first. Add two private vertices $l_j,r_j$ at each outlet, making a triangle, and link $r_j$ to $l_{j+1}$. Let $u_j$ indicate previous consumption of outlet $j$ and $b_j$ use of the outgoing link, with $b_0=b_K=0$. A unique triangle completion exists just when $u_j+b_{j-1}+b_j$ is odd. Propagating from the left succeeds because the number of unused outlets is even. Indeed the number used is congruent modulo two to the total number of exits, by $h_i=s_i\oplus t_i$, and both $N,K$ are even.

This gives mutually inverse maps between configurations and perfect matchings. The selected labeled edges read the whole displayed vector. All configurations are distinct binary vertices. For the coordinate selector $L$ and graph $G$ this proves

```math
P=L\,\mathrm{PM}(G),\qquad
h_P(w)=h_{\mathrm{PM}(G)}(L^\top w),\qquad
F_P(w)=L F_{\mathrm{PM}(G)}(L^\top w).
```

Here $F$ includes every maximizer. A scalar support call returns the value only. Decoding a supplied matching takes linear time in graph size. The bijection on optimizers says nothing about the cost of listing them or the uniqueness of preimages of mixtures. A common summand on the matching side passes through $L$ by linearity.

**Prefix check.** On the all-matching face in the [host dictionary](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/faces.md) a one-hot row has $s_{j,r-1}s_{j,r}=s_{j,r-1}$ in its prefix notation. Thus at size four the price $-s_{1,1}s_{1,2}$ is $-e_{12}$. Both $13\mid 24$ and $14\mid 23$ win at zero, and $12\mid 34$ loses at $-1$. Ignoring the auxiliary price ties all three. This computation uses the dictionary at `d4db31edbfa303d83a1a78e3e0998a5a488641fb` and follows directly from the one-hot equation. It gives no new host theorem.

The replay embeds this same test into a four-row, two-bit instance of both graph constructions (outside the padding convention). Give each actual pair base price two, each bit price minus one and all remaining prices zero before adding the prefix price. This forces perfect pairing and zero bits, including the cube decorations. The scores on the face shift by four. The same face embeds in the padded family by fixing all remaining rows to disjoint pairs and all bits to zero.

## Physical costs

Set $U=Nm-2m$, $g(k)=2(\lceil\sqrt{k}\rceil+\lceil k/\lceil\sqrt{k}\rceil\rceil-2)$ and $J=2m g(m-1)+(N-2m)g(m)$. Each patch uses nine corners and five path vertices. It adds nine triangle edges, five connector edges and six boundary edges. Including the $N$ rows, $3K$ outlet vertices and the ordinary menu paths gives

```math
V=4N+17m+J,\qquad
E=\binom N2+U+J+20m+4K-1 .
```

The [old full graph with unit wires](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/control.md#cost-of-the-score-map) uses $34m$ more vertices and $38m$ more edges. Its correction takes $m$ maxima, $m-1$ additions and one subtraction. The two graphs have different primitive costs. For supplied circuits with binary gate counts $M_G,M_{\rm old}$ and free fan-out the respective separate implementations cost $M_G$ and $M_{\rm old}+2m$. This does **not** order their optimal gate budgets. The new wiring adds no maximum depth. If desired, merge ordinary labels into one edge per menu after $U-N$ binary maxima and depth at most $\lceil\log_2 m\rceil$. Then use $U=N,J=0$ in the graph formulas, pay for that different call, and expand all attaining labels at selected menus. Folding loses the fixed coordinate projection and vertex bijection.

Printing takes $O(m^2)$ indexed operations and $O(m^2\log m)$ bits. For integer prices of magnitude at most $2^B$, edge magnitudes obey the same bound and matching scores use $B+O(\log m)$ bits. Reading and wiring costs $O(m^2(B+\log m+1))$ bits. Two distinct ways to account for the primitive are as follows.

* For an integer value, [Duan, Pettie and Su, v6, Theorem 4.3 and following parameter choice](https://arxiv.org/pdf/1411.1919v6#page=19) give $O(E\sqrt V\log(VW))$ time for maximum weight perfect matching with positive integer weights at most $W$ in their model. Shift by $2^B+1$, take $W=2^{B+1}+1$ and undo the shift on $V/2$ edges. This gives $O(m^{11/4}(B+\log m+1))$ in full mode. This is an algorithmic time bound in that model. Arithmetic bit costs and physical circuit gates are separate.
* For all real scores, [Kolman, Koreček and Tiwary, v1, 13 December 2026, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/2612.21167v1#page=4) supply the **external preprint** premise V3 for uniform polynomial-size max, plus and minus circuits. The family is uniformly printable, integral, nonempty and admits polynomial-time integer value evaluation. A circuit with $M_G$ such gates has $O((M_G+E)\log(M_G+E))$ bits of indexed wiring and can use $B+M_G+O(1)$ bits per intermediate integer by induction. Polynomial size alone gives no useful shallow depth guarantee. The coordinate projection and the tests above are independent of V3.

## Origin and checks

The triangle is classical. See [Fisher, 1966](https://doi.org/10.1063/1.1704825), [Schraudolph and Kamenetsky, v2, Theorems 12 and 13](https://arxiv.org/pdf/0810.4401v2#page=12) and the repository's [earlier parity triangles](../../../../../../../../branches/planar-joins-on-the-physical-xor-path.md) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`. The local rule is the expanded dual of a plane tetrahedron on $0,x,s,t$ with its outer triangle removed. The cited theorems give unique complementary matching for a triangulation and the converse in the plane. Here the product prices use **internal** triangle edges. Only the local patch uses this picture. The ambient row graph can be nonplanar. [Eppstein and Vazirani, v2, Observation 16 and Lemma 17](https://arxiv.org/pdf/1802.00084v2#page=14) already realize differences of optimized terminal prices. Here both bit choices remain as configurations before any price arrives. The contribution claimed for this ticket is the application and exact resource comparison. Priority is open.

```sh
D=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matching-observations
python3 -B "$D/triangles.py"
(cd lean && ~/.elan/bin/lean "../$D/Triangles.lean")
```

[Python](triangles.py) compares complete projected multisets to independent configuration enumeration in the pinned old generator. There are exactly 172 and 1,996 perfect matchings on the two-bit four- and six-row controls. It checks the prefix test in both presentations at signs minus, zero and plus, and graph counts and wire uniqueness at $m=4,8,32,64$. [Lean 4.19.0](Triangles.lean) proves `triangle`, `patch` and `trade` with no axioms reported by `#print axioms`. They cover the internal triangle matching, the local parity and product table, and equal local edge totals on the two parity classes of $(x,s,t)$. Graph assembly, costs and the other hand arguments await independent review.
