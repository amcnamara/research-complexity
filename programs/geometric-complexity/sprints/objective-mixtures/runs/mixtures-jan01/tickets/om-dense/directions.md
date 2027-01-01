# Dense sections need width in the directions invisible to every mixture

DENSE · candidate for [faces](../../../../../../OBLIGATIONS.md). Use the [direct model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`. One added polytope $Q$ has a lift with $a$ inequalities. Let $b$ be the width of one nonnegative factorization of its joint table. Keep every mixture, word, tie and losing vertex. Costs are exact over the reals. No assumption is made on optimal multipliers, signed kernel corrections, fiber boundedness or ordinary branchwidth.

**Finding.** Let $w$ measure branchwidth only on slack changes in the negative lift that leave *all pure readings* unchanged. For polynomial $b$, even $`w=O(n)`$ implies

```math
 a=\Omega\left(\frac{n^3}{\log^4 n\,\log\log n}\right).
 \qquad (1)
```

This includes arbitrary dense sections described directly in the space of readings and projections with at most linearly many invisible dimensions. For $`a=O(D\log D)`$ and polynomial $b$, one needs $`w=\Omega(D/(\log D\,(\log\log D)^2))`$, with $`D=n(n+1)/2`$. Thus high width carried by changes of the visible readings alone does not suffice. A projection can have large hidden width. There is **no unrestricted price increase** here.

## What counts as hidden

Let $E$ consist of quadratic functions of the mask bits restricted to the layer $`|A|=r`$, with $`k=3r`$ and $`r=\lfloor n/12\rfloor`$. Use $`Pz`$ to denote the change of the list of **negative** readings $`(-u_A(q))_A`$ for a change $z$ of the lift's slack vector. This is well defined on the direction space $M$ of feasible slacks. A displacement preserving equations and slacks gives a line and has zero output by boundedness of $Q$. Put $`H=\ker P`$. For a tree with the $a$ inequalities as leaves and internal degrees three, take the largest over edge cuts $`J,\bar J`$ of

```math
 \dim H-\dim H_J-\dim H_{\bar J},\qquad
 H_J=\{z\in H:z_i=0\text{ off }J\}.
```

Minimize over trees to get $`w=w(H)`$, zero for at most one leaf. In particular $`w\le\dim H`$. Any direct description of a polytope of readings, including a section in that space, has $H=0$.

The proof works more generally for **any** width-$`a`$ nonnegative representation $`T_\lambda(q)=d_\lambda^\top j(q)`$ of the deficits at all vertices, independent of the joint representation. Take $M$ to contain the span of column differences with a linear map $`P:M\to E`$ satisfying

```math
 d_\lambda^\top z=\sum_A\lambda_A(Pz)(A),\qquad z\in M.
 \qquad (2)
```

The span itself always works by cancellation of support levels. For a lift use one preimage per vertex and supporting multipliers. A finite attained optimum gives the multipliers even with unbounded fibers. Equation residuals vanish on differences. The joint factorization restricted to the zero word is also eligible with its own size as $a$.

## Finite charge

Use binary logs and the allowance $`e(u)=5uL`$ from [the cube lemma](slices.md), where $`L=O(\log(2b)\log(2+\log(2b)))`$. Define

```math
 \begin{aligned}
 h&=\lfloor r^2/65536\rfloor,& g_0&=1+\lfloor 2a/h\rfloor,\\[0pt]
 m&=16\lceil\log_2(2g_0)\rceil+1,&
 p&=\lfloor r/(8m)\rfloor,\qquad N=mp.
 \end{aligned}
```

Assume $`h\ge2`$ and $`r\ge16m`$. Then

```math
 \frac{p^2}2 \ \le\ e(4N+1)+
 g_0\left(8m^2 e(3p)+2w\right).
 \qquad (3)
```

In fact for a joint representation itself with $M$ the span of all its column differences, take $a$ equal to its width and define $P$ by the differences of the joint rows as in (2). Then (3) holds with **both errors zero**. The negative estimate is the one that tests the design of $Q$ before any positive lift is specified.

To read off (1), it suffices to take $`a\le n^3`$, since larger costs already meet the claim. We have $`m=O(\log n)`$, $`p=\Theta(n/m)`$ and $`g_0=O(1+a/n^2)`$. Thus $`n^2/m^2=O((1+a/n^2)(mnL+w))`$. For $`w=O(n)`$ and polynomial $b$ this gives (1). With $`a=O(D\log D)`$, use $`m=O(\log\log n)`$ directly in (3). With $`a=O(D)`$ and $`w=O(n)`$, even $`b\ge 2^{\Omega(n/\log n)}`$ follows, by separating $`\log b\ge n`$ first.

## The common price and the required directions

Use two banks with $N$ pairs of labels each. Denote by $`d_i`$ the difference between the two unit vectors at position $i$ in the first bank, and by $`d'_j`$ its counterpart. Let $D_1,D_2$ have these columns. For a real $N$ by $N$ matrix $Z$ fix the reading

```math
 R(Z)(A)=\mathbf1_{A,1}^\top D_1 Z D_2^\top\mathbf1_{A,2},
```

using the incidences in each bank. This is an injection since we can test one label on each side padded away from the banks. Choose a linear $`B:Z\mapsto M`$ such that $`PBZ=R(Z)`$ whenever $`R(Z)\in PM`$, extending a linear section by zero on a complement. The rank of $`PB-R`$ is at most $`e(4N+1)`$. Indeed use one pin, one complementary pair outside the banks and all $4N$ bank bits free in the cube lemma. Every cross product belongs to the space $W$ there by taking four word differences, varying one bit per bank. The extra positions fit since $`4N\le r/2`$. The span from that lemma lies in $PM$ up to sign. For joint columns the differences at any fixed $q$ already give all cross products exactly.

Partition each bank's positions into $p$ groups of size $m$. Independently at each position designate one label active, recording $+1$ for the first and $-1$ for the second. Let $X,Y$ be the two $N$ by $p$ signed incidence matrices, each row equal to its sign times the unit row of its group. Each **block** consists of the $m$ designated labels in a group. Use $p^2$ masks, one union of a block on each side with fixed padding to size $r$ away from the banks and a spare pin. On the readings $R$ these evaluations span the normal space

```math
 S=\{X C Y^\top:C\in\mathbb R^{p\times p}\},\qquad \dim S=p^2 .
 \qquad (4)
```

Take a generic strictly positive mixture of these masks. A relative neighborhood has the same set of winning vertices $F$ on $Q$, since only finitely many proper tie hyperplanes need be avoided. Let $`M_F`$ span differences of their columns $j(q)$. In the joint case let it span differences of all zero columns there. All row coefficients for prices in the neighborhood vanish coordinatewise on the union of supports of those columns, by nonnegativity. For joint columns the target word must be tight on every mask and the vertex must win. Thus these columns stay zero throughout the neighborhood.

**Claim.** In the Frobenius orthogonal complement $`S^\perp`$, the subspace of $Z$ with $`R(Z)\in PM_F`$ has codimension at most $`8m^2 e(3p)`$, zero on the joint side.

Let $U,V$ be the ordinary $2N$ by $p$ incidence matrices of the two banks of blocks, with zero rows at the inactive labels. For $`Z\in S^\perp`$ the matrix $`T=D_1ZD_2^\top`$ satisfies $`U^\top T V=0`$. All such $T$ in the full rectangular matrix space are spanned by

```math
       \ker U^\top\otimes\mathbb R^{2N}
             + \mathbb R^{2N}\otimes\ker V^\top .
 \qquad (5)
```

Here a tensor denotes an outer product. To see equality, split each bank into its kernel and an arbitrary complement. On the product of the complements the block-sum map is injective. A basis for $`\ker U^\top`$ consists of differences of two active labels within a group, using one fixed reference, and individual inactive labels. The same description holds for $V$.

For the first term of (5), order the active and inactive labels in each group separately. Choose one of $m-1$ nonreference active slots, or one of $m$ inactive slots, **in parallel** in every first-bank group. Choose one of $2m$ slots in parallel in the second bank. For each such pair of choices use the following cube of words, with an extra pin away from the masks.

* For an active slot use it and its reference as a complementary pair in every first-bank group, all other first-bank bits zero.
* For an inactive slot keep it free in every group. Also take the first two active labels as a complementary pair in each group, all others zero.
* In the second bank keep just the chosen slot free in each group. Other bits apart from the pin are zero.

Each block on the first side contributes one hit, and each second block at most one. Every original union mask is tight. The number of independent bits is at most $3p$ and there are at least $`r+2`$ fillers. Taking four word differences, varying just one chosen degree of freedom in each bank, produces exactly the corresponding cross reading in (5). The identity uses the coefficient $+1$ of the pair term in $g$ and works also when the first variation is a difference of labels. Hence the whole batch of readings is in the tight space $W$ of [the cube lemma](slices.md#putting-the-cube-inside-one-negative-face). In the joint table it is in $PM_F$ already, by using one fixed winner throughout.

For the negative table, perturb the original mixture arbitrarily little toward a generic positive average on all masks tight on this cube. All new winners still lie in $F$ by strict gaps. The cube lemma puts the batch inside $PM_F$ up to codimension $`e(3p)`$. Reverse banks for the second term. In total there are $`2(2m-1)2m\lt8m^2`$ batches. In the quotient by $PM_F$ the dimension of a sum is at most the sum of image dimensions. This counts missing directions only. No prices are added over the tests. Equations (4) and (5) now prove the claim.

## Charging actual groups of rows

Fix a minimizing tree and split it into components with at most $h$ leaves each by at most $`2a/h`$ edge cuts. Root at a subdivided edge. While more than $h$ leaves remain, remove a deepest subtree with more than $`h/2`$ remaining leaves. Neither child has more than $`h/2`$, which proves the counts. For at most one leaf use one component. Denote the components' leaf sets by $J$. Before choosing either bank partition or the signs, record

```math
 U_J=\{B^\top v : v\text{ supported in }J\},\qquad \dim U_J\le h .
```

We use the [signed block intersection estimate](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-hidden-cuts.md#3-small-intersection-with-signed-block-products) at `236ffc57ab4353516e1784afa632d139bc92e4c3`. The argument is recalled below. Since $`N\ge r/16`$, each dimension is at most $`N^2/256`$. For independent uniform partitions and signs it gives

```math
 \mathbb E\dim(U_J\cap S)\le(m+1)(2^{-m}+2^{-(m+1)/2})p^2 .
```

Thus some choice gives $`\sum_J\dim(U_J\cap S)\le p^2/2`$ by our $m$ and at most $`g_0`$ components. For example $`m+1\le 2^{1+m/4}`$ for $`m\ge17`$. Use this choice in the preceding section.

Pick $`p^2`$ affinely independent mixtures within the indicated neighborhood in the simplex of union masks. Their mixture vectors are linearly independent since all sum to one. Let $`d(\alpha)`$ be the corresponding linear combination of row coefficient vectors and $`\lambda(\alpha)`$ the same combination of the mixtures. We use linear combinations only for the dimension count. All table rows are taken at actual mixtures. For a leaf set $J$ restrict $`d(\alpha)`$ to $J$, padding by zeros, and define

```math
 T_J\alpha=B^\top d_J(\alpha),\qquad
 A_J\alpha=d_J(\alpha)^\top|_H .
```

The sum of the $T_J$ has rank at least $`p^2-e(4N+1)`$. By (2) it reads $`\lambda(\alpha)`$ on $PB$, whereas reading on $R$ has image $S$. The difference has rank at most the global section error.

Set $`W_0=\{Z\in S^\perp:R(Z)\in PM_F\}`$. For $`Z\in W_0`$, take $`z\in M_F`$ with $`Pz=R(Z)`$. Then $`BZ-z\in H`$. Every restricted row kills $z$ because every coordinate in its support is zero in all the selected columns. Consequently $`A_J\alpha=0`$ implies $`T_J\alpha\in U_J\cap W_0^\perp`$. By the claim, $`W_0^\perp`$ contains $S$ with excess dimension at most $`8m^2 e(3p)`$. Rank-nullity yields

```math
 \mathrm{rank}\,T_J\le
 \mathrm{rank}\,A_J+\dim(U_J\cap S)+8m^2e(3p).
 \qquad (6)
```

On each cut, the two maps $A$ sum to zero by (2). Each annihilates changes in $H$ supported wholly on either side, by the disjoint supports on one side and the zero sum on the other. Thus each rank is at most $w$. For a component $J$, its map is minus the sum of maps on the exterior sides of its boundary cuts. Each cut counts twice, so $`\sum_J\mathrm{rank}\,A_J\le2g_0w`$. Sum (6) and apply the lower bound on the rank of the total to get (3). Both displayed codimension errors disappear for the joint table. This counts a physical inequality once in the partition even when many mixtures use it.

### Why the intersection estimate applies

For completeness, let $X$ be one signed bank and let $V_0$ be a space of $N$ by $q$ matrices determined by a fixed set of at most $`N/16`$ rows. Write $`\eta=2^{-m}+2^{-(m+1)/2}`$. Then the expected dimension of $`\{C:XC\in V_0\}`$ is at most $`\eta p q`$. Each group has chance at most $`2^m(1/16)^{m/2}=2^{-m}`$ of placing more than half its members among these rows, by sampling without replacement. Impose zero on those bad groups in $C$, losing at most $q$ dimensions apiece. Fix the partition and expose the signs at the determining rows. All other rows are prescribed linear functions of these rows, extended linearly as needed. For each of $`(m+1)/2`$ rounds take one fresh row per good group outside the determining set. Opposite sign patterns in this round give two survivor spaces with zero intersection, since satisfying both sets of prescriptions forces every good row of $C$ to vanish. The conditional expected dimension is therefore at most half the preceding dimension. If the observation on the determining rows has kernel dimension $d_0$ instead, allow another $d_0$ dimensions by splitting off that kernel.

Now filter $U_J$ by setting successive initial rows to zero, and let $V_i$ be the available row $i$ when all earlier rows are zero. The dimensions sum to $`\dim U_J`$. At most $`N/16`$ rows have $`\dim V_i\gt N/16`$. With $Y$ fixed apply the preceding bound to $`\{Z:ZY^\top\in U_J\}`$ with those large rows observed and $q=p$. The observation kernel has dimension at most $`\sum_{i\text{ small}}\dim(V_i\cap\mathrm{im}\,Y)`$ by the same filtration and injectivity on rows. Every small $V_i$ is determined by at most $`N/16`$ coordinates, so the one-bank estimate for $Y$ with $q=1$ bounds the expected sum by $`N\eta p`$. Adding $`\eta p^2`$ gives the asserted estimate. This uses the same $Y$ for every row.

## Scope and earlier results

The direct price has loss $`g(s+1-t+j)`$ by substitution, with $`j=|A\cap V|`$. The three possible shifts give $`g(j),\binom j2,j+\binom j2`$. The zero word always wins. Choosing one preimage for each sum and applying supporting multipliers gives the one-way comparison $`B(n)\le V(C_n)`$. For the [old fixed order](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices) at `19ff3ae9718fda1dc943a945b74c47ec05f5613e` the specified extensions have quadratic readings. The second-part words relative to a common winner give all direct evaluations, whose span is $E$ by the weight-one and weight-two words and the direct coefficients. Linear sections of the two reading maps transport the negative polytope either way at no increase in lift cost. Use one preimage of each image vertex and fixed interpolation as needed. Duplicating the second-part columns gives the direct table, and going back costs one factor for the fixed first-part losses plus the existing zero-word profiles. This checks $`B\le\widetilde B\le B+1`$ on one order only. No counting floor is imported.

The [earlier partition bound](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-cuts.md) at `37eca07c921aacacf8b7458c253a48b0ae2c019b` concerns all changes in the factors. The [earlier hidden bound](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-hidden-cuts.md) uses partial certificates for a positive lift and a different face involving parity. Here the union masks give the signed normal space inside the specified mixture family. The further cube exposures are needed on the **negative** table, which has no target words in its columns. The [interval comparison](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/intervals.md) at `a4ac09f91123b776256b82e65c977517b6daade1` varies the target and forces high ordinary widths at low cost given its separate base premise. None of these controls bounds hidden width for an arbitrary projection here. The present proof requires no assumption about the number or sparsity of edge lines, and no decomposition into relabeled boxes.

## Reproduction and attribution

[Dense.lean](Dense.lean) checks the section vanishing implication, the subspace excess and (6), the four-word identity, the complementary-pair hit and the final combination of inequalities. Lean 4.19.0 with trust zero and warnings as errors reported only standard axioms. The face choices, dimension estimates for the banks, probabilities and application to the factors remain hand proofs. [The exact fixtures](directions.py) checked the two-bank ranks and 95,488 contacts in 1,032 batches with 2,616 changes on 24 signed layouts. All tests are finite checks of the identities. They make no assertion about typical optimizers.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense
python3 -B "$d/slices.py"
python3 -B "$d/directions.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Dense.lean"
)
```

The closest internal sources are the three proofs linked above. The [rectangle argument](slices.md#one-choice-works-for-the-entire-difference-space) uses the Kaibel–Weltge disjoint-pair count. [Sanyal–Ziegler, v1, Definition 2.9](https://arxiv.org/pdf/0710.2162v1#page=6) treats block triangular deformed products. It does not supply the hidden-width implication. Comparison included program lexical and semantic results, the older local shard flagged stale, and the academic graph through arXiv changes on 29 December 2026, S2AG CS v2 on 10 November 2026 and Crossref–arXiv July 2026. Citation checks used both arXiv and DOI records of the two papers. Some directions were empty. The v6 and v1 preprint statements were consulted directly, without a full journal-edition comparison. Independent verification and priority remain open.
