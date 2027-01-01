# Counting independent equations along a sequence of actual faces

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use [the fixed core and one-way transfer](contacts.md). The [three-face test](relations.md) requires short linear dependencies locally. Here we account for **reuse of the same equations at different stages**. The measurement is the number of coordinate bases of the equations already used. It remains valid if the next face makes some of those equations disappear on the remaining coordinates.

## Result

Fix $`a,H(R)\le C N^2\log N`$ as before, and put $`L=1+a/N^2`$. Reserve **any** $`\lfloor N/2\rfloor`$ physical labels. There exists a sequence of nested faces of the negative body $R$ obtained by actual triple laws on the other labels, taking full preimage faces in the given lift. On reaching the last face, the projection to the reserved labels still supports the complete smaller test with contact count at most $`H(R)`$. In particular its dimension is $`\Omega(N^2)`$ by the [dimension test](incidence.md#why-the-dimension-bound-survives-on-every-branch).

Let $`M_0`$ be the span of original feasible slack differences. There are at least

```math
             \Omega_C\left(\frac{N^2}{L\log(2L)}\right)               \qquad (1)
```

independent equations in $`M_0^\perp`$ selected along this **one sequence**. At selection, outside the coordinates already made tight, each uses at most

```math
             h_*=O_C\left((1+H(R))^{1/3}(\log N)L^2\right)            \qquad (2)
```

indices. In fact the equations come in groups, each on one such additional set, with the sum of the sizes of these sets $`O(N^2 L)`$, counting repetitions. These supports are from the unions of three actual sets of new tight inequalities. Earlier coordinates are allowed in lifting each equation to $`M_0^\perp`$.

There is a consequence **at the last face alone**. Write $I$ for the indices tight throughout its preimage. The space $`M_0^\perp`$ supported on $I$ has dimension at least half the count obtained in (1), or the last face's equations on the remaining coordinates include at least half that many independent equations of support at most (2). To see this, project the selected space off $I$ and take a basis from the projected list. No additional support can appear. For a simple lift the first alternative is impossible and the whole list survives. As in [the perturbation argument](basis.md#perturbation-and-the-quantifier-over-contacts), one may assume simplicity when testing the implication about $H$ over **all** bodies, at the cost of allowing the image to change.

Thus at counting cost, in the simple case a single remaining system on the last face has $`\Omega_C(N^2/(\log N\log\log N))`$ independent equations, each on $`O_C(N^{2/3}(\log N)^{10/3})`$ indices, while still allowing a test on a linear number of labels. These equations can involve inequalities slack throughout the final face. There is no claim that each is necessary for the projection onto the reserved labels.

## A count that permits repeated use

For a subspace $U$ of equations on the current coordinates, let $`b(U)`$ count the bases of coordinate functionals on $U$, by index sets. Put

```math
                 Z(U)=2^{\dim U}b(U),\qquad Z(0)=1 .
```

At every step the current slack direction space is a support restriction of $`M_0`$, with the previously tight coordinates set to zero and then removed. This follows from small motions of both signs at a relative interior point of the preimage face. Its equation space is the projection of $`M_0^\perp`$ onto the remaining coordinates. Indeed the annihilator of the intersection with a coordinate subspace is the sum of the two annihilators. Thus every local equation lifts, and all previous equations project further as the face shrinks.

**Adding equations.** Suppose $`U'=U+D`$, with $D$ supported on at most $h$ coordinates and $`b=\dim U'-\dim U`$. Then

```math
                      Z(U')\le 2^b\binom hb Z(U).                    \qquad (3)
```

Start with a row basis of $U$ and add $b$ rows of $D$. Expand any nonzero full minor along the added rows. At least one term uses $b$ coordinates of their support together with a basis for $U$. Counting all such pairs bounds the number of bases, regardless of the coefficients or the signs of the other terms.

**Dropping coordinates.** Write $`f_U(x)=\sum_A\prod_{i\in A}x_i`$, with $A$ running over the coordinate bases of $U$. For the removal of a set $J$ write $`x^J_i=1/2`$ on $J$ and one elsewhere. With $`V=\pi_{\bar J}U`$ the coordinate projection,

```math
             Z(V)\le 2^{\dim U} f_U(x^J)\le Z(U).                    \qquad (4)
```

Fix $`m=\dim U-\dim V`$ indices of $J$ giving a coordinate basis on the kernel of projection. Every basis on $V$ extends by those fixed indices to a distinct basis on $U$. The extra weight is exactly $`2^{-m}`$. This explains the rank factor in $Z$.

**Three choices.** Suppose $U$ contains an $r$-dimensional space supported on $`J_1\cup J_2\cup J_3`$. Then some choice satisfies

```math
                    Z(\pi_{\bar J_i}U)\le (5/6)^r Z(U).              \qquad (5)
```

Every coordinate basis meets the union in at least $r$ places, since restriction to those basis coordinates is injective. The arithmetic mean of the three weight vectors in (4) has entries at most $`5/6`$ on the union and at most one elsewhere. At this mean $`f_U`$ is at most $`(5/6)^r b(U)`$. By [log-concavity of basis polynomials](#the-log-concavity-input) at least one of the three values is no greater than the value at the mean. Use (4) for that choice. No pairwise disjointness or genericity is required.

**Accumulation.** Start with $`U=0`$. At visit $j$ with three choices of next face, adjoin the available $`r_j`$-dimensional space $`D_j`$ of equations on the union of their three new tight sets, of total union size $`h_j`$. Lift just $`b_j`$ independent new rows as in (3) to original equations and record them. The chosen lifts from all visits are independent. Otherwise project a dependence to the coordinates still present at its last contributing visit. The earlier equations project into the previous $U$, and the last rows were independent modulo that space. Now apply (5) to $`U+D_j`$, move to the indicated child and project the enlarged space. At any intervening restrictions simply use (4).

Write $`B=\sum_j b_j`$, $`F=\sum_j h_j`$ and $`T=\sum_j r_j`$. Since the final count is at least one, multiplication gives

```math
              (6/5)^T\le 2^B\prod_j\binom{h_j}{b_j}
                         \le 2^B\binom FB.                           \qquad (6)
```

For the last inequality use disjoint formal copies of the lists, even if actual coordinates recur. For $`T\gt0`$ this implies $`B=\Omega(T/\log(2F/T))`$. In fact $`0\lt B\le T\le F`$ and $`T\log(6/5)\le B\log(2\mathrm e F/B)`$. Divide by $B$ and absorb the term $`\log(T/B)`$ using $`\log x\le x\log(6/5)/2+O(1)`$ for $`x\ge1`$.

The logarithm allows even repeated use of the same space. For example, take $r$ rows on disjoint blocks of $`3^k`$ coordinates, each constant one on its own block. In each of $k$ rounds partition what remains in every block into three equal parts. The three choices delete respectively the first, second or third parts across all blocks. No matter which is chosen, every row remains present on $`2^k`$ coordinates at the end. The count drops by a factor $`(2/3)^r`$ per round, with **zero** new ranks after the first. This is a check of the counting inequality alone.

## Making enough visits

Put $`l=\lceil C_0((1+H(R))^{1/3}\log(4N^3)+L)\rceil`$ for a sufficiently large absolute constant $`C_0`$. Thus $`l=o(N)`$. Use three banks of $`q=\lfloor N/(6l)\rfloor`$ blocks of $l$ labels on the unreserved half. As in [the block test](local.md#many-choices-with-all-earlier-targets-zero), use the $`m_*=\lceil3q^2/4\rceil=\Theta(N^2/l^2)`$ block triples whose indices from zero sum to $`\lfloor3(q-1)/2\rfloor`$, in any order. Each stage carries the complete $l$-label triple problem by averaging the six placements of its three positions across the three current blocks.

For clarity, the earlier support always stays tight on a current labeling. Give all lower blocks in each bank constant zero and all higher ones constant one. Each earlier block triple has both a lower and a higher index. Thus a sufficiently small move from the earlier exposing law toward any present law realizes exactly the desired whole subface. This works with arbitrary histories. The contact count on each local projection is at most $`H(R)`$, since all earlier mass is tight and a fixed preimage of a common winner may be used throughout. At the very end give the entire first bank zero and the entire second bank one, leaving the reserved labels available. This proves the promised remaining test.

At the start of each block stage compare the maximum possible number of new tight indices through **any** chain within this local problem to

```math
                            A=2a/m_*=O(Ll^2).
```

If the maximum exceeds $A$, take such a chain and continue to the next stage. Maxima exist by finiteness of face sets and small moves. Fewer than half the stages can be so spent, since along one sequence each original index becomes tight at most once. On every other stage all subsequent choices within it have cumulative additional cost at most $A$. This is an upper bound on a chain of active sets, with no size bound on the union of all the alternatives.

### Repeated visits within a stage

On each of these latter stages put $`n=\lfloor l/2\rfloor`$ and start with $n$ opposite pairs, assigning a spare consistently. Use the [completed faces and deficit bound](incidence.md#why-the-dimension-bound-survives-on-every-branch) on this local projection. Namely, let $`u=\min\{j\ge3:4\binom j3\gt H(R)\}`$, $`k=\lceil2u\log(4N^3)\rceil`$, $`D=2nk+1`$, $`\delta=D/n`$. At $`m\ge n/4`$ bits, every completed face $Y$ has

```math
                    0\le e(Y)=1+\binom m2-\dim Y\le D .
```

Here dimensions are in the local edge image. The signed identification estimate applies since $`n/(8u)`$ exceeds $`16\log(4N^3)`$ by a sufficiently large choice of $`C_0`$. Also $`\delta/l`$ can be made smaller than any fixed positive constant by that choice. All descendant stages considered here are within the current block test.

Pick a completed descendant, allowing the present completed face itself, maximizing

```math
                  \Psi(Y)=e(Y)/D+|I(Y)|/A+8m/n ,                    \qquad (7)
```

where $`I(Y)`$ counts only new tight indices since the current block stage began. Keep $`m\ge n/4`$ throughout. Initially the maximum is at least eight since one may complete without identifying any pair of variables. The first two terms total at most two. At a maximizing parent with $`m\ge5n/8`$ use the [observed-coordinate degree choice](incidence.md#balancing-dimension-and-actual-lift-costs), with at least half its bits available. For a further completion on $t$ disjoint newly merged pairs there, with $`t\le n/16`$, the same calculation gives

```math
  -17t\delta\le e(\text{child})-e(\text{parent})\le8t\delta,\qquad
  |I(\text{child})\setminus I(\text{parent})|\le25t A/n.             \qquad (8)
```

Indeed the new equations lose at most $`17t\delta`$ rank on the parent by the degree choice, giving the lower bound. Maximality in (7) and monotonicity of active indices give the other bounds. The original number of inequalities does not enter (8) except through the stage budget.

Choose a power of two $t$ between $`C_2 L`$ and $`2C_2 L`$ for a sufficiently large absolute constant $`C_2`$. Take $`C_0`$ sufficiently large afterward. Use the [two baseline matchings and the signed shifts](relations.md#comparing-with-two-fixed-lists) with $s$ equal to one quarter of the available bits rounded down. Each completion costs $`O(tlL)`$ indices by (8). The projected graph dimension $`d=ts`$ loses at most $`\lceil42t\delta\rceil`$ by (1) there, hence retains at least half. This last inequality suffices for the signed shift count, with no need for a vanishing relative error. If the two baseline lists in union have size $h$, then $`h/d=O(L)`$ by (8) with absolute constant independent of $`C_0,C_2`$. Thus $`2t\gt16h/d`$ by the choice of $`C_2`$. Some third choice forces

```math
                    r_j=\Omega(tl/L),\qquad h_j=O(tlL),             \qquad (9)
```

by the three-face proof. The extra equations are on the remaining indices at the current parent, hence eligible for (3)–(5). Select the child given by (5). All three choices in this application merge exactly $t$ pairs.

Now maximize (7) anew among completed descendants of that child. The deliberate step decreased (7) by at most $`25t/n`$ by the first bound of (8), and the new maximization cannot decrease it. After $`j\le\lfloor n/(25t)\rfloor`$ deliberate steps the maximum is at least seven, forcing $`m\ge5n/8`$. Each deliberate step itself stays above $`n/4`$. This justifies $`\Theta(l/t)`$ visits on the stage, allowing the reoptimizations to consume other bits as needed.

In total the visits have $`T=\Omega(N^2/L)`$, $`F=O(N^2L)`$ and each $`h_j=O(lL^2)`$. Equation (6) now gives (1) and the choice of $l$ gives (2). All choices are for the same lift, with every restriction made by a legal mixture. We do not charge the sum of ranks of all candidate faces.

## The log-concavity input

The polynomial of coordinate bases is the basis generating polynomial of a real vector matroid. Its log-concavity on the positive orthant is included in the stronger result of Anari, Oveis Gharan and Vinzant, [Theorem 4.2](https://arxiv.org/pdf/1807.00929#page=18), also [Theorem 25 in the conference text](https://ieee-focs.org/FOCS-2018-Papers/pdfs/59f035.pdf#page=8). Only ordinary log-concavity at the three positive weight vectors is used. Here is a direct derivation to specify the premise fully.

For the basis polynomial $f$ of a vector list of rank $p$ evaluate at any positive $x$. Ignore zero vectors and use $`g=\nabla f`$, $`H=\nabla^2 f`$ in this paragraph only. Ranks zero and one are immediate. For $`p\ge2`$ prove by induction that $H$ has at most one positive eigenvalue. At rank two its quadratic form is the square of the sum of the coordinates minus the sum of the squared sums over parallel classes, since any two nonparallel vectors form a basis. At higher rank the derivative at coordinate $i$ is a basis polynomial for the other vectors modulo the line of that vector. Its Hessian $`H_i`$ therefore has at most one positive eigenvalue. Euler's identities give

```math
         H_i x=(p-2)H e_i,\qquad
         x^\top H_i x=(p-2)(p-1)g_i\gt0,\qquad
         \sum_i x_i H_i=(p-2)H .
```

For any symmetric form $A$ with at most one positive direction and $`x^\top A x\gt0`$ one has $`A\preceq (Ax)(Ax)^\top/(x^\top A x)`$ by subtracting the component along $x$ orthogonal for this form. Apply this to $`H_i`$, multiply by $`x_i`$ and sum. With $`D=\mathrm{diag}(x_i/g_i)`$ this gives $`(p-1)H\preceq HDH`$. Every positive eigenvalue of $`D^{1/2} H D^{1/2}`$ is at least $`p-1`$. But its entries are nonnegative and it has positive eigenvector $`D^{-1/2}x`$ with eigenvalue $`p-1`$. Its positive entries connect the indices, since independent pairs extend to bases. Conjugating by the diagonal of this eigenvector and dividing by $`p-1`$ gives a matrix of row sums one. A coordinate of maximum absolute value bounds all eigenvalues in modulus by one, and an eigenvector at one is constant by propagation of a maximum. Thus only one positive eigenvalue is possible. Congruence gives the desired assertion for $H$.

Finally $`Hx=(p-1)g`$ and $`x^\top Hx=p(p-1)f`$ give $`H\preceq (p-1)gg^\top/(pf)`$. The Hessian of $`\log f`$ is negative semidefinite. This proves the required input independently of estimates on the conditioning of the list. For related use of the Euler identities and restriction of a Hessian to a hyperplane see Brändén and Huh, [Lemma 2.15](https://arxiv.org/pdf/1902.03719#page=15), [journal record](https://annals.math.princeton.edu/2020/192-3/p04).

## Evidence and limitation

[Sequence.lean](Sequence.lean) checks the weighted drop given the basis injection and weights, the bound on a basis monomial at the mean, the numerical three-way choice from the log-concavity inequality, a multiplicative telescope and the repeated parent budget. Five printed theorems use only `propext`, `Classical.choice` and `Quot.sound` at trust zero with warnings as errors in Lean 4.19. [sequence.py](sequence.py) checks all binary subspaces on four coordinates and all unordered triples of deletion sets with repetitions. All 54,672 tests of (5) pass, including 44,657 with rank loss on at least one choice. It also tests 1,983 direct sums for (3), 1,072 dual projections and 48 repeated-use counts. Use [the same commands](contacts.md#evidence-and-scope). The geometry, choice of descendants, extension of equations, determinant expansion, log-concavity proof and asymptotics are hand proofs.

The semantic shortlist for basis polynomials and log-concavity included related matroid strictness and general surveys. The [partial snapshots](contacts.md#evidence-and-scope) gave 64 S2AG and zero linked Crossref citing records, zero S2AG and three linked Crossref references each under `arxiv:1807.00929` and `doi:10.1215/00127094-2020-0091`. I checked the two primary theorem statements linked above. The second source `arxiv:1902.03719` gave nine linked Crossref citing records. Its [published identifier](https://doi.org/10.4007/annals.2020.192.3.4) gave no matched paper in the local query. I checked the indicated preprint argument. Full edition and citation coverage and priority for the application are open.

The cost (1) is compatible with the counting budget. In particular, this method controls repeated **linear** equations without showing that the surviving sparse equations require additional inequalities in the reserved test. That interaction and the general contact question remain open.
