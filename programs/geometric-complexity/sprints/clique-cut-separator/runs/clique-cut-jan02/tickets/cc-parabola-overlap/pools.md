# Overlap even when the hidden pools change

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · author candidate. The [matching comparison](pairings.md) at `88eafd27d8251cad4c9647625f55fa732e057f18` fixed the three pools within each mixture. We can drop this hypothesis at polynomial additional cost. The main step is an observable quadratic form on each cardinality slice. Small values reveal the simultaneous requirements on the labels **without recovering any one underlying mixture**.

## Claim

Use the notation of the [section](section.md) at `72dd088bc2b1925942626cdeb4bd0d6a0f18fd4c`, with $`m=3r+2`$, $`R=2m`$, $w$ the unsigned width at $r$, $`W_R`$ that at $R$, and $N$ the full bit length at $R$. Take sufficiently large $r$. Let $`\mathcal Z`$ be the convex hull of **all permutations** of the [four-type center](../../reports/2027-01-02-proper.md#center-and-perturbations) at `608eaafd4d17b252226883710401d01e0c3711fc`, using $`t=m+1`$ markers, $`2m`$ endpoints and $`f=3m-1`$ fillers. Call the region every encoding of a positive-mass input within $`2^{-w}`$ in maximum normalized pair distance of $`\mathcal Z`$. Include arbitrary perturbations in that radius. No common labels, matching, support list, number of mixture terms, minimum positive weight or marginal extension are given.

* For the **full** coloring, take any witness of size $s$. At $`s+O(m^7 W_R^2)`$ cost there is a full witness using one copy in which all $s$ inherited slacks at required words in this region are functions of just one quadratic on at most $m$ bits, or are zero on a safe bypass. The polynomial is the raw loss on the selected family of cuts, cleared by $`R(R-1)`$. This also holds for the reflected polygon or the left factors of either shifted product model with the common shift optimized. In all cases a word has **one** preimage or row for every simultaneous use.
* On the region alone for $`M\le D_0 2^{3w}`$, using the mass and center denominator of the [matching comparison](pairings.md), the price is at most $`p_{m+2}+O(m^7 W_R^2)`$. A full lift can add this whole branch and use zero old slacks at these required words.

The region includes every relabeling of every proper embedding and arbitrary convex mixtures of the normalized images on the grid. The full result charges all added constraints, including tests that ensure safety outside the region. It does not bound the remaining separator or force any rank restriction on the added slacks. For the linear-overhead comparison on a family with an embedded grid see [complementary matchings](crossings.md) at `a7ba3a4553fee305b3237cf906459a92a0477cf7`.

## An observable quadratic

Use a positive-mass nonnegative input normalized to $z$ with zero diagonal, singletons $`h_i=\sum_{j\ne i}z_{ij}/(R-1)`$, and $`K=2m+1`$. For an indicator $x$ write
```math
                 F_z(x)=1-h^\top x+\tfrac12 x^\top z x .
```
Use constants $`T=1/t`$, $`U=1/(2m)`$, $`H=(R-2)/f`$ for the three singleton values at any pure center. Fix rational $`a,b,c,d`$ by this interpolation table. The third column is $`a+b h_i+(c+d h_i)x_i`$.

| Role at a tight cut | $`x_i`$ | $`(zx)_i`$ at the pure center |
|---|---|---|
| Marker | $`1`$ | $`5/(8t)`$ |
| Endpoint | $`0`$ | $`5/(8m)`$ |
| Endpoint | $`1`$ | $`3/(8m)`$ |
| Filler | $`0`$ | $`3H/2-1/(8f)`$ |

For the marker, the two-marker and marker-endpoint types contribute $`1/(2t)`$ and $`1/(8t)`$. For an endpoint the marker and the case as outside endpoint contribute $`1/(8m)`$ each. As a pair member it contributes $`(1-x_i+1/2)/(4m)`$. For a filler the four type means of the hits are $`1,2,3/2,3/2`$, weighted by the probabilities of including it, namely $`(R-j)/f`$ within a type of nonfiller size $j$. These give the table. In particular for
```math
       D_z=z-\mathrm{diag}(c+d h_i),\qquad \epsilon=2-d-2b,
```
we have $`D_z x=a\mathbf1+b h`$ on the pure center's entire tight cube. The interpolation is unique. First determine $`a,b`$ at $`U,H`$, then $`c,d`$ at $`U,T`$. In particular
```math
     b=\frac{3H/2-1/(8f)-5/(8m)}{H-U},
     \quad b+d=\frac{2m-3}{4(m-1)},\quad c+dU=-\frac1{4m}.
```
Hence $`b\to3/2`$, $`d\to-1`$, $`mc\to1/4`$ and $`m\epsilon\to1/8`$.

For each possible cut size $k$ work on the **real** hyperplane $`\sum_i x_i=k`$. Set
```math
 \begin{aligned}
 B_{z,k}(x)={}&x^\top D_z x-2(a\mathbf1+b h)^\top x+aK+3b/2\\[0pt]
              &+\frac{K-k}{8m}\sum_i (h_i-U)x_i(1-x_i).
 \end{aligned}                                                     \qquad (1)
```
The last line vanishes at Boolean inputs and matters for every other point of this hyperplane. The following Boolean identity holds for **every** normalized array, by $`-c-2a=-\epsilon U`$ and $`aK+3b/2-2=-\epsilon t(T-U)`$ from the table.
```math
       B_{z,k}(x)=2F_z(x)+\epsilon\left(\sum_i(h_i-U)x_i-t(T-U)\right).
                                                                    \qquad (2)
```

## Uniform lower bound on each real slice

For a pure center $Z$ put
```math
 V_Z(x)=\frac1m\sum_{\text{markers }i}(x_i-1)^2
          +\sum_{\text{fillers }i}x_i^2
          +\frac1m\sum_{\text{mates }\{i,j\}}(x_i+x_j-1)^2 .
```
There is an absolute $`\rho\gt0`$ such that, simultaneously for $`0\le k\le 3R`$ and all real $x$ on that slice,
```math
                           B_{Z,k}(x)\ge \rho V_Z(x).                 \qquad (3)
```
Here is a proof including the direction transverse to the expected cardinality.

Let $`x_0`$ equal one on markers, one half on endpoints and zero on fillers. It is the mean of the tight cuts. The first line of (1) is $`(x-x_0)^\top D_Z(x-x_0)`$ by the interpolation, $`\sum_i(x_0)_i=K`$ and $`h^\top x_0=3/2`$. Write $`\xi=(k-K)/m`$. On expanding the second line around $`x_0`$, the diagonal shift on deviations is $`\xi(h_i-U)/8`$ and the remaining linear part is
```math
            \frac{\xi}{8}\left((T-U)\sum_{\text{markers }i}(x_i-1)
                           -(H-U)\sum_{\text{fillers }i}x_i\right).
```

Split off within-pool contrasts and, on the endpoints, separate within-pair differences from contrasts of pair averages. This is an orthogonal decomposition with no cross terms by constant within- and between-pool entries except for the mate entries. Set $`J(h)=-c-dh+\xi(h-U)/8`$ and let $`Z_{FF}`$ denote an off-diagonal filler pair. The eigenvalues on the four contrast spaces are as follows, using a multiplier in the middle column to exhibit the limits.

| Contrast | Scaled eigenvalue | Limit as $`\xi\to v`$ and $`m\to\infty`$ |
|---|---|---|
| Markers | $`m(J(T)-1/(2t(t-1)))`$ | $`3/4+v/16`$ |
| Pair averages | $`2m(J(U)-1/(4m(m-1)))`$ | $`1/2`$ |
| Within a pair | $`J(U)-1/(4m)`$ | identically zero |
| Fillers | $`J(H)-Z_{FF}`$ | $`2/9+v/12`$ |

Here $`Z_{FF}`$ is the four-type average of $`(R-j)(R-j-1)/(f(f-1))`$. The endpoint entries are $`1/(4m)`$ on mates and $`1/(4m(m-1))`$ otherwise. All limits except the within-pair direction are positive throughout $`-2\le v\le4`$. The within-pair difference also costs zero in $`V_Z`$.

It remains to check deviations constant in each pool. Denote their values by $u$ on markers, $`v'`$ on endpoints and $`w'`$ on fillers. Use $`l=2fw'/3`$. On the slice, $`\xi=(tu+2m v'+fw')/m`$. In the linear part above substitute this last expression for $`\xi`$, making it quadratic. Keep $`\xi`$ as a parameter in the diagonal shift. For clarity the full unshifted quadratic on these means is
```math
 \begin{aligned}
 &\frac14\sum_{(i,j)\in\mathcal T}
     (iu+jv'+(R-i-j)w')^2\\[0pt]
 &\qquad -t(c+(d+1)T)u^2-2m(c+(d+1)U)(v')^2-f(c+(d+1)H)(w')^2 ,
 \end{aligned}
```
where $`\mathcal T=\{(1,0),(2,0),(1,1),(0,3)\}`$. This is the second moment of the linear statistic on the mask with the diagonal corrected. After both shifts the form in $`(u,v',l)`$ converges coefficientwise along $`\xi\to v`$ to
```math
 \begin{aligned}
 &\frac54 u^2+\frac12 u v'+2(v')^2+2(u+v')l+l^2
       +\frac{(u+2v')(u/2-l)}8+\frac{v u^2}{16}\\[0pt]
 &\quad=\left(l+\frac{15u+14v'}{16}\right)^2+
       \frac{65(u-2v')^2+14u^2+56(v')^2}{256}
                    +\frac{(v+2)u^2}{16}.
 \end{aligned}                                                       \qquad (4)
```
This dominates $`(u^2+(v')^2+l^2)/100`$ for every possible limit $v$. Thus a fixed smaller positive bound holds for all sufficiently large $m$ uniformly in $k$, by compactness of the unit sphere and passage to a convergent subsequence of $`\xi`$. The same uniformity holds for the scaled contrasts. The means cost $`(t/m)u^2+4(v')^2+9l^2/(4f)`$ in $`V_Z`$, while the contrast costs per squared Euclidean norm are $`1/m,2/m,0,1`$ respectively. This proves (3).

## A sign test that does not use the pools

In proving coverage only, fix a hidden mixture $`\bar Z`$ and average $`V_Z`$ with its weights to get $V$. Put
```math
       \lambda=2^{-\lfloor7w/8\rfloor},\qquad
       R_k(x)=B_{z,k}(x)+\lambda(1+\|x\|^2).
```
Since (1) is affine in the observations, (3) applies to the mixture. On the region its perturbation changes (1) by at most $`\mathrm{poly}(m)2^{-w}(1+\|x\|^2)`$ on every real slice, by bounding the coefficients and summing. Therefore
```math
                 R_k(x)\ge \rho V(x)+\tfrac12\lambda(1+\|x\|^2).
                                                                   \qquad (5)
```
For $`k\ne K`$, Cauchy applied to the marker, filler and pair sums gives $`(k-K)^2\le (mt+f+m^2)V_Z(x)`$ for each center and hence for the mixture. So $`R_k(x)\gt 2\lambda(k+1)`$ on these slices for all large sizes.

To compare (5) to (2) choose $y$ minimizing $`R_k`$ over its real hyperplane and put $`s_i=\mathbf1_{\{y_i\gt1/2\}}`$. Compute solely from the observed data
```math
           J_k(x)=\sum_i(h_i-U)((1-2s_i)x_i^2+2s_i x_i)-t(T-U).
```
On Boolean inputs the parentheses reduce to $`x_i`$. We claim $`|J_k(x)|\le C R_k(x)`$ on the whole real slice with an absolute constant $C$.

Hold these chosen $`s_i`$ fixed while evaluating this expression on a pure center. Endpoints drop out. Allocate the constant equally to the markers. A marker's contribution divided by $`T-U`$ is $`-(1-x_i)^2`$ if $`s_i=1`$, and $`x_i^2-1`$ otherwise. The latter absolute value is bounded by $`12((x_i-1)^2+(y_i-1)^2)`$ since $`y_i\le 1/2`$. A filler's contribution divided by $`H-U`$ is $`x_i^2`$ if $`s_i=0`$, and $`2x_i-x_i^2`$ otherwise. The latter absolute value is at most $`12(x_i^2+y_i^2)`$ since $`y_i\gt1/2`$. Using $`0\lt T-U\le1/m`$ and $`0\lt H-U\le1`$ gives at most $`12(V_Z(x)+V_Z(y))`$ in absolute value. Average over the centers, and absorb the additional $`\mathrm{poly}(m)2^{-w}(1+\|x\|^2)`$ error by (5). Now $`R_k(y)\le R_k(x)`$ gives the claim.

Since $`\epsilon=O(1/m)`$, on the region all the following tests hold as **strict positive definiteness** of the corresponding homogenized forms restricted to the slice.
```math
 R_k\gt0,\qquad \tfrac12 R_k\lt R_k-\epsilon J_k\lt 2R_k,\qquad
 R_k-2\lambda(k+1)\gt0\quad(k\ne K).                               \qquad (6)
```
Indeed (5) leaves a positive multiple of $`1+\|x\|^2`$ in each difference, including after subtracting the small constant for $`k\ne K`$. This also proves strict positivity in directions at infinity.

Use (6) as **guards on every word**. Require nonnegative entries and positive mass. Test the first form before computing $y$. On failure return to the untouched word, or reject in the restricted branch. No assumption on the hidden decomposition now enters soundness. For any word passing these guards and any Boolean $x$ on its slice,
```math
                  R_k(x)-\epsilon J_k(x)=2F_z(x)+\lambda(k+1)
```
by (2). Thus every possible negative loss is at $`k=K`$ with $`R_K(x)\lt 2\lambda(K+1)`$. In particular the proof has not discarded small negative signs on that slice.

## One simultaneous system of literal constraints

Set $`\gamma=2^{-\lfloor3w/4\rfloor}`$. Run through the $`O(m^2)`$ affine expressions
```math
               x_i,\qquad 1-x_i,\qquad x_i+x_j-1\quad(i\ne j).
```
For each expression $v$ impose $`v=0`$ on candidate cuts precisely if $`R_K-\gamma v^2`$ passes the same strict positive definiteness test. Every possible violating cut satisfies all imposed equations because nonzero Boolean residuals have magnitude at least one and $`2\lambda(K+1)\lt\gamma`$. This argument holds independently of whether the input belongs to the region.

The solution set of these equations on bits is empty or a family of literals. Propagate pins and opposite parities in each connected component by reachability on two copies as in the [matching test](pairings.md#price-and-scope). Inconsistency certifies safety. Otherwise order free components by their first labels and choose the bit of that label for each. Require at most $m$ free components and every assignment to have size $K$, checking the constant and linear terms of the size. Finally require the raw cleared polynomial on this family to fit the section's coefficient bound. If a requirement fails take the same fallback as at (6). This is sound on every word, since whenever we use the section, all violations are in the supplied family.

To see that no fallback is needed on the region, put $`\kappa=2^{-\lfloor 2w/3\rfloor}`$. For the argument only, label each center with the marker pins, filler pins and mate oppositions defining its transversal cube. Whenever an equation appears with mixture probability at least $`\kappa`$, (5) dominates $`\rho\kappa v^2/m`$ in addition to its regularizing term. Since $`\rho\kappa/m\gt\gamma`$, this equation is imposed. By a union bound the total mixture weight of centers using even one equation below threshold is $`O(m^2\kappa)`$. Hence we include all constraints of at least one center. In the consistent case there are at most $m$ free components and every assignment has size $K$. The cuts obey the full constraints of all but $`O(m^2\kappa)`$ of the mixture weight. Even a remaining center contributes at most $`O(m^2)`$ in normalized loss. Thus all normalized losses on the family are absolutely bounded by $`\mathrm{poly}(m)\kappa`$, including the perturbation.

As in the [matching estimate](pairings.md#why-these-gates-are-sound-even-off-the-region), at most four evaluations give each multilinear coefficient. The raw cleared coefficients are bounded by $`M\,\mathrm{poly}(m)\kappa`$. This fits $`W_R-\lfloor w/2\rfloor`$ bits, or $`3w`$ bits in the restricted case since $`3-2/3\lt3`$. Apply the [section construction](section.md#one-physical-list) with the extra width allowed in the matching estimate. A safe bypass can use an added point for the fixed accepting word, with all old slacks zero. Equations that depend on the same input are imposed jointly before selecting a single component order, target encoding and preimage. A selected family may differ between distinct words with different perturbations. There is no sum of costs over possible families.

## Physical price

Only exact rational operations on observed bits are used for these guards. They give a Boolean circuit, so no semidefinite constraint is provided for free in the lift.

* Write the last coordinate as $k$ minus the sum of the others. Include a final homogenizing coordinate. Each form now has order $`O(m)`$. Clearing a common positive denominator takes $`O(W_R)`$-bit integers. Indeed all entry denominators from the input use the same total and polynomially bounded size factors, the dyadics use $`O(w)`$ bits, and the interpolation uses fixed-degree rational functions of $m$. After the first positivity check, $y$ is determined by the nonsingular quadratic block of the form and its last column. Only comparisons with one half are needed. They are signs of bordered determinants by Cramer's rule. The remaining forms use these **bits**, so there is no iterative denominator growth.
* Use $`O(m^2)`$ determinant or leading-pivot computations in all, including all coordinate tests at all sizes. Leading pivots are positive exactly for positive definiteness by completing squares. To get one numerator for $y$, a border with a signed unit row and the linear column around the positive block gives the determinant times that coordinate by the Schur complement. All leading pivots up to the last are then positive.
* Each computation uses $`O(m^3)`$ operations with $`O(mW_R)`$-bit intermediates. For clarity, store a Schur complement multiplied by the leading determinant already eliminated. Its entries are bordered minors. The next stored entry is the pivot times the current entry minus the corresponding pivot-column times pivot-row entry, divided exactly by that previous leading determinant. This follows by one scalar elimination, starting with multiplier one, and proves integrality inductively. Minors have the stated bit bound by the permutation formula. Products only double it. Stop that test at a failed pivot, masking inactive operations and using denominator one on inactive wires.
* Schoolbook multiplication and division give $`O(m^7 W_R^2)`$ gates in total, including the lower-order work of forming the matrices, checking parities and routing the section. The restricted mass guard is one additional exact comparison. All these gates and constants can be generated with polynomial bit work. The [lift and product accounting](section.md#polygon-and-products) costs a bounded number of inequalities per gate, plus input bounds, reflections where used and the stated single target witness. Only the added circuitry has a uniform bit guarantee. In particular no assumption on coefficient sizes, fiber bounds, product margins or real precision is made for the inherited separator.

## Checks and comparison

[Pools.lean](Pools.lean) proves the lower bound in (4) and the two wrong-side estimates at fixed scalar inputs. Lean 4.19 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [pools.py](pools.py) checks both endpoint cardinalities for the finite mean form at five sizes from $`m=11`$ through $`10^6`$. The stronger demand that the **finite** form already dominate the limit's displayed $`1/100`$ estimate fails at $`m=8,k=0`$. We only use a smaller fixed bound for sufficiently large $m$. The script checks seven rational slice instances and 6,831 candidate constraints at $`m=11`$ with reduced exponents, changing pools, small hidden weight, an inconsistent choice and signed perturbations. It uses the inverse matrix to verify the rank-one tests by completing squares. These are finite checks. The interpolation, convergence and mixing estimates, bit accounting and global implications are hand proofs.

For the geometry of exact kernels compare [Ramana and Goldman](https://doi.org/10.1007/BF01100204) as stated in [Netzer, Plaumann and Schweighofer, Theorem 2.3](https://www.math.uni-konstanz.de/~schweigh/publications/exposed.pdf#page=3). The face description by kernel containment does not supply (1), the cardinality correction, or the quantitative tests at perturbed inputs. The exact arithmetic uses the classical [Bareiss elimination](https://doi.org/10.1090/S0025-5718-1968-0226829-0), accounted for above. I checked the theorem statement in the cited exposition, the [section sources](section.md#checks-and-provenance) and the local reference and citation index for both papers on faces, including arXiv 0902.3345 and its publication. The index did not resolve the Bareiss DOI to an S2AG record and I could not verify the original edition directly. Snapshot limitations in the section apply. In the shared semantic search the [rational splitting result](../cc-marginal/split.md) at `4d7835ce78d415307df389bc4505d0eb9a7e17cc` has different hypotheses. Here the tests branch on comparisons, use separate cardinalities and return to the original witness on guard failure. They give no global rational summand. Priority and independent review remain open.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-overlap
python3 -B "$d/pools.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Pools.lean")
```
