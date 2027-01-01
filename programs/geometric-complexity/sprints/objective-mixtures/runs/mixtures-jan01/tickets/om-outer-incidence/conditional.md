# A simultaneous obstruction after conditioning the indicator lift

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** Use [one pure facet and the prescribed matching](anchor.md). A polynomial-size outer lift and **any** polynomial-size solution of the local indicator test would have the following property. It concerns one fixed projection, including its zero faces.

* On all but an exponentially small fraction of disjoint pairs in an $`(r-1)`$-label test, a single pinned word and selected winner remain incompatible with a common change of lifted slacks throughout **every** cell containing that winner specified by $`\Omega(r/\log r)`$ or fewer coordinate observations. The precise budget is (1) below. All observations use the same preimages, but those can be chosen arbitrarily before the test.
* In each such cell there is a supporting obstruction given by a nonnegative sum of outer slack functions whose projected inequality is crossed by the pinned translation. Every coordinate in that sum can vanish at some point of the **same** coupled indicator lift satisfying the observations. No one such point can make them all vanish. The coefficients add exactly under subdivision. One signed family per word works on all the cells simultaneously.
* Even at the single winner, every lifted realization of a positive step along that word has to **decrease** more slacks than the observation budget. A separate positive step size is allowed for each winner and word, however small.

These are necessary properties even if a cheap indicator lift exists. They rule out particular ways of implementing the margins, including a conditional cover by common changes. I do not infer the desired lower on the indicator price from them.

## 1. Fixed choices and the quantitative statement

Let $`F=P^{w_A}`$, $`Z_A`$ and the list of marked ridges be as in [anchor, sections 1–2](anchor.md#1-there-is-always-a-facet). Here and below $`Z_A`$ uses **all** the open winners on $F$. Take the outer lift restricted to $F$, with $p$ remaining inequalities. Write $s$ for the vector of their slacks. Fix the preimages $`s_z`$ for $`z\in Z_A`$ and the indicated supporting certificates for the marked ridges. Write $`J_z`$ for the positive support of $`s_z`$ and $`t_z=1_{J_z}`$. Lift any qualifying local indicator polytope with $h$ inequalities.

**Coupling.** Add the outer lift, with slack vector $s$, and impose
$`\delta t_i\le s_i\le M t_i`$ for one $`0\lt\delta\le M`$ containing every designated pair $`(s_z,t_z)`$. Finiteness suffices. Call this domain $X$ with $`H=h+3p`$ inequalities, counting both bounds. Its actual indicator image can shrink. It keeps all required points, and its physical projection lies in $F$ avoiding every listed ridge, since the chosen certificate on each ridge uses a coordinate with $`t_i\gt0`$. Fix a point $`x_z`$ of $X$ over each designated pair. No compactness of these lifts is assumed.

Use any fixed list of $L$ Boolean observations on the selected winners. Include all $p$ indicator bits. For example, one may also include the positive supports of all $H$ slacks at $`x_z`$, or any prespecified binary labels. A cell is the set of winners agreeing on specified outcomes of at most $q$ observations. Count the whole set as a cell. We need at most
$`N_q=\sum_{j=0}^q2^j\binom Lj`$
cells. Write $`m=r-1`$. The exceptional fraction in the test below is at most

```math
        p(1+H+p)N_q(2/3)^m .                                          \qquad (1)
```

For polynomial $`p,h,L`$ this is exponentially small at $`q=\lfloor c r/\log_2 r\rfloor`$ with a sufficiently small positive constant depending only on the degree bound. The formula also works with an arbitrary finite list of cells in place of this list, using its size after adjoining the whole set and complements if needed. Do not choose the observations after seeing the exceptional pairs.

**Rows and words.** Reserve the last outside pair and index the other pairs by $`[m]`$. For $`V\subseteq[m]`$ take the mode $01$ word with pin $a$, the first endpoint on $V$, the second on the other data pairs and the first on the reserved pair. Write $`b_V`$ for its loss slope. For $`B\subseteq[m]`$ take the actual mask with the first endpoints on $B$ and pad to size $r$ from $`A\setminus\{a\}`$ and the second reserved endpoint. Write $`v_B`$ for the pure price. The loss is $`g(|B\cap V|)`$ and the anchor loss is zero. For each $B$ fix **any** $`z_B\in Z_A`$ winning over $F$ at $`v_B`$, possible by [anchor, (1)](anchor.md#1-there-is-always-a-facet). Repetition is allowed. We use only these selected winners for the cells. Count pairs with $`B\cap V=\varnothing`$ with multiplicity in $B$.

## 2. The obstruction on an ordinary cell

In slack coordinates the lifted affine space has a direction subspace $U$ and a linear map on $U$ giving physical changes. To see well-definedness, a change leaving slacks fixed is a lineality direction and hence has zero image by boundedness of $F$. Free equations remain in force. Let $K$ be the kernel of that physical map on $U$, and $`\pi:\mathbb R^p\to\mathbb R^p/K`$ the quotient map. Fix any $`d_V\in U`$ with physical change $`-b_V`$. Such a change exists by the [anchor steps](anchor.md#1-there-is-always-a-facet). Thus every vector in $`d_V+K`$ gives that same physical change.

For each $V$ there are signed vectors $`\lambda_z\in K^\perp`$ on the distinct selected winners. They obey

```math
      \lambda_z^\top d_V\le0 \quad\text{for every }z,\qquad
      \lambda_{z_B}^\top d_V\lt0
             \quad\text{outside the exceptions of (1) on disjoint pairs}.     \qquad (2)
```

For each cell $E$, form
$`u_E=\sum_{z\in E}\lambda_z`$.
Then $`u_E\ge0`$ coordinatewise. If $E$ contains the winner of a nonexceptional disjoint pair for $V$, it follows that $`u_E^\top d_V\lt0`$. Call such an aggregate marked. A common change of lifted slacks cannot work throughout this cell, since

```math
       u_{E,i}=0\quad\text{whenever }i\in\bigcap_{z\in E}J_z.           \qquad (3)
```

Indeed any common change in $`d_V+K`$ must be nonnegative on the other coordinates for a positive step at every winner. That contradicts its negative pairing with $`u_E`$.

**Actual incidence.** A nonnegative $`u\in K^\perp`$ gives a valid inequality $`u^\top s\ge0`$ on $F$, since this affine functional depends only on the physical point there. If $`u^\top d_V\lt0`$, its slack is strictly positive at every point of $X$. Otherwise take such a point of zero slack. It lies on no listed ridge. All its incident facets in $F$ permit the step $`-b_V`$, so a small step stays in $F$, contradicting validity. Call $I$ the support of $u$. No point of $X$ has $`t_i=0`$ on all of $I$. This holds for **every** nonnegative representation of such an inequality. The aggregate need not itself define an original facet.

For each $i$ with $`u_{E,i}\gt0`$ the following is an actual point in $X$ even though its coefficients may have either sign,

```math
              x^{E,i}=\frac{\sum_{z\in E}\lambda_{z,i} x_z}{u_{E,i}},
                \qquad t_i(x^{E,i})=0 .                               \qquad (4)
```

It lies in the affine hull of the listed preimages in that cell, hence preserves every fixed indicator bit there. It also preserves any common zero of their affine slacks. For observations of positivity of inner slacks we can preserve positivity too with the additional tests in section 4. Arbitrary extra observation labels simply specify which preimages enter (4).

In particular the matrix $`M^E_{ij}=\sum_{z\in E}\lambda_{z,i}t_{z,j}`$ is nonnegative with zero diagonal and entries at most $`u_{E,i}`$. On a zero row total these assertions follow by applying the weighted positivity below to $`t_j,1-t_j`$. For a marked aggregate **each** row with positive total must hit every listed ridge support, as well as every marked support just defined. The corresponding row divided by its total is the actual indicator projection in (4). When the cell with the extra condition $`t_j=1`$ is also tested, the column is exactly its aggregate. In particular these matrices across different cells cannot be chosen independently.

## 3. Proof by allowing the step length to vary

For each cell include as nonnegative functions on the selected winners its indicator times one, each of the $H$ slacks of $X$ at $`x_z`$, and each of the $p$ values $`s_{z,i}`$. List them in a vector $`f_z`$ of length $`N\le(1+H+p)N_q`$. The whole-set block includes the original outer slacks. For a given $V$ consider all nonnegative matrices $C$ with $p$ rows and $N$ columns and all individually nonnegative lengths $`\tau_z`$ satisfying

```math
                      \pi C f_z=\pi s_z+\tau_z\pi d_V
                              \quad\text{for every }z .                \qquad (5)
```

The zero lengths are feasible. The output is an actual outer preimage at each winner by the quotient equality. By averaging finitely many solutions we can simultaneously make every length positive that can ever be positive. Do this separately for every $V$, with no common step size or calibration across either index.

For the pure row $B$ take any supporting multiplier vector $`c_B\ge0`$ for $F$ in the outer lift. Its optimum is attained at $`z_B`$. Consequently for these choices

```math
        c_B^\top C_V f_{z_B}=\tau_{z_B,V}\,v_B^\top b_V
                        =\tau_{z_B,V}\,g(|B\cap V|).                   \qquad (6)
```

The left side is a sum of at most $pN$ nonnegative products between $B$ and $V$, by expanding the two indices. Each positive rectangle of a product misses every single-hit pair. Such a rectangle contains at most $`2^m`$ disjoint pairs by the [direct rectangle bound](../../../../MODEL.md#cheap-checks-before-investing).

For clarity, split its row family and column family by their last bit into $`A_0,A_1`$ and $`B_0,B_1`$ after deletion. On one fewer label the rectangles $`(A_0\cup A_1)\times B_0`$ and $`A_0\times(B_0\cup B_1)`$ still miss all single hits. Together their counts with multiplicity dominate the original disjoint count. A disjoint pair in the $00$ block cannot also occur in **both** cross blocks since its $11$ extension would be a single hit. This proves the induction from the empty ground set.

Among the $`3^m`$ disjoint pairs, at most the fraction (1) can have positive lengths in (5). This is a zeros-only argument. It makes no assumption on how fast the positive values approach zero.

**One simultaneous separator.** In the product of the quotient spaces indexed by $z$ put

```math
 \mathcal C=\{(\pi C f_z)_z:C\ge0\},\qquad
 y=(\pi s_z)_z,\qquad
 T=\mathrm{cone}(\mathcal C-y) .
```

The cone $`\mathcal C`$ is finitely generated, $`y\in\mathcal C`$ and $`T=\mathcal C+\mathbb R y`$ is closed polyhedral. Let $`D_z`$ denote the tuple with $`\pi d_V`$ only in block $z$. If the length at $z$ can never be positive in (5), then

```math
        D_z\notin T+\mathrm{cone}\{-D_{z'}:\text{all }z'\}.           \qquad (7)
```

Membership would put $`D_z+\sum_{z'}a_{z'}D_{z'}`$, $`a_{z'}\ge0`$, in $T$, giving a feasible positive step at $z$ by the definition of $T$. Separate the point from this closed cone. The functional is nonnegative on $`\mathcal C`$, zero at $y$, nonpositive on every $`D_{z'}`$ and strictly negative at $`D_z`$. Sum one such functional for each impossible length. Use zero if there are none. Pulling the blocks back by $`\pi`$ gives precisely $`\lambda_z\in K^\perp`$ satisfying (2), and

```math
       \sum_z f_{z,j}\lambda_z\ge0\quad\text{for every }j,\qquad
       \sum_z \lambda_z^\top s_z=0 .                                  \qquad (8)
```

The vector inequalities follow by using single-entry matrices $C$. All the hidden coordinates can change independently for each word and point in the quotient. Nothing in the derivation of (8) fixes them in advance.

For any cell $E$ and any affine function $l$ nonnegative on $X$, (8) implies
$`\sum_{z\in E}l(x_z)\lambda_z\ge0`$
by affine Farkas on $X$, including the constant feature. This works on unbounded lifts as well. For each $i$ the sum $`\sum_{z\in E}s_{z,i}\lambda_{z,i}`$ is nonnegative. In the whole set all such sums are zero by (8). For the stated coordinate cells any complement partitions into tested cells, by the first disagreeing observation. Thus the individual sums vanish also in $E$. For a general prescribed list include complements as well, charging them in the list size.

Apply weighted positivity to $`t_i`$ and $`s_i-\delta t_i`$ to deduce $`\sum_{z\in E}t_{z,i}\lambda_{z,i}=0`$. This proves (3). For a positive coordinate of $`u_E`$, the signed average (4) has weights of total one. It satisfies every equation by affinity, and every inequality by (8), including $`t_i=0`$ by the last identity. This proves the incidence claim.

## 4. Consequences at a surviving pair

Fix a nonexceptional disjoint pair and write $`z_*=z_B`$. Every tested cell containing $`z_*`$ has a marked aggregate for this **same** $V$ by (2). We give three consequences.

**Many decreases.** For any $`S\subseteq J_{z_*}`$ of size at most $q$, test the cell fixing these bits to one. Its aggregate vanishes on $S$. Thus no vector in $`d_V+K`$ can be nonnegative outside $S$. A feasible change of positive length at the specified preimage can decrease only slacks that start positive. Divide by its length to conclude that it must decrease more than $q$ slacks, even allowing a completely new lifted endpoint. Equivalently there is no such small $S$ hitting the supports of every nonnegative pullback in $`K^\perp`$ crossed by this translation. This conclusion concerns pullbacks including redundant inequalities.

**A chain of dependencies.** For a tested cell $E$ through $`z_*`$ put $`\Lambda=\mathrm{supp}(u_E)`$ and take the cone

```math
        U_E=\{v\in K^\perp : v\ge0,\ \mathrm{supp}(v)\subseteq\Lambda\}.
```

This is the face with support $`\Lambda`$ in a linear section of the orthant. It contains an extreme ray $`\rho`$ with $`\rho^\top d_V\lt0`$, by decomposing $`u_E`$. No such ray has a coordinate private to it among the extreme rays of this face. Indeed for $`i\in\mathrm{supp}(\rho)`$, the point (4) must hit $`\mathrm{supp}(\rho)`$. Take $j$ there with $`M^E_{ij}\gt0`$. Column $j$ lies in $`U_E`$ by the bounds on the matrix and the common kernel. Its coordinate $j$ is zero. Decomposing this column supplies a different extreme ray positive at $i$.

Consequently $`\rho`$ lies in the span of the other extreme rays. For a direct proof, take their sum. It is strictly positive wherever $`\rho`$ is, so a sufficiently small positive multiple of $`\rho`$ can be subtracted while staying in the cone. Decompose the remainder and rearrange. In particular this face is nonsimplicial.

Starting at the whole set, take such a ray and choose $`j\in J_{z_*}\cap\mathrm{supp}(\rho)`$, possible since $`x_{z_*}\in X`$. Fix $`t_j=1`$ for the next cell. The new aggregate is column $j$, is still marked, and loses coordinate $j$. Thus the face strictly decreases, dropping the chosen ray. The number of extreme rays minus dimension decreases by at least one. Indeed the dropped ray is in the span of all the others, so the remaining dropped rays already span the quotient by the smaller face's span. This works for $q$ steps, with another nonsimplicial face at the end. It forces at least $`q+1`$ independent dependencies among extreme rays of the first face. These are dependencies of the pullback cone, not additional priced inequalities.

**Other views of the same lift.** If the observations include positivity of inner slacks, add for each tested cell and each such slack positive throughout it the slack minus its positive minimum on the selected points of that cell, multiplied by its indicator. This increases the count in (1) by at most $`p H N_q(2/3)^m`$. Equation (4) now preserves those strict signs too. More generally arbitrary prespecified nonnegative features can be added at the corresponding cost in $N$. For instance many descriptions over the same selected points can be tested together, by including the affine slacks of each on each cell. The strict witness in (2) persists with the revised budget.

## 5. What remains unpaid

The [affine-domain test](../om-switch-outer/fibers.md) regroups outer slacks for fixed choices of displacements. Here even **separate, variable positive step lengths on each winner and word** cannot admit the representation (5) with the stated small feature list. The zero-length option and (7) give the simultaneous signed witnesses and the actual conditional points (4). Neither a preferred preimage nor an inverse-polynomial gap is used. The argument applies to arbitrary admissible outer bodies in the [one-facet restriction](anchor.md#3-equivalence-and-proximity) and allows arbitrary signed changes of invisible directions.

The gap is precise. An inexpensive indicator lift supplies the points and inequalities used in (4). It does **not** automatically provide one feature representation (5) of all translated preimages, or a cover of the winners by a small list of cells with common changes. It may allow all the conditional hits of a supporting inequality while excluding their simultaneous zero. The number of ray dependencies by itself gives no bound of the desired order on $h$. This is an obstruction to inferring a simple common representation, and a test for any stronger proposed implication. The uniform lower bound stays open.

The proof uses the [same comparison pin](incidence.md#scope-and-comparison). It invokes no comparison-body premise. For the earlier contact controls, [KERNEL](../om-kernel-radial/contacts.md) also treats neighborhoods of all the one-hit and two-hit means, on a specified centered body with a polynomial budget and other centers. The [linear-cost refinement](edges.md) uses the corresponding slopes for a different question about the incident marked facets with every open winner. No priority claim or independent review is made.
