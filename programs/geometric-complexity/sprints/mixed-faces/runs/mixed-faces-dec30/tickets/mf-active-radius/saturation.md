# How many product bounds can fail together?

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author result.** The [earlier half-unit test](../mf-red/masks.md) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1` concerns a different worst point for each mask. At one point the geometric radius gives a sharp restriction. The largest possible fraction of mixed positions attaining a half-unit violation tends to **0.47287339…** at radius $1/(2m)$ and **0.27036814…** at $1/m$ (decimals truncated). The limits are unchanged for violations within $o(1)$ of a half. For a prescribed square at the limit, the construction uses only two positive labels.

## 1. Statements and scope

Use the [common experiment](../../../../SPRINT.md) on the one-selector piece, $`p=m\ge2`$, weights $`\lambda_j`$ summing to one, zero selector pairs and the usual marginal equations and bounds. At a point write $`x_{ja},y_{jb}\in[0,1]`$ for the two **conditional** means, assigning arbitrary values at weight zero. The selector-bank outputs are $`\lambda_j x_{ja},\lambda_j y_{jb}`$, and $`X_a,Y_b`$ are their sums over labels. Use $`Z_{ab}`$ for the mixed matrix. Write $`\mathbb E`$ for the weighted label average. For a test choosing a bank and binary word per label, let $L$ be the average Hamming loss (absolute differences from the selected bits), and $A$ the mixed matrix minus the average of the prescribed word times the opposite means, in the appropriate order.

Consider any body containing all one-selector atoms, with every point satisfying, for every test,

```math
 \|A\|_1=\sum_{a,b}|A_{ab}|\le C L,\qquad C=cm,\qquad c\in\{1,2\}.         \qquad (1)
```

This alone with the marginal conditions gives exact winning faces. At zero loss the positive labels have their prescribed bank fixed, (1) forces every mixed reading, and independent free bits per label realize the point. No simultaneous affine choice of dual multipliers is assumed.

For this comparison impose the four pooled product bounds $`\max(0,X_a+Y_b-1)\le Z_{ab}\le\min(X_a,Y_b)`$. Intersecting any candidate with them costs at most $`4m^2`$ inequalities, keeps the atoms and all their winning mixtures and preserves (1). This qualification is important. Half a unit is the natural maximum in this intersection.

At each position choose a parity $e$ and a subset of labels $S$. For parity zero the violation is

```math
 D_{ab}=\mathbb E[1_{j\in S}(x_{ja}+y_{jb}-1)]-Z_{ab}.                 \qquad (2)
```

For parity one use the same rule with $`y_{jb}`$ replaced by $`1-y_{jb}`$ and $`Z_{ab}`$ by $`X_a-Z_{ab}`$. These are exactly the two families in [Masks, (1)](../mf-red/masks.md#1-the-test-and-bounds), with $S$ the zero positions in the mask. Count a position just once. For $`0\le\epsilon\le 1/2`$ let $E$ be the set of positions where some violation is at least $`1/2-\epsilon`$ at the **same point**.

Define $g$ for $`0\le t\le m`$, $`0\le u\le m-t`$, with value zero at $u=0$, by

```math
 g(t,u)=\frac u2\left(\frac{C^2}{2C+u}+
                 \frac{(C-t)^2}{2(C-t)+u}\right),\qquad
 h(t)=g(t,m-t).
```

Let $`\theta_c`$ solve $`(m\theta_c)^2/2=h(m\theta_c)`$. Scaling removes $m$. The solution is unique in $(1/2,1)$ by monotonicity and the endpoint values. Direct substitution gives

```math
 0.51996937206279\lt\theta_1\lt0.51996937206280,\qquad
 0.68765790198437\lt\theta_2\lt0.68765790198438 .
```

**Theorem.** Uniformly over the designer and the points,

```math
 |E|\le (\theta_c^2+3200\epsilon)m^2.                                  \qquad (3)
```

At $`\epsilon=0`$ any prescribed square with side $`n=\lfloor m\theta_c\rfloor`$ can have all $`n^2`$ violations at one point. More generally the construction works for every $`1\le n\lt m`$ with $`(1/2-\epsilon)n^2\le h(n)`$. This also shows the linear dependence on small $`\epsilon`$ in the asymptotic density has the right order, since the derivative of $`t^2/2-h(t)`$ at the positive root is strictly positive and finite. The coefficient 3200 has not been optimized.

## 2. Rounding at a large violation

Regard $E$ as a bipartite graph of row and column positions. Fix the witnesses in (2), using the complemented right bit for parity one throughout this paragraph. Suppress indices, write $`v=\Pr(j\in S)`$, $`d=\mathbb E[1_{j\in S}(x+y-1)]`$ and $z$ for the corresponding mixed entry. Then $`d\le v`$, $`X+Y\ge d+v`$, $`z\ge0`$, $`z\ge X+Y-1`$. The hypothesis $`d-z\ge1/2-\epsilon`$ implies

```math
 |v-1/2|\le\epsilon,\qquad
 \mathbb E(|x-1_S|+|y-1_S|)=X+Y-2d\le2\epsilon .                    \qquad (4)
```

In particular at zero error every incident bit is deterministic conditional on the label. Two incident vectors agree or are complementary, according to parity. Also the original product of conditional means satisfies $`|\mathbb E x_{ja} y_{jb}-Z_{ab}|\ge1/2-\epsilon`$ at every counted entry, since $`xy\ge1_S(x+y-1)`$, also after complementation.

Write $R,S'$ for the numbers of incident row and column positions and $N=(R+S')/2$. It suffices to handle $`|E|\ge m^2/4`$. For the purpose of finding one coherent component only, successively delete vertices of degree less than $m/16$ among the incident vertices. If $`\ell`$ are removed, at most $`\ell m/16`$ edges are lost. A remaining component with $`r_i,s_i`$ vertices on the two sides has at most $`((r_i+s_i)/2)^2`$ edges. Choose a component maximizing $T=(r+s)/2$ with corresponding sizes $r,s$. Thus

```math
 |E|\le (N-\ell/2)T+\ell m/16,\qquad
 T\ge m/8,\qquad
 |E|\le NT\le ((N+T)/2)^2 .                                           \qquad (5)
```

Indeed at least $`m^2/8`$ edges remain and the sum of component half-sizes is at most $m$. Along a shortest path every third vertex has disjoint neighborhoods from the other such vertices. Each neighborhood has size at least $m/16$ out of at most $2m$ vertices. Thus the chosen component has diameter less than 96.

Round a root bit of this component to its witness vector in (4), with the complement taken if needed, and propagate it along a shortest path tree using the edge parities. By (4) the weighted error per incident bit in this component is at most $`194\epsilon`$ by the triangle inequality. Round every other incident vertex, **including deleted ones**, by any original incident edge, at cost at most $`2\epsilon`$. Nonincident bits stay unchanged. On the chosen component this gives two complementary deterministic patterns on two classes of labels with weights within $`\epsilon`$ of $1/2$. Nothing requires consistency around cycles at positive error.

Let $F$ be the total weighted absolute change of all conditional means, so $`F\le388m\epsilon`$. Keep $Z$ unchanged. For any test the new loss differs by at most $F$, and the change of its reading in sum norm is at most $mF$. Thus the rounded data satisfy (1) with additive error $(C+m)F$ on the right. We use only that inequality, without asserting membership of the rounded point. On these data put

```math
 W_{ab}=Z_{ab}-\mathbb E x_{ja}y_{jb},\qquad
 D=\sum_{(a,b)\in E}|W_{ab}|
       \ \ge\ (1/2-\epsilon)|E|-mF .                                    \qquad (6)
```

The last estimate uses the product difference bound on the unit square. We now omit rounding accents.

## 3. Averaging tests without averaging certificates

Let $u=m-R$ and $v=m-S'$ count unused lines. At every label prescribe the true rounded bits on **all incident positions** of the chosen side. If $u=0$ or $v=0$, use that fully incident side everywhere. Then $`D\le(C+m)F`$ and (3) follows directly. Otherwise consider one of the two classes defined by the chosen component. Let $a,b$ now count the ones in its $r,s$ occupied positions in this component. Set $`w=C-b\ge v`$ and $`z=C-a\ge u`$. The two classes have counts $(a,b)$ and $(r-a,s-b)$.

We will show, averaging over the two class weights, that

```math
 D\ \le\ (C+m)F+
 \mathbb E\,\min\left\{\frac{uwz}{2z+u},\frac{vwz}{2w+v}\right\}.        \qquad (7)
```

Choose for each class whichever term is smaller. For the first term use the following test distribution within the class. Write $x,y$ for an individual label's sums of unused left and right means. The state $X0$ fixes the left bank and sets its unused bits to zero. The other states have the analogous meaning. Put $`P=z/(2z+u)\in[1/3,1/2]`$.

| State | Probability | Loss times $C$ | Signed contribution beyond $W$ |
|---|---:|---:|---:|
| $X0$ | $P$ | $Cx$ | $bx$ |
| $X1$ | $P$ | $C(u-x)$ | $b(u-x)+uy$ |
| $Y0$ | $1-2P$ | $Cy$ | $ay$ |

For the second term transpose the rule, including the roles of the two banks. We verify that one **common** sign matrix per draw supplies the last column, irrespective of which rule each class uses. Apply the inequality $`\langle H,A\rangle\le CL+(C+m)F`$ for entries of $H$ between minus one and one.

1. On $E$ take the sign of $W$. These entries contribute exactly $D$ since the prescribed bits there are true. On all remaining entries between incident positions take zero.
2. Draw one uniform real on $[0,1]$. In both classes put the state with unused bits one on the initial interval of its stated probability, the other states on the rest. On the unused-by-unused block use sign minus one on the first half and plus one on the rest. The constant mixed entry (equivalently $W$ plus the mean product) averages to zero against this sign. The subtracted prediction then adds $uy$ during $X1$ or $vx$ during $Y1$.
3. For an unused row and an incident column in the chosen component, only the class with that column bit one can contribute beyond $W$. Within that class choose plus one on $X0$ and minus one on $X1$. On the other states choose a value in $[-1,1]$ to make this sign have zero average. This is possible since neither specified sign occurs with probability above $1/2$, also under the transposed rule. Thus the correction is $x$ or $u-x$ on that column. Use the transposed prescription for unused columns and incident rows of the chosen component. Use zero on all other positions.

These signs are common to the labels. At a fixed label the correction to $W$ is the product of the discrepancy on the prescribed side and the actual opposite mean, which gives the table. The average of its third column minus its fourth is

```math
 P w u + ((1-2P)z-Pu)y = P w u .
```

This proves (7), using only the point inequalities. In particular arbitrary choices of multipliers for different corners are allowed.

## 4. Optimizing the bound

Replace the class probabilities in (7) by equal halves at cost at most $`\epsilon m C`$, since the two candidate minima belong to $[0,mC]$. Bound the minimum by the geometric mean. Cauchy–Schwarz across the two classes gives

```math
 D\le(C+m)F+\epsilon m C+\sqrt{g(r,u)g(s,v)}.                           \qquad (8)
```

Indeed the product of the two terms in (7) is $`[uz^2/(2z+u)] [vw^2/(2w+v)]`$. The function $`w^2/(2w+u)`$ is convex for $`w\ge0`$ with $`u\gt0`$, so the average over $a,r-a$ is maximized at $0,r$ and likewise on the other side.

We need two shape facts.

* Along $`(t,u)\mapsto(t+\eta,u+\eta)`$ within its domain, $g$ is nondecreasing. Writing $`w=C-t\ge u`$, the derivative is $`C^3/(2C+u)^2+[w^3-uw(w+u)]/(2w+u)^2`$. The first term is at least $`w^3/(2w+u)^2`$ and $`2w^3-uw(w+u)=w(w-u)(2w+u)\ge0`$. Thus $`g(r,u)\le h((R+r)/2)`$, and similarly on the right.
* The decreasing function $h$ is log concave for $`0\le t\lt m`$. With $u=m-t$ it is $u J(u)/2$ where $`J=C^2/(2C+u)+(l+u)^2/(2l+3u)`$ and $`l=C-m\ge0`$. Both terms increase after multiplication by $u$. Their second derivatives before multiplication are $`2C^2/(2C+u)^3`$ and $`2l^2/(2l+3u)^3`$. Hence $`u^2J''\le 2J/9`$ since $`u\le C`$. The second derivative of $`\ln(uJ)`$ is negative.

The geometric mean in (8) is therefore at most $`h((N+T)/2)\le h(\sqrt{|E|})`$ by (5). Combining with (6) gives

```math
 \frac{|E|}{2}-h(\sqrt{|E|})
      \le (C+2m)F+\epsilon(mC+|E|)\le 1600\epsilon m^2 .
```

Monotonicity at the defining root proves (3).

## 5. Matching examples with the radius everywhere

Pick a square of $n$ rows and $n$ columns. Use two labels at equal weight of types $i=0,1$. On both banks set all its incident bits to $i$ and all $u=m-n$ remaining means to

```math
 w_i=C-i n,\qquad t_i=\frac{w_i}{2w_i+u}
```

where the mean is $`t_i`$. Set $Z$ to $`\epsilon`$ on the square, zero on the unused-by-unused block, and $`t_1/2`$ elsewhere. These satisfy the pooled product bounds since the incident means are $1/2$, the other means $`(t_0+t_1)/2\le1/2`$. The same subset in (2) picking the type-one label gives violation $`1/2-\epsilon`$ everywhere on the square.

For (1) it suffices to check tests prescribing the true bits on the incident lines of the chosen side. Each change there raises $CL$ by $C$ times its label weight and changes the reading by at most $m$ times that weight in sum norm. The square costs $`(1/2-\epsilon)n^2`$. Off it use the triangle inequality across the two labels, representing the cross strips by the conditional products and the unused-by-unused block by zero. Per unused prescribed line of type $i$, a prescribed zero leaves budget $`w_i t_i`$ after its strip error. A prescribed one leaves $`w_i(1-t_i)-ut_i=w_i t_i`$ after both errors. Both orientations give the same value. The spare budget is exactly $h(n)$, proving feasibility.

**One body for every position and nonconstant mask.** At $`\epsilon=0`$ cover the two axes by sets of size $`n=\lfloor m\theta_c\rfloor`$, using at most three sets per axis since $`\theta_c\gt1/2`$. Take their at most nine squares. For each, the ordered pair of positive labels can vary freely. Even coincident labels are allowed by combining their conditional data linearly, since a test then assigns the same choice to both types. The convex hull for that square is an affine image of two independent label simplices, one per type, with $Z$ constant. Thus every position and nonconstant parity-zero mask attains the full violation at some point, and each such example violates the same mask throughout one covering square.

Adjoin these polytopes by convex hull to any admissible body satisfying (1) after the pooled bounds. Use nonnegative mixing weights summing to one and scale each lift and output by its weight. At weight zero a lift's recession directions have zero output by boundedness of its projection. The additional cost is $O(p)$ beyond the pooled bounds. All constraints (1) are convex and hence persist, and containment of atoms retains exact faces. In particular one can start with [the paired endpoint](../mf-red/radius.md) at `a43f110fe3779b652994747a04c86a705a589c6f` for $c=2$ and the ordinary four-cell endpoint there for $c=1$. The examples do not require a change in the leading inequality count. They defeat an inference of small individual violations from a fixed radius. They do not decide a minimum lift cost.

## 6. Verification and attribution

[Exact replay](saturation.py) brackets the roots, checks 407,808 test choices on two occupied labels, both radii and two errors for $`2\le m\le6`$, and checks 44,364 component and class parameters in (7)–(8). [Lean](Saturation.lean) checks (4)'s scalar inequalities, the cancellation and probabilities in the schedule, the final graph estimate, the derivative numerator and the matching unused-line budget. Lean 4.19.0 at trust zero with warnings fatal reports only `propext`, `Quot.sound` and `Classical.choice`. The global schedule, rounding, shape and polyhedral arguments are hand proofs. No independent review.

The test uses [the visible masks](../mf-payment/cells.md#2-exact-rectangle-count-after-projection) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1` and the earlier RED comparisons above. For the broader model compare [Bärmann, Martin and Schneider, v1, §2](https://arxiv.org/pdf/2009.11674v1#page=4) on the bipartite Boolean quadric hull with multiple-choice constraints. Their continuous product representation uses exact products. Our displayed entries may differ from conditional products subject to (1). The program and paper index queries included simultaneous mask violation and bipartite Boolean quadric inequalities. Academic reference and citation checks under arXiv 2009.11674 and [the journal DOI](https://doi.org/10.1137/22M147579X) used the arXiv 316 update through 29 December 2026, S2AG CS of 10 November and July Crossref links. Coverage outside CS and journal changes remain incomplete. Priority open.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-active-radius
python3 -B "$d/saturation.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Saturation.lean")
```
