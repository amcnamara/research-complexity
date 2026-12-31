# One exact list across many paths forces large signed cancellations

**JOINT · adaptive test of the [slack obligation](../../../../../../OBLIGATIONS.md).** Retain **every** translated column. On any one list of $R$ nonnegative products at the benchmark size, covering even an inverse-polynomial fraction of register paths forces large terms when recovering the elementary mixed differences. This holds after deleting up to $`\lfloor m/2\rfloor`$ terms at **each** stage from the estimate, even for the cheapest signed reconstruction on the active positions. It also holds if a translation is chosen after the mask from a polynomial menu fixed before it. The same terms cannot be charged at a later stage of that path.

The estimate measures the size of the terms. An invertible change in the mixed readings below makes their required sizes arbitrarily large on a small family of paths without adding any positions. The unrestricted decision stays **open**.

## 1. What one list has to do

Use [the register tree](../../../../SPRINT.md#statement-for-check) with dimensions $d,m,t$ and any fixed sufficiently large cumulative multipliers at least one. Take the full tree or any prefix-closed subtree. At an included child use all $m$ payload steps in order, indexing the steps by their payload coordinates. Take the same list of $R$ nonnegative products for these rows and the following columns.

* Start from any nonempty real polytope $Q$ and $`Q+C_n`$. Use columns of the joint table $`[S\mid T]`$ of [the path note](path.md), including **all** points $q$ and words on the translated side. One can start with generating points by using a fixed convex combination for each additional point. All comparisons are on these common columns. In particular physical factorizations from a pair of lifts use $`R\le a+b`$, with free equations, affine outputs, arbitrary coefficients and unbounded fibers. A point before additions has zero negative block.
* At each parent choose a menu of at most $J$ pairs consisting of a negative point $q$ winning the prefix, and an arbitrary current mask $V$. Require at least one pair. The menu may depend on the factorization and the prefix. It is fixed **before** seeing the new mask $A$. One may take $V=0$, or use actual terminal optimizers from any fixed continuations. At the root every point wins the prefix.
* For each menu entry take the columns over $q$ with data empty or singleton and payload zero or a unit vector. Match every previous register to the prefix on these data, the current register to $V$, and set unused bits to zero. Later registers may also match any fixed continuation since they have no coefficients yet. The current stage is $h$. Word values include every losing reading under $A$. No dependence of a column on the tested row is allowed. Repeated labels are harmless if a preimage for each is fixed. The proof works also, as a separate application, for the negative component columns of [scaled padding](../pr-design/adaptive.md#1-scope-and-costs) at `42d91187e36af7a0418cebdeb1d03a87e68b59e1`. In that case use $`(1+\lambda)q+\lambda c_V(X,y)`$ with $`\lambda=n^9`$ and divide the mixed differences by $`\lambda`$. The product and rescaling cost at most $`a+2b`$ across both lifts. The argument can be run anew after any redesign.

At a parent let $`D_\ell\in\mathbb R^{d\times m}`$ be the mixed differences of the right factor at position $`\ell`$ for the selected menu entry. In coordinate $`(i,j)`$ use the signs $`+,-,-,+`$ at $`(\{i\},e_j),(\{i\},0),(\varnothing,e_j),(\varnothing,0)`$ respectively, with the stated scaling if needed. Let $`I(A)`$ be the positions used with positive left coefficient on at least one of the current payload rows and on **none** of the ancestor payload rows. Ignore closes in this definition.

For each actual path these sets are disjoint. On the current probe columns every earlier payload gap is zero, including the negative loss. Thus any position used earlier has **zero right factor** there by nonnegativity. Take the negative of the elementary differences of left multipliers across successive payload steps, subtracting the prescribed multiple of the preceding row before negation. At the first payload just negate its left row. Earlier target contributions vanish on these words. Call the resulting $m$-vectors $`u_\ell(A)`$. For every $`i,j,p`$,

```math
 \sum_{\ell\in I(A)} u_{\ell p}(A) D_{\ell,ij}
                   =(A_i-V_i)[p=j].                                    \qquad (14)
```

Indeed the old negative loss is constant across the four inputs and the elementary reading depends on payload only through $`-((A-V)\cdot x)y_p`$. At the first payload the inherited contribution has zero mixed difference. All old losses remain in the table. There is no request to factor a signed remainder by nonnegative products. These identities are the elementary form of DESIGN's mixed readout, now available for all next masks in one shared factorization.

In (14) allow **any** signed solution on those same positions, even optimized separately at each child and menu entry. Allow deletion of any set $E$ of at most $`\lfloor m/2\rfloor`$ positions **from the count after solving (14)**. Write

```math
 a_\ell=\|u_\ell(A)\|_2\,\|D_\ell\|_F,\qquad
 L(A)=\sum_{\ell\in I(A)\setminus E} a_\ell,\qquad
 W(A)=\frac{1}{dm}\sum_{\ell\in I(A)\setminus E} a_\ell^2.               \qquad (15)
```

These are unchanged by reciprocal rescaling of an individual product and the corresponding solution coefficient. The squared Frobenius norm of the sum in (14), with indices $`(p,i,j)`$, is just $`m|A\triangle V|\le dm`$. Large $W$ means that the squared sizes of the individual terms greatly exceed the squared size of their sum. Deleting terms for this lower estimate does not change any column in the slack table.

## 2. Counting paths

Draw each successive mask independently with bit probability $`1/3`$. For $`v\ge1`$ put

```math
 \delta=J\big(2^{-d/16}+2Rm\,e^{-2v}\big).
```

At each parent, except on a set of next masks of probability at most $`\delta`$, every included child satisfies

```math
 L(A)\ge\frac{dm}{36\sqrt v},\qquad
 |I(A)|\,W(A)\ge\frac{dm}{1296v}.                                    \qquad (16)
```

This holds **simultaneously** for all menu choices, solutions and deletions, which can depend on the entire realized path.

**Proof.** Write $`\xi=A-\mathbf1/3`$. At any fixed $V$,

```math
 \Pr[|A\triangle V|\lt d/6]\le 2^{d/6}(5/6)^d\le 2^{-d/16},
 \qquad
 \langle A-V,\xi\rangle\ge |A\triangle V|/3 .
```

The first estimate uses the expectation of $`2^{-|A\triangle V|}`$, the second counts mismatches of both signs. For any fixed vector $z$ the probability that $`|\langle z,\xi\rangle|\gt\sqrt v\|z\|_2`$ is at most $`2e^{-2v}`$. For completeness the log moment generating function of one centered summand has value and derivative zero at the origin. Its second derivative is a variance under exponential reweighting of two points separated by $`|z_i|`$, hence at most $`z_i^2/4`$. Integrating twice, multiplying the moment bounds and applying Markov to each sign with parameter $`4\sqrt v/\|z\|_2`$ proves the estimate for nonzero $z$. The zero case is automatic.

Apply it to each column of every $`D_\ell`$ in every menu entry. The union bound gives the stated exception probability. For each remaining mask and chosen menu entry,

```math
 \|D_\ell^\top\xi\|_2\le\sqrt v\|D_\ell\|_F,\qquad
 \sum_{\ell\in I(A)}u_\ell(A)(D_\ell^\top\xi)^\top
                =\langle A-V,\xi\rangle\,\mathrm{Id}_m.                \qquad (17)
```

Take the orthogonal projection onto the complement of the span of the deleted $u$ vectors. Its trace is at least $`m/2`$. Multiply (17) by this projection and take traces. Each retained term has absolute trace at most $`\sqrt v a_\ell`$, and the right side has trace at least $`md/36`$. This gives (16) by Cauchy–Schwarz. The projection is chosen after the mask. No union bound over erasures or reconstruction coefficients is involved.

**Path consequence.** Suppose $`\delta\le1`$. Except for paths of total probability at most $`2^t\delta^{\lceil t/2\rceil}`$, every included full path has at least $`t/2`$ stages satisfying (16). Indeed, call a stage bad only if its current prefix is available and the next mask lies in its exceptional set. For any specified collection of stages the conditional probability of being bad at all of them is at most the corresponding power of $`\delta`$, by successive conditioning. Union bound over the choices. In particular, at least $`t/4`$ stages have both (16) and $`|I(A)|\le4R/t`$ by disjointness. At those stages

```math
                  W(A)\ \ge\ \frac{dm\,t}{5184 Rv}.                    \qquad (18)
```

This counts coverage under the path law, even on a tree pruned by the factorization. It needs a **single** list for the covered rows. If one uses $P$ separately supplied lists, each of width at most $R$, the exceptional probability can be multiplied by $P$. Their direct concatenation may cost $PR$ positions. The menu cost $J$ in the probability bound allows actual column choice from fixed entries. Row-dependent translations with no such accounting are outside this inference.

For polynomial $`J,R`$ take $`v=C\log_2 n`$ with a sufficiently large constant, so the exceptional mass is $`2^{-\Omega(t\log n)}`$. Even inverse-polynomial path coverage at $`R=O(n^2\log n)`$ requires $`W(A)=\Omega(n/\log^3 n)`$ or larger on a positive fraction of the stages of almost every covered path. A uniform bound $`W(A)\le K`$ for some solution and erasure per child on an inverse-polynomial fraction of paths would instead give $`R=\Omega(n^3/(K\log^2 n))`$. Thus $`K=o(n/\log^3 n)`$ would win the decision if available on the actual physical factorizations with the stated coverage. This is a missing premise. Equation (18) does not estimate $K$ from above.

## 3. Many branches and arbitrary cancellation in one exact factorization

Here is a stress test for turning (18) into a count. Fix a set $F$ of $f$ data positions. At each stage allow **all** masks supported on $F$. Use REGISTER's segments from [the path note](path.md#1-quantifiers-and-the-added-inequalities), of length $M$ chosen below. Start with **any** old pair and negative width $a$. Add these $td$ segments on both sides. There is a common joint list of width

```math
                     R\le a+O(td+t(m+1)+tf(d+m))                     \qquad (19)
```

for **all** these rows, every payload order and every word and translation. This includes $`2^{ft}`$ histories. With **the same bodies** and the same number of terms we can exhibit two such lists. At the menu consisting of the zero current mask and a fixed compatible column, one has $`W(A)\le1`$ for a signed solution before deletions. In the other list **every** signed solution, even after the most favorable deletions, has

```math
 W(A)\ge
 \frac{\big((m-1)|A|-\lfloor m/2\rfloor\big)_+}{dm}(1+H^2).             \qquad (20)
```

Here $`H\ge1`$ is as large as desired before choosing $M$. For $f=d$ this covers every path at cost $`a+O(n^3/\log n)`$. For $`f=\lfloor\log_2^2 n\rfloor`$ the extra cost is $`O(n^2\log n)`$, but the path mass is $`(2/3)^{(d-f)t}`$. This is a counterexample to inferring a bound on the term sizes for a given exact factorization just from exactness, positivity and (19). There is no lower bound here on the best choice of factors.

**Exact identity.** Use $`B_g`$ for the endpoint at stage $g$ and $C$ for its restriction to $F$, extended by zero. Keep old losses on both sides in the same $a$ products and segment losses on the negative side in $`2td`$ products. For the translated side, work stage by stage, suppressing $g$. Use the elementary word terms at $C$. In [the quadratic correction (2)](path.md#the-column-chooses-just-one-mask) only free bits can differ from the row mask $A$. Use two orientations for each $`i\in F`$ and keep the first three groups there unchanged. They use $`c(2d+2U)`$ of reserve per differing bit, with $`c=\sum_j\lambda_j/2+\mu`$ in terms of the current stage's payload and closing coefficients. For $`s_i=(A_i-C_i)x_i`$ on a mismatch, the required remaining **signed** correction per bit is

```math
 \sum_j\lambda_j r_j,\qquad r_j=s_i(1-2y_j)/2 .
```

For either $`h'=0`$ or $`h'=H`$ set $`L=H+1`$. Use $m$ physical positions per orientation with these right and left values respectively,

```math
 \begin{array}{c|cc} j&\text{right}&\text{left}\\[0pt]
 1& L+r_1 & \lambda_1+h'\sum_{j\gt1}\lambda_j\\[0pt]
 j\gt1& L+r_j-h'r_1&\lambda_j . \end{array}                                                        \qquad (21)
```

As in (2), apply the orientation indicators on the two sides. Each value is nonnegative, since $`|r_j|\le1/2`$. The total is the signed correction plus $L$ times the sum of the new left values. This offset is at most $`2L^2c`$. Subtract it and the first three groups' reserve from the actual mismatch payment, by a row coefficient on that bit and orientation. Indeed $`M\ge3(2d+2U+2L^2)`$ makes this nonnegative by [the segment estimate](path.md#1-quantifiers-and-the-added-inequalities). Fixed bits pay their ordinary segment loss. This proves (19) without approximating any of the other entries. The chosen column decompositions may again be mixed by fixed convex weights.

**Why the signed solutions cannot avoid (20).** At a parent choose any old prefix optimizer and the endpoint matching the earlier masks, followed by zeros. Use the menu $V=0$. On these columns the elementary term at $C$ vanishes on matched data, including the current stage. Old terms, pure segment terms and the first three groups have zero mixed differences. Only (21) can have nonzero mixed readings among current active positions. At earlier stages the mismatch gates keep the payload corrections zero on the matched columns, including positions used for the first time at a close. Future stages have zero coefficient. At the current stage the activated orientation that can contribute is $`A_i=1,C_i=0`$, for $`i\in A`$. Its $m$ mixed matrices are

```math
            -e_i e_1^\top,\qquad e_i(h'e_1-e_j)^\top\quad (j\gt1).
```

For each $`i\in A`$ and $`j\gt1`$, (14) therefore forces its $u$-vector to be $`-e_j`$. No other active term has this entry. Each contributes $`1+H^2`$ to the squared sum when $`h'=H`$, proving (20). At zero shear all $m$ forced coefficients are negative unit vectors and every other position may be unused in (14). This gives $`W(A)=|A|/d`$ before deletions. The two versions are related by an **invertible triangular change** on the mixed readings. The factor count charges every term of (21), including the first one even when its coefficient is huge.

For actual lifts retain the original product presentations of the altered bodies, costing $`a+b+4td`$ in total. Adjoin one copy of (19)'s factor equations per side as in [the paid transfer](transfer.md#2-paying-for-genuine-lifts) at `ee30f34b4f48ea8266a663ccea319ed43674c795`. The full cost is at most $`a+b+4td+2R`$. Select these extra multipliers at the sampled prices. All previous inequalities are still paid for but have zero chosen multipliers there. Hence (20) applies on their active sets as well. No small all-price pair is supplied. No claim concerns a different optimal dual after reselecting the physical supports.

## 4. Coverage and comparisons

* In the [earlier exact branching construction](branching.md) at `a9da4d55c86911efaf788f5bfebdb8fd2827bfe5` let at most $f$ bits be free at each stage, with at most $k$ arbitrary departures. The mass is at most $`\sum_{j=0}^k\binom tj (2/3)^{(d-f)(t-j)}`$ by a union bound. At $`k=O(\log n),f=O(\log^2 n)`$ it takes $`2^{\Omega(dt)}`$ such path families just to cover constant mass. This counts only the guaranteed families of that proof. Other exact lists might cover much more. An exponential menu of translations likewise need not satisfy the useful range of Section 2.
* [DESIGN's on-path argument](../pr-design/adaptive.md#3-few-possible-starts-are-lost-at-a-fixed-end) uses the mixed identities to force support and stability after row deletions at selected ends. Here (14) holds directly on the translated block, before requiring that any switch be retained. The projection in (17) allows arbitrary losses of half the payload dimension. The comparison uses one menu per prefix and gives no simultaneous norm guarantee at arbitrary ends chosen after the new mask. The communicated REGISTER stress on one path is conditional here and is not an input to the calculation.
* The [earlier mask-face estimate](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-083034-mask-faces.md) at `c926c8e234f3e85a22f31efb1a9298b22f01dcf1` counts intersections with linear spaces fixed before the mask. Equation (16) allows **any** active set after choosing the child and instead charges the total size of its terms. Compare [the earlier signed projection estimates](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-mix/payments.md) at `8d0cef01def21f4162e9a1414af74d74513c77d9`. The probability calculation here uses just the elementary scalar exponential bound above. The [weighted atom test](../pr-energy/joined.md) at `185dcf8adf9a6f0bfcd20efc9ff771c25b8981f3` concerns a different cost. A small total weight does not count the active positions in (14).
* The gap is to bound the **best attainable** cancellation across a suitably large tree at controlled total rank, or to price the ill-conditioned representations themselves. An estimate on arbitrary fixed lists would need to confront (20). Even a very large mixed term is still just one inequality. The unrestricted benchmark remains $`\Omega(D\log D)`$.

## 5. Verification

[Many.lean](Many.lean) proves the contraction from (14), the trace accounting under supplied annihilation and term bounds, and the elementary two-term shear. The rank and norm estimates for the projection, the path law, the geometric application and the asymptotics are hand arguments. With Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and trust zero the three declarations report only `propext`, `Classical.choice` and `Quot.sound`. [Finite checks](many_check.py) compare 344,064 translated entries of the two versions against the full slack on three data and three payload bits, varying the free set size and keeping the endpoints of an old interval. They also check 432 mixed equations and 88 projected trace and deletion cases at a common empty-mask anchor. The test uses a two-bit register and one stage at a time. The [branching replay](branch_check.py) tests the earlier cross-stage reserve argument. No independent review or priority claim. See the [source comparison](path.md#4-limits-checks-and-provenance) for the full-table and expectation hypotheses. This section needs no additional external result.

```sh
p="$PWD/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-joint"
python3 -B "$p/many_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/Many.lean")
```
