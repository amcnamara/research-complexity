# The same k rows can be compulsory for every silent set

**SILENT · [faces](../../../../../../OBLIGATIONS.md) · author candidate.** There is a stronger obstruction than the [outer counterexample](overlap.md). It applies to the unrestricted pair model by a paid change of presentation and bodies. It leaves both size questions open.

## Statement and consequence

Write $`D=D_n`$, $`r=\lfloor\log_2 n\rfloor`$, $`k=2^r`$, $d=n-r$ and $`U=U_n`$ as in the [brief](../../../../SPRINT.md). A center $w$ is any vector on the $D$ coordinates supported on $d$ singleton positions, each nonzero entry $`\pm1`$. Write $T$ for the omitted labels and $a$ for the visible assignment given by the signs. The face $`F_w=U^w`$ is the complete tagged simplex on the set $X$ of $k$ completions, by private tags as proved in [the first comparison](overlap.md#scope-of-the-counterexample). Centers need no tag prices.

**Theorem.** For all sufficiently large $n$, take **any** admissible pair $R,Q$ in (1) of the brief, with positive and negative lifts of $`b,a_0`$ inequalities respectively. There is a change of pair with the following properties.

* The new pair $`R_*,Q_*`$ satisfies (1) for **all** eligible prices. If $R=U+Q$ it also satisfies the full sum. Its positive and negative counts are at most $b+P(n)$ and $`a_0+P(n)`$, for one absolute polynomial $P$ independent of all supplied coefficients.
* For every center, $`Q_*^w`$ is a point $`q_w`$, distinct across centers, and $`R_*^w=q_w+F_w`$. The **same $k$ specified physical inequalities** in the new positive lift have slacks equal to the barycentric coordinates on this simplex, in a permutation depending on the center, on **every preimage**.
* In any direction $v$, consider the support loss on $`R_*^w`$, namely $`h_{R_*^w}(v)-v\cdot y`$ at output $`y\in R_*^w`$. In **every** exact decomposition into nonnegative multiples of the physical slacks on the preimage of $`R_*^w`$, only those $k$ inequalities can make nonzero payments there. Each multiplier is forced to equal the loss at its associated vertex. Every such loss admits a decomposition. This includes the restriction of the full positive support certificate at $`w+\epsilon v`$ after division by sufficiently small $`\epsilon\gt0`$.
* With further padding $`R'=(1+t)R_*`$ and $`Q'=Q_*+tR_*`$, $`t\ge0`$, the same assertions about payments hold on the scaled positive simplex with the losses scaled accordingly. Negative maximizing faces for distinct centers remain disjoint. The total cost is at most $`a_0+2b+3P(n)`$. The translated readings with a nonunique optimizer are given below.

A payment here is the multiplier **times** the physical slack. Additional rows can be tight throughout a face and have positive multipliers. The conclusion says nothing about their use on points losing at that center. In particular, this is not a bound on the union of supports of center dual vectors.

Let $`W_{\rm pay}(n)`$ denote the minimum total physical count over admissible presentations with the first three properties about centers and payments. The comparison is

```math
 W(n)\le W_{\rm pay}(n)\le W(n)+2P(n).
 \qquad (5)
```

The same statement holds for the full sum with its own minimum. Demanding these shared payments is compatible with any polynomial budget up to a fixed additive polynomial. For each mask and one visible assignment, take the $k$ separate losses defined by a negative private tag for each vertex. Each mask requires $k$ distinct positions because the resulting loss matrix is the identity, whose real rank is $k$. Here **every** choice of splits uses precisely the same $k$ paying positions on the entire family. A counting argument that assigns $k$ such charges per mask and limits each position to $L$ masks would need $L$ below $`\binom nr`$ by more than every polynomial factor to make this count decisive. It can be exactly $`\binom nr`$ even after imposing unrestricted admissibility. This does not disprove such an estimate at an exact minimum, or one using other prices.

## 1. A unique coloring at each center

Use a family of $H$ colorings $`h:[n]\to[r]`$ so that each $r$-set is a transversal for some coloring. We only need this property of [the earlier family](overlap.md#the-colorings). Alternatively $`H\le\lceil e^r(1+r\ln n)\rceil`$ suffices by independent uniform coloring and the union bound since $`r!/r^r\ge e^{-r}`$. Discard nonsurjective maps and order the rest. Give coloring number $j$ scale $`c_h=1+j/(2nH)`$ for $`1\le j\le H`$.

For each $h$ use marker coordinates $`\alpha_{ib},\zeta_i\ge0`$ with $`b\in\{0,1\}`$ satisfying

```math
 \alpha_{i0}+\alpha_{i1}+\zeta_i=1,\qquad
 \sum_{i:h(i)=c}\zeta_i=1\quad(c\in[r]),\qquad
 e_i=\alpha_{i1}-\alpha_{i0}.
```

Here $e$ is supported on the singles. Its one-norm is at most $d$. At a center, $`w\cdot e`$ is at most the number of visible labels minus the number of color classes with no silent label. If the coloring is good, meaning transversal on $T$, equality at $d$ forces the unique marker with $e=w$, $`\alpha_{i,a_i}=1`$ for visible bits and $`\zeta_i=1`$ on $T$. A bad coloring scores at most $d-1$. Even scaled by $`c_h`$ this is less than $d-1/2$ for a bad coloring. Among good colorings the last one, denoted $`h_*`$, wins by at least $`d/(2nH)\ge 1/(4H)`$ against any other good coloring.

Allow a mass $`\lambda_h\ge0`$ per coloring summing to one, replacing each right side one in its marker equations by $`\lambda_h`$. We use $`e_h`$ for this scaled marker. Put

```math
 G=4096HD(k+1),\qquad
 \gamma=\frac1{32nH},\qquad
 E:\quad \text{output } G\sum_h c_h e_h.
```

Write $`\lambda=\lambda_{h_*}`$, $`\sigma=1-\lambda`$, $`\delta_i=\lambda-\alpha_{i,a_i}`$ on visible coordinates of $`h_*`$, and $`\delta=\sum_{i\notin T}\delta_i`$. For the best branch

```math
 w\cdot(\lambda w-e_{h_*})\ge\delta,\qquad
 \|\lambda w-e_{h_*}\|_1\le3\delta.
```

Indeed the distance on a visible label is $`\zeta_i+2\alpha_{i,1-a_i}`$, and the total possible nonzero mass on silent labels is at most the sum of visible omissions by the class equations. At $p=w+v$, $`\|v\|_\infty\le\gamma`$, the best branch therefore loses at least $`\delta/2`$ before multiplication by $G$, in comparison to placing its full mass at the correct marker. All other branches lose at least $`\sigma/(8H)`$ together since the perturbation costs at most $`3n\gamma`$ per unit of mass. The loss against the marker $`G c_{h_*}w`$ is at least

```math
 G\big(\delta/2+\sigma/(8H)\big). \qquad (6)
```

This also proves uniqueness of the marker in $E$ throughout each box.

## 2. Only k shared mass rows

Use the [signed word functions](overlap.md#a-signed-moment-test-of-polynomial-size) separately for each $h$, dropping the zero-word feature, the bit probability inequalities and **all** old mass inequalities. More explicitly, for $h$ take one linear functional $`L_h`$ on the span for this coloring alone with $`L_h(1)=\lambda_h`$ and bound each listed function under it by $`\pm 2\lambda_h`$. Use its own marker. The functions include the output $f$, the indicators $`M_{h,u}=[H_h(x)=u]`$ of the color parities, the mixed functions for singles, products, prefix residues and their bit products, and the sign prefixes specified there. In (2) and (3) of that note replace $`p_{i,1-b}`$ by $`\lambda_h-\alpha_{ib}`$, also for each index in the sign chain. Keep coefficients eight and sixteen. Instead of requiring any individual $`L_h(M_{h,u})`$ to be nonnegative, impose just

```math
 m_u=\sum_h L_h(M_{h,u})\ge0\quad (u\in\{0,1\}^r).
 \qquad (7)
```

They sum to one. Denote the positive body with these constraints by $J$, with output

```math
 G\sum_h c_h e_h+\sum_h L_h(f).
```

At the correct marker each completion gives a feasible deterministic point by evaluation for $`h_*`$, all other functionals zero. The marker fixes all visible bits. The two bounds on each controlled expression are both tight when the marker right side is zero. If it is nonzero they are both strict at every deterministic completion, since it is then eight or sixteen, versus an absolute reading at most one or two. Every variable bound in the active functional is strict at all those evaluations. Inactive bounds are tight throughout this list. Thus, except for (7), each physical slack has constant **zero versus positive** status across these evaluations.

The shared rows might allow signed mass from another coloring to improve the support. We check this possibility on the whole feasible set. For the best coloring write $x(u)$ for the completion with parity $u$. Exactly the argument of [(4) in the first comparison](overlap.md#both-inclusions-with-the-whole-tag-vector) gives

```math
 \left\|L_{h_*}(f)-\sum_u L_{h_*}(M_{h_*,u}) f(x(u))\right\|_\infty
 \le48k\delta.
```

For clarity, each multiplication by a visible bit is in error by at most $`8\delta_i`$. For a silent bit the bound is eight times the sum of those errors' budgets $`\delta_j`$ over visible labels in its color, by the sign chain. The sum of all bit budgets is $`2\delta`$. A prefix residue step selects one predecessor up to two bit-product errors, and the attached bit incurs one more. Neither the sign argument nor propagation uses nonnegative moments or unit mass. The other colorings contribute at most $`2\sigma`$ per output coordinate and at most $`2\sigma`$ to each combined mass, in absolute value. Hence

```math
 \left\|\sum_h L_h(f)-\sum_u m_u f(x(u))\right\|_\infty
 \le48k\delta+2(k+1)\sigma .
 \qquad (8)
```

The second sum is a genuine point of $`F_w`$. Use that mixture of deterministic evaluations at the correct marker. Relative to it, the possible score gain from (8) is at most $`2D(48k\delta+2(k+1)\sigma)`$ since $`\|p\|_\infty\le2`$. The loss (6) strictly exceeds this gain when $`\delta+\sigma\gt0`$. Thus all winning preimages use only $`h_*`$ and its correct marker. Equations (7) and (8) then give the actual masses, uniquely by the tags. A word outside $X$ loses at least one at $w$. To ensure this also dominates arbitrary tag perturbations, from here on take

```math
 \beta=\min\{\gamma,1/(2D)\}.
```

For $`\|v\|_\infty\le\beta`$ the full conclusion, using deterministic mixtures for the reverse containment, is

```math
 E^{w+v}=\{G c_{h_*} w\},\qquad
 J^{w+v}=G c_{h_*} w+F_w^v=E^{w+v}+U^{w+v}.
 \qquad (9)
```

The local positive system has $O(HknD)$ inequalities. The negative system uses $O(Hn)$. This counts all $H$ sets of conditional rows, both sides of every bound, every marker and each shared mass row once. The linear span equations have the same polynomial size justification as in the first comparison.

## 3. Preserve the unrestricted test, including switches

The local bodies alone have no obligation outside the boxes. This step uses the **given** pair. For any price $p$ let $`s=\|p\|_\infty`$, and let $L(p)$ be the sum of the $d$ largest absolute singleton entries. On the displayed space, including all off-singleton coordinates, we have

```math
 \Delta(p)=\min_{w\ \mathrm{center}}\|p-sw\|_1
 =ds+\|p\|_1-2L(p).
```

Each selected singleton changes its distance contribution from $`|p_i|`$ to $`s-|p_i|`$ with the best sign. This proves the identity, including ties. Let $`\eta=\beta/4`$. Use two bodies $A,B$ of supports

```math
 h_A(p)=(2+\eta/d)L(p),\qquad h_B(p)=ds+\|p\|_1.
```

The first uses the scaled convex hull of the centers. A lift has positive and negative masses per singleton with sum at most one per label and total mass $d$, output their signed differences before scaling. No price can beat the top $d$ entries by distributing these capacities and a center attains the bound. At $p=w$ the output is uniquely $`(2+\eta/d)w`$. The second uses the sum of a scaled cross-polytope and a box on $D$ coordinates, costing at most $4D$ inequalities using signed nonnegative masses and box bounds. The first costs $3n$. Both lifts are bounded.

For $`s\gt0`$, outside the local region $`\Delta(p)\le\beta s`$ we have

```math
 h_A(p)-h_B(p)=\eta L(p)/d-\Delta(p)\le-(\beta-\eta)s .
```

At every center this difference equals $`\eta`$. Take $`C\ge1`$ larger than all one-norms on $J,E,R,Q$ and $`M=8C/\eta`$. Put

```math
 \begin{aligned}
 R_*&=\mathrm{conv}\big((J+MA)\cup(R+MB)\big),\\[0pt]
 Q_*&=\mathrm{conv}\big((E+MA)\cup(Q+MB)\big).
 \end{aligned}
 \qquad (10)
```

The differences of the unguarded branch supports have absolute value at most $2Cs$. Accordingly only the original branches win outside the local region, and only the local branches win at each center. In fact the latter holds throughout $`\|p-w\|_\infty\le\eta/(8D)`$, since $`L(p)/d\ge 1-\eta/(8D)`$ and $`\Delta(p)\le 2D\|p-w\|_\infty`$ there.

Inside the local region at nonzero $p$, normalize by $s$ to use (9). At every eligible price in this region the positive support in **each** branch equals the negative support in that branch plus $`h_U(p)`$. The two lists of winning branches therefore agree exactly. In each winning branch the full positive exposed face is the corresponding negative exposed face plus $`U^p`$. Taking the convex hull of this union adds the very same $`U^p`$ to the convex hull of the negative faces. Indeed a convex mixture of target points stays in $`U^p`$, and conversely one target point can be used in every summand of a mixture. This proves both inclusions through all switches. Outside the local region the original pair alone gives the identity at eligible prices. The proof does not take a full-face limit at any ineligible price. For an original full sum repeat the argument at every nonzero price. Equality of all supports implies the full sum, including equality at price zero.

The two hulls use separate homogenized lifts of their respective branches. Assign nonnegative masses summing to one and scale all right sides, equations and affine output constants by the respective mass. At zero mass one may take the zero vector. Every other permitted recession vector has zero output because the original image is bounded. At positive mass divide by the mass. This proves the exact hull description with the sum of the branch counts plus two inequalities per hull, even with unbounded input fibers. Sums within branches cost the two counts by products. Thus the positive and negative increments are each at most $O(HknD+n+D)$, before any further padding. The pair is fixed before all tests. An unrestricted real norm bound $C$ costs no inequalities. For rational presentations of polynomial **total bit length**, an integer bound of polynomial bit length exists by the usual determinant bound on basic feasible solutions after splitting free variables and adding slacks to the descriptions. Each coordinate extremum is finite and attained. This bound and the span equations are existence statements. No printer or running time follows.

## 4. Every split on every lifted face

At a center $`q_w=(G c_{h_*}+M(2+\eta/d))w`$ is the unique negative optimizer. These points are all distinct. The positive face is $`q_w+F_w`$. Every positive preimage in (10) has local mass one. Even for a nonzero recession vector on the other branch, its output is zero. By (8) the designated $k$ inequalities (7) read precisely the barycentric coordinates on **every** such preimage.

For any direction $v$ let $`\ell_u=h_{F_w}(v)-v\cdot f(x(u))`$. The loss on the whole face is $`\sum_u\ell_u m_u`$. This is already a nonnegative decomposition into the $k$ rows, and some $`\ell_u=0`$. Consider any other exact nonnegative decomposition on the full preimage of this face. Equations are immaterial and a nonnegative constant, if admitted, must be zero at a winner.

Evaluate on the $k$ deterministic completions of Section 2, with the same maximizing preimage in $A$ and zero in the inactive branch. Apart from (7), every physical slack is either zero on all $k$ evaluations or strictly positive on all $k$. In the latter case its multiplier has to vanish at a winning evaluation, hence is zero. The $k$ evaluations on (7) form the identity matrix, forcing multiplier $`\ell_u`$ in every position $u$. Since these terms now account for the entire loss at every other preimage, every remaining payment there is individually zero by nonnegativity. This allows any new optimizer and any new split on every test. It includes full support multipliers on $`w+\epsilon v`$ by restricting the loss to the $w$-face and dividing by $`\epsilon`$, using the strict local region for small positive $`\epsilon`$. The argument is about derivatives of that face, even when fewer than $k$ words win in the tilted direction.

Each of the $k$ rows is indispensable for these tests in this presentation. Deleting it while keeping the equations and projected body would give a split without it by linear programming duality, extended by zero to the original list, contradicting a private-tag loss. There is no assertion that a redesigned presentation must preserve its identity.

### Padding and fresh translations

For $`R'=(1+t)R_*`$ keep the positive lift and change only its output. Present $`Q'=Q_*+tR_*`$ by a product. Addition and positive scaling commute with exposed faces, so every required identity persists. The cost bound follows by charging the extra copy of the positive lift. Negative maximizing faces cannot intersect at two centers, since any decomposition of a common maximizing point would have to maximize the $`Q_*`$ term at both.

Write any negative winner as $`q=(1+t)q_w+t p_0`$ with $`p_0\in F_w`$ of barycentric vector $`\mu`$. If $t=0$ choose $`\mu`$ arbitrarily in the simplex. At $f(x(j))+q$, every positive preimage reads

```math
 m_u=\frac{[u=j]+t\mu_u}{1+t},\qquad
 \text{payment in row }u=(1+t)\ell_u m_u.
```

This follows by dividing the positive output by $1+t$ and applying the result above, with the direction losses on the scaled simplex multiplied by $1+t$. It includes all hidden ties and all choices of $`\mu`$, even a fresh translate per word. Different paid products can therefore occur with exactly the same physical multipliers.

## 5. Limits and provenance

Even a negative optimizer unique at each center does not force independent payment for the completion tests. Positive padding can instead make every such optimizer face a simplex and preserve the exact same overlap. The unresolved step is to charge **other** rows, for example on losing translations across different centers or on prices far from them, or to prove an overlap bound on selected presentations within a justified budget. A cost at the exact minimum would need a separate argument. The fixed power overhead in (5) can exceed any proposed small finite allowance.

For a fixed mask, the visible projection of any admissible pair still has exact Minkowski difference $`C_d`$ by [TRANSFER, Section 4](../../../../TRANSFER.md). Indeed equality of values at unique visible winners extends by continuity to all visible prices, and only the projected supports are extended. All masks use the same two sets of physical inequalities. This gives no permission to impose a full unprojected face identity at ineligible limits. Nothing above bounds the cost of an initial pair by a polynomial. The parameters are word length $n$, $`D=O(n^5\log(n+1))`$ displayed coordinates and separately the total input bit length for rational data. There is no complexity class implication from this adverse test.

**Prior comparisons.** The [first comparison](overlap.md#attribution-and-checks) at `ea22b354ddb9732ded37d5697466b8eb3a0aadd0` records the residue group testing and Boolean neighborliness comparisons, sources and snapshot limits. The sign argument and separate coloring estimates there are used here. [Balas's union formulation as stated by Conforti, Di Summa and Faenza, v1, Theorem 1](https://arxiv.org/pdf/1711.00891v1#page=1) and the [pyramid argument](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-contraction/pyramid.md) use homogenized hull branches. The latter shields an apex with Hamming layers. The [earlier localization argument](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-red/localization.md) controls all choices of optimal multipliers at selector rays by a common set of positions in a different pair. The [earlier capacity audit](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-share/adverse.md) explains why the union matters. Here one set of exactly $k$ rows is forced for the complete directional losses on every signed singleton face. Other multipliers on tight rows are allowed. The separate role of the signed mixture in (7)–(8) is to share those $k$ rows before any coloring is selected. The [positive-body test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) supplies the padding operation. Earlier checkout sources pinned at `838e8edcaf69575fd5b0c04c9acc4dd84edf111e`. Additional program and semantic queries covered localized convex hulls, common summands, switches and projection. These comparisons leave priority open.

**Checks.** [Universal.lean](Universal.lean) verifies `compulsory` from the exact mass identity and strict support pattern on the deterministic evaluations, including the conclusion about all other preimages. It also checks the two-error domination step given coefficient comparisons, equality of branch comparisons and distribution of a common target over a union before convexification. The union statement has no axioms. The other three report only `propext`, `Classical.choice` and `Quot.sound`. [Overlap.lean](Overlap.lean) supplies the sign-chain lemma. The guard geometry, constants, marker and signed moment estimates, convexification, costs and general transfer to actual lifts are hand proofs. No independent verdict is included.

[universal.py](universal.py) checks all 24 centers at four bits with 1,152 comparisons of deterministic markers, 1,440 padded readings covering every nonempty winner pattern, 256 signed feature tests, 3,125 guard distances and 25 branch ties. It checks the mechanism separately from the larger prime replay in [replay.py](replay.py). No finite computation is used to establish the asymptotic conclusions.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-silent
python3 -B "$d/universal.py"
node graph/github_math.cjs "$d/universal.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && \
 for f in Overlap Universal; do
   "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
 done)
```
