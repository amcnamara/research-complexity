# More missing inputs force more readings of the surviving gates

**ADVERSARY · [signed](../../../../../../OBLIGATIONS.md) · author candidate.** The [one-scalar obstruction](levels.md) at `80a76ebb24d09141a8062a15e48867dd795acd4f` forbids a cheap repair through a smaller scalar core. A parent could also read internal wires. Here is a quantitative test for several such readings. It gives a simultaneous deletion rule for a class of cuts of the actual graph. The unrestricted rates for $G$ and $V$ stay **Open**.

## Result for a block of gates

Write $`N=m+1`$, $`D=\binom N2`$ and use the same spin support $h$ as in [the scalar result](levels.md). Consider any exact identity on all real prices

```math
 h(w)=F(Aw,H(T(w))),\qquad T(w)=Bw+g(Aw),\qquad H:\mathbb R^d\to\mathbb R^p . \qquad (4)
```

Here $`A,B`$ are linear, $`g,F`$ are finite continuous piecewise affine and $H$ can be arbitrary. Put $`r=\mathrm{rank}(A)`$. Let $e$ be $D$ minus the **maximum** rank of the linear part of $T$ on an open cell. In particular $`e\ge D-d`$ if the input list is short. Then for an absolute $`c\gt0`$ and all large sizes,

```math
 p+1\ \ge\ c\min\left\{ e^{1/4},\left(\frac{D}{r+1}\right)^{1/8}\right\}. \qquad (5)
```

For bounded $p$, either some open cell restores all but boundedly many independent price directions, or the outside readings alone cost order $D$. The scalar result is sharper for $`p=1`$, where even one missing direction suffices.

In any topological order of a signed graph, choose a contiguous block. Write each binary maximum as one input plus the positive part of the difference. Substitute linear maps. Let $T$ be the vector of block gaps before adding contributions from positive parts **inside** the block. These inputs include the raw terms and all contributions from earlier gates. The dimension $p$ can be taken to be the rank of the joint coefficient matrix from the block positive parts to all later gaps and the output. Factor that matrix through $p$ scalars. The block, followed by the first factor, supplies $H$. The raw rows of gaps outside the block and the final raw row give $A$. Thus with $R$ outside maxima, $`r\le R+1`$. Any additional linear output from the change of gradient coordinates is absorbed in the final raw row. This argument counts each gate once and imposes no depth, sign, sparsity, description size or fan-out restriction. The same test applies to a redesigned graph and to the exact homogeneous limit for bounded absolute error everywhere.

## Derivation

Suppose the ratio of the left side of (5) to its minimum on the right tends to zero along a sequence. Set $`l=p+1`$ and $`\eta=(3(r+1)/N^2)^{1/4}`$. Then

```math
 l^4=o(e),\qquad l^2\eta=o(1),\qquad l^2=o(\sqrt N).
```

The argument includes constant $l$. First choose the reference as in [the averaging argument](levels.md#choose-the-reference-and-the-prices), transporting all maps by its sign change. Put $`W=\ker A`$, $`U=W^\perp`$. There are at most $`\eta^2 N`$ exceptional stars, and at every good star $i$ the all-ones incident vector $`v_i`$ satisfies $`\lVert P_U v_i\rVert\le\eta\sqrt N`$. Give the exceptional vertices disjoint groups of five good signs and take singleton groups for leftover good signs. In each group an exceptional sign is always completed by majority.

Use the price $`w_0`$ from that construction, with weight one on the good clique and $`N/20`$ on the five links of each exceptional vertex. Add an arbitrary perturbation of absolute sum below one putting $`w_0`$ inside an open cell for $T$. Write $K$ for the kernel of its linear part, so $`\dim K\ge e`$. Importantly, the same local change of $T$ applies at every price in $`w_0+W`$, since $g$ sees only $`Aw`$. The choices below can now depend on $K$.

### Select switches controllable by the missing directions

We will fix all but $l$ good signs, with one free sign per chosen group and the indicated majority completions. Away from the free signs only $`O(l^2)`$ good signs will be negative. On this finite family **every** pattern will be uniquely preferred by some price in $K$.

A group has at most 32 states and default state all plus. For a tuple $x$ of group states, let $`v(x)`$ be the completed spin product vector. The functions

```math
 x\longmapsto \langle z,v(x)-v(\mathbf{+})\rangle,\qquad z\in K
```

form a space of dimension $`\dim K`$ by [full affine span](levels.md#why-the-winning-vectors-span). Each is a sum of terms depending on at most two groups. Fix a sufficiently large absolute integer $C$ and set $`b=Cl^2`$. Choose an inclusion-minimal set $J$ of groups on which the restricted dimension, setting all others to default, is at least $`2048 b^2`$. Such a set exists eventually. There are at most $`32|J|+32^2\binom{|J|}2`$ nonconstant degrees of freedom, so $`|J|\ge b`$.

For each of $b$ distinct indices $`i\in J`$ choose a nonzero restricted function $`f_i`$ vanishing whenever group $i$ is at default. This is possible since restriction to $`J\setminus\{i\}`$ drops dimension. Each has a nonzero witness on $i$ and at most one other group, by the expansion into constant, single-group and two-group variations about default. Keep the union of these witnesses and the $b$ indices. Set all other groups to default. We now have at most $`2b`$ groups. Each $`f_i`$ still has positive norm. Rescale it to have second moment one under independent uniform states of the retained groups.

Each $`f_i`$ consists of a term on $i$ and terms on $`i,j`$ with $`j\ne i`$, since the terms avoiding $i$ in the expansion vanish. Center each pair term over $j$, absorbing its mean into the term on $i$. Conditional on $i$ the centered terms are independent. The sum of their second moments, averaged also over $i$, is at most one. Let $`b_{ij}`$ bound the absolute change in $`f_i`$ when only $j$ changes, taking the largest such change, and put $`b_{ii}=0`$. The maximum square of a pair term is at most $`32^2`$ times its second moment, so

```math
 \sum_j b_{ij}^2\le 4\cdot32^2 . \qquad (6)
```

Some state at $i$ gives conditional second moment at least one. Connect the default to it by at most five single-sign flips. The triangle inequality in the other variables' $`L^2`$ space gives a step with difference $`Y_i`$ of norm at least $`1/5`$. Fix this step for each $i$. This difference is a constant plus independent centered contributions, one per other group. Each contribution has fourth moment at most 32 times its squared second moment. Expanding the fourth power of the centered sum leaves only fourth moments and six times products of pairs of second moments. Thus $`\mathbb E Y_i^4\le 256(\mathbb E Y_i^2)^2`$, using $`(a+b)^4\le 8(a^4+b^4)`$ for the constant. Cauchy–Schwarz on the event $`Y_i^2\ge\mathbb E Y_i^2/2`$ gives probability at least $`1/1024`$.

Choose one common tuple of states with at least $`b/1024`$ such successes by averaging. Each has contrast at least $`\delta=1/10`$ in absolute value. Choose $`2l`$ of the successes uniformly without replacement. By (6), among $M$ successes the total off-diagonal sum is at most $`64M\sqrt M`$. Each ordered pair is selected with probability $`2l(2l-1)/(M(M-1))`$. For sufficiently large fixed $C$, some sample has total at most $`2l\delta/16`$. Delete indices whose row plus column sum in that sample exceeds $`\delta/4`$. At least $l$ remain. Keep exactly $l$. Both sums for each survivor are at most $`\delta/4`$.

Let the chosen groups independently take the endpoints of their chosen steps. Leave all others at the common tuple or default as appropriate. Given a target pattern, orient each chosen $`f_i`$ by a sign so its target endpoint wins at the common tuple. Correcting one wrong switch increases its own oriented function by at least $`\delta-2(\delta/4)`$ by the row bound, and costs at most $`\delta/4`$ across the others by the column bound. Thus the sum uniquely selects the target. Each such sum is the restriction of a score from $K$ up to a constant. This proves the switch assertion with no claim about words outside the selected family.

### Find a simultaneous tie in the fixed slice

Write $I$ for the $l$ switch vertices and $`J_0`$ for the other good vertices. Write $`\beta_i`$ for the prescribed fixed signs on $`J_0`$, and $`a=|J_0|=N-o(N)`$. For $`\alpha\in[-1,1]^I`$ replace the unit clique weights as follows, keeping every other term including the small perturbation. Denote the change by $`d(\alpha)`$.

| Endpoints | Replacement weight |
|---|---|
| $`i,j\in J_0`$ | $`\beta_i\beta_j`$ |
| $`i\in I,\ j\in J_0`$ | $`\alpha_i\beta_j`$ |
| $`i,j\in I`$ | $1$ |

Use the actual price $`w(\alpha)=w_0+P_W d(\alpha)`$. Here the adjustment in [equation (3)](levels.md#choose-the-reference-and-the-prices) is unnecessary. We need a face, with no prescribed scalar value.

The error $`P_U d(\alpha)`$ has norm $`o(\sqrt N)`$ uniformly. Indeed let $`B_0`$ consist of the switches and the negative fixed signs, so $`|B_0|=O(l^2)`$. Off pairs internal to $`B_0`$ and edges from $`B_0`$ to exceptional vertices, the change is a sum of stars at $`B_0`$ with coefficients of magnitude at most two. Thus its projection norm is at most

```math
 O\left(|B_0|\eta\sqrt N+|B_0|+\sqrt{|B_0|\eta^2 N}\right)=o(\sqrt N).
```

The same estimate holds for each coefficient $`d_i=\partial d/\partial\alpha_i`$ by differencing the two endpoint arrays. In particular all absolute star errors are $`o(N)`$.

Orient a winner by global reversal to have at most $`a/2`$ mismatches on $`J_0`$. Correcting them gains at least $a$ per mismatch within $`J_0`$ and costs at most $`2l+N/10+o(N)`$ per mismatch elsewhere, including the small initial perturbation. Thus the fixed signs are correct. Each exceptional sign follows its majority, since the gain from a correction is at least $`N/10-o(N)`$. Finally, on a boundary facet $`\alpha_i=\pm1`$ every winner has that sign at $i$. A correction with all other signs held fixed gains $`2a`$ on the fixed vertices, against at most $`2l+N/10+o(N)`$ elsewhere. These comparisons are with legal rival words even if the rival has a wrong majority.

For a pattern $x$ the slope in parameter $`\alpha_i`$ is $`\langle P_W d_i,v(x)\rangle`$. After subtracting the same linear function of $`\alpha`$ from all scores, these slopes are

```math
 a x_i+o(N) \quad\text{uniformly in }i,x . \qquad (7)
```

Indeed the ideal term is $`a x_i`$. Subtract the error slope $`-\langle P_U d_i,v(x_*)\rangle`$ at a fixed pattern $`x_*`$. Any two patterns differ on at most $`2l`$ vertices. More precisely, $`d_i`$ differs from one full star on $`O(l^2+\eta^2N)`$ edges by at most two, so $`\lVert P_U d_i\rVert=O(\eta\sqrt N+l)`$. The remaining error is at most $`O(l\eta N+l^2\sqrt N)=o(N)`$. This extra estimate avoids multiplying an unspecified small error by a growing number of switches.

Minimize the maximum of the adjusted scores minus $`u\cdot\alpha`$ on the parameter cube, with $`\lVert u\rVert_\infty\lt a/4`$. Choose $u$ outside the finitely many proper affine spans of subsets of the adjusted slopes. A minimum exists. At a boundary point, moving inward in one boundary coordinate decreases every winning score after tilt by (7), so the minimum is interior. The convex hull of the adjusted winning slopes contains $u$, since otherwise a separating direction decreases all winners, and the finite list of strict losers stays below for a small step. By the choice of $u$ the winning slopes affinely span dimension $l$. Subtracting a common slope leaves their differences unchanged.

### Read the winners through the same core

Let $w$ be this minimizing price $`w(\alpha)`$. Pick $`l+1`$ winners having affinely independent slopes there. For each winner $j$, take a selecting direction in $K$ from the switch assertion. A sufficiently small positive multiple $`z_j`$ exposes that winner uniquely at $`w+z_j`$, since other patterns have lower secondary scores and all other gradients were strict losers. Simultaneously stay inside the chosen preprocessing cell in the sense that the local formula for $T$ holds. These choices are for testing the same graph.

Vary $y$ over a small open neighborhood of zero in $W$. Each winner stays unique. All the $`T(w+z_j+y)`$ coincide because the $`z_j`$ lie in the kernel of the same linear part. For each $j$, $`A(w+z_j+y)=A(w+z_j)`$ is fixed throughout this variation. The tuple of true scalar values is affine in $y$ and has rank at least $l$. Indeed its differences have rank $l$ already on the parameter directions $`P_W d_i`$ in $W$.

But this tuple belongs to the image of the single map

```math
 b\longmapsto \big(F(A(w+z_j),b)\big)_j,\qquad b\in\mathbb R^p .
```

That image is contained in a finite union of affine spaces of dimension at most $p$. These cannot cover a relatively open set of dimension at least $`l=p+1`$. This proves (5). Neither independence of different graph evaluations nor regularity of the internal answers is assumed. The tuple argument charges the dimension of one shared answer at each $y$.

## What this deletes, and where it fails

Here is the costed test on the [record inequality](../../../../SPRINT.md#the-test-at-a-hard-length). At one price $q$ exposing a face $Q$ with $`P(Q)=C_{m-k}`$, take a contiguous block containing all ties, in any topological order. It may contain strict gates too. Use the original binary coordinates here, or include the affine coordinate correction when transporting the test.

Every gate outside is strict. Differentiate the entire graph at $q$ on $`P^\top u`$, choosing the winning slot at each strict gate and the larger derivative at every tie, once per physical label. By induction this is a single graph on all real $u$. The directional derivative of the finite maximum is the maximum of the derivatives of its winners, hence the result is $`h_Q(P^\top u)=h_{m-k}(u)`$. There are zero new maxima. At most $`M-R`$ remain from the original $M$ gates, since even the strict gates inside the block can be removed. Keep just $R$ for the following guarantee.

By (5), for an absolute $C$, either

```math
 e\le C(p+1)^4
 \quad\text{or}\quad
 R+2\ge \frac{D}{C(p+1)^8}. \qquad (8)
```

The first alternative refers to one open cell of the **original** input to the block. The second is a deletion on one legal child. For example, suppose $`k=O(\log m)`$, $`p+1=O(\log^{1/8}m)`$ and $`e/(p+1)^4\to\infty`$. At records tending to zero for $`f(m)=m^3/\log_2^2(2m)`$, the required number is at most $`3kM/m=o(D/\log m)`$, since the log denominator decreases on restriction. The second alternative pays it. For cubic records, bounded $`p,k`$ and diverging $e$ suffice. The same latter test beats the first diverging benchmark in the brief. These are conditional criteria for a choice at every sufficiently large putative record. The guaranteed $`\Omega(D/(p+1)^8)`$ alone does not pay $`AkM/m`$ for arbitrary polynomial degrees or a fixed fraction at the counting scale.

**An explicit escape.** At a generic price in the relative interior of the chosen normal cone, let $b$ be the strict count inside the block and $f$ the affine dimension of $Q$. The rank of the input to the block on the actual strict prefix cell is at most $`f+b`$. To see this, resolve gaps in the block in order. This multiplies its input rows by an invertible unit lower triangular matrix. Each tied row vanishes on the normal span by the generic choice avoiding all nonidentically zero formal rows there. Only the $b$ strict rows can add rank beyond the $f$ tangent directions. The input rank on **another** prefix cell can be much larger. Changing a single formal prefix choice changes the input matrix by rank at most one, since its entire effect with every other choice fixed factors through one scalar gap. Telescoping between two resolutions proves that some common realized prefix cell differs in at least

```math
 D-e-f-b
```

positions, whenever this is positive. At a persistent prefix tie take a resolution for the whole open cell. This counts changed choices, allowing a tie there, with no claim of additional deletions at $q$. In particular when $`p=1`$ and $`R=o(D)`$, the proof of the scalar result forces $`e=0`$.

For $k$ fixed zero labels, $`D-f=D_m-D_{m-k}`$. For a register $`L=U-\sum_i a_i x_i`$ with at least three nonzero coefficients in the full list of $m$ variables, the face $`L=0`$ has $`D-f\ge m+1`$. Indeed $L$ and its products by each variable vanish there. After reducing squares, a dependence would give $`L(c_0+\sum_j c_j x_j)=0`$ identically, indexing all variables here. If $`l_i`$ are the coefficients of $L$, the pair equations are $`l_i c_j+l_j c_i=0`$. The ratios on three nonzero positions must be zero, then all variable coefficients and finally $`c_0`$ vanish. This tests precisely the extra inputs that a proposed scalar repair might restore.

Covering all ties may leave few outside gates, a block can restore full rank elsewhere, and its output rank can be large. Interleaving lets the parent send fresh values back into surviving gates. The block argument then includes those intervening gates and uses the resulting input and output ranks. Nothing proves the existence of a block avoiding all these escapes in a minimum circuit. Arbitrary redesign remains legal. There is no application here to unrestricted pairs of lifts.

## Checks and comparison

[Switches.lean](Switches.lean) checks the trimming bound and the strict improvement from correcting a wrong switch, given the row and column bounds. Both declarations on Lean 4.19.0 with trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [switches.py](switches.py) uses 12 spins, three active choices and a five-sign majority. It tests three interacting private scores on all eight patterns, checks the common outside readings, and compares all 2,048 gradients for the four ties and separate selections. The three common variation directions give affine rank three. This fixture supplies its own weights. The selection argument, geometry, dimension estimate and applications are hand proofs. No independent review is claimed.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-adversary
python3 -B "$d/switches.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Switches.lean"
)
node graph/github_math.cjs "$d/readings.md"
```

The [separate readings result](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/third-reading/transfer.md) at `5049eb21ccac340be489a984503c9ca0897e24a8` and the [joint rank report](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-072327-remaining-slopes.md) at `db169f5c08f1d52744c9f00d54aee87625a079f4` permit several fixed linear readings of rank missing a fixed fraction, with stronger lower bounds in their settings. Here a single map can miss a vanishing fraction of inputs and change with the outside readings. The argument depends on the number of answers returned. I also searched for private functions, disjoint restrictions, sensitivity, rank cuts and arbitrary features in the index collections described in the [source comparison](levels.md#comparisons-and-verification). Priority remains open.
