# Independent check of the two and three interaction claims

**Confirmed for the mixed configurations.** With two products per bit, a single weighted matching computation suffices for the exact signed maximum. With three, every simple cubic graph on the given labels has the requested exposed face. Different exposing directions can give very different numbers of tied configurations over precisely the same stable sets.

This checks `face-transfer` only through [the opening experiment](../../../../EXPERIMENT.md#the-intermediate-experiment), lines 33–59 at `846a23e13ff2e9d4613fbddf7dd23eb4a43551f0`. The file digest matches the review pin. I had no known prior exposure to the proof. Before seeing the program records or evidence I froze tests for opposite marginal signs, parallel edges, ties, and an alternative construction with one spare per graph edge. I ran the independent constructions before reading the pinned proof. The review covers obligation `boundary`, excluding subsequent work by the parent.

## Eliminating exits first with two interactions

Use the public coordinate labels for any fixed disjoint triples, with $m$ a positive multiple of four and $9m/2$ rows. Let $w$ denote row-pair weights, $c$ bit weights, $h$ exit weights and $g$ product weights. Fix an original partial matching $M$. All uncovered rows must exit. For the first two ports of a bit $i$, write $s,t$ for **availability** (one if uncovered). The correct local table is

```math
\begin{aligned}
H_j(b)&=\max_{\ell}\bigl(h_{j\ell}+\mathbf{1}_{\ell=i}b g_{ji}\bigr),\\[0pt]
F(s,t)&=\max_{b\in\{0,1\}}\bigl(c_i b+sH_{j(i,1)}(b)+tH_{j(i,2)}(b)\bigr).
\end{aligned}
```

Every other uncovered row earns its best exit weight, even when negative. Choice of the same label at several rows creates no contention. The two ports share just this one bit, and no other table uses either row. Thus the table maxima and ordinary exit maxima are simultaneously attainable.

Write $(A,B,C,D)$ for the table in order $00,10,01,11$. Set

```math
k=A+D-B-C,\quad P=\max(0,k),\quad Q=\max(0,-k),\quad u=B-A-Q,\quad v=C-A-Q.
```

Use row credits $u,v$ for those two rows and the best exit weight for every row outside the tables. Start with the sum of all credits and all table constants $A$. Reduce each **original** edge weight by the credits of both endpoints. Add a separate edge of weight $P$ on each port pair, and a private vertex for that pair with edges of weight $Q$ to its two ports. Charge no credits against these added edges.

Among matchings whose original part is $M$, auxiliary choices on different pairs are independent. The maximum bonus for zero, one or two available ports is respectively $`0,Q,\max(P,Q)`$. The two available ports cannot collect both bonuses. In particular

```math
A+u+v+\max(P,Q)=B+C-A-2Q+|k|=D.
```

The other entries are $A,A+u+Q,A+v+Q$. Hence for **each** $M$ the best augmented score including the offset equals the original optimum with that matching. Deleting auxiliary edges and reoptimizing the independent local tables decodes a global optimizer. The negative sign matters. The table $(0,1,1,1)$ needs a bonus when either row is free. Paying two separate bonuses would give two at joint availability.

Parallel edges are competing interpretations. For the value keep the larger weight, storing all attaining labels if decoding ties. For an explicit reduction to perfect matching, add as many dummy vertices as there are augmented vertices. Give dummy pairs and all dummy-to-augmented pairs weight zero. Every partial matching extends by covering its unused vertices with distinct dummies and pairing the remaining even number of dummies. Restriction recovers a partial matching of the same value. A common shift of all edge weights now changes every perfect matching by the same known constant.

The graph has $O(m)$ vertices and $`O(m^2)`$ edges. Scanning all label options and forming the graph takes $`O(m^2)`$ arithmetic operations. For input coefficient bit bound $`B_0`$ the weights use $`B_0+O(1)`$ bits and offsets and totals use $`B_0+O(\log m)`$ bits. Use established deterministic integer weighted perfect matching, for example [Duan, Pettie and Su, v6, Theorem 4.3](https://arxiv.org/pdf/1411.1919v6#page=19) ([journal article](https://doi.org/10.1145/3155301)). Its dependence on the weight bound is logarithmic. Recover the offsets and compare with the full signed binary threshold. This is a deterministic polynomial bit-time computation.

### Direct audit of the pinned matching argument

The source instead fixes exits and eliminates the bit. Its flags indicate choosing the designated label, so an available row taking another label has flag zero. Expanding the four values of the bit maximum gives exactly the stated mixed difference $`\Delta`$. With unary adjustments included in $L,R$, write $`a=L+\min(0,\Delta)`$ and $`b=R+\min(0,\Delta)`$. A single active flag earns $`\max(a,L)=L`$ or $`\max(b,R)=R`$. With both flags active the attainable best is

```math
\max(a+b,L+b,a+R,L+R+\Delta)=L+R+\Delta.
```

The shared dummy rules out claiming both shared edges. The joint edge alone realizes equality for either sign. For example a negative mixed difference cannot be clipped to zero on that edge. Zero flags leave ordinary pairings and other exits unchanged. All real rows are covered once, leaving an even number of unused dummies after the prescribed parity adjustment. Completing these by zero edges preserves every interpretation. Even using a separate dummy for every exit and a complete dummy graph costs only $`O(m^2)`$ vertices and $`O(m^4)`$ edges. Degenerate completions need not count optimizers faithfully.

## Two exposing directions with three interactions

Assign the three incidences at each vertex $i$ in neighbor order to its three existing ports. Assign the $3m/2$ edges in lexicographic order to the remaining rows in label order, one center per edge. No port or product is relabeled to fit a score. For an incidence at port $j$, let $y$ be its own exit indicator and $z$ its matching indicator to the assigned center.

**Independent direction.** Maximize the sum over incidences of

```math
x_i+2y-2x_i y+z.
```

Since $`y+z\le 1`$, each term is at most two. At $`x_i=0`$ equality requires the own exit. At $`x_i=1`$ equality requires the assigned edge. This rejects a wrong label even when the row is unmatched. Two adjacent selected vertices would require the same center twice. Conversely every stable set attains $6m$ by making exactly the required port choices and letting all idle centers exit arbitrarily. The empty set witnesses feasibility. There are only $10m$ nonzero coefficients, with absolute values at most three after collecting bit terms.

For a stable set $S$ there are $`r=3m/2-3|S|`$ idle centers. They may also pair among themselves. The exact number of maximizing configurations above that vector is $`T_r`$, where

```math
T_0=1,\quad T_1=m,\quad T_r=mT_{r-1}+(r-1)T_{r-2}\quad(r\ge2).
```

Indeed the first idle center chooses one of $m$ labels or one of $r-1$ partners.

**Pinned direction.** Maximize the negative of the sum of forbidden edge indicators, forbidden exits and the slacks $`x_i-x_i y`$ over all ports. Here only the two assigned port-center edges per center and own exits at ports are allowed. Every summand before negation is nonnegative. At zero each center must pair once, leaving exactly one of its two ports to exit. Every selected vertex forces all its ports to exit, so both ends cannot be selected. Conversely when just one endpoint is selected, pair the center to the opposite port. When neither is selected, either port can take the pair. Each remaining port takes its own exit. These choices are independent across edges since the ports are distinct. This gives exactly $`2^r`$ configurations over $S$, including all ties, and shows the optimum is zero. The collected direction again has coefficients of magnitude at most three.

For both directions the maximizers in the hull are precisely the convex hull of maximizing configurations, since positive weight on a strictly worse configuration lowers the score. Projection commutes with that convex hull, giving exactly the stable-set polytope. All coefficients, including zeros, can be printed in fixed order in polynomial time with $`O(m^2)`$ coefficient bits. Neither direction depends on a secondary objective. The uniform claims use the explicit public row and product labels of the experiment.

## Reproduction and limits

Run from the checkout root.

```sh
D=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-boundary
python3 -B "$D/check.py"
(cd lean && ~/.elan/bin/lean "../$D/Boundary.lean")
```

* [Python](check.py) uses all $81$ tables in $`\{-1,0,1\}^4`$ for each of two bits and three edge patterns, including parallel ties. It constructs the local values by enumerating bits and four possible labels. Label zero denotes the local bit after a row-specific permutation. An ordinary row supplies the constant $A$. These four interacting rows embed at $m=4$ by using two ordinary rows for the constants, zeroing other bit and exit scores and giving every edge touching the outside weight $-100$. Dropping such an edge and taking exits always improves the score. All $19{,}683$ cases agreed separately for each of ten original matchings.
* On $`K_4`$ the recursion branches over every potential partner and label at the first remaining row, pruning only locally nontight choices. Across all sixteen bit vectors it found exactly the empty set and four singletons for each direction. The independent counts were $8{,}671$ for the empty set and $76$ per singleton, totaling $8{,}975$. The source counts were $64$ for the empty set and $8$ per singleton, totaling $96$.
* [Lean 4.19.0](Boundary.lean) checks the integer identity `table` with `propext` and `Quot.sound`, and `exitWeights` with those axioms and `Classical.choice`. The local Boolean checks `incidence` and `sharedSpare` use no axioms. These are the `#print axioms` results. Graph assembly, the matching theorem, the arbitrary-size lifting argument, convexity and bit costs are proved or cited above and outside the formal check.

## Comparison and decision

The established matching theorem supplies the optimization primitive. [Bärmann, Martin and Schneider, section 1](https://arxiv.org/pdf/2009.11674v1#page=2) allow at most one choice per block on one side of a bipartite product model. Our row with no choice must participate in a matching, and that partner is scored. [Conflict pairs](https://doi.org/10.1016/j.cor.2012.10.022) forbid simultaneous edge choices in a perfect matching. Here the two designated exits can both occur and can earn either sign of interaction. [Real-weighted general factors, Definition 2.1 and introduction](https://doi.org/10.1007/s10107-026-02416-3) concern degree sets and additive edge objectives. The independent direction exhibits the familiar degree set $`\{0,3\}`$ on the vertex side of the incidence graph and $`\{0,1\}`$ on the edge side when one records only intended port-center pairs. The review verifies how the **fixed mixed coordinates** enforce this while allowing all stable sets to tie.

I checked the program and historical index, semantic searches for weighted matching and matching realizability, and the offline academic graph (arXiv 316 updated through 2026-12-29, S2AG CS 2026-11-10, Crossref to arXiv July 2026). Citation searches included arXiv 1411.1919, 2009.11674 and 2301.11761 and the journal DOIs, including [the multiple-choice article](https://doi.org/10.1137/22M147579X), plus the conflict-pair DOI. Some records split preprint and published titles, several lack outgoing references and I checked the conflict-pair abstract only. No priority finding follows.

Keep the two fixed projections as controls. A proposed cost based on completion counts should first explain why the two directions above give different counts for the same projected polytope. Neither the value reduction nor the exposed face prices a shared pair of arbitrary lifts. This check gives no verdict on geometry, correlation transfer, hardness citations, circuit costs or unrestricted lower bounds.
