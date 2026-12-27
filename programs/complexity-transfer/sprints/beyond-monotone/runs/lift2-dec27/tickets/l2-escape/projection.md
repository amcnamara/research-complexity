# A lower bound for arbitrary negations on the two closures

**Candidate hand theorem for the circuit obligation.** Fix maximum degree $`\Delta`$ and edge expansion $`\alpha\gt0`$ as in [the sprint](../../../../SPRINT.md). There are $`c,C\gt0`$ and a threshold depending only on these parameters and the fixed external inputs below. For every sufficiently large simple host of order $v$, every odd public charge and every integer $`k\ge0`$ with $`2^k\le c v/\log_2 v`$, the minimum over **all** separators of $`\uparrow A`$ from $`\downarrow B`$ at two addresses satisfies

```math
C_k\ \ge\ 2^{C v/(2^k\log_2 v)}. \qquad (1)
```

Count physical binary AND and OR and unary NOT gates, including negated inputs and producers, with free wires, depth, fan-out, inputs and constants. No support restriction or particular choice of the negated signals is needed. At $k=1$ the exponent has order at least $`v/\log v`$, or $`P/\log P`$ on the four-regular control with one charge and $P=16v$. This contrasts with polynomial one-NOT cost when [only Bob](alice.md) or [only Alice](bob.md) is closed.

The step tested here is a projection of **arbitrary sparse binary span programs** into promised words using affine local constraints. The sparse hard seed, first-negation argument and expander minor theorem are prior inputs. The claim is conditional on the cited external lower bound and minor theorem. Independent review and priority remain open.

**Concurrent result.** After deriving this argument and drafting the bound I found the [SUPPORT projection](https://github.com/amcnamara/research-complexity/blob/100fb5b6685812f1970da1feb6dd66f2931c09a4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/proof.md). Count (1) once. That argument uses partial generators on cubic graphs. Here each local port describes an affine relation on every source word, so the negative side follows from an inconsistent linear system. This difference lets us control the number of deleted ports by controlling local codimensions. The [archived affine terminal construction](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/near-logarithmic-negations-for-proper-affine-sat-decision.md#a-parity-equation-with-two-independent-ways-to-continue) already implements the same asymmetric Boolean operation by a single parity constraint identifying the parent and first child. Here a separate equality simplifies the occurrence count.

## Why both closures suffice to encode any system of local affine constraints

Regard one address bit on each host edge as a variable. The local relation at $w$ is its set $`Z_w`$ of enabled tuples. On the subdomain where each relation is an affine solution set over $`\mathbb F_2`$ (possibly empty), the promise has **no gap**.

* A common assignment selects a raw Alice word inside $Z$, so $`Z\in\uparrow A`$.
* If there is no common assignment, some sum of the local equations has zero left side and right side one. Indeed the right-side column is outside the image of the coefficient matrix, so a linear functional vanishing on the image and taking one there exists by basis extension. Group the selected equations at each vertex into a single consequence $`s_w\cdot a=r_w`$, using $0=0$ if the group is empty. Since each edge variable occurs only at its two ends, the two coefficients agree, say $`s_e`$. The $`r_w`$ sum to one. Solve the incidence sums of $`p_e`$ equal to $`c_w+r_w`$, possible by leaf elimination on a spanning tree because the sum is even. Bob's two-entry tables $`b_e(j)=p_e+s_e j`$ then satisfy every enabled tuple at every vertex. Thus $`Z\in\downarrow B`$.

No common assignment can lie under Bob by odd charge. The argument for failure uses all local equations, including those introduced for wires. It constructs an ordinary Bob cover existentially. The circuit receives no certificate.

## A projection of sparse binary span programs

Take a list of binary columns $`a_i`$ with input labels $`x_i`$ (labels may repeat), and a nonzero binary target $`\tau`$. The predicate $h$ asks whether the enabled columns span $`\tau`$. Build a system with a flag bit $z$ and coefficient bits $`u_i`$:

```math
\sum_i a_i u_i=z\tau,\qquad
u_i\in\begin{cases}\{0\}&x_i=0,\\[0pt]\{0,1\}&x_i=1.\end{cases}
```

Each coordinate is a parity check. Each unary relation permits zero constantly and permits one on input $`x_i`$. Thus every relation is affine for each input, and each local port is a constant or one original input. Flag zero is always feasible by zero coefficients. Flag one is feasible exactly when $h=1$.

The same interface composes on disjoint systems. To implement $`X\land(Y\lor Z)`$ put flags $x,y,z$ on the three children and flag $p$ on the parent, and impose

```math
x=p,\qquad y+z=p.
```

The all-zero flags work when disabled. When enabled the first child and exactly one of the other two must be enabled. Even if both latter children can accept one, either may still take zero. Pin the root flag to one. This costs five variable occurrences per internal node and one for the pin. For **every** word in the input cube, root feasibility agrees with the composed function.

### From variable occurrences to a simple subcubic graph

Let $M$ count variable occurrences, including the unary tests. Omit unused variables and vacuous zero equations. Split each variable into a tree of equality constraints with one terminal half-edge per occurrence. Split each parity check into a tree of parity constraints with one terminal half-edge per summand, using a shared auxiliary bit on each tree edge. Give one node the original right side and the others zero. Summing gives the original check, and leaf elimination gives an extension whenever it holds. Keep unary tests as single nodes. A tree with $`d\ge1`$ external incidences can use at most $d$ nodes of degree at most three, including the one-node cases $d=1,2,3$. A degree-one equality is free choice of its bit. Join corresponding half-edges. Each variable occurs at most once per check, so this gives a simple graph. There are at most $2M$ vertices and $3M$ edges.

For any minor model of this graph in the host, choose one link for each guest edge. In each branch tree join up to three attachment points to their median by arms meeting only at the median, with zero-length arms for repeated attachments. For fewer points one may use an attachment or any point for an isolated vertex. This gives internally disjoint paths between distinct centers, with no center internal to a path. At centers impose the guest relation. At internal path vertices impose equality of the two path bits. Fix every spare edge at zero at both ends, including edges at unused vertices. Restricting and extending assignments proves equivalence. All relations are still affine on each input. In particular a center for a unary test has constant zero at tuples violating padding, constant one at the allowed zero and the source input bit at the allowed one.

This constructs a **single monotone projection** from the whole source cube to the host ports. Every yes word lands above Alice and every no word below Bob. Plugging it into any separator costs no gates and no NOTs, regardless of sharing. The source word need not itself be a raw image. This is where each of the two closures enters.

## Charging arbitrary shared negations

Use [Kardeş, v1, Lemma 2.1 and Remark 2.2](https://arxiv.org/pdf/2612.00464v1#page=4) with the read-once outer function above. This is the ternary restriction argument of that preprint. Let $`T_0=h`$ be a nonconstant monotone seed and on independent copies put

```math
T_{j+1}=T_j(X)\land(T_j(Y)\lor h(Z)).
```

There are $`2^{j+1}-1`$ seed copies in $`T_j`$. Let $S$ be the minimum monotone gate count of $h$. Every circuit for $`T_j`$ with at most $j$ NOTs costs at least $S$. Induct from $j=0$. A smaller monotone circuit for $`T_{j+1}`$ gives one for $h$ by setting $`X=\mathbf1,Y=\mathbf0`$. Otherwise let $g$ feed the first NOT in topological order. It has a monotone circuit of size below $S$, so $`g(\mathbf1,\mathbf0,Z)`$ disagrees with $h(Z)$ at some word $z$.

* If $g=1$ and $h(z)=0$, fix $`X=\mathbf1,Z=z`$. Monotonicity forces $g=1$ for every $Y$ and the output becomes $`T_j(Y)`$.
* If $g=0$ and $h(z)=1$, fix $`Y=\mathbf0,Z=z`$. Now $g=0$ for every $X$ and the output becomes $`T_j(X)`$.

Replace that NOT at **all** its uses by the appropriate constant. The remaining circuit contradicts induction. This argument uses correctness on the entire projected cube. A lower bound only on the cost of computing a chosen extension would not justify the restriction.

## Parameters and dependency status

Use [McGuire's external Lean release, Walsh.native_exponential](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L159-L180) at the 26 December 2026 revision. It supplies one fixed $`q\gt0`$ and for every $`n=4^a\ge384+q^{16}`$ a total monotone binary span predicate with at most $`nq^{16}`$ input ports and size strictly over $`2^n`$ in its monotone model. The [incidence degree](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L20-L35) is at most sixteen. By the [span definition and circuit conventions](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Circuit.lean#L16-L120) the target is a unit vector and each generator has at most seventeen nonzero entries. Its constants can cost gates. A free-constant monotone circuit for this nonconstant predicate can eliminate all constants by propagation without increasing binary cost. Hence $`S\gt2^n`$ also in the sprint model. This is an external preprint / formal artifact, inspected at statement level, not rebuilt here. It bypasses the need to assume the new sprint's two-address lower bound.

For $`T_k`$ there are $`2^k-1`$ internal nodes. Each leaf uses at most $`18nq^{16}+1`$ occurrences, counting the coefficient tests and flag. Hence

```math
5M\le 5\left((2^{k+1}-1)(18nq^{16}+1)+5(2^k-1)+1\right)
\le 240 q^{16} n 2^k .
```

Use [Chuzhoy and Nimavat, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) as the external existence theorem, with expansion reduced to $`\min(\alpha,1/2)`$. Take $`\gamma\gt0`$ small enough that every simple guest with vertices plus edges at most $`\gamma v/\log_2 v`$ fits as a minor for sufficiently large hosts. Choose the largest power of four $n$ at most

```math
B=\frac{\gamma v}{240q^{16}2^k\log_2 v}.
```

Take $c$ small enough that $`B\ge4(384+q^{16})`$. Then $`n\gt B/4`$, the guest fits and the separator costs more than $`2^n`$, proving (1). This uses existence of a nonuniform projection only. In particular polynomial size requires $`k\ge \log_2 v-2\log_2\log_2 v-O(1)`$, with the additive constant depending on the polynomial. There is no unrestricted lower bound.

**Prior comparisons.** The [previous seed comparison](https://github.com/amcnamara/research-complexity/blob/a54a9a232abf8ac4a30fa9da8289330d89e3d2b1/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/inputs.md), [earlier host routing](https://github.com/amcnamara/research-complexity/blob/a54a9a232abf8ac4a30fa9da8289330d89e3d2b1/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/review.md) and [ternary restrictions](https://github.com/amcnamara/research-complexity/blob/a54a9a232abf8ac4a30fa9da8289330d89e3d2b1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-alternating/review.md#related-evidence) are precedents for the ingredients. Kardeş v1 was submitted 30 November 2026. Chuzhoy and Nimavat v2 is dated 29 January 2019. The projection and its consequence for every separator of these two closures require independent checking. No claim of priority.
