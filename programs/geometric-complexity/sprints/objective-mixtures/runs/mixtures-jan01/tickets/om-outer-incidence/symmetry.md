# Simultaneous contacts with a bounded number of label classes

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author proof.** Test the [one-facet obstruction](anchor.md) by allowing a pure anchor followed by **arbitrary mixtures** whose pair frequencies have a bounded number of symmetry classes. One pair of lifts of total cost $`O_M(D)`$ suffices for this whole test. It covers open price sets approaching every such contact, including when the classes change or coalesce. Here $M$ is fixed before choosing the lifts. Every word, every negative vertex, ties, arbitrary weights and losing sums are charged. The test remains within the [direct family](../../../../MODEL.md) with the fixed zero winner.

## 1. Which prices are kept

Write $k=3r$, $`r=\lfloor n/12\rfloor`$, $`d=\binom k2`$ and $`D=n(n+1)/2`$. A pair array $w$ has a partition into at most $M$ classes if it is invariant under all permutations within each class. Thus the entries are constant between each two classes and on the distinct pairs of each class. Let $`S_M`$ be the union of these sets **inside the actual price simplex**. We prove

```math
       \mathrm{xc}(Q)+\mathrm{rank}_+\big[S_Q|_{S_M}\big]=O_M(d)
                     \quad\text{for one }Q .                         \qquad (1)
```

* At any fixed $M$ this includes all positive laws invariant within such classes. Uniform on all masks has one class, full singleton second-moment rank and $k$ distinct membership patterns. More generally the mixing law need not be invariant, provided its pair array is. Compare [DESCENT](../om-descent/profiles.md) on identical membership patterns and [GLUE](../om-glue/patterns.md) on bounded moment rank. Either bounded hypothesis there implies a bounded number of classes here. In the rank case use the membership code on a basis of masks.
* For the [anchor test](anchor.md#1-there-is-always-a-facet), all segments from **any** pure price to **any** member of $`S_M`$ belong to $`S_{2M}`$ by common refinement. More generally convex combinations of any fixed number of such prices have bounded class count by multiplying the bounds. This covers arbitrary positive averages invariant within the membership classes of a fixed number of tight words, even when additional words tie.
* Section 6 also gives one pair at this cost with **every negative face** exposed at actual prices where the positive and negative faces coincide. It does not limit the extra vertices of the outer body elsewhere.

Use $`g(j)=(j-1)(j-2)/2`$ and $`f=s+1-t\in\{0,1,2\}`$ for mode bits $`s,t`$. At mask $A$ with $J$ hits the direct loss is $`g(f+J)`$. All signs, the one-way support transfer and fixed-order scope are as in [incidence](incidence.md#1-which-supports-are-charged).

## 2. Simultaneous readings for the class partition

We first give $`O_M(d)`$ alternatives in the [shared lifted summand](edges.md#3-confining-complete-incident-cones). The only linear inputs will be **differences of pair entries**. The relation on labels given by identity or by a transposition preserving the array is an equivalence relation, since the transpositions within a component generate its symmetric group. Use these maximal classes. For distinct $`i,j`$ let

```math
         \Delta_{ij}=\max_{l\notin\{i,j\}}|w_{il}-w_{jl}|.
```

It vanishes exactly for a preserving transposition. On $`S_M`$ the positive values number at most $`N=\binom M2`$, being constant between any two classes. We use the following less expensive readings in the lift.

For each pair take $M$ fixed linear forms on the displayed difference vector, and let $`D_{ij}`$ be the largest absolute evaluation. We can arrange for one $`0\lt\xi\le1`$ that

```math
                  \xi\Delta_{ij}\le D_{ij}\le\Delta_{ij}              \qquad (2)
```

on $`S_M`$. On the remaining labels the vector is constant on each class. For each of finitely many such partitions its space has dimension at most $M$. Generic forms are jointly injective on each by avoiding zero minors, since label representatives would suffice for any one partition. Normalize the forms to norm at most one on the maximum-norm ball. Compactness on the finite list of unit spheres proves (2). Linear combinations are free in the lift. We use $`O_M(1)`$ alternatives per pair. Take $`D_{ii}=0`$.

**Small nonzero differences.** For $`M\ge2`$ put
$`\alpha_j=(\xi/4)^j`$ for $`1\le j\le N+1`$ and $`\alpha_*=\alpha_{N+1}`$. Retain the root array $`E=(D_{ij})`$ and, through depth $`N-1`$, all arrays obtained by taking one of these fractions at each step, with

```math
       R=\max_{i,j} E_{ij},\qquad
       E'_{ij}=\min\{E_{ij},(\alpha R-E_{ij})_+\}.          \qquad (3)
```

Here $`\alpha`$ denotes the **one chosen fraction for the entire step**, independent of the pair indices. The number of arrays depends only on $M$.

If at least two classes occur, at some retained array $`R\gt0`$ and **every original** nonzero $`D_{ij}`$ is at least $`\alpha_* R`$. Indeed at any positive step with surviving entries unchanged from the root, there is a fraction $`\alpha`$ for which no surviving value lies in $`[\alpha R/2,\alpha R]`$. Each original positive level of $`\Delta`$ can block at most one fraction by (2) and their spacing. For this step (3) kills the upper entries and keeps the lower ones unchanged. The whole level containing the maximum is killed, since its surviving entries are at least $`\xi R`$. Hence within $N$ steps none remain. At the last positive array all original positive entries have been or are about to be killed at a threshold at least $`\alpha_*R`$, since the maxima decrease. This proves the claim.

**Reading the labels.** At each retained array take $`b=\alpha_* R`$, $`A_{ij}=b-\min(b,D_{ij})`$. At the successful one, $b$ is positive and $`A_{ij}`$ equals $b$ for equal classes and zero otherwise. The following homogeneous readings have $`O_M(d)`$ alternatives in total. For a label $j$ set

```math
 \begin{aligned}
 u_j&=\big(b-\textstyle\sum_{l\lt j} A_{lj}\big)_+,\qquad
 c_j=\textstyle\sum_{l\le j}u_l,\\[0pt]
 v_{je}&=\min\{u_j,(b-|c_j-eb|)_+\},\qquad
 X_{ie}=\max_j\min(A_{ij},v_{je}),\quad 1\le e\le M .
 \end{aligned}                                                       \qquad (4)
```

There $`u_j=b`$ just at the first member of each class. The $e$-th such member has $`v_{je}=b`$. Thus each label has score $b$ at its unique class slot, zero at all other slots. Attach to **each** retained array and label a terminal maximum over slots with alternatives $`X_{ie}`$. For any choice of slot the terminal slack multiplier is $`\max_l X_{il}-X_{ie}`$. At the successful array it is $b$ for an incorrect slot.

Use the balances and projection of [edges, (5)](edges.md#3-confining-complete-incident-cones), each terminal unused by all other readings and of total one. Let $`Q_0`$ be this projected polytope. It has $`O_M(d)`$ inequalities. Fix once per vertex an exposing linear functional and a preimage placing each total on a single maximizing alternative. This is possible by the slack identity there. The vertex column now includes one slot per label per retained array. Every vertex winning at the actual price uses the correct slots for a successful array, by the same identity at **that** price. We will pay the losses at every other vertex too. One class alone will use no such tests.

## 3. A small factorization with a controlled size error

Consider a row partition with class sizes $`s_a`$ and actual mask counts $`t_a`$, $`0\le t_a\le s_a`$, using $M$ slots including empty ones. Condition on these counts in a law symmetrized within the classes. This is legitimate since the pair array is unchanged by averaging within its symmetry group. Conditional on counts, the choices of a uniform $`t_a`$-subset in each class are independent. This is the elementary count representation of [Fontana and Semeraro, Theorem 5.1 and Remark 2](https://iris.polito.it/retrieve/2f194e60-a60a-4a7e-996f-357ed563e661/ExchBern_jspi_Rev2.pdf#page=27) on the fixed-total slice.

For a column, use its assigned slots to count all labels $`s'_a`$ and selected labels $`\ell_a`$ in each. These may be wrong. With

```math
  p_a=t_a/s_a,\qquad q_a=\frac{t_a(t_a-1)}{s_a(s_a-1)},\qquad
  \mu_a=p_a\ell_a,\qquad J_a=q_a\binom{\ell_a}2
```

take ratios with zero denominator to be zero. The formal loss on the column counts is

```math
 H=g(f)+(f-1)\sum_a\mu_a+\sum_a J_a+\sum_{a\lt b}\mu_a\mu_b .           \qquad (5)
```

It gives the conditional word loss for correct assignments. For all assignments we claim

```math
            H=H^+ +\sum_a (s_a-s'_a)E_a,                              \qquad (6)
```

where the nonnegative rank of $`H^+`$ and the ordinary ranks of the $`E_a`$ are at most $`O_M((1+\log k)^M)`$, with row data $`(s_a,t_a)_a`$ and column data $`(f,s'_a,\ell_a)_a`$. This is a statement about fixed sums of products. The $`E_a`$ terms need not be positive.

**Small counts.** Split each class into the following cases. The case indicators are products of row and column indicators.

1. For $`t_a\le5`$ fix its value $u$ on the row side. Use formal weights for $`0\le j\le u`$
```math
             h_j=\binom{\ell_a}j\binom{s_a-\ell_a}{u-j}
                               \bigg/\binom{s_a}u .
```
Use polynomial binomials even for negative arguments. These give total one, first moment $`\mu_a`$ and second binomial moment $`J_a`$. For $`0\le\ell_a\le s_a`$ this follows by counting. The identities then hold for all $`\ell_a`$ by univariate interpolation of degree at most $`u\le s_a`$, since terms of too high degree vanish for $u=0,1$. Replace $`s_a`$ by $`s'_a`$ **only in the second numerator binomial**. The new weight is a nonnegative row times column product since $`0\le\ell_a\le s'_a`$. The old minus new is $`s_a-s'_a`$ times a bounded number of signed products, by the difference of two values of a polynomial of degree at most five. The denominator on the row is unchanged.
2. For $`t_a\ge6`$ and $`\ell_a\le5`$ fix the column count $u$. Use $`\binom{t_a}j\binom{s_a-t_a}{u-j}/\binom{s_a}u`$. All these weights are nonnegative row factors on this case and give the same moments. No replacement is needed.
3. All remaining classes have both counts at least six. Keep their moment expressions in (5).

Expand over the small counts in cases 1 and 2 with weight the product of their $`h_j`$ or case 2 weights, adding their $j$'s to $f$ and deleting their terms from (5). Before replacement this recovers (5) by the three moment identities, even for formal weights, since $`g(f+j)=g(f)+(f-1)j+\binom j2`$.

**Large counts.** Call the enlarged shift $l$. For $`l\ge1`$ the remaining terms are nonnegative products. For $l=0$ partition the remaining $`\ell_a`$ separately into integer intervals $`[L_a,U_a]`$ with $`6\le L_a\le U_a\le 11L_a/10`$. Taking each next lower endpoint after the previous floored upper endpoint uses $`O(1+\log k)`$ intervals. In each such block the row factor

```math
       1-\sum_a p_a U_a+\sum_a q_a\binom{L_a}2
                         +\sum_{a\lt b}p_a p_b L_a L_b                \qquad (7)
```

is nonnegative. Indeed with $`x=\sum_a p_aL_a`$ the expression is at least $`1-11x/10+(25/72)x^2\gt0`$, since $`1-1/t_a`$ and $`1-1/L_a`$ are both at least $`5/6`$. The remainder consists of nonnegative products using the differences $`U_a-\ell_a`$, $`\binom{\ell_a}2-\binom{L_a}2`$ and $`\ell_a\ell_b-L_aL_b`$. Empty sums cause no problem.

After replacement every product just described is nonnegative. They give $`H^+`$. Telescope the change of the small-count products one class at a time. Each changed factor contributes its size difference times the signed products of case 1. The other small-count factors, changed or unchanged, have bounded signed rank by polynomial expansion. Multiplying out costs a constant per combination depending only on $M$, besides the $`O_M((1+\log k)^M)`$ large-count blocks. This proves (6). Case restrictions can always be imposed by zeroing the row or column factors outside their respective conditions.

## 4. Correcting the entire table at losing vertices

On a row use one successful array of section 2, indexing the actual classes by their first members. Write $`a_i`$ for the true slot at label $i$ and $`e_i`$ for the slot in the fixed preimage of the column vertex. The word selects bits $`v_i`$. Use (6) with the column data from $`e_i`$. The error between (5) and the true loss is a sum of label and pair terms. With $`q_{aa}=q_a`$ and $`q_{ab}=p_ap_b`$ for distinct classes, **true minus formal** equals

```math
     (f-1)\sum_i v_i(p_{a_i}-p_{e_i})
           +\sum_{i\lt j}v_i v_j(q_{a_i a_j}-q_{e_i e_j}).             \qquad (8)
```

Split each pair difference at $`q_{e_i a_j}`$. Each term then vanishes for a correct slot on one specified label. The size errors in (6) also have this property after writing

```math
               s_a-s'_a=\sum_i(1_{a_i=a}-1_{e_i=a}).                    \qquad (9)
```

Group by the column slot $e$ of that label $i$, also fixing the other column slot in a pair term. Thus every correction is of the form
$`1_{e_i=e}\,u(w)\,v(\mathrm{column})`$ with $`u=0`$ if $`a_i=e`$. The row factors may first depend on the conditional counts. Averaging with the actual count probabilities preserves this support property, the equality, and nonnegativity of the row factors for $`H^+`$. The column factors are fixed throughout. Use separate copies for the bounded list of arrays. For the one-class case use (6) directly with every label in a single slot and no errors. In total the nonnegative products and signed corrections number at most

```math
                O_M\big(d+k(1+\log k)^M\big)=O_M(d).                   \qquad (10)
```

In particular the potentially signed part from size discrepancies costs a factor $k$ times the small rank, even though all subsets of misassigned labels are allowed.

## 5. One scale independent of the mixture

First restrict the rows to a finite list. For each partition with at most $M$ classes take the intersection of its invariant price polytope with each closed region of optimality of a vertex of $`Q_0`$. Take all vertices of all nonempty intersections. They are actual rows with at most $M$ classes. Every row in $`S_M`$ is a convex combination of listed rows in a region with a common optimal vertex. The support, hence every deficit on every column, is affine on each such region. This is the [closed-cell interpolation](../om-glue/cells.md#which-finite-test-is-exact) on the restricted rows. The list can be huge. Its size does not enter (10).

At each listed row the supporting slack formula for $`Q_0`$ includes all terminal penalties of section 2 at their **actual** values. Each correction just identified can be made nonnegative at the expense of $`|u|C`$ of the coefficient of $`1_{e_i=e}`$, where $C$ bounds the absolute column values of that term. Indeed use the two nonnegative products with row factors $`u_+,(-u)_+`$ and respective column factors

```math
              1_{e_i=e}(C+v),\qquad 1_{e_i=e}(C-v).
```

They sum to the desired correction plus the stated charge. Whenever that charge is positive the terminal multiplier for this label, slot and successful array is strictly positive. All corrections sharing it can be covered simultaneously after multiplying **all** deficits of $`Q_0`$ by one sufficiently large constant $`\gamma`$. This uses just finiteness of the listed rows and independence of the comparisons from the dilation. Subtract each charge from the scaled terminal coefficient. Use all remaining slack terms, terminal or otherwise, unchanged at this scale. Together with $`H^+`$ and the corrected terms these are nonnegative factors for the entire joint table with $`Q=\gamma Q_0`$.

At other rows use the indicated convex combinations of the full row vectors of coefficients, keeping all columns fixed. No lower bound on a positive class difference on the continuum is used. This proves (1).

## 6. Consequences for exposed faces

At the uniform mask price $`\mu`$ the linear inputs of section 2 vanish. Hence $`\mu^\top q=0`$ on all of $Q$. There is some $`\eta\gt0`$ such that the same body, at $`O_M(d)`$ total cost, also covers

```math
      (1-u)v+u\rho,\quad v\in S_M,\quad 0\le u\le1,\quad
            \rho\text{ actual},\quad\lVert\rho-\mu\rVert_\infty\lt\eta .
```

Use the [uniform reserve and signed pair split](incidence.md#3-a-cheap-joint-input-on-an-open-set) with the actual coordinate bound of this dilated body, paying all zero word profiles by the negative slacks. No inverse-polynomial radius is claimed.

Use the [capped equations](incidence.md#4-testing-simultaneous-contacts) on these prices to get an outer $P$ at the same order. Pure prices are included for $`M\ge2`$, as we can assume by increasing $M$. This gives containment of all translated points and support equality. In particular $`P^\mu=Q`$, since the supports agree in a neighborhood of the uniform price by spanning and homogeneity, and the entire negative body ties there. Every exposed face of $Q$ is therefore also seen as the common face of these two bodies at an actual price near uniform. Indeed a small perturbation in the exposing direction, normalized by its mass, is still an actual price, and the flat term does not affect the face of $Q$.

Likewise the entire faces coincide on open regions approaching **every** designated price, by taking $u$ small and positive and $`\rho`$ near uniform. Thus the indicator test on all outer vertices winning there is cheap simultaneously for **every** mark by [the single-shift comparison](incidence.md#1-which-supports-are-charged). The same conclusion on those open sets holds after adding the common pure ridge summand to both bodies. The union with the earlier order controls is possible at counting order by [the two-sum argument](edges.md#6-paying-the-full-joint-table-on-the-patches).

The remaining open winners are precisely the danger in applying this to [the local lower question](anchor.md). At a pure facet the new controls cover all bounded-class perturbation rows and open sets approaching them. Vertices reached only from other perturbations need not belong to the negative body. Nor is the convex hull of $`S_M`$ a valid replacement for it in (1). That hull already contains all mixtures, and the deficit interpolation above requires a common optimal vertex. The result therefore gives no unrestricted upper bound. Author proof at the [same run pin](incidence.md#scope-and-comparison), with no external comparison preprint used. Priority and independent verification remain open.
