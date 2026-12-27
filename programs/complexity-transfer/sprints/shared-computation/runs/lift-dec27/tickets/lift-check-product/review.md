# One-bit products on the eight-port graphs

**Confirmed under the cited spectral and polynomial calculus inputs.** The [direct argument in linear.md](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/linear.md#L5-L99) gives a single set $A$ chosen before the charge vector and deletions, and

```math
\log_2 s\gt \frac{\lfloor q/L\rfloor^2}{36864}-2.
```

Here $`N=8q^2`$. In $`H_q`$ take the eight-cycle at each residue pair and match ports $`i=0,1,2,3`$ to $`i+4`$ at the images under

```math
(x+2y,y),\quad(x+2y+1,y),\quad(x,y+2x),\quad(x,y+2x+1)
\pmod q ,
```

respectively. A defect means that the incident product parity differs from the public charge.

For every fixed $`0\lt\varepsilon\lt1`$ the constants below work for all sufficiently large integer $q$. The set has at least $`(1-\varepsilon)N`$ vertices. Charges have odd total, are arbitrary on $A$ and have at most $`\delta N`$ ones elsewhere. The result includes any zero, one or two edge deletions, and at most $`\lambda N`$ deletions leaving a connected graph. Each player has one unrestricted bit on every remaining edge. The search returns any defective vertex with zero error. The cost counts all physical nodes of the rooted binary rectangle DAG, including sinks, once. This review gives no verdict on other results in the pin.

**Exposure and record.** At 08:29:48 UTC on 27 December 2026 I froze a new adverse test and declared substantial prior exposure. My earlier CHECK work covered TRACE, SIGNED, two-address hosts, Boolean range, the regular family, the certificate-free estimate, the bare pyramid, literal maps and masks. I knew the port family, expansion and connectivity arguments, word routing, charge and minor transfers, lifting premises and rectangle DAG model. I had seen related assignments and commit text. I had not audited this combined product and deletion statement. At 08:30:23 UTC I pinned `75ba91ea830b3f5c949cc4d1e80ead170776a9dd`, checked ancestry on `origin/main` and verified all 45 digests from `git show`. My tests targeted cuts, the order of choices, complemented products, simultaneous paths, the final bridge and the strict exponent.

## External inputs actually used

* **EXTERNAL-PUBLISHED.** [Hoory, Linial and Wigderson, 2006, Construction 8.1 and Theorem 8.2, p. 503](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65) state the Gabber–Galil bound $`5\sqrt2`$ on nonconstant eigenvalues for the degree-eight graph. Both shears have coefficient two. The shifts are zero or one in the changed coordinate. The inverse moves are included. Multiplicities and loops count, and the modulus need not be prime. I use the theorem as stated. The accompanying proof in the survey advertises a weaker estimate.
* **EXTERNAL-PREPRINT with released Lean sources.** I checked the declarations at [Sam McGuire's 26 December 2026 revision](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG). [Basic](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) and [Lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17) give the exact rooted rectangle model with a common terminal answer. [AllDegrees](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) and the explicit witness in [RectangleLower](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) give a derivation of one at degree $`D_*=256\lceil\log_2(2s)\rceil`$ for full Index, on taking the field to be the rationals and alphabet size
  $`M=2\cdot32768\cdot 2^{32768}=2^{32784}`$. The witness matters because the statement of `PCAll.lifting` alone is existential. [PolySyntax](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PolySyntax.lean#L55-L68) allows the literal-product axiom of any subcube with a common answer.
* At the same revision [ShoreGap](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L28) and [tseitin_pc_connected](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L84) exclude such a rational derivation at degree $D$ on a connected incidence system of at least four vertices when every shore of size between one third and two thirds inclusive has boundary larger than $3D$. In the graph application every edge has two different endpoints, so odd incidence across a shore means exactly a crossing. The singleton source charge is odd. I read the [upstream dependency report](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/audit.txt) for the lifting results and the underlying `tseitin_polynomial_calculus` theorem. I did not rebuild that external Lean 4.29.0 project. No other external lifting or minor theorem is needed.

## Port graph and simultaneous placement

**Expansion and small cuts.** I checked [WIDTH's estimate](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#the-explicit-cubic-graph) on both graph scales. For a base cut the centered indicator gives the unnormalized gap $`8-5\sqrt2\ge8/9`$ times $`f(x)=x(1-x/q^2)`$ at its size $x$. In a port cut of size $a$ with $b$ crossing cycle edges and $c$ crossing matching edges, rounding each cycle to a majority moves at most $`d\le2b`$ ports. The rounded base size changes from $`a/8`$ by at most $`d/8`$, and its boundary is at most $`c+d`$. Since $f$ is 1-Lipschitz,

```math
(8/9) f(a/8)\le c+(10/9)d\le c+(20/9)b.
```

Thus the boundary is at least $`a(1-a/N)/20`$, giving expansion $`h=1/40`$ on sets of at most half the vertices.

For the [two-edge case](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/receivers.md#width-under-zero-one-or-two-deletions), consecutive translations generate each entire row and column. A split line contributes at least two base crossings by even degree. Splitting both directions costs at least four, and splitting only one direction splits all parallel lines in it. Assume $`q\ge3`$. Removing one base point leaves a connected graph because all intact rows meet an intact column and the remaining points in the damaged row each have an intact column. Hence a nontrivial port cut costing at most two would split just one cycle, use both crossings there and put every other cycle on the same side. The interval on the opposite side must be matched internally by antipodal pairs. Such a proper nonempty interval is impossible since the shorter of it and its complement has at most four consecutive ports. This excludes disconnection after any two deletions even at residues with loop moves.

**Network.** Use the [cell lemma](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/minor.md#L13-L18) and [tuple construction](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#L44-L54) at `76e034c471ab67166c79a23d82874e61a1443002`, here on the unmodified $`H_k`$. Let $`t=8k^2`$, $`k=\lfloor q/L\rfloor`$ and $`\sigma=q/k\ge L`$. The direct layout needs only centers for triples of incident addresses. For each incidence and value, the corresponding $`M^2`$ centers are the leaves of a private full binary tree. Linking the roots across a logical edge at that value makes one connection. Distinct connections have disjoint edges and can meet only at centers. Each center is a leaf in each incident connection.

A cell has eight triples of incidences and eight local cycle edges. Its vertex and internal edge counts are

```math
V=8M^3+24M(M^2-1)=32M^3-24M,\qquad
I=24M(2M^2-2)+8M=48M^3-40M .
```

The four outgoing moves each add $M$ external links. Incoming and outgoing ends are distinct roots even for a move back into the cell. There are no parallel links because their root pairs are distinct. The centers and internal tree vertices have degree three. These counts fit the lemma's per-cell bounds of $`34M^3`$ vertices and $`51M^3`$ internal edges.

I checked the geometry that also controls the number of used edges. For $`L\ge100000M^3`$, a coordinate ceiling moves an offset by less than $`1/\sigma`$, and a shear moves the rounded destination by less than $`3/\sigma`$. This preserves the four required carries and the same-side height order, whose within-group spacing is $`1/(1000M)`$. The bottom routing rows stay below $0.106$ and the columns stay below horizontal offset $0.16$. The sheared internal rows have horizontal offset at least $0.358$ and avoid the higher turns. The two-step unit paths use one intermediate outside the square band. The sign intervals in the lemma are disjoint modulo one in each row, with translations injective for each sign. Vertical intermediates are outside in the other coordinate. Thus all direct square-to-square links remain available even when $`q/k`$ is nonintegral.

Per cell count at most $`V+8M+I`$ grid segments of length at most $`\sigma`$ each, charging remote segments at their sources. Add $`2I+4M`$ direct base edges. Each used base edge requires its matching edge and at most two entire eight-cycles. In disjoint branch sets the tree median of the at most three attachments gives disjoint arms, permitting zero-length arms. Passing to this subdivision uses a subset of the counted edges. The total $R$ satisfies

```math
R\le17\big(2(V+8M+I)qk+(2I+4M)k^2\big)\le4352M^3qk.
```

In particular, each physical wire of the subdivision belongs to a single connection, even inside the branch sets.


## A uniform charge and deletion budget

Choose the integer $L$ at least $`\max(100000M^3,4352M^3/(2\varepsilon h))`$. Then $`R\le\varepsilon hN/4`$. Delete all network edges temporarily. If every component had size at most half, the sum of their original boundaries would give $`hN\le2R`$. The strict majority component therefore exists. Its complement has size at most $`R/h\le\varepsilon N/4`$. Use that component as $A$, **before either the charge or deletions are known**.

Here is my finite estimate for the [sparse pairing step](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/positive.md#L75-L81). The following constants work.

```math
T=2560L^2,\qquad p=4\cdot961\cdot960\,T,\qquad
\delta=\lambda=\frac{1}{4T(81+83p)} .
```

Take $q$ large enough that $`q\ge 2L`$, $`\lambda N\ge2`$ and $`N\ge2T(p+1)`$. Then $`k\ge q/(2L)`$, so $`N/T\le t/640`$. All allowed deletion sets $D$ now satisfy $`d=|D|\le\lambda N`$ with connected remainder, using the two-cut argument when needed.

1. Pair the charged sites in $A$ along paths in the complement of the network, leaving at most one unpaired there. Take paths modulo two to obtain $`F_0`$. Discard the deleted edges in it. For the boundary operator $`\partial`$ over the binary field, $`c\oplus\partial(F_0\setminus D)`$ has odd weight at most $`\delta N+1+2d`$, since each removed edge toggles two endpoints. No path length bound is needed for this first pairing.
2. In the remainder, repeatedly split only a part larger than half the original host on a cut below expansion $`h/8`$, charging each newly cut edge to the smaller side. The smaller sides are disjoint. If no part larger than half survived, the original graph would have $`hN/2\le d+hN/8`$, impossible at this rate. The surviving induced part has expansion at least $`1/320`$. Its complement has size $U$ with $`hU\le d+hU/8`$, hence $`U\le80d`$.
3. Contract this part to a root. Connectivity supplies a spanning tree of the quotient. Correct the outside parities from leaves to root, using at most $U$ edges and changing at most $U$ inside sites. Even if every surviving leaf outside the core is charged, each tree edge is used at most once. An odd number $`w\le1+83\lambda N`$ of sites remains inside. Reserve one and greedily pair the others by shortest distance in the induced part.
4. Put $`\rho=960/961`$. Let $`a_j`$ count pairs at distance greater than $2j$. Just before the first such choice all remaining terminals have disjoint balls of radius $j$. Their sizes grow by a factor at least $`1+1/960`$ per step until exceeding half the part, since each new vertex can account for at most three boundary edges. With at least two disjoint balls this gives at least $`(1+1/960)^j`$ vertices per ball. Indeed if this threshold exceeded half the part then every ball would exceed half. There were at least $`2a_j`$ terminals left, so $`2a_j\le N\rho^j`$. Also $`2a_j\le w`$. A path of length $`\ell`$ contributes $`2\lceil\ell/2\rceil\ge\ell`$ to the sum of $`2a_j`$ over $`j\ge0`$.

The sum $B$ of pairing lengths is therefore at most $`pw+961N\rho^p`$. Bernoulli's inequality gives $`\rho^{-p}\ge1+p/960\ge4\cdot961T`$. Let $`F_1`$ be the tree edges and core paths taken modulo two. Including a reserve of one edge,

```math
\begin{aligned}
d+|F_1|+1 &\le d+U+B+1 \\[0pt]
 &\le (81+83p)\lambda N+961N\rho^p+p+1 \\[0pt]
 &\le N/(4T)+N/(4T)+N/(2T)\le t/640 .
\end{aligned}
```

This covers damaged network edges, repairs that use the same logical edge repeatedly, a long thin fringe, and the final removal. All estimates are uniform in the charge locations.

## Recovering an odd source

The fixed one-edges $`F=(F_0\setminus D)\mathbin{\triangle}F_1`$ give a single residual defect $r$. Discard each logical edge having any connection touched by $`D\cup F_1`$, at **all** its addresses. Edge disjointness makes the cost at most $`d+|F_1|`$. The bulk correction touched no network wire.

Both now and after deleting one more logical edge a component of order greater than $`t/2`$ must exist. Otherwise summing original expansion over components costs at least $`ht/2`$ lost edges, more than the budget. Keep the connections of the current majority component. Take a path from $r$ in the surviving host until its first vertex $z$ on those connections. No edge of this path is kept. Toggle the fixed assignment along it, leaving a singleton at $z$. This works for $`r=z`$ too.

Choose any connection $`(e,j)`$ containing $z$ and remove $e$ from the logical graph. The new majority component $G$ lies in the old one. It contains an endpoint $`w_{*}`$ of $e$ even if $e$ was a bridge. From any surviving vertex a path to the endpoints in the old component reaches one before using $e$. Put the source singleton at this fixed endpoint.

For a middle cut of $G$, both shores have size at least $`|V(G)|/3\gt t/6`$. Extend it to $`H_k`$ by adding discarded vertices to one side. Every extra crossing from the other side must be a lost edge since $G$ was a component. The minimum middle boundary $b$ therefore satisfies

```math
b\gt ht/6-t/640=t/384 .
```

## Every possible output decodes

Use a full Index address $`x_f`$ and independent $M$-bit table $`Y_f`$ on each edge $f$ of $G$. Fill absent incidences with public letters, using $j$ for the removed $e$. At each source vertex $v$ this specifies one center $`u_v`$ even when its degree has fallen.

* For each retained edge Alice marks only the path in the chosen address connection joining the two selected centers. Bob puts the corresponding table bit throughout **each** address connection without seeing the choice. Products along the chosen path read $`Y_f[x_f]`$ and other data products vanish.
* On $`(e,j)`$ Alice marks the path from $z$ to $`u_{w_{*}}`$, possible because the missing incidence was filled with $j$. Bob puts one on this whole connection. Its boundary is the sum of the two endpoint singletons, zero when they agree. It cancels $z$ even if $z$ is an unselected tuple or belongs to the discarded shore.
* Put the corrected constants on other wires, using the same bit on both sides. The fixed ones avoid all data and pivot wires. In particular there is no request for a complemented nonconstant product.

Taking parities cancels every path interior. The entire host defect vector is

```math
\mathbf 1_{u_{w_{*}}}+
\sum_{f=vw\in E(G)}Y_f[x_f]\big(\mathbf 1_{u_v}+\mathbf 1_{u_w}\big)
\quad\text{over }\mathbb F_2.
```

Thus **only** selected centers of genuine source defects can be answers. Decode every center by its permanent vertex label and choose any source vertex for other labels with empty preimage. The address and table maps are separate. Their preimages preserve the full root, each binary cover and each common sink answer. An order with children first gives exactly the indices required by the lifting theorem. Empty preimages, shared children and enlarged rectangles require no extra node.

Apply the degree inputs only to this full Index problem on the connected $G$ of order at least four. The produced degree $`D_*`$ forces $`b\le3D_*`$, since otherwise it is excluded by `ShoreGap`. This checks the ceiling argument directly at the produced degree. With $`t=8k^2`$,

```math
8k^2\lt384b\le384\cdot3\cdot256\,\lceil\log_2(2s)\rceil .
```

Finally $`s\ge1`$ and $`\lceil\log_2(2s)\rceil\lt\log_2 s+2`$, retaining strictness even at powers of two. This proves the assigned inequality.

## Verification coverage

**Independent controls.** [audit.py](audit.py) checks the port graph for $`q=1,2,3,4,6,8,9,10,12`$. After deleting each edge it constructs a spanning tree and checks, for each tree edge, a nonempty set of alternative edges crossing its cut. Deleting a non-tree edge already preserves the tree. This covers all 3,096,366 unordered pairs. Enumerating all separate Boolean relabelings of one product gives ten truth tables. The complement of the ordinary two-input product is absent, which makes the separation of the fixed correction from live data necessary for this implementation.

I also used a separate cubic test graph with 832 vertices and 1,248 edges. Its alphabet has two letters. I took the connections over $`H_1`$, subdivided every wire once and joined each midpoint by a spoke to a separate vertex of a new cycle. I fixed a connected set of 624 vertices off the network edges and a dense charge contribution there before deleting edges. The four cases include losing a correction edge, repairing through a different connection, deleting three edges with connected remainder, and losing both addresses of one logical edge. Each case checks the lost edge set and the fixed boundary.

For each case I fixed Bob's symbolic table map before enumerating Alice's rows. For all 3,584 rows I compared the **entire** defect vector coefficient by coefficient, including the constant and every unused table entry. This covers all Bob tables for those rows by linearity. The 76,288 comparisons include 512 rows with an empty pivot path, 512 with the hit center on a discarded shore, 1,024 with an interior hit and 1,536 with a bridge. Categories overlap. These are local tests of the transfer. The small graph does not model the large geometric embedding or its asymptotic budget.

**Local formal checks.** With Lean 4.19.0 and the Mathlib revision below, I checked these files at trust level zero with warnings treated as errors.

* [Price.lean](Price.lean) gives the floor estimate, wire count conditional on the placement bound and the strict real logarithm inequality from the middle cut and degree inequalities. It uses the predecessor of the integer ceiling logarithm, including when $s=1$.
* [RepairCost.lean](RepairCost.lean) proves the packing arithmetic, truncation depth, a finite path sum under the terminal and ball bounds, and the total cost calculation.
* [Transfer.lean](Transfer.lean) proves the separate product formulas by wire role and the resulting defect formula given the linear boundary operator and the three boundary identities for constants, pivot and data paths. It also gives a same-size pullback on a predicate formulation of the cover model. The printed dependencies of the checks are contained in `propext`, `Classical.choice` and `Quot.sound`. The pullback prints no axioms.

The layout, expansion, component cuts, choice of paths, ball growth, endpoint identities and instantiation of the formal hypotheses are hand arguments. The local files do not give an end-to-end Lean proof.

```sh
set -eo pipefail
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-product
python3 -B "$d/audit.py"
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean
  "$HOME/.elan/bin/lean" --version
  for f in Price RepairCost Transfer
  do
    "$HOME/.elan/bin/lean" --trust=0 -j 3 -DwarningAsError=true "../$d/$f.lean"
  done
)
node graph/github_math.cjs "$d/review.md"
```

**Replays of cited inputs.** I extracted [damage.py](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/damage.py) and [Loss.lean](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/Loss.lean) at the pin with `git show`. The finite check reports 299 initial damage sets, 2,488 cases retaining both endpoints, 288 bridge cases, 8 without a strict majority outside the hypothesis, 903,744 charge checks and 694,784 data checks. The Lean check covers endpoint survival and majority and middle-cut arithmetic. I also replayed [Grid.lean](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/Grid.lean) and [grid.py](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/grid.py) at `76e034c471ab67166c79a23d82874e61a1443002`, with its `lift-regular/route.py` and `lift-width/checks.py` at the same revision, preserving the sibling directories. These check offset exclusion and separation, 1,256,400 unit steps and four compressed layouts from the earlier construction. I use them for the common grid geometry only. For these extracted files use `python3 -B` and the Lean invocation above with `--root` set to the extraction directory.

## Attribution and limits

The parent credits the supervisor for the sparse layout argument, charging damaged connections and the last removal. WIDTH supplies the shear geometry. SYNTH discards deleted correction edges before repairing and treats the connected deletion case. The explicit common rate and finite estimates above are my check of this argument. The [earlier regular-family review](https://github.com/amcnamara/research-complexity/blob/a0606070193a14fb94d1edb1813b1e0a8b80bc05/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/results/lift-check-regular.json) concerns a different local input model.

For comparison, [Garg, Göös, Kamath and Sokolov, Theorem 3.1](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=5) use a polynomial-size Index alphabet for a subcube width bound. The present count needs a fixed alphabet and uses polynomial calculus degree. I searched the program index, public academic records and web sources on Tseitin search, product rectangles, Margulis expanders and constant-size lifting. The offline citation records for [the expander survey](https://doi.org/10.1090/S0273-0979-06-01126-8) and [CCC 2025, article 36](https://doi.org/10.4230/LIPIcs.CCC.2025.36) give incomplete coverage. The index did not resolve the 2020 paper by DOI, so I checked its text directly. Priority remains open. This verdict concerns the assigned inequality only.
