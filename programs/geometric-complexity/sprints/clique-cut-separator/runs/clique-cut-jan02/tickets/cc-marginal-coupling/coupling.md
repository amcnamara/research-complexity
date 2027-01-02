# The cost of coupling overlapping views through common marginals

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · candidate on the [full signed promise](../../../../MODEL.md). **Private real lifts can be large and their choices can depend on the actual bits. The following way of sharing them still requires more than quasipolynomial cost.** The restriction is on which variables can be shared and which raw fields each private lift reads. It does not bound the number, order or precision of the common moments.

## Model and result

Write $Y$ for the decoded pairs of the $3r$ labels and $q$ for a measure on $r$-masks with those pair readings. Use a single real vector $w$ in all blocks. At a corner ask for one feasible $w$ and private witnesses for every block at that same $w$.

* Direct inequalities and equations can be arbitrary affine functions of **all** the signed input bits and $w$. Write $`s_0`$ for their inequality count.
* Block $j$ observes both complete fields on a fixed set of edges. Given these bits it can use any polyhedral test on **all decoded pairs** $Y$ and $w$, with private real variables, $`s_j`$ inequalities, free equations and unbounded fibers. Even choosing a different polyhedron for every observed bit pattern at no cost is allowed in this lower bound. The block can linearly compare all of $Y$ to all of $w$, including entries seen by other blocks.
* For completeness there is an affine assignment $`w(q)=w_*+\sum_A q_A u_A`$ that works for **every generating measure** of the required integer arrays, at every encoding. It suffices to have one such assignment per fixed mass. It can record arbitrary joint statistics, including any subset of the full marginal tables, or any other functions of the mask in expectation. The private choices need no such representation. A purported solution need never find a law. At a forbidden corner **every** choice of all variables must fail.

Take $`s=s_0+\sum_j(s_j+1)`$. The extra one counts blocks even if their free equations depend on bit patterns. For an ordinary affine lift partitioned this way, blocks with only equations eliminate to direct equations. Then $s$ is at most twice the physical inequality count. Cube bounds can be included or added at cost $2N$.

**Claim.** If every private block omits the raw fields of at least $`\epsilon\binom{3r}2`$ edges for fixed $`\epsilon\gt0`$, then for all sufficiently large $r$

```math
                    s\ \ge\ \exp(\Omega_\epsilon(r/\log r)).        \qquad (1)
```

If each block sees raw fields only on edges incident with at most $`\lfloor r/16\rfloor`$ anchors, the conclusion strengthens to $`\exp(\Omega(r))`$. Blocks can overlap arbitrarily. Additional unrestricted shared variables are treated [below](#additional-shared-variables).

At a violating input each block might reject a different proposed statistic vector. The proof produces a **single signed measure** whose common vector works in every block if the cost is too small. It simultaneously passes the dense direct rows. Only the private witnesses can then differ. One negative cut remains, four bits from a genuine tie at the same mass and singletons. This is a failure at a binary input.

## What has to be hidden

Use the [face construction](faces.md) at `dcfbbe83a916dd0e71924ed84f5ec98a252b0b6c` with $m$ variables, $`B=2^{r^3}`$ and the notation there. Cuts $`S_x`$ select all markers and the true literal labels. Give variable $i$ one distinguished positive literal label. For $`y\in\{0,1\}^m`$ let $`D_y`$ contain those distinguished labels with $`y_i=1`$, completed by a fixed prefix of fillers to size $r$. All these masks contain a common pool of $r-m$ fillers. Fix two such fillers and two markers for a trade $`\Delta`$ of loss one. For each variable use the two fixed trades $`E_{i,b}`$ of (2) in the face construction, reading $`\mathbf1[x_i=b]`$.

Say a trade is hidden from a block if all four edges are unobserved as raw fields. We need the following for each block, with its own subset $J$ of at least $h$ variables.

1. Both trades $`E_{i,b}`$ are hidden for each $`i\in J`$.
2. One hidden trade $`\Delta'`$ uses two markers and two common fillers.
3. Every distinct $`i,j\in J`$ has a hidden trade $`E_{ij}`$ of loss $`x_i x_j`$, using a positive copy of each variable and two fillers.

These conditions cost only a logarithmic factor in the number of variables for dense omissions, as shown [later](#placing-the-trades). They describe edges whose **decoded** values remain available. A block can impose any number of linear consistency equations on those readings.

## One deficit for all blocks

Use the disjoint pairs of subsets $(x,y)$ of $[m]$, identified with their indicators. Write $`D=D_y`$. In $D$ swap the fixed two fillers into the fixed two markers and take the [signed trade](../cc-adversary/repairs.md#three-neighboring-arrays) $`M_D=\delta_D-\delta_{D_1}-\delta_{D_2}+\delta_{D_{12}}`$ at `e2fb753a16d674711b5401492d15a6cb9fa3ff22`. It has array $`\Delta`$ independently of $y$. With $`V_x`$ the fully fixed measure of (2) in [faces.md](faces.md), take

```math
 Q=V_x-M_D,\qquad Y(Q)=H+B^{11}\sum_i E_{i,1-x_i}-\Delta .          \qquad (2)
```

The sole negative atom is $D$, of weight $-1$. Its three swap partners are tight at $x$. This point has loss $-1$ on $`S_x`$ while every other cut stays strictly positive, by the reserves in [faces.md](faces.md) and the unit trade formula. The corresponding tie and positive neighbor use $`V_x`$ and $`V_x+M_D`$. All pairs are positive. Use positive fields for the multiple of $B$ in (2), with the signed units applied in the corresponding low bits. The two neighbors of the tie differ from it in four bits each. There is room for arbitrary common cancellation bits at levels one through $r+2$ on every edge.

Use $w(Q)$ as the proposed common vector even though $Q$ is signed. The [order argument](order.md#how-a-failed-inequality-induces-a-fixed-order) at `023b8bd3d70fe2396806abc6087c2fd1957843f0` works unchanged for direct rows. Indeed $`|D_z\cap S_x|=|z\cap x|`$. Every one-hit column has reserve at least $`B^{10}-1`$ at $Q$, enough for all single and double digit repairs. The fixed mass is the same for every row. Thus for $`s_0\lt 2^r`$ fix the cancellation bits once so each direct inequality can fail on at most $`3\cdot2^{3m/2}`$ disjoint pairs. Equations hold automatically.

## Common columns for one private lift

Fix one block and its set $J$. Write $`I=[m]\setminus J`$. Freeze disjoint $`x_I,y_I`$. Its observed bit pattern on (2) is now **constant**, by property 1. Let $a$ be the partial assignment fixing $`x_I`$. For each column $z$ extending $`y_I`$, build a genuine measure $`P_z`$ with those same observed bits, independently of $`x_J`$. Set $`t=B^6`$ and use the following hidden trades.

```math
 T_z=\Delta'-\sum_{i\in J}z_i E_{i,1}
           +\sum_{i\lt j,\ i,j\in J} z_i z_j E_{ij}.
```

On every completion the loss of $`T_z`$ equals $`g(|z\cap x|)`$, since the fixed parts are disjoint. Start with $`V_a+4t\delta_{D_z}`$. Require

```math
             Y(P_z)=Y(V_a)-\Delta+\Delta'+4t T_z .                 \qquad (3)
```

The needed correction $`-\Delta+\Delta'+4t(T_z-v_{D_z})`$ has zero loss on every completion. Use (1) in [faces.md](faces.md) on this restricted family. The correction uses only masks in $`\mathcal T_a`$, has coefficients of magnitude at most $`d!\cdot O(tr^2)\lt B^7`$, and fits the reserves. Thus $`P_z`$ is nonnegative, contains at least $4t$ units at $`D_z`$ and is supported otherwise on $`\mathcal T_a`$. Off $`\mathcal T_*`$ all its weights are at most $`2B^{12}`$, and on that set at most $`2B^{14}`$. All columns have the same mass and singletons as $Q$, and integral pairs. Their observed entries equal those of (2). Copy the very same bits on them.

Fix one feasible private lift of each of these column points with its true common vector $`w(P_z)`$. This is allowed because the generating measures are genuine. The column lifts are fixed **before** choosing any remaining row bits or a separating inequality.

## The two integral repairs

Suppose this block excludes $`(Y(Q),w(Q))`$ at the common observed bits. The projection is a polyhedron, so choose a valid affine reading $L$ strictly negative at this point and nonnegative throughout the projection. Abbreviate $`L(Y(q),w(q))`$ to $L(q)$ and put $`s_z=L(P_z)`$. For **every** column $z$ meeting $x$ once we claim

```math
            B^{-3}s_z\lt B^{-6}s_y .                               \qquad (4)
```

Put $`e=B^{-3}`$, $`c=B^{-6}=1/t`$ and $`\beta=e-c`$. Use the signed trade $`M'_D`$ for $`\Delta'`$ with the same starting mask $D$. Its two fillers exist in every such $D$. Consider the measures

```math
 R=(1+\beta)Q+cP_y-eP_z,\qquad
 R_\nu=R+(\beta-\nu)M'_D\quad(\nu=0,1).
```

**Nonnegativity.** All subtractions except at $D$ are on masks tight at $x$. This includes the entire support of $`P_z`$ because $`D_z`$ hits once. At $D$, the weight is at least $`-(1+\beta)+4ct+\beta-\nu\ge2`$. At any tight mask outside $`\mathcal T_*`$ the base contributes at least $`B^{10}-1`$, the column subtraction costs at most $`2B^9`$, and the rounding costs at most one. On $`\mathcal T_*`$ the corresponding bounds are $`B^{14}-B^{13}-1`$, $`2B^{11}`$ and one.

**Integrality.** Subtract (2) from (3) and substitute. The only possible fractional trade cancels exactly.

```math
 Y(R_\nu)-Y(Q)=\beta B^{11}\sum_{i\in J} E_{i,1-x_i}
                         -\nu\Delta'+4 T_y-4B^3 T_z .              \qquad (5)
```

All terms are integral and hidden. Mass and singletons are unchanged. Every array in this argument fits the fields since its maximum entry is at most $`2^{3r} B^{14}+O(r^2 B^{11})`$, well below $`2^{dJ}`$ where $J$ in this exponent denotes the grid parameter. Use the original bits on observed edges, and any valid encoding on the others.

Completeness gives $`L(R_0),L(R_1)\ge0`$ at the **same** observed bits. Their convex average with respective weights $`1-\beta,\beta`$ gives $`L(R)\ge0`$ by affinity. Since $`L(Q)\lt0`$, this is (4). The proof requires validity only for the two integer repairs. In particular there is no assumption of correctness at a fractional input or of any lower bound on separation margin.

## From private choices to physical inequalities

For the fixed bit pattern the block has $`s_j`$ inequalities. Their nonnegative slacks $`h_i(z)`$ at the chosen column lifts, together with one constant coordinate, are **common scores** on columns. By Farkas' lemma, eliminating the private variables, every valid $L$ above has

```math
             s_z=\sum_i \lambda_i h_i(z),\qquad \lambda_i\ge0.
```

Indeed lift the affine reading to the private polyhedron. Validity gives a nonnegative combination of its slacks plus a nonnegative constant and equation terms, and those equation terms vanish on the chosen lifts. This holds even for unbounded fibers. There is no common choice of the multipliers required across failed points.

If $`s_j+1\le B^3`$ then some single physical score, possibly the constant, ranks $y$ above every one-hit competitor. Otherwise for each $i$ choose such a competitor $z$ with $`h_i(z)\ge h_i(y)`$. By (4),

```math
       B^{-3}\lambda_i h_i(y)\le B^{-3}s_z\lt B^{-6}s_y .
```

Summing contradicts $`s_y\ge0`$. With no one-hit competitor the desired ordering holds vacuously.

There are $`3^{|I|}`$ frozen disjoint pairs outside $J$. For each, [the order count](order.md#an-order-count) limits one score to $`3\cdot2^{3|J|/2}`$ disjoint pairs inside. Writing $`\rho=3/2^{3/2}`$, the fraction of all $3^m$ disjoint pairs excluded at the proposed vector by this block is at most $`3(s_j+1)\rho^{-|J|}`$. Direct rows together exclude at most $`3s_0\rho^{-m}`$. If $`3s\lt\rho^h`$ the union misses a pair. All private witnesses for this pair coexist since they share only the fixed inputs and the **same** $w(Q)$. That would accept a forbidden corner. Larger costs excluded earlier already satisfy the bound.

## Placing the trades

**Anchors.** Take $`m=\lfloor r/4\rfloor`$. Give each variable its own two opposite literals, one marker and two fillers, the latter in the common pool. The two orientation trades use these literal labels respectively, with the same marker and fillers. All other labels can be fillers. Each block loses at most one group per observed anchor. Take $J$ to be all untouched groups. Any two surviving variables give a hidden constant trade using their markers and one filler each. Each product uses the two positive literals and one filler each. Thus $`h\ge m-\lfloor r/16\rfloor`$ works, proving the anchor claim.

**Arbitrary dense omissions.** Write $k=3r$ and fix $`0\lt\epsilon\le1`$. For the graph of omitted edges of any one block there exists a constant $`p=p(\epsilon)\gt0`$ with the following property. After deleting at most $`\epsilon k/16`$ labels, a uniformly sampled ordered quadruple of distinct remaining labels supports all four prescribed trade edges with probability at least $p$. Indeed the remaining graph has average degree at least $`\epsilon k/3`$ for large $k$. On $v$ vertices with adjacency matrix $A$ and average degree $a$, the sum of squared entries of $`A^2`$ is at least $a^4$, by Cauchy twice on common-neighbor counts and degrees. This counts closed walks of length four. Repeated vertices account for $`O(k^3)`$ walks. Relabel the four cycle positions to put its edges in the prescribed order.

Let $`L=\lceil C_\epsilon\log k\rceil`$ and $`m=\lfloor\epsilon k/(32(2L+12))\rfloor`$. Place all roles below uniformly without replacement among the labels. Unassigned labels are fillers. Use disjoint roles within this list for every variable.

* Two orientation trades use one literal of each sign, two markers and four fillers, eight labels total. Use the positive endpoint as the distinguished data label.
* A candidate constant trade uses two further markers and two common fillers. These can be included in the common pool since $`2m\le r-m`$.
* At each of $L$ indices put one additional positive copy of the variable and one filler. A product trade for a pair at that index uses the two positive copies and the two fillers at that index.

At most $`\epsilon k/16`$ labels are used, leaving ample fillers. Test one block. When exposing just the orientation roles in sequence, the conditional chance that both trades of a variable are hidden is at least $p^2$. With probability $`1-\exp(-\Omega_\epsilon(m))`$ at least $`p^2m/2`$ variables succeed. For example, for the success count $Z$ condition successively to obtain $`\mathbb E 2^{-Z}\le(1-p^2/2)^m`$ and apply Markov's inequality. Likewise the chance of having no hidden constant is at most $`(1-p)^m`$.

A pair is bad when all $L$ product trades fail. Put $`u=\lceil p^2m/16\rceil`$. For any fixed matching of $u$ pairs, its $uL$ trials use distinct labels. Exposing these roles alone, the probability of all failures is at most $`(1-p)^{uL}`$. There are at most $`m^{2u}`$ such matchings. Choose $`C_\epsilon`$ so that $`m^2(1-p)^L\le1/2`$. Outside probability $`2^{-u}`$ a maximal matching of bad pairs has size less than $u$. Delete its endpoints from the successful variables. Every remaining pair has a hidden trade. This gives $`h=\lfloor p^2m/4\rfloor`$ for large $k$. The matching argument allows the same copies to be used for different pairs.

These are separate estimates in one random placement. A union bound over at most $`\exp(c_\epsilon m)`$ blocks leaves one placement satisfying all of them for a sufficiently small positive $`c_\epsilon`$. More blocks already cost that much. Combined with $`3s\ge\rho^h`$ this proves (1). Randomness is used only to prove existence of a fixed family of test points against a fixed design.

## Additional shared variables

One consequence allows shared coordinates chosen with **no** prescribed dependence on a law. Suppose besides $w$ there are $b$ such coordinates, with all constraints involving them grouped into $q_0$ anchor blocks of at most $a$ anchors each. Dense direct rows may still use all bits and $w$. If $`a(b+1)\le\lfloor r/16\rfloor`$, testing all subfamilies of at most $b+1$ blocks with their own copies of the extra coordinates preserves feasibility for each fixed $w$. Indeed their projections onto the $b$ coordinates are convex, so this follows by Helly's theorem. Equivalently a finite infeasible subfamily gives a positive dependence of at most $b+1$ projected half-space normals including the signs of equations, by Farkas' lemma.

Count each combined block with all its private inequalities and the same observed bits on the union. The anchor result forces

```math
      s_0+(1+s)(1+q_0)^{b+1}\ \ge\ \exp(\Omega(r)).
```

For polynomially many polynomial-size blocks on $`O(\log r)`$ anchors, the number of freely shared coordinates must be $`\Omega(r/\log r)`$. This includes taking $w$ empty. It charges the dimension **beyond** a true affine marginal assignment, even in a representation that shares arbitrarily many such statistics.

## Scope and verification

**Where the assumption enters.** Equations enforcing agreement of true moments across different overlap patterns, even including every pair in every block, are covered. Completeness at the common columns and at both perturbed measures has to work with the same affine assignment rule for the shared coordinates. A method accepting one specially selected representation per genuine input can avoid that rule. A private block reading all input fields jointly can also escape (1). If a block is granted all decoded pairs and an arbitrary convex test of unlimited size, exact cone membership already works. The count here is for paid polyhedral descriptions.

This is separate from the [rational menu bound](../cc-marginal/responses.md) at `125ae3fe26baeee2251eb28a328cbb9bd4f53d3f`. No menu, degree bound, measured probability of success, iterative deletion or proper-length hypothesis appears. The positive control remains the [reflection product](../cc-marginal/packed.md#matching-controls-on-the-product-family) on its restricted family. There each simultaneous tuple itself is realized, so independent convex mixing gives a joint measure. A convex product with equality of local projections alone provides no such assertion over the full domain. The earlier [repairs](../cc-adversary/repairs.md) gave common moments for local genuine completions omitting edges. Here **every** block can see the decoded defect and test those moments in its own lift. The loss is exposed by a common order on lifted columns, with the same signed shared vector for all blocks.

No positive or negative answer for unrestricted $p$ follows. The tests leave the free gap unconstrained, keep the original common winner and use actual ties and strict losses. A full solution must cover every encoding of every mixture including zero and reject negative entries too. All observations used in the lower bound occur on the stated finite grid. Coefficient precision and generation time were unrestricted for the proposed separator. Enumerating the measures in the proof is expensive and supplies no uniform upper bound.

[Coupling.lean](Coupling.lean) checks the averaging identity, both reserve implications, the strict slack comparison and extraction of a single physical score from nonnegative multipliers. Lean 4.19 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [coupling.py](coupling.py) uses the [exact incidence checks](faces.py) at $r=5$ for nine signed points, 16 common columns, 16 comparisons and both integral repairs in each comparison, with three cancellation patterns. The first draft tested a redundant low-bit condition on unobserved entries. Equation (5) can change them by four. The replay requires exact integral entries there and bit equality on every observed edge. It also checks equality of the averaged measures, including the hidden statistics. The existence of a placement, the full separation argument, the asymptotic estimates and the Helly consequence are manual. No independent review is claimed.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-coupling
python3 -B "$D/coupling.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Coupling.lean")
```

**Comparison.** [Atserias and Kolaitis, 20 September 2020, Theorem 4](https://arxiv.org/pdf/2009.09488v1#page=33) characterize the local-to-global consistency property by acyclicity in their positive semiring setting. That property quantifies over supplied relations. The present bound concerns implicit witnesses, unrestricted private real lifts, and the cost of enforcing **cut signs** even with the decoded pairs available. The [prior observation bound](../cc-adversary/slots.md) at `9cd78648e89e0183a125fb7d30eaf6f0ab508d8a` constrains the global span of projected readings. That span can be full here. I checked the shared search on marginal consistency, [the earlier rectangle comparison and offline snapshots](order.md#checks-and-attribution), the above consistency paper and its references and citations under arXiv 2009.09488. I found no separate publication identifier for that edition in the local records. The placement, reserves and private-block comparisons are deductions here. Priority remains open.
