# A rank cost for the actual faces of the added summand

The [affine sections](fibers.md) let us charge tied directions to an arbitrary **single pair** of lifts. These directions are in the output space. No matching form, label decoder, affine recourse or common choice of a vertex optimizer is assumed for either lift.

Let $P$ be the mixed three-port hull on $m$ bits, in the reduced coordinates of the [experiment](../../../../EXPERIMENT.md). Write $`r_+`$ for the number of inequalities in any lift of $R=P+Q$, with $Q$ any nonempty polytope. Equations are free. Write $L(C)=\mathrm{span}(C-C)$, let $`F_C(u)`$ denote the maximizing face and let $\mathrm{xc}$ count ordinary inequalities. Both lifts can be arbitrary real polyhedra with bounded nonempty projected sets. The pair precedes all exposing directions. All equalities are exact.

**Candidate bound.** For every simple cubic $G$ on the $m$ labels put $h=3m/2$. There are $h$ simultaneous section tests $`u_i`$ on the same displayed dictionary, with $`V_i=L(F_P(u_i))`$ linearly independent as subspaces. Let $W$ be their direct sum. Then

```math
\begin{aligned}
\dim(L(Q)\cap W)
&\ge \sum_{i=1}^h \dim\big(L(F_Q(u_i))\cap V_i\big)\\[0pt]
&\ge h\left(\log_2\mathrm{xc}(\mathrm{STAB}(G))-\log_2(r_++1)\right).
\end{aligned}
```

The same lower bound holds for the rank of the projection of $L(Q)$ on the center-to-port matching coordinates alone. Even the spaces in the sum project injectively and independently there. With blocks of labels the bound forces rank $`\Omega(m^2/\log m)`$ whenever $`r_+`$ is polynomial. With [S1](../../../../../../SECOND-LOOK.md) it forces $`\Omega(m^2)`$. The first scale occurs already on a matching control. The last section gives a polynomial common summand which passes **all** the unstretched cubic tests at full rank. In particular, this estimates necessary variation and cannot itself give a superpolynomial lower bound on a general pair.

## From one tied face to a pinning cost

Take any face $`S=F_P(u)`$ of dimension $d$ whose vertices have a separating affine binary dictionary, meaning its linear part is injective on $L(S)$ and its values on vertices are binary. Take

```math
 A=L(S)\cap L(F_Q(u)),\quad t=\dim A,\quad D=\dim R .
```

Choose $t$ coordinates whose linear parts restrict to a basis of the dual of $A$. Indeed they span by injectivity. For every occurring pattern of these bits the corresponding subface $S'$ is exposed **within** $S$ by maximizing the signed sum of the chosen coordinates, with signs prescribed by the pattern. Coordinate ranges are contained in $[0,1]$. This also shows that all vertices of $S$ are covered by at most $`2^t`$ such faces. The chosen functionals are independent on $L(S)$, so $\dim S'\le d-t$ and $`L(S')\cap L(F_Q(u))=0`$.

The same second direction applied inside $`F_R(u)=S+F_Q(u)`$ gives $S'+Q'$ for a face $Q'$ of $`F_Q(u)`$. Take a linear functional on $L(Q')$ exposing a vertex of $Q'$ and extend it to vanish on $L(S')$. This is possible because the spaces have zero intersection. Its maximizing face inside $S'+Q'$ is a translate of $S'$. Faces of faces are faces. This argument allows ties on $Q$ at both of the original directions and uses no small perturbation premise.

A face of $R$ of dimension $d'$ has an ordinary lift with at most $`r_+-D+d'`$ inequalities. In the supplied lift take the preimage face. Its directions project into those of the output face while the whole direction space projects onto $L(R)$. Its codimension in the lift's affine hull is therefore at least $D-d'$. At a relative interior point the tight inequalities cut out that face within the lift, so at least that many independent tight rows can become equations. This works for an unbounded lift as well.

Consequently

```math
 \mathrm{xc}(S)\le 2^t\big(r_+-D+d-t+1\big)
 \le 2^t(r_++1). \qquad (1)
```

For the first inequality use the convex-hull union bound of Balas, recalled by [Conforti, Di Summa and Faenza, v1, Theorem 1](https://arxiv.org/pdf/1711.00891v1#page=1). For clarity, homogenize each nonempty face lift with its own nonnegative weight and require the weights to sum to one. Positive weights give convex combinations after rescaling. A zero weight gives only recession directions whose projected component vanishes by boundedness. This costs at most one extra inequality per piece. This use of a potentially exponential union proves a lower bound. It supplies no cheap description of an unrestricted family.

There is a second, purely additive consequence. Expose $S$ and then keep all of $S$ while maximizing a generic functional annihilating $L(S)$ on $`F_Q(u)`$. In its quotient by $L(S)$ the latter has a vertex optimizer unique in the quotient. Thus the remaining $Q$ face has dimension at most $t$ and the remaining $R$ face has dimension $d$. They still form a pair for $S$. If $`r_-`$ is the inequality count for $Q$, the sum of the two lift sizes drops by at least

```math
 (D-d)+(\dim Q-t).
```

This is an inequality-count statement. Normal choices here can depend on the candidate lifts. No uniform algorithm for computing their optima or the surviving lifts is asserted.

## How to obtain independent copies without changing a port

Orient the edges of $G$ so each vertex is the first end of at least one edge. In each component orient a cycle cyclically and a forest leading into it toward the cycle, then orient the remaining edges arbitrarily. A cycle exists since the minimum degree is three. Choose one incidence-to-port bijection once. Number edges and centers from zero. For shift $i$ send edge $e$ to center $(e+i)\bmod h$. Expose the [section](fibers.md) where the first end's exit equals its bit. The normal consists of the forbidden choices, forced-product slacks and first-end equalities. Its integer coefficients are bounded by a constant, using $`O(m^2)`$ dense bits plus $O(m\log m)$ bits for the labeling. Supplying all shifts separately takes $`O(m^3)`$ bits or one rule and the labeling. They use the same triangulation and every nonselected port remains a specified row.

For edge $e=(u,v)$ with ports $p,q$ and center $c$, the two exit indicators and two matching indicators on the section are

```math
 (y_{pu},y_{qv},M_{cp},M_{cq})=(x_u,1-x_u,1-x_u,x_u).
```

Each of the three designated products at a label equals its bit. Every other exit or pair outside the permissions vanishes. Hence the direction for changing a single bit $`x_u`$ is its singleton section point minus the empty point. It can be detected by $`M_{cq}`$ on any one outgoing edge. Neither a different bit nor a different shift uses that coordinate variably, since each port belongs to one edge and the centers for that edge are distinct. These detectors supply a left inverse on each $`V_i`$ that kills every other $`V_j`$. In particular the $hm$ directions are independent. This holds on actual sections with one class per stable vector, irrespective of completion multiplicities on the original cubic faces.

Apply (1) to each $`S_i`$ with the $m$ bits as separating dictionary. The intersections $`A_i`$ are independent inside $L(Q)\cap W$, and their images retain that property on matching coordinates. This proves the bound. It also works if only $s$ labels in a block have all three ports, $s$ a multiple of four. Use any $3s/2$ consecutive centers in the cyclic order of **all** $h$ centers, shifting through every residue modulo $h$. Fix all inactive bits to zero and each unused row to a fixed exit. A designated product on an unused row with inactive bit vanishes. The affine sections and detectors still work. Use disjoint label blocks in separate directions with the same centers. Their detectors use disjoint ports, so the sums add even across blocks. Each test remains on one fixed hull. This version applies with only the listed third products visible.

## Quantitative instances

Here are the external inputs and the graph size conversion. Only ordinary exact linear extension complexity enters.

* **Established input C1.** [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) give $`\mathrm{xc}(C_k)\ge(3/2)^k`$ in the symmetric matrix convention, equivalent by diagonal and upper triangle selection. A bounded-degree stable-set face suffices. For each pair of labels make a clique of its four local bit patterns. At each label put its incident pairs in a path and join inconsistent states of consecutive pairs. Degree is at most $3+4\cdot2=11$. The face selecting one state per clique is nonempty and all occurrences of each bit agree there. Project to each bit using the two states with that bit set in any one incident pair and to each product using the double-one state. This gives exactly $`C_k`$ with $`4\binom k2`$ graph vertices. The claim uses $k\ge2$.
* **Conditional input S1.** [Pelleriti and Pokutta, v1, 21 December 2026, Theorem B.3(i), p. 38](https://arxiv.org/pdf/2612.35578v1#page=38) assert bounded-degree graphs on every sufficiently large $N$ with $`\mathrm{xc}(\mathrm{STAB})\ge\exp(cN)`$ for a fixed $`c\gt 0`$. The project treats this as an external preprint. No verification of its formalization or running time is used here.

For either input on $N$ vertices of maximum degree $\Delta$, replace vertex $v$ by a cycle of length $`2a_v`$ with $`a_v=\max(2,\deg v)`$. Use distinct even positions for its incident edges and join the corresponding positions between cycles. Bring each remaining degree-two site up to degree three by joining it to the new subdivision vertex in a fresh $`K_4`$ with one edge subdivided. Set all attachment vertices, meaning every vertex of every new copy, to zero on the desired face. Require equality of the alternating-set bound on every cycle, namely $`a_v`$ selected sites. Summing these valid constraints exposes a face. Each even cycle then has exactly its two alternate options by tightness on all consecutive pairs. Choosing even positions means selecting $v$. This realizes the input stable-set hull by projection. The order is even and at most $12\max(2,\Delta)N$. Arbitrarily larger even orders with difference at least four are obtained with disjoint copies of $`K_4`$ and $`K_{3,3}`$ fixed to zero. This is a face comparison only.

Assume $`r_+\le m^a`$ for any fixed $a$ and sufficiently large $m$.

1. For C1 choose $k$ a sufficiently large constant times $\log m$ depending on $a$. Each block of $`s=\Theta(k^2)`$ labels, rounded up to a multiple of four with padding, forces $`\Omega(k)`$ dimensions **per shift** by (1). There are $`\lfloor m/s\rfloor`$ disjoint blocks and $h$ shifts, proving $`\Omega(m^2/\log m)`$. All blocks use the same ambient $P$ and $Q$.
2. For S1 take $N=\lfloor m/(24\max(2,\Delta))\rfloor$. Pad to $m$. Every shift now forces $`\Omega(m)`$ dimensions, proving the conditional quadratic bound. With $s$ active third labels one can instead use one block of size $s$ rounded down to a multiple of four. For $s/\log m$ sufficiently large depending on the polynomial and S1 constants the bound is $`\Omega(ms)`$.

These are constraints on $Q$ even if its own description has unlimited size. They do not rule out two polynomial descriptions. Large dimension is compatible with polynomial cost.

## A matching control with the same observed coordinates

The preprint-free scale also arises on the mixed **two-port** hull. Use only row matchings, setting all bits to zero. Pick an even $\ell$ proportional to $\log m$ with a sufficiently large constant. Reserve disjoint blocks of $`\ell+\binom\ell2`$ port rows each, using all full blocks that fit. The first $\ell$ are endpoints. Each unordered pair $a,b$ of these gets a private port row $`q_{ab}`$ from the rest of its block. For each block and each cyclic shift of the $h$ centers, test that block alone. Give the pairs distinct centers $`c_{ab}`$ by shifted consecutive order. Allow only the three-edge paths

```math
 a,\quad c_{ab},\quad q_{ab},\quad b .
```

Forbid exits on these rows and fix every remaining row to a single exit. This is a face by the nonnegativity of the forbidden coordinates. A path either uses both outer edges or its middle edge. Thus every perfect matching on $\ell$ endpoints yields one class and the entire section is affine in its edge indicators. The middle edges on private port rows give the complements of those indicators. They are disjoint detectors for all blocks and shifts. This time (1) uses the binary matching indicators. By [Rothvoß, Theorem 1](https://arxiv.org/pdf/1311.2369#page=3) ordinary extension complexity on even $\ell$ is $`2^{\Omega(\ell)}`$. The product of $`\Omega(m/\ell^2)`$ blocks, $h$ shifts and $`\Omega(\ell)`$ forced dimensions gives $`\Omega(m^2/\log m)`$ on the **same** center-to-port coordinates. The test survives unchanged at three ports and within the matching-only restriction of the mixed configurations. It uses no compilation result.

## What a cheap added summand can imitate

For any common $T$, the exposed faces of $Q+T$ and $R+T$ add $`F_T(u)`$ to their respective old faces. Their support difference and hence all target values and target faces are unchanged. Ties among auxiliary optimizers can change.

For the original cubic sections, list all possible singleton directions before seeing any cubic graph. Each has the bit and its three designated products with coefficient one. For each of its at most three outgoing ports, choose the opposite port and a center. Include $+1,-1$ on the own and opposite exits and $-1,+1$ on the two matching coordinates as in the displayed table. Allow each incidence to be absent. Keep valid distinct local choices or any superset with bounded entries. The list has $`O(m(1+3mh)^3)=O(m^7)`$ members, each of constant support. It includes every singleton direction for every graph, endpoint order, assignment of incidences, shifted or arbitrary bijection of centers, and active block.

Take $T$ to be the sum of the segments from zero to the listed vectors. This is a linear image of a box, with two inequalities per generator and $`O(m^7\log m)`$ indexed sparse bits. The list is generated in polynomial time independently of all scores. Every normal exposing one of the sections is perpendicular to **all** its singleton directions. Their segments therefore remain wholly tied on $`F_T(u)`$ and

```math
 L(F_{Q+T}(u))\cap V_i=V_i .
```

The same holds for every nonempty further bit fixing, since the remaining direction space is spanned by the freely selectable singletons after removing fixed vertices and the neighbors of selected ones. This saturates the rank conditions simultaneously. For the matching control a polynomial list suffices too. The direction space of the complete perfect matching polytope is spanned by alternating four-cycles. Indeed any two perfect matchings can be brought together edge by edge by switching the two pairs at a missing target edge, preserving agreements. In the three-edge path representation each such switch changes at most twelve matching coordinates. List all signed vectors on at most twelve coordinates among the $`O(m^2)`$ matching entries. The same box argument saturates the unpinned matching sections at cost $`O(m^{24}\log m)`$ indexed bits. These deliberately loose polynomial bounds include the maps. They make no claim about an arbitrary additional face in either family.

Everything above survives changing products to XOR with the singles retained. Invertible linear changes transport faces by pulling normals back, intersections and dimensions by the map, and edge displacements by the same map. Center-to-port indicators can still be selected from singles. The bounded-degree sparse map adds constant entries per affected coordinate on the host, and the expansion to all redundant prefix readings is polynomial as in [the score accounting](fibers.md). A mere coordinate projection without an inverse must be treated separately. In particular no proof here lifts a cubic face back through deletion of a third product in the reverse direction.

## Verification

[Sections.lean](Sections.lean) proves the finite-dimensional coordinate pinning lemma by strict rank descent, the dimension inequality by an injective sum with private decoders, and their combined budget. It treats arbitrary subspaces given the decoder and separation hypotheses. It does not formalize polyhedral faces, the graphic realizations, the union argument or external bounds. All three `#print axioms` reports give `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The [finite checks](fibers.py) test the actual cubic detector and the local generator formula. Run from the root.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes
python3 -B "$d/fibers.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Sections.lean")
```
