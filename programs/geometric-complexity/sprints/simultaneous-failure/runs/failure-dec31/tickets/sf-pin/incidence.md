# When ordinary padding forces exact incidences

**PIN · Structural lower bound.** Ordinary padding at cost at most $a+2b$ turns bounded losses at the actual supports into a test of exact incidences in the original pair. One scale works for **every** finite test, including common exposed faces, auxiliary encodings, projections and prices chosen later. Even a different near optimizer in each column must respect one joint incidence pattern.

On any hypothetical subcubic sequence the padded representatives still have subcubic cost, yet no $`L\le D`$ groups can pass the test on the required fraction of the [sprint panel](../../../../SPRINT.md). The stronger [two-row obstruction](faces.md) can cost more. Neither statement establishes existence of a subcubic sequence.

## 1. A uniform bound on the original bodies

Let $C$ be a full-dimensional real polytope in dimension $`D\ge1`$, $Q$ any nonempty polytope there and $R=C+Q$. Write $`L_X(w,x)=h_X(w)-w\cdot x`$ for loss and $`F_X(w)`$ for the maximizing face. Use the [ordinary padding test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) with positive scale $M$.

```math
 Q_M=Q+MR,\qquad R_M=(1+M)R=C+Q_M.
```

If $`a=\mathrm{xc}(Q)`$ and $`b=\mathrm{xc}(R)`$, the negative body costs at most $a+b$ by the product of the lifts. The positive body has exactly the old cost $b$ by invertible scaling. Thus $a+2b$ suffices with arbitrary affine outputs, free equations and unbounded fibers. The negative body is full dimensional and contains $MC$ as a summand. We count only inequalities, without a bit bound on coefficients.

Normalize each outward facet normal $f$ of $R$ by $`h_R(f)+h_R(-f)=1`$. Let $`\alpha`$ be the least **positive** $`L_R(f,z)`$ over these normals and vertices $z$ of $R$. This minimum exists by finiteness. For any prescribed finite $`W\ge0`$ take

```math
 M\gt0,\qquad M\alpha\ge 2D(D+1)W.                                  \qquad (1)
```

**Claim.** For each $`p\in Q_M`$ there is one $`q_p\in Q`$. For each real price $w$ there is one price $`v_w`$. They satisfy the following bounds simultaneously for **all** $`p,w`$ and $`x\in C`$.

```math
 \begin{aligned}
 L_{Q_M}(w,p)\le W &\ \Longrightarrow\ L_Q(v_w,q_p)=0,\\[0pt]
 L_C(w,x)-\tfrac12 &\ \le\ L_C(v_w,x)\ \le\ L_C(w,x).
 \end{aligned}                                                       \qquad (2)
```

The choice of $`q_p`$ is independent of which rows are hits. The price $`v_w`$ is independent of the column family. Arbitrary ties and unbounded changes of prices invisible at the columns are allowed.

**Proof.** Fix a decomposition $p=q+Mr$. Express $r$ as a convex combination of at most $D+1$ vertices of $R$. Fix a vertex $z$ with weight $`\beta\ge1/(D+1)`$ and any decomposition $`z=c+q_p`$ in $C+Q$. Nonnegativity and additivity of losses give

```math
 M\beta L_R(w,z)\le M L_R(w,r)\le L_{Q_M}(w,p).                       \qquad (3)
```

At a maximizing vertex of $R$ for $w$, the incident facet normals generate the normal cone. Write $`w=\sum_i a_i f_i`$ with at most $D$ nonnegative terms there. Both sparsity assertions follow by removing affine or linear dependencies respectively, varying coefficients until one vanishes. Use the empty sum at zero. The normals have a common optimizer on each summand since their common vertex decomposes in $C+Q$. Therefore on all three bodies the losses for any nonnegative combination of these normals are the corresponding sums of losses.

Set $`t=1/(2D)`$ and $`v_w=\sum_{a_i\gt t}a_i f_i`$. On $C$ each normalized facet direction has range at most one since the widths of the summands add. Dropping the small terms can remove at most $Dt=1/2$ loss and cannot increase it. Under the premise of (2), equations (1) and (3) give $`L_R(w,z)\le t\alpha`$. If even one retained normal missed $z$, its term alone would contribute more than $`t\alpha`$. Every retained normal therefore has $z$ as a winner, so $`q_p`$ wins on $Q$ for their combination. This proves (2).

## 2. What one group can realize

Specify arbitrary finite row and column labels with two disjoint lists of cells called hits and misses. A group chooses any finite sequence of common exposures and linear projections, including the identity, as in [the face argument, Section 3](faces.md#3-uniform-loss-even-under-changes-of-scale-and-display). Use a single point of the terminal target and a single point of the terminal negative body per column. Prices and positive row normalizations are arbitrary. In normalized units require only the following.

* On hits the target loss vanishes and the negative loss is at most $W$.
* On misses the target loss is at least one.

For $`(C,Q_M)`$ under (1), existence of such data is equivalent to the following incidence condition on **the original pair**. Choose one pair of faces $`(F_C(w_i),F_Q(w_i))`$ exposed by a common price per row. Choose nonempty faces $`G_j\subseteq C`$ and $`H_j\subseteq Q`$ per column, allowing the whole body. Require

```math
 \begin{aligned}
 (i,j)\ \text{hit}  &\ \Longrightarrow\ G_j\subseteq F_C(w_i),\qquad H_j\subseteq F_Q(w_i),\\[0pt]
 (i,j)\ \text{miss} &\ \Longrightarrow\ G_j\not\subseteq F_C(w_i).
 \end{aligned}                                                       \qquad (4)
```

For necessity, first absorb the row scales into the terminal prices. Lift each column point once through the common operations. Pull prices back with earlier exposures taking lexicographic priority and the final price at coefficient one. Finitely many vertex comparisons suffice, so original losses at surviving points equal terminal losses. Apply (2) on the original space. Each target hit is still zero and each target miss has loss at least $1/2$. The same $`q_p`$ wins at every required hit of its column. The minimal faces of the target point and $`q_p`$ give (4) at the changed prices.

Conversely, take points $`c_j,q_j`$ in the relative interiors of $`G_j,H_j`$. Every miss is strict, so rescale each row to make all such losses at least one. At every hit, both $`q_j`$ and $`c_j+q_j`$ win in their respective bodies. Hence $`q_j+M(c_j+q_j)`$ wins on $`Q_M`$ at all the hits of column $j$. The identity display suffices. This direction works at every positive scale.

The equivalence concerns the stated freedom to choose real prices and columns. When a particular encoding, projected subspace or exact table of miss values is prescribed, necessity still holds. The changed prices need not realize those extra requirements. In particular, (4) already tests a relaxation of the proposed common translation.

## 3. Charge to physical inequalities

Take $`C=C_n`$ with $`D=n(n+1)/2`$. The zero word, singletons and pairs affinely span by triangularity. For rows $`\varnothing\ne A\subseteq[k]`$ and all columns $`B\subseteq[k]`$, require hits when $`\lvert A\cap B\rvert=1`$ and misses when the intersection is empty. Leave all other cells free. Suppose $L$ groups cover the rows. Each group may start afresh with all its choices after both lifts have been seen.

For each group, (4) supplies a table on the old $R$ with points $`c_B+q_B`$ and one price per assigned row. Its support slacks vanish on hits and are positive on misses. In any lift of $R$ with $b$ inequalities choose one preimage per point within the group. The inverse image in the lift of a maximizing face is a face. For each inequality take the rectangle of rows on whose whole maximizing face it is tight and columns at whose chosen preimage it is slack. These rectangles avoid every hit. They cover every miss because a nonempty polyhedral face is the intersection, inside the lift, of the inequalities tight throughout it. This works with equations, degeneracy, separate factors and unbounded fibers. An inequality occurs once per group irrespective of how often it is used.

One extra rectangle covers the empty row. Each rectangle contains at most $`2^k`$ disjoint pairs by [Kaibel and Weltge, v6, proof of Theorem 1, page 3](https://arxiv.org/pdf/1307.3543v6#page=3). Indeed the disjoint pairs in it form a valid set because neither cross pair can be a hit. There are $`3^k`$ disjoint pairs. Consequently

```math
 \boxed{Lb+1\ge(3/2)^k.}                                             \qquad (5)
```

The same inequality holds with $L$ the total weight of a fractional row cover, by counting covered pairs with multiplicities.

This also applies to the sparse panel with $`k=\lceil24\log_2 D\rceil`$ and $m=4k$. If the union of covered rows contains at least $`(2^m-1)/D`$ rows, it shatters some $k$ labels. Indeed a family with no such set has size at most $`\sum_{j\lt k}\binom mj`$ by the [sprint's Sauer–Shelah estimate](../../../../SPRINT.md#2-a-sparse-set-of-compatible-columns-would-suffice), at most $`3^k(4/3)^m`$, smaller for large $D$. Use one representative per nonempty trace and columns supported on the shattered labels. These columns are all allowed, and the intersections are preserved. Thus (5) applies without requiring any single group to shatter the labels.

Since $`(3/2)^2\gt2`$, the right hand side exceeds $`D^{12}`$ for large $D$. In particular $`b=o(D^{3/2})`$ forbids the stipulated coverage even with $`L\le D`$. The original total $`a+b=o(D^{3/2})`$ gives $`a+2b=o(D^{3/2})`$ on the same sequence. This is where the subcubic hypothesis enters. Replacing lifts of the same two bodies cannot invalidate (5), which uses their actual supports and the original minimum $b$.

## 4. Why two rows are a stronger demand

For the two rows $`\{1\},\{2\}`$ and the four columns on these labels, failure of (4) is equivalent to

```math
 F_R(u)\cap F_R(v)\ne\varnothing
 \quad\Longrightarrow\quad
 F_C(u)\subseteq F_C(v)\ \text{or}\ F_C(v)\subseteq F_C(u)           \qquad (6)
```

for all prices. In fact the doubleton column gives a common winner in $R$ and the singleton columns witness incomparability in $C$. Conversely, if (6) fails, decompose a common winner as $c+q$. Use $q$ throughout. Use $c$ at the doubleton and a point in each target face outside the other for its singleton. Their midpoint loses strictly on both rows and serves for the empty column. Rescale the rows. This converse uses arbitrary target points, including mixtures.

There is an intrinsic charge on **both** lifts when (6) holds. Write $`\Phi(C)`$ for the number of complete flags of nonempty faces, one face per dimension, and $`\Phi_x(C)`$ for the number through vertex $x$. Then

```math
 2^a\ge\max_x\Phi_x(C),\qquad 2^b\ge\Phi(C).                       \qquad (7)
```

For each flag descend from $C$ to $x$ starting with the zero price. At each step add a small positive multiple of a price exposing the next face. Preserve all previous strict comparisons on the vertices of both $C$ and $Q$. At that step the target winners are exactly the next face and the negative winning faces form a decreasing chain. Choose a final winning vertex $q$ of $Q$. The point $x+q$ is a vertex of the last winning face of $R$, hence a vertex of $R$, and wins at every step. Distinct flags differ at a common rank by incomparable faces. By (6) they must receive distinct vertices of $R$. For flags through the same $x$, their vertices of $Q$ must therefore also be distinct. Counting the tight sets of the inverse images of vertices in each lift proves (7).

Even this stronger exclusion has a counting limitation. The [binary flag ceiling](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/projection.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c` gives $`\Phi(C_n)\le D!(D+1)!`$ by triangulation in the unit cube. Thus the logarithms in (7) alone cannot pay cubic cost. Equation (5) rules out large groups at the original asymptotic budget without proving (6) for all cheap pairs.

## 5. Decision, dependencies and checks

**Open.** The [first note](faces.md) refutes the claim that some choice of common exposed face and equivalent prices always permits raw pinning, even just for incomparable rows. That obstruction can cost $`O(a+b\log(2b))`$. Here the smaller cost $a+2b$ suffices for a necessary failure on every putative cheap sequence. The next missing implication is that small total cost forces (4) for enough rows, or contradicts its simultaneous failure. Existence of cheap pairs has not been assumed as a fact. A signed offset outside the body, reoptimization after simultaneous tightening and removing a common summand are outside the actual-support test. No decision on those steps follows.

**Prior work.** The [ordinary padding argument](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` preserves old witnesses after tightening. The [grouped review](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) at `b68593cc3391d01059190648b0045c729fdae37e` uses common columns and bounded row shifts. [Earlier clipping](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/caps.md) at `3e28deb14438430c7361ed2b2c5d4d914af62aa8` addresses arbitrary disjoint heights under a mean gap. Here (2) preserves exact winners simultaneously over all incidences after adversarial scaling. It requires a pointwise bound on negative hit losses only and permits arbitrary finite $W$ chosen before the scale. The bound involves the geometry of $R$ through $`\alpha`$ and is not uniform in dimension alone.

For the valid-set argument I checked [arXiv v6, 25 February 2016](https://arxiv.org/abs/1307.3543), including Lemma 2 and Theorem 1. In v6 the authors correct a definition in Lemma 2 of the [journal version](https://doi.org/10.1007/s00454-014-9655-9). The preimage argument above spells out the convention used here. The searches recorded in [the first note](faces.md#6-comparison-and-verification) were extended to near optimizers, facet gaps, valid sets and unique disjointness on the same snapshots. Both identifiers resolved locally. The academic graph had no outgoing S2AG references for that record, one mined Crossref reference and partial citing lists including OpenAlex dated 30 December. Local semantic results again flagged stale history. Priority and independent review remain open.

**Replay from the root.**

```sh
D=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-pin
python3 -B "$D/incidence.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Loss.lean")
node graph/github_math.cjs "$D/incidence.md"
```

[Lean](Loss.lean) checks the bound on discarded losses, tightness of the retained terms and their combined implication given the nonnegative coefficients, normalized gap bounds and scale inequalities. All three declarations passed at trust zero under Lean 4.19.0 with only `propext`, `Classical.choice` and `Quot.sound`. The geometric hypotheses, choice of representatives, incidences, shattering and counts remain hand proofs.

[Exact arithmetic](incidence.py) tests a square plus triangles of three different sizes. It checks 7,497 hits, 9,700 miss comparisons and 78 equalities at the threshold, including fractional columns and coefficients of magnitude $`10^{30}`$. These examples test the inequalities at one finite set of prices.
