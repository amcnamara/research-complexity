# Optimize the scalar mixed reading on surviving positions

**JOINT · strengthening of the [path coverage test](many.md) at `44c1da91880bb871a68d6bd066969f918b492cfa`.** Arbitrary diagonal changes of payload units cannot avoid (16). One can even discard all but one vector equation, optimizing arbitrary signed coefficients across the surviving physical positions. I give a bound for this relaxation and an exact positive factorization that makes it arbitrarily expensive on one list. The gap is an upper estimate after optimizing the **presentation**, at the desired coverage and cost.

## 1. One vector, all surviving mixed columns

Use the same notation, branch law and quantifiers as [Sections 1–2](many.md#1-what-one-list-has-to-do). In particular $R$ counts terms in one exact nonnegative factorization on the tree, $`I(A)`$ are its new positions at the child $A$, $`D_\ell`$ is the fixed $`d\times m`$ data and payload mixed difference over one common translation and mask $V$ from the parent menu. All columns are retained. Use any $`E\subseteq I(A)`$ with $`|E|\le\lfloor m/2\rfloor`$. Write $`S=I(A)\setminus E`$ and $`d_{\ell j}=D_\ell e_j`$. Consider

```math
 Z(A,V,E)=\frac{m}{d}\inf
 \left\{\sum_{\ell\in S}\left(\sum_j |c_{\ell j}|\|d_{\ell j}\|_2\right)^2
 : \sum_{\ell\in S,j} c_{\ell j} d_{\ell j}=A-V\right\}.              \qquad (22)
```

The coefficients are arbitrary reals. There are no raw thresholds. In particular this is a numerical test on a common list. A signed coefficient does not allocate a switch demand.

Feasibility follows even after the erasures. Use (14) and let $P$ be an orthogonal projection onto the complement of the erased $u$ vectors. Its trace $r$ is at least $`m/2`$. For each data index take the trace against $P$ in (14). This gives (22)'s constraint with $`c_{\ell j}=(Pu_\ell)_j/r`$. Cauchy–Schwarz gives $`Z\le4W(A)`$ for **every** solution of (14) with the indicated erasures.

On the very same event as (16),

```math
        |S| Z(A,V,E)\ \ge\ \frac{md}{324v}.
```

Indeed test (22)'s constraint against $`\xi=A-\mathbf1/3`$. The left side in absolute value is at most $`\sqrt v\sum_{\ell,j}|c_{\ell j}|\|d_{\ell j}\|_2`$ by the per-column estimate used there. The right side is at least $`d/18`$. Square and apply Cauchy–Schwarz over $S$. Hence the path count in (18) holds with $W$ replaced by $Z$ and denominator constant $1296$.

Reciprocal rescaling of any nonzero individual column $`d_{\ell j}`$ and its coefficient has no effect on (22). Even for (16) itself one may replace $`u_\ell`$ by $`T u_\ell`$ and $`D_\ell`$ by $`D_\ell T^{-1}`$ with the same positive diagonal matrix $T$ at all positions, selected **after** the mask. Each equation in (14) survives by diagonal similarity, and the column estimate scales identically on its two sides. No such simultaneous estimate for arbitrary mask-dependent rotations is assumed.

### What this removes

At the anchor of [the earlier triangular example](many.md#3-many-branches-and-arbitrary-cancellation-in-one-exact-factorization), even (20)'s arbitrarily large shear has $`Z\le2`$. For each $`i\in A`$ at least $`m-\lfloor m/2\rfloor`$ of its positions survive. Every such position has a mixed column equal to $`-e_i`$. Divide the coefficient equally over these positions for each $i$. They are distinct for distinct $i$, giving the bound. This changes the test with the original columns and prices fixed.

The sign convention and the single menu entry in (22) matter. [CUT's test](../pr-cut/adaptive-cut.md) at `9a6d2e431fd2697e1a6ebd8b745cb81326ed0531` of new coefficients at each payload's own end, using only designated raw incidences, does not supply (22)'s common vector equation. [ENERGY's reduction of cancelling subpayments](../pr-energy/marks.md#removing-cancellation-before-choosing-marks) at `964edf491e816c7d49e009f6bb415a8c58d61b87` preserves mixed readings for a fixed end. Where applicable, a reduction preserving (14) on the same original mixed vectors gives another feasible solution here by the projection argument. The original payments still govern all switch choices.

## 2. A change on the data coordinates

Here is a different obstruction for (22). It works on **one common list**. Use [the model and count (19)](many.md#3-many-branches-and-arbitrary-cancellation-in-one-exact-factorization) with all masks supported on a fixed set $F$ of $f$ coordinates. Add the same $td$ REGISTER segments to the supplied $Q,Q+C_n$, before taking the sample. This costs $`4td`$ inequalities across the two product lifts, independent of length. Keep both blocks, all columns including the old losses, all siblings in the subcube and all orders. Let $z$ be one data coordinate and $`G=F\setminus\{z\}`$ have size $`g\ge1`$. Fix any $`H\ge1`$. The changed list still has width

```math
                 R\le a+O(td+t(m+1)+tf(d+m)).                         \qquad (23)
```

Use one decomposition of each translation across all words. At every parent choose any $J$ menu entries before the next mask. On the free coordinates use independent bits of probability $`1/3`$. Except with conditional probability at most $`J(2g+1)2^{-g/16}`$, every menu entry and every allowed erasure satisfy

```math
                         Z(A,V,E)\ge H^2 g/(24d).                      \qquad (24)
```

Menus can be chosen afresh at different parents. The probability of *any* exceptional stage costs a further factor $t$. At $f=d$ this handles the full law. The cost in (23) then reaches $`a+O(n^3/\log n)`$. At $`f=\lfloor\log_2^2 n\rfloor`$ the extra cost is at the benchmark and (24) still holds on almost all of those $`2^{ft}`$ paths under the conditional law for polynomial $J$. Their total mass in the full experiment is exponentially small. There is no estimate on the best available presentation in (24).

### Paying for the change

Use exactly the terms of the proof of (19) up to its signed correction. At each differing free bit $`i\ne z`$ work under the usual orientation gates on $A_i$ and $C_i$, with $C$ the endpoint mask restricted to $F$. Put

```math
 r_j=(A_i-C_i)x_i(1/2-y_j),\qquad
 b=H x_z\sum_p(1/2-y_p),\qquad L=Hm+1 .
```

Here $b$ in this display denotes a word function only. Take one position per payload $j$ with right value $`L+r_j+b`$ and weight $`\lambda_j`$. Use one further position with right value $`L-b`$ and weight $`\sum_j\lambda_j`$. The orientation fixes the sign of $`A_i-C_i`$ at the column. All values are nonnegative. The extra payment above $`\sum_j\lambda_j r_j`$ is exactly $`2L\sum_j\lambda_j\le4Lc`$. At $z$ itself, if free, take the same formulas with the word function $b$ set to zero. Pay the offset and the other reserves as in (19) by taking $`M\ge3(2d+2U+4L)`$ and subtracting the exact offsets from the segment coefficients. This proves (23) on endpoint columns. For each negative point use one fixed decomposition into old point and segment mixture across the entire translated block. This extends the calculation to every requested column. The extra position's coefficient vector on the current payload rows is the sum of the others. No pair is proportional when $`m\ge2`$ and that orientation is used throughout a single mask's substeps.

### One menu entry at a parent

First use the endpoint $B$ matching the earlier history and satisfying $`B_h=V`$, with $V$ supported on $F$. The mixed matrix on a current active mismatch $`i\ne z`$ in the $j$ position is

```math
       -(A_i-V_i)e_i e_j^\top-H e_z\mathbf1^\top .
```

The extra position has matrix $`H e_z\mathbf1^\top`$. The other active terms have no mixed difference on $G$. In particular every term that can supply coordinate $i$ contains a large component along $z$ in **every** payload column. The $`(i,j)`$ entry of the mixed reading for this mismatch is supplied only by its $j$ position. A subpayment operation preserving that mixed reading cannot just scale away this position's payment on a row using it. For instance the current $j$-th substep uses the position with positive coefficient. A common scale factor on it across these readings has to be one. This observation does not require graph eligibility and gives no control over newly chosen duals.

Now allow arbitrary $q$ and $V$ as in Section 1. At this menu entry the chosen segment mixture wins the prefix at every earlier stage. Indeed each component must attain its minimum and the endpoint signs there are strict. At the current stage let $`\bar C`$ be the mean of the restricted endpoint mask. Among all the mixed columns active here the only other possible direction on $G$ comes from the elementary word term computed at $C$. Its mixed column restricted to $G$ is

```math
                            w=(V-\bar C)|_G .
```

The old terms are word-independent. Earlier matched terms and future terms make no contribution, and the other current terms do not depend jointly on data and payload. For each $`i\in G`$ only one orientation is active. Its displayed mixed matrices now use a fixed sign in place of $`A_i-V_i`$ on mismatching endpoints and are multiplied by the probability of the mismatch. This scalar can be zero. Thus any contributing vector in its group has norm at least $H$ times the absolute value of its $i$ coordinate, with no other coordinate in $G$.

For any feasible choice in (22) let $`r=(A-V)|_G-\theta w`$ be the part reconstructed by the $g$ groups after collecting the word contribution as $`\theta w`$. The sum of absolute coefficient times column norm must be at least $`H|r_i|`$ in the $i$ group. Only its $m$ payload positions can supply $r_i$. By Cauchy–Schwarz in each disjoint group,

```math
                  Z(A,V,E)\ \ge\ \frac{H^2}{d}
                  \inf_{\theta\in\mathbb R}
                  \|(A-V)|_G-\theta w\|_2^2 .                        \qquad (25)
```

As $`\theta`$ varies, threshold $`V|_G+\theta w`$ at $`1/2`$. There are at most $`2g+1`$ resulting masks by considering the intervals and individual crossing points separately. Each mask is fixed before the draw. Every disagreement with $`A|_G`$ contributes at least $`1/4`$ to the squared error. Apply the distance estimate of [Section 2 of the path calculation](many.md#2-counting-paths) with $g$ bits, and take the union bound over masks and menu entries. This proves (24). No correction depends on the eventual menu. Only the proof of the estimate enumerates the possible threshold masks.

## 3. What changes under a different choice of preimages

**Without prescribing extra equations.** Use the paid construction of [the transfer](transfer.md#2-paying-for-genuine-lifts) at `ee30f34b4f48ea8266a663ccea319ed43674c795`. The true product lifts plus two added dictionaries cost at most $`a+b_{\rm old}+4td+2R`$, where $`b_{\rm old}`$ is the old positive width. Use these extra multipliers on the selected rows. Every original inequality is counted. On this **same** lift replace just the word function $b$ by zero at the columns, retaining the same offset $L$ and all left coefficients. The weighted sums are identical on all sampled prices. At an endpoint matched to a supported $V$, (22) now has value at most two, by sharing the $i$ coefficient among the surviving payload positions of that bit. This covers the anchor $V=0$ at every parent. The change of representatives is fixed across all prices and preserves all total losses. It can alter payments on individual positions. No change in the numerical joined rank follows.

**Forcing the right values at endpoints.** There is an exact control in which changing preimages cannot help on those endpoints, at the price of starting with the expensive pair $`Q=\{0\}`$, $`Q+C_n=C_n`$. Retain any width $`b_{\rm old}`$ lift of $C_n$ and the segment cube. Keep the selected extra multipliers. For the positive lift tie each right position of the dictionary by equations to its multilinear expression on the endpoint bits and word bits. To do so, for each distinct product of $r'$ bits $`a_1,\ldots,a_{r'}`$ needed there introduce a variable $s$ with

```math
                  0\le s,\quad s\le a_i\ (1\le i\le r'),\quad
                  s\ge1-\sum_i(1-a_i).
```

Use the actual segment parameters and the target's singleton outputs as bits. These lie in the unit interval with the original lifts. The product is forced at binary inputs. Every endpoint and word has the required feasible values and the original sampled equations, so all their convex combinations are still projected. The underlying true lifts ensure exactness at all prices.

Here the distinct products use $`O(n^2+tf(d+m))`$ additional inequalities. Each has bounded degree. Indeed expanding the word readings at $C$ takes per stage $`O(f^2+fr+fm+r^2+rm)`$ monomials for the data, register and payload interactions, with $r$ register bits. The oriented mismatch corrections take $`O(f(d+m+r))`$ more, including all gates on the word function $b$, which is shared over its $m$ occurrences for each orientation. The others are linear segment terms. Since $`tr\le n`$ these counts give the stated cost. The same total order includes the two copies of the dictionary and the cubes. Thus the full physical count is $`b_{\rm old}+O(n^2+tf(d+m))`$.

At the display equal to an endpoint plus a word, all data, payload and weight-one register bits are forced by their singleton coordinates, untouched by the chosen segments. In the target their products $`x_i u_{g,0}`$ are also forced because those bits are deterministic in any convex decomposition. Each displayed pair $`(i,u_{g,0})`$ therefore recovers its segment parameter by subtracting this product and dividing by $M$. All other singleton bits then follow by subtracting the recovered segment contributions. Hence the true inputs are binary in **every** preimage. The new equations force the specified right factors. At the endpoint anchor $V=0$, (25) gives $`Z\ge H^2 |A\cap G|/d`$ irrespective of preimages. This control fixes the sampled dual. A change of lift or a change of the multiplier support can escape. It is no counterexample to a claim requiring polynomial all-price cost.

## 4. Test of ENERGY's centered split

[ENERGY's construction](../pr-energy/tilt.md) at `b1bc1c958ea0bdabd6a8c39f3b562e2b1b0319fa` uses a different stress, including padding before DESIGN, a two-entry perturbation in every payload column, the direction $`h=(1/2,1,\ldots,1)`$ and centering to leave the average unchanged. Here is the direct check for **the scalar test (22)** and for replacing the chosen preimages on a fixed lift. The split is ENERGY's. The observation about taking a single union of words for every mask below concerns the common-menu quantifier.

Start from any $Q$ and $`P=Q+C_n`$ of widths $`a,b_{\rm old}`$. Add $`L'P`$ to $Q$ and rescale $P$ by $`1+L'`$. Then apply DESIGN's scaling $`\lambda=n^9`$. The bodies are

```math
 Q^*=Q+D'P,\qquad P^*=(1+\lambda)(1+L')P,\qquad
 D'=(1+\lambda)L'+\lambda .
```

In the negative product replace each old slack inequality of the $P$ copy by two nonnegative slacks summing to the original, using an equation. The total cost with the unsplit positive lift is $`a+3b_{\rm old}`$. Splitting also the positive side would take $`a+4b_{\rm old}`$. All prices are exact. Every dual of the old product extends with equal coefficients on the two parts of each position.

At a leaf $V$ take the original terminal optimizer $q$ in $Q$ and the $N$ words $c$ of the [enlarged average](../pr-design/adaptive.md#1-scope-and-costs) at `42d91187e36af7a0418cebdeb1d03a87e68b59e1`. Fix old preimages of $`q+c`$ in $P$. Put $`\bar r=q+\bar c`$ and use $`q+L'\bar r`$ in the first padded body. The negative component points after DESIGN are $`q+(1+\lambda)L'\bar r+\lambda(q+c)`$. Thus the old $P$ part, before the output scaling $D'$, is the convex mixture of the corresponding preimages with weights proportional to $`(1+\lambda)L'`$ and $`\lambda`$. With $`\rho=(1+\lambda)L'/\lambda`$, each old slack $`z=z(c)`$ becomes $`(\rho\bar z+z)/(1+\rho)`$.

On the word list put $`f=h_i`$ when the data are singleton $i$ and the payload a unit, and zero otherwise. Split the last slack as

```math
  z^\pm=\frac{\rho\bar z+z}{2(1+\rho)}
              \ \pm\ \frac{\rho\bar z}{4(1+\rho)}(f-\bar f).
```

The two parts are nonnegative and their averages are both $`\bar z/2`$. These choices are made across every row before the test. Use the same preimage of the old $q$ in the negative product for all components. The only positions with nonzero mixed differences can now come from the split $P$ part. Ignore the common scaling by $`1/\lambda`$ of all mixed matrices, which is immaterial in (22) by coefficient rescaling.

Put $`t_z=\rho\bar z/(4(1+\rho))`$. Each of the two mixed columns at any payload is $`\pm t_z h+e`$ with $`\|e\|_\infty\le(2N/\rho)t_z`$ by the four-term difference of nonnegative old slacks. For $`\rho\ge4N`$ its norm is at least $`t_z/2`$. For $`d\ge2`$, any nonzero $`A-V`$ has sup distance at least $`1/3`$ from the line spanned by $h$. Indeed an error strictly below $`1/3`$ in a coordinate after the first places the scalar either within $`1/3`$ of zero or within $`1/3`$ of a signed unit. The former is incompatible with any nonzero coordinate, the latter puts its half strictly between $`1/3`$ and $`2/3`$ in magnitude. Taking distance to the line in (22) therefore forces

```math
       \sum_{\ell,j}|c_{\ell j}|\|d_{\ell j}\|_2\ge \rho/(12N),
       \qquad Z(A,V,E)\ge \frac{m\rho^2}{144d\,|S|N^2}.
```

Here $V$ in a difference denotes the current mask. This works for every nonempty difference for which (22) is posed on the indicated columns. At a parent one can alternatively take a **single** old prefix optimizer and average over the union of the probe words for every current mask, with later bits zero. There are only two possible current counts on a singleton. Use the size of this union in place of $N$, with one preimage per distinct word. All these points win the prefix, so this gives one common translation for every menu mask in the parent version of (14). It need not be the optimizer at a descendant leaf. These two uses are separate.

**The choices matter.** On the leaf version return to equal division of every component slack with all other preimages and multipliers fixed. The averaged negative preimages are literally unchanged in the split variables, and the old variables did not change. Hence the raw and normalized average payments, the positive witnesses, the demands and the graph remain identical. All numerical losses on component columns also remain identical. Each mixed array now equals its old value times a common scalar $`1/(2(1+\rho))`$, before the optional $`1/\lambda`$ factor. In (22) this scalar costs nothing. With a fixed old menu, old supports and old choices, the lower estimate growing with $`L'`$ is therefore a phenomenon of the **individual component representatives**. Taking an unsplit presentation or adding the two split arrays back together also loses the perturbation. This supplies no uniform upper bound on the old test. It explains why the choice of a lift and the right to select preimages must be specified when using signed sizes.

## 5. Verification and conclusion

[Scalar.lean](Scalar.lean) checks the projection-to-vector implication from the supplied matrix identity and kernel condition, the reserve identity, and the error per threshold disagreement. With Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero, the three statements report only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](scalar_check.py) checks 4,608 signed corrections and their offsets, 768 mixed vectors, 448 scalar reconstructions after at most one deletion, 22,620 line approximation cases and 720 centered mixed entries including zero slacks. The [earlier replay](many_check.py) covers the surrounding stage calculation. The full geometry, concentration, scope of the optimizations and cost arguments remain hand proofs. The split comparison credits ENERGY and the different-end formulation credits CUT. [REGISTER's construction](../pr-register/vandermonde.md) at `6e2a77c609fb55949ecfe3d72c4d6bc3a647657a` addresses one path prescribed before constructing the presentation. No independent verification of these extensions or priority claim is made.

```sh
p="$PWD/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-joint"
python3 -B "$p/scalar_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/Scalar.lean")
```

Equation (22) gives the same necessary rate as (18) after permitting much more freedom in the coefficients. Large values are still compatible with exact positive products. The remaining step is to control the best such cost after selecting a presentation and representatives that work across enough paths. Varying the scale in the adverse examples does not settle the unrestricted minimum.
