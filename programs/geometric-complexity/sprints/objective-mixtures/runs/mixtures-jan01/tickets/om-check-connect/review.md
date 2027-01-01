# One marked set for two cut bounds

CHECK of [om-glue-cover, common.md](https://github.com/amcnamara/research-complexity/blob/d2ebb50c4434d304e2074122e5db34abe5d01682/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/common.md) at `d2ebb50c4434d304e2074122e5db34abe5d01682`. The obligation is [slack](../../../../../../OBLIGATIONS.md). Only the following two assertions about the fixed triple test are reviewed.

**(i) Confirmed for lifts.** Take all triple laws on $N$ labels and any nonempty real edge polytope $R$. Write $w$ for the expected indicator of the three edges and $`h_R(w)`$ for the maximum of $`w^\top z`$ on $R$. Suppose $`a,H(R)\le CN^2\log N`$. Use the span $M$ of differences of feasible slacks of any real lift with $a$ inequalities. Equations are free and fibers can be unbounded. Projection $P$ records physical differences. Here $`H(R)`$ is the maximum number of patterns on three distinct free bits, up to reversal, displayable at one maximizer under one labeling. Labels can be constants or signed bits with repetitions. Each display assigns positive mass to representatives of its pattern and all remaining mass to triples that can never be monochromatic.

**(ii) Confirmed for joint factors.** Assume just $`a\le CN^2\log N`$ for the width of an exact real nonnegative factorization of $`\Pr(\mathrm{monochromatic}\mid x)+h_R(w)-w^\top z`$ on all laws and every coloring and vertex pair $`(x,z)`$. Use the span $M$ of differences of the actual columns of the column factor. Here $P$ records evaluations against all row factors. No hypothesis on $`H(R)`$ enters.

In each case put $`K=\ker(P|_M)`$, $`L_0=1+a/N^2`$ and $`\ell=\log\log N`$. Write $`L_J`$ for support in $`J\subseteq I`$, where $`|I|=a`$, and $`\lambda_L(J)=\dim L-\dim L_J-\dim L_{I\setminus J}`$. For fixed $C$ and all sufficiently large $N$, one choice of $`W\subseteq B\subseteq I`$ and $`c=c(C)\gt0`$ gives

```math
\begin{aligned}
  \dim PM_B-\dim PM_{B\setminus W}&\ge cN^2,\\[0pt]
  \lambda_M(J)&\ge c|J\cap W|/(L_0\ell^2) && (|J|\le cN^2),\\[0pt]
  \lambda_K(J)&\ge c|J\cap W|/L_0 && (|J|\le cN/L_0).
\end{aligned}
```

These are simultaneous inequalities over original cuts. The loss is measured inside $B$.

## What the adverse test distinguishes

I froze the test and disclosed the 22 earlier reviews in this run before opening the source for this check. That experience included contact, incidence, signed grouping, projection and kernel arguments. The result record `results/om-check-connect.json` carries the full disclosure. This review has prior exposure.

I tried to separate the two kinds of connectivity by redundant coordinates, slack lineality and nonlinear column splitting. Two simpler implications fail.

* Let $`M=\langle(1,1,1)\rangle\oplus\mathbb R^3`$ and $`K=0\oplus\langle(1,1,1)\rangle`$. The two singleton cut functions have disjoint supports. Two independent size estimates would allow this.
* Let $`P(x,y)=x+y`$ on $`M=\mathbb R^2`$. Deleting the first coordinate costs one dimension in the first coordinate block and zero globally.

These are tests of the inferences. Neither example is asserted to meet the triple hypotheses. My check below compares the **same** physical subspace in two different projections. On the kernel side it charges the entire uncovered set once, directly by its image rank.

## Two sources of actual support restrictions

Fix a labeling with both signs of each of $r$ bits, allowing repetitions. Write $T$ for the space of arrays whose three-edge sums vanish on all tight triples. Pick a strictly positive law on these triples, avoiding every proper vertex tie hyperplane in their simplex. Finitely many vertices suffice. Winners agree on all tight readings and the same whole face wins in a relative neighborhood. All these laws are permissible.

**Lift.** A linear combination of feasible differences preserving all slacks preserves all equations and gives a lineality direction. Boundedness of $R$ kills its projection, so $P$ is well defined. At a relative interior point of the whole winning preimage, any direction in $M$ zero on the inequalities tight there lifts to small feasible motions of both signs. Both motions are optimal by linearity. Conversely differences in the preimage vanish there. Thus the direction space in slacks is a support restriction $Y$ and its projection equals the direction space of the winning face.

For $`r\ge3`$ the tight triples are exactly those containing an opposite pair. Each such pair has a common entry $g$. Indeed summing the two tight equations against the ends of a disjoint opposite pair and interchanging pairs gives equality. A third pair handles overlap. A same-sign copy edge has entry $`-2g`$. Adding $`g/2`$ on cross edges makes them change sign on switching a literal, and copies agree by comparison with an opposite. These coordinates are free by substitution. Thus $`PY\subseteq T`$ and $`\dim T=1+\binom r2`$.

I rechecked the [incidence estimate](https://github.com/amcnamara/research-complexity/blob/d2ebb50c4434d304e2074122e5db34abe5d01682/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/incidence.md#why-the-dimension-bound-survives-on-every-branch) for the smaller bit counts here. Define

```math
 q=\min\{j\ge3:4\binom j3\gt H(R)\},\qquad
 L=\lceil 2q\log(4N^3)\rceil,\qquad D_r=2rL+1.
```

For $`r/L\to\infty`$ the codimension of $PY$ in $T$ is at most $`D_r`$. Here is a direct check of the range and the conditioning.

Project to the edges among one positive representative of each bit. If codimension there exceeds $`2rL`$, keep annihilator equations of coefficient sum zero, losing at most one. Echelon reduction by lexicographically last edge $`(i,j)`$, $`i\gt j`$, gives at least $L$ first indices with at least $L$ pivots each, by counting the other rows. Identify the representatives independently with uniform signed unit vectors $`Z_i`$ in $q$ dimensions. If all signs occur, every array vanishing on the newly tight triples, shifted by half its new common opposite entry, has form $`Z_i^\top F Z_j`$ for one symmetric matrix $F$ with constant diagonal. The shift leaves the chosen equations unchanged. Bound survivors among all symmetric forms.

At a selected row, each pivot equation uses $`Z_i^\top F v_j`$ plus a linear form in $F$ fixed by earlier choices, with $`v_j=Z_j+\sum_{k\lt j}c_{jk}Z_k`$. Expose these earlier indices in order. At codimension $u$ of the span already obtained, at least $u$ axes lie outside it. For each, at least one sign increases the rank, by subtraction. For the random codimension $`b_i`$ after the row's $L$ pivot vectors, this gives $`\mathbb E b_i\le q\theta^L`$ with $`\theta=1-1/(2q)`$.

Now condition on all indices before $i$. For a current survivor space of dimension $f$, the two signs at each axis together impose at least the rank of that row of $F$ tested on the span of the $`v_j`$. Across the axes these tests have joint nullity at most $`q b_i`$. Averaging gives conditional expected remaining dimension at most $`\theta f+b_i/2`$. This bound tolerates correlation of the defect with previous survivors. After $L$ selected rows, the expectation plus the probability of missing a sign is at most

```math
      (q^2+Lq/2)\theta^L+2q\theta^r\lt1 .
```

Indeed $`q=O_C(N^{2/3}\log^{1/3}N)`$ and $`\theta^L\le1/(4N^3)`$. Some identification therefore has both signs and no surviving form. Its diagonal is minus three halves the new opposite entry, so that entry vanishes too.

Extend the representative identification to all literals by sign. Expose inside the old face by a generic law on the newly tight triples of the representatives. A sufficiently small positive mixture realizes the subface globally and old tight triples stay tight. The preceding calculation makes all winners agree on **all** representative edges. Small positive moves toward each pattern separately retain a common winner by the finite gaps outside. This gives $`4\binom q3`$ displays, a contradiction. Restoring the common opposite coordinate costs at most one dimension. This proves the estimate without a fixed positive lower bound on $`r/N`$.

**Joint factors.** On a point triple the monochromatic indicator is $`(1+x_ix_j+x_ix_k+x_jx_k)/4`$ for signs $x$. In differences the constant and support level cancel. The vertex part contributes the negative vertex difference. Thus evaluations identify each physical difference with an edge array. Uniqueness for $`N\ge5`$ follows since zero triangle sums force the differences of any two rows off those two indices to have all pair sums zero. With at least three other indices these differences vanish. The resulting common entry is zero. This identification preserves every image dimension and the kernel.

Let $Y$ be the restriction of $M$ to zero on the union of supports of row factors in the relative neighborhood above. Evaluations vanish there, hence on all tight triples by linearity on the simplex, giving $`PY\subseteq T`$. Fix one winning vertex throughout the neighborhood. Each assignment column at that vertex vanishes on the entire union by nonnegativity. Over uniform independent bits, average the actual columns with weights four times the product of two distinct free signs. The weights sum to zero, so the result belongs to $Y$. By the expansion its image is the signed cross array of those bits, zero elsewhere. This gives all the directions used below exactly, regardless of how the factors depend on the law or coloring. Set $`D_r=0`$ in this case.

## The quantifier over cuts

Supported dimensions are supermodular by the sum and intersection formula. Hence each nonnegative cut function is symmetric and submodular. Applying submodularity to $A$ and $`I\setminus J`$ gives

```math
 \lambda(A\setminus J)+\lambda(J\setminus A)
 \le\lambda(A)+\lambda(J).
```

Minimize $`\sum_A\lambda(A)+\rho |U|`$ over disjoint nonempty pieces of size at most $h$, with $U$ uncovered. The empty family bounds the charge by $`\rho a`$. Insert any $J$ up to the cap, clipping each old piece by removing $J$. Applying the inequality with the remainder of $J$ successively telescopes by disjointness. The old sum increases by at most $`\lambda(J)`$, and the insertion costs another $`\lambda(J)`$. Thus $`2\lambda(J)\ge\rho |J\cap U|`$ even across old boundaries. Choose independent minimizers with uncovered sets $B$ for $M$ and $O$ for $K$. Write $`D=I\setminus O`$.

## The full-space cuts leave most physical directions in the block

Let $m$ be the least odd integer at least $`24\log_2\log_2 N`$, $`p=2\lfloor(N-2)/(4m)\rfloor`$, $`n=mp`$, $`s=\lfloor n/3\rfloor`$ and $`d=\binom p2`$. Fix $n$ pairs of labels with signs. The fixed space $E$ has one coordinate per pair of distinct pairs, placed with the products of signs on their four edges, zero otherwise. Use these $`e=\binom n2`$ coordinates with the ordinary inner product.

Make a uniform partition of the pairs into $p$ groups of size $m$, independently flipping each pair. Give one bit to each group and both signs of an extra bit to spare labels. The signed cross arrays of the groups span $`S\subset E`$ of dimension $d$. They have disjoint supports of size $`m^2`$. The mean orthogonal projector is $`(d/e)I_E`$ by permutation symmetry and trace. Every off-diagonal entry averages to zero because two distinct edges leave at least one independent sign to the first power. For every grouping,

```math
  \dim T=d+p+1,\qquad \dim(PY\cap S)\ge d-D_{p+1}.
```

Indeed $`p/L\to\infty`$ in the lift case and $`D_{p+1}=o(d)`$. In particular $`a\gt0`$.

**Intersection estimate.** I checked the [rectangular argument](https://github.com/amcnamara/research-complexity/blob/d2ebb50c4434d304e2074122e5db34abe5d01682/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense/directions.md#why-the-intersection-estimate-applies) in the distribution used here. For fixed $`V\subseteq E`$ of dimension at most $`n^2/1024`$, split the groups uniformly into two equal banks. Each member of a basis of coordinate functionals on $`V\cap S`$ in group entries survives across the split with probability at least half. Retained functionals are still independent on the cross restriction. Conditional instead on the split of positions, the two signed groupings are independent. The cross restriction of $V$ is then fixed of dimension at most $`b^2/256`$, with $`b=n/2`$ and $`k=p/2`$.

For one bank let $X_1$ be its $`b\times k`$ signed grouping matrix and set $`\eta=2^{-m}+2^{-(m+1)/2}`$. For a fixed space of $`b\times t`$ matrices with observation kernel of dimension $f$ on at most $`b/16`$ rows, the expected dimension of parameters $Z$ with $`X_1 Z`$ in that space is at most $`f+\eta kt`$.

* Fix a linear reconstruction from observations, extending it arbitrarily. For genuine solutions, the residual lies in the observation kernel. Imposing zero residual costs at most $f$.
* A group having more than half its rows observed has probability at most $`2^m(1/16)^{m/2}=2^{-m}`$ by sampling without replacement. Zero its parameter row at cost at most $t$.
* Given the grouping and observed signs, the prescriptions are fixed linear maps of $Z$. In each of $`(m+1)/2`$ rounds take one unused unobserved position per remaining group. Flipping all fresh signs preserves the past. A simultaneous survivor of the two outcomes must have every remaining row zero. Their dimensions therefore sum to at most the previous dimension. Conditional averaging halves the bound in each round.

For the rectangle, filter by zeroing successive rows. The available row dimensions sum to the dimension of the fixed space. At most $`b/16`$ exceed $`b/16`$. Observe those rows. Fix the second signed grouping $`X_2`$ and consider matrices $A$ with $`AX_2^\top`$ in the fixed space. The observation kernel has dimension at most the sum, over other rows, of the dimensions of their available spaces intersected with $`\mathrm{im}\,X_2`$. This follows by filtering again, since multiplication on rows is injective. Each small available space is determined by at most $`b/16`$ coordinates. The one-bank estimate with $`t=1`$ bounds this sum in expectation by $`b\eta k`$. Independently applying it with $`t=k`$ on the first bank adds $`\eta k^2`$. Restoring the split yields

```math
       \mathbb E\dim(V\cap S)\le 2(m+1)\eta k^2 .
```

**Charge and averaging.** Use $`h_M=\lfloor n^2/1024\rfloor`$ and $`\rho_M=d/(10^5a)`$. Merge paid pieces up to the cap while possible. Subadditivity preserves the total budget. At most one final piece has size at most half the cap, so their number is $`O(1+a/n^2)=O_C(\log N)`$. All are fixed before sampling.

On $M$, clipping to $A$ modulo $M$ has kernel $`M_A+M_{I\setminus A}`$ and rank $`\lambda_M(A)`$. On $Y$ the common kernel of these tests splits into the supported parts on the pieces and $B$, because clipping preserves the defining zeros of $Y$. The image of each paid part lies in $`PM_A\cap T`$, of dimension at most $`\dim(PM_A\cap S)+p+1`$. Taking the quotient of $`PY\cap S`$ by its intersection with $`PM_B`$ gives

```math
 d-\dim(PM_B\cap S)\le D_{p+1}+d/10^5+
    \sum_A\left(\dim(PM_A\cap S)+p+1\right).
```

Each $`V=PM_A\cap E`$ meets the dimension cap. The sum has expectation $`o(d)`$ since $`\eta=O((\log N)^{-12})`$ and $`p=\Theta(N/\ell)`$. For $`U=PM_B\cap E`$, $`\dim(U\cap S)\le\mathop{\rm tr}(\Pi_U\Pi_S)`$ by extending an orthonormal basis of the intersection inside $S$. Averaging and using $`e/s^2\to9/2`$ gives

```math
    e-\dim(PM_B\cap E)\le (10^{-5}+o(1))e\le s^2/100 . \qquad (1)
```

This is the step that recovers a fixed space of quadratic dimension from much smaller random spaces.

## The kernel cuts force missing directions in the same space

Use $`h_K=\lfloor s^3/(16a)\rfloor`$ and $`\rho_K=s^2/(64a)`$. Use the first $`3s`$ of the **same pairs** in three banks of size $s$. Take $`X\subset E`$ with two $`s\times s`$ tables across banks one and three and banks two and three, zero elsewhere. Assign bank two from bank one by a signed permutation $Q$. In averages take the permutation uniformly with independent fair signs. Give bank three fresh bits and all remaining labels both signs of an extra bit. Opposites across the first two banks tested against bank three force $`X\cap T=G_Q=\{(U,QU)\}`$, with sufficiency by cancellation. For the corresponding forbidden coordinates $`I_Q`$ in $Y$,

```math
 Y_Q=X\cap PY\subseteq G_Q,\qquad
 \dim Y_Q\ge s^2-\delta,\qquad \delta=D_{2s+1}=o(s^2/\log^2 N).
```

For joint factors the product averages give the graph matrix units exactly. For lifts the estimate follows from $`L=O_C(N^{2/3}\log^{4/3}N)`$. The complementary graphs for $Q$ and $`-Q`$ show $`Z=X\cap PM`$ has codimension at most $`2\delta`$ in $X$.

### A fixed section before the matching

Write $`r_D=\dim X-\dim(X\cap PM_D)`$. Take any section on $Z$ extended linearly to $X$. Subtract its values from a section into $`M_D`$ on $`X\cap PM_D`$ and extend this difference to $X$ with values in $K$. Adding the correction gives one map $`\beta:X\to M`$, still a section on $Z$. For $`U_J`$ the span of the coordinate functionals on $J$ pulled back by $`\beta`$, this proves $`\dim U_O\le r_D`$. The bound survives every subsequent linear map.

Identify duals of tables with tables. Put $`A_Q=K^\perp\cap\mathbb R^{I_Q}`$ using zero padding, $`F_Q=\beta^\top A_Q`$ and $`S_Q=G_{-Q}=G_Q^\perp`$. The restriction of $`\beta z`$ to $`I_Q`$ can be canceled by a kernel direction precisely when every functional vanishing on the restricted kernel also vanishes on this restriction. Consequently $`Z\cap F_Q^\perp=Y_Q`$. Thus $`F_Q+Z^\perp=Y_Q^\perp\supseteq S_Q`$ and $`F_Q`$ has excess dimension at most $`\delta`$ modulo $`S_Q`$.

Use any surjection on the column factor to dimension $`b\ge s/2`$, writing primes for images. Then $`\dim F'_Q\ge sb-2\delta`$, since $`S'_Q`$ is still a graph. For any partition of $D$ into $g$ groups $`J_i`$ allowing empty groups, clip $`A_Q`$ to each group $`J=J_i`$. Each clipped covector vanishes on $`K_J+K_{I\setminus J}`$. Requiring it to vanish on the rest of $K$ costs at most $`\lambda_K(J)`$ dimensions, and puts it back in $`A_Q`$. After pullback and transformation, its space therefore has dimension at most $`\dim(U'_J\cap S'_Q)+\delta+\lambda_K(J)`$.

For $O$ use its entire image bound directly. Summing the restrictions reconstructs every original covector, even if their images overlap. The [partition estimate](https://github.com/amcnamara/research-complexity/blob/d2ebb50c4434d304e2074122e5db34abe5d01682/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/trace.md#arbitrary-groups-and-their-boundaries) therefore holds with a single charge for $O$.

```math
 sb-2\delta\le r_D+\sum_{i=1}^g
       \left(\dim(U'_{J_i}\cap S'_Q)+\delta+\lambda_K(J_i)\right). \qquad (2)
```

### Distribution and order of choices

Set $`g=\lceil32a^2/s^4\rceil`$. Assign each paid piece independently to a uniform group. For any one group, $`U=U_J`$ has finite law and $`\mathbb E\dim U\le a/g`$. The law determines **one** column map before either partition or matching is sampled. I checked the [trace argument](https://github.com/amcnamara/research-complexity/blob/d2ebb50c4434d304e2074122e5db34abe5d01682/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/trace.md#spreading-the-average-partial-trace) as follows.

For a table space $V$, let $`C(V)`$ sum the diagonal row blocks of its orthogonal projector, so it is positive semidefinite of trace $`\dim V`$. Put $`\alpha=2a/(gs)`$. Whenever a nonzero column space $L'$ satisfies $`\mathbb E\dim(U\cap(\mathbb R^{2s}\otimes L'))\ge\alpha\dim L'`$, quotient it out and use the resulting law. The mean dimension drops by at least the right side. Thus at most $`s/2`$ column dimensions are lost. In the remaining dimension $b$ all such tests are strict in the reverse direction.

For orthonormal basis columns $`D_U`$ of the quotient images, minimize over $`0\prec Y\preceq I`$

```math
 \mathbb E\log\det(D_U^\top(I\otimes Y)D_U)-\alpha\log\det Y .
```

Empty determinants are one. To check attainment, order eigenvalues $`1=y_0\ge y_1\ge\cdots\ge y_b`$ along a sequence approaching singularity and pass to convergent orthonormal eigenbases. In the limiting basis greedily choose independent rows of each $`D_U`$ in increasing index order, all table rows at each index. The selected count in the suffix beginning at $i$ equals the intersection dimension with tables on the limiting suffix space $`L_i`$, by rank on the prefix. All chosen full minors stay bounded away from zero on a common tail by finiteness. Keeping those minors in Cauchy–Binet lower bounds the objective by a constant plus

```math
 \sum_{i=1}^b
 \left(\alpha\dim L_i-\mathbb E\dim(U\cap(\mathbb R^{2s}\otimes L_i))\right)
 \log(y_{i-1}/y_i).
```

The fixed positive coefficients and diverging sum of log ratios exclude a singular limit. At a minimum, differentiate along $`Y^{1/2}(I-\tau H)Y^{1/2}`$ for positive semidefinite $H$ and small positive $`\tau`$. The projector formula for the transformed basis gives derivative $`\mathop{\rm tr}(H(\alpha I-\mathbb E C(U')))`$. Rank-one tests prove $`\mathbb E C(U')\preceq\alpha I`$ for the quotient followed by $`Y^{1/2}`$. This also handles a minimum at the upper constraint.

For fixed $`U'`$ compress the reflection $`(A,B)\mapsto(Q^\top B,QA)`$ to it. The squared Frobenius norm bounds the intersection dimension with its negative eigenspace $`S'_Q`$. For an orthonormal basis $`(A_i,B_i)`$ the entries are $`\langle B_i,QA_j\rangle+\langle B_j,QA_i\rangle`$. In the expected square of the first summand only terms with the same row index survive sign averaging and their partners are uniform. Writing $`C_A=\sum_i A_i^\top A_i`$ and similarly for $`C_B`$, summing and bounding the square of a sum gives

```math
 \mathbb E_Q\dim(U'\cap S'_Q)
 \le 4\mathop{\rm tr}(C_A C_B)/s
 \le \mathop{\rm tr}(C(U')^2)/s .
```

The second inequality is the nonnegative squared norm of $`C_A-C_B`$. Independence of the matching from the grouping matters here.

In a single group, including a piece of size $`h_i`$ enlarges a nested span by at most $`h_i`$ dimensions. Its projector increment is positive semidefinite and the partial trace increment has Frobenius norm bounded by its trace, at most $`h_i`$. Successively averaging independent membership indicators costs at most $`g^{-1}(1-g^{-1})\sum_i h_i^2\le ah_K/g`$ in mean squared norm. This follows from the two-point variance identity and convexity under previous averages. The squared norm of the mean is at most $`\alpha a/g`$ by the scaling and trace bounds. Taking expectations in (2) needs only equal group marginals. Subadditivity bounds the total kernel charge by $`\rho_K a`$. We obtain

```math
 s^2/2\le r_D+(g+2)\delta+2a^2/(gs^2)+ah_K/s+\rho_K a .
```

The defect term is $`o(s^2)`$ since $`g=O_C(\log^2 N)`$. The last three terms are at most $`s^2/16`$, $`s^2/16`$ and $`s^2/64`$, respectively. Hence $`r_D\ge s^2/4`$.

## Simultaneity and limits

Take $`W=B\cap O`$. By (1) the space $`PM_B\cap X`$ has codimension at most $`s^2/100`$ inside $X$. Its image modulo $`PM_D`$ has dimension at least $`r_D-s^2/100`$. Since $`B\setminus W\subseteq D`$, the required deletion costs at least $`6s^2/25`$. Both original cut inequalities follow by inclusion in the two uncovered sets. The same positive $c$ works after taking the minimum of the constants. Indeed $`s=\Theta(N)`$, $`d=\Theta(N^2/\ell^2)`$, $`a\le N^2 L_0`$ and $`1\le L_0\le1+C\log N`$. Thus $`h_M=\Omega(N^2)`$, $`h_K=\Omega(N/L_0)`$ even with the floors, $`\rho_M/2=\Omega(1/(L_0\ell^2))`$ and $`\rho_K/2=\Omega(1/L_0)`$. These estimates cover both quadratic and counting widths.

This verifies necessity only. The first missing implication for the slack obligation is an obstruction to both kinds of connectivity on actual triple faces, or a realization meeting all the requirements. Separate cuts and projected dimension alone leave that decision open. This review makes no assertion for other objectives.

## Verification and prior work

[Section.lean](Section.lean) proves existence of the corrected section, the uncovered rank bound after any linear transformation and the exact cancellation criterion. [Cut.lean](Cut.lean) proves the quotient rank identity for idempotent clipping, its dual cost after any linear map, and the paid group estimate given the graph excess and local span. [Halving.lean](Halving.lean) checks the residual cost, disjoint opposite outcomes and finite conditional sum. All nine printed results and the ten in the pinned [Common.lean](https://github.com/amcnamara/research-complexity/blob/d2ebb50c4434d304e2074122e5db34abe5d01682/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/Common.lean) and [Trace.lean](https://github.com/amcnamara/research-complexity/blob/d2ebb50c4434d304e2074122e5db34abe5d01682/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/Trace.lean) replays use only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19 at trust zero with warnings as errors. The two verdicts rely on hand proofs, including the geometry, random constructions, scaling, assembly and asymptotics.

[controls.py](controls.py) uses exact small cases. It tested 956,218 clipping inequalities including 154,650 crossing at least two pieces, 36,880 block comparisons and 301 minimizing tests meeting both the marked set and the exterior of the block. The flags include duplicate inequalities, a redundant ray and free lineality. A point polytope at zero gives a full table factorization by triple indicators. Splitting one indicator by global orientation changes the column under reversal while preserving every reading. All 96 tested signed products reproduced their arrays on all 364 point laws. For three scalar groups with the identity prescription the expected surviving dimension after three fresh rounds was $`3/8`$. Reusing the signs leaves $`3/2`$. These controls test individual inferences at small sizes. The pinned scripts also passed, including 27,888 signed groupings and 1,472 signed reflections.

[Grohe, Definition 4.1](https://arxiv.org/pdf/1605.06704#page=25) uses one connectivity function with coefficient one on the smaller marked side of every cut. Here two functions have restricted cut sizes and weaker rates with a common visible deletion. [Franks, Theorem 77](https://arxiv.org/pdf/1801.01412#page=30) characterizes approximate isotropy for weighted vectors with a prescribed positive definite target. The one-sided mean partial trace bound for quotiented table spaces was checked above. Neither theorem is an external premise.

The program semantic comparison found the parent. The wider history graph was stale and the public semantic shortlist yielded no equivalent statement. I checked the primary definitions and theorem and both citation directions in the partial local graph. Coverage includes arXiv through 2026-12-29, S2AG CS v2 of 2026-11-10 with citing years from 2020, and linked Crossref through 2026-07. In S2AG and Crossref respectively, `arxiv:1605.06704` and `doi:10.48550/arxiv.1605.06704` each gave seven and four citing records, zero references. For `arxiv:1801.01412` and `doi:10.1145/3188745.3188932` each gave two and two citing records and zero and six references. The Grohe search resolved only the preprint. Edition coverage and priority remain open.

Replay from the checkout root with the shared Lean dependencies available.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-connect
python3 -B "$d/controls.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Section Cut Halving; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  done
)
p=d2ebb50c4434d304e2074122e5db34abe5d01682:programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-glue-cover/
for f in common trace; do
  git show "${p}$f.py" | python3 -B -
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Common Trace; do
    git show "${p}$f.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
  done
)
node graph/github_math.cjs "$d/review.md"
```
