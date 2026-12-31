# Short combinations and a simultaneous change of the mixed readings

**JOINT · final comparison on many paths.** The [one-direction stress](scalar.md) can be removed inside the estimate. Two columns of one mismatch group recover the desired direction by subtracting their common large part. Here is a test permitting combinations of **any** small sets of columns of one numerical factorization before measuring lengths. It uses CUT's projection argument. A different interpolation example survives this test. The supervisor's simultaneous minimum-norm optimization **removes the example**. The gap concerns the best attainable cost.

## 1. Parent test with arbitrary short combinations

Use [the exact joined list](many.md#1-what-one-list-has-to-do) at `44c1da91880bb871a68d6bd066969f918b492cfa` with polynomial width $`R\le n^4`$, a polynomial menu per parent chosen before the mask and the same probes. Fix one menu entry $`(q,V)`$ at a parent. The available vectors are **all** $`d_{\ell j}`$ of [the scalar test](scalar.md#1-one-vector-all-surviving-mixed-columns) at `5248b34bde971afce534eed0ed40b46749dfc49b`. Use all $`Rm`$ columns, including those not used at this child. Omit identically zero left factors from the numerical list. Use the same $`S=I(A)\setminus E`$ with at most $`\lfloor m/2\rfloor`$ erasures. Put

```math
 k=\lfloor d/(256\log_2 n)\rfloor,\qquad 0\le u\le k/4,\qquad 1\le s\le k/4 .
```

Choose a space $U$ spanned by at most $u$ available vectors and one $`b_0\in U`$. At each $`\ell\in S`$ allow a finite list of vectors $`b_{\ell r}`$, each in the sum of $U$ and the span of any at most $s$ available vectors. Reuse is free among these auxiliary choices. Define

```math
 P_s=\frac md\inf\sum_{\ell\in S}
             \left(\sum_r\|b_{\ell r}\|_2\right)^2,\qquad
 \left\|A-V-b_0-\sum_{\ell,r} b_{\ell r}\right\|_\infty\le1/4.             \qquad (26)
```

Everything in the infimum can depend on the tested child. This relaxes (22) by using its individual summands as lists, with $`b_0=0`$. The sets $S$ are still disjoint between stages of a path. The companions cost no extra physical positions in this lower estimate. [CUT (34)](../pr-cut/paired.md) at `37f8edee579d9b68edbe326a5e3054969d98fb7f` concerns a graph with different ends per source and actual incidence requirements. Here one menu entry serves the **whole** vector equation. No conclusion about that graph is needed.

**Necessary cost.** At each parent, except for next masks of total probability $`2^{-\Omega(d)}`$ under the independent $`1/3`$ law, all choices simultaneously satisfy

```math
                  |S|P_s=\Omega(mk/s).                                \qquad (27)
```

Here and below claims involving the menu include all its entries. By the [path count](many.md#2-counting-paths), outside mass $`2^{-\Omega(dt)}`$ every covered path has at least $`t/4`$ stages with $`P_s=\Omega(mkt/(sR))`$. At benchmark width this requires $`\Omega(n/(s\log^3 n))`$. An upper bound $`sP_s=o(n/\log^3 n)`$ along sufficiently many paths, at controlled total cost, would therefore exclude that width.

**Mask count used twice below.** On $g$ independently drawn bits, consider a fixed end mask and one fixed real subspace of dimension at most $`g/512`$. The chance that the difference lies within Euclidean distance $`\sqrt g/128`$ of the space plus the sup cube of radius $`1/4`$ is at most $`2^{-g/3}`$ for large $g$. Indeed the vector used from the space can have norm at most $`2\sqrt g`$. A net of radius $`\sqrt g/128`$ there has at most $`513^{g/512}`$ points by the disjoint half-radius ball argument. Round the end plus a net vector at one half. After the cube error, each wrong bit costs at least $`1/4`$ in Euclidean residual of norm at most $`\sqrt g/64`$. There are at most $`g/256`$ wrong bits. Their choices number at most $`256^{g/256}(1+1/256)^g`$ by the binomial theorem. Each mask costs at most $`(2/3)^g`$ in probability. Multiplication proves the claim.

At $g=d$ take a union bound over the menu and at most $`(1+Rm)^k`$ spans of $k$ available vectors per entry. This preserves an exponential exception bound. Use [CUT's residual projection](../pr-cut/adaptive-cut.md#3-the-cost-inside-a-cut) at `9a6d2e431fd2697e1a6ebd8b745cb81326ed0531`. Project $`A-V`$ onto the current space plus the quarter cube, starting with $U$. Write $r$ for the residual. While one charged vector $b$ has

```math
               |r\cdot b| \gt \sqrt{4sd/k}\,\|b\|_2 ,
```

include its at most $s$ new generators. Optimizing the multiple of $b$ lowers the squared error by more than $`4sd/k`$. Starting below or at $d$, the procedure uses fewer than $`k/(4s)`$ additions and hence at most $k$ generators. At termination $`\|r\|^2\ge d/128^2`$. The projection inequality against the feasible cube error plus $`b_0`$ gives $`\sum_{\ell,r'}r\cdot b_{\ell r'}\ge\|r\|^2`$. The stopping test and Cauchy–Schwarz over $S$ give (27). This proves the estimate even for optimization after the actual preimages and path are fixed.

## 2. Interpolation on every mask in the sample

Use the [common addition and lists of (23)](scalar.md#2-a-change-on-the-data-coordinates), allowing all masks supported on $F$, $`|F|=f`$. Split the $d$ data bits into a set $B$ of $`q_0=\lfloor d/2\rfloor`$ coordinates and its complement, choosing $B$ to make $`G=F\setminus B`$ as large as possible. Write $`g=|G|`$. The count stays

```math
                  R\le a+O(td+t(m+1)+tf(d+m)).                         \qquad (28)
```

The new positions replace only the signed payload correction at free mismatches. For each stage, free index $i$ and orientation $`\sigma=\pm1`$, use a group of $`p=2m+q_0-1`$ positions. Assign distinct positive real nodes $`t_l`$ over **all** positions in all groups. Within a group set

```math
 L_l(X)=\prod_{k\ne l}\frac{X-t_k}{t_l-t_k},\quad
 c_l=[X^{m-1}]L_l,\quad w_l=[X^{p-1}]L_l,\qquad
 n_l=w_l(1,t_l,\ldots,t_l^{q_0-1}) .
```

Lagrange interpolation through these nodes is exact at degree below $p$, since the difference has $p$ roots. For $`1\le j,r\le m`$ this gives

```math
 \sum_l t_l^{j-1+m-r}c_l=[j=r],\qquad
 \sum_l t_l^{j-1+m-r} n_l=0.                                         \qquad (29)
```

In the second identity even the highest power is $`2m-2+q_0-1=p-2`$. Also any at most $`q_0`$ of the $`n_l`$ from the entire list are independent by the Vandermonde determinant and $`w_l\ne0`$.

Use the usual two gates on the row and column mask for the orientation. Write $`a_l(y)=\sum_{r=1}^m t_l^{m-r}(1/2-y_r)`$. Center $`\psi_l=(n_l\cdot x_B)a_l(y)`$ by its mean $`\bar\psi_l`$ on the data and payload marginal of [DESIGN's enlarged average](../pr-design/adaptive.md#1-scope-and-costs) at `42d91187e36af7a0418cebdeb1d03a87e68b59e1`. This marginal is independent of the leaf. Take left and right values

```math
 \sum_{j=1}^m\lambda_j t_l^{j-1},\qquad
 C+\sigma c_l x_i a_l(y)+H(\psi_l-\bar\psi_l).                        \qquad (30)
```

Here $`H\ge1`$ is arbitrary and $C$ large enough for nonnegativity both at this $H$ and at zero. The first identity in (29) supplies the required signed correction. The second cancels both the perturbation and its mean. Pay the constant $C$ times the sum of the left values from this mismatch by increasing the same segment length and reducing the direct mismatch coefficient. This is the subtraction of (23). It works since the debit is bounded by a fixed multiple of $`\sum_j\lambda_j`$ over all groups and the segment pays at least $`M\sum_j\lambda_j/2`$. There is no price-dependent choice of a column. The other products and the old losses remain, proving (28). The interpolation is used here across all next masks. [REGISTER](../pr-register/vandermonde.md) at `6e2a77c609fb55949ecfe3d72c4d6bc3a647657a` uses Vandermonde rows and a kernel perturbation to test the different question of payments from a prescribed path.

## 3. Why the short combinations remain costly

Use the same mixture of old point and segment endpoints for each word at a translation. Use later registers zero, or matched to a prescribed suffix. At a parent menu entry the available mixed vectors from (30) are each zero or proportional to

```math
                   v_l=\sigma c_l e_i+H n_l ,
```

where $`n_l`$ is extended by zero outside $B$. Indeed the mixed difference at payload $r$ gives the scalar $`-t_l^{m-r}`$ times the mismatch-gate probability. Each position gives only one direction, although all $m$ payloads can be used. The other nonzero mixed vectors span a space $W$ of dimension at most $t$. Only the elementary word term can contribute. It gives one direction per stage, namely the probe's count mask minus the mean restricted endpoint mask there. This includes **future** positions available as companions. At endpoint columns with the registers all matched to the restricted masks, $W=0$.

Suppose
```math
              u+s\,\dim W\le g/1024,\qquad \dim W\le g/1024.           \qquad (31)
```

The following proof uses all available directions as companions, including erased ones. At $f=d$ condition (31) holds for large $n$ with $`u=\lfloor k/4\rfloor`$ and $`s=o(\log n)`$. At the smaller $`f=\lfloor\log_2^2 n\rfloor`$, use matched endpoints and $`u\le g/1024`$. With $W=0$ it will suffice there that $`u+s\le q_0`$. The controls on (26) itself still apply.

For fixed $n$, there is a positive constant $D_n$ independent of $H$, the menu and its mixture, such that outside conditional next-mask probability $`J 2^{-g/4}`$ on the free bits, for $H$ sufficiently large,

```math
                      P_s\ \ge\ \frac{m H^2 g}{D_n d R}.             \qquad (32)
```

Here the perturbation scale can depend on $n$. This gives unbounded growth at fixed sufficiently large $n$ and width. There is no quantitative control of $D_n$ with $n$.

**First exclude a small-dimensional approximation.** At each fixed menu entry apply the mask count of Section 1 to $G$, using $`W|_G`$ plus any at most $`g/1024`$ coordinate axes. There are at most $`1024^{g/1024}(1+1/1024)^g`$ such choices of axes, giving the claimed probability for large $g$. Thus after deleting any such axes, the difference on the remaining coordinates has distance at least $`\sqrt g/128`$ from the restricted $W$ plus the quarter cube. This holds for every menu choice, including the actual one used in (26).

**Then control all companions together.** Take any finite representation in (26). For each nonzero vector $b$ used there, including $`b_0`$, divide by its norm. Write the resulting unit vector as a sum of a vector $`w_b\in W`$ and a linear combination of $`v_l`$ from the common at most $u$ indices and at most $s$ additional indices for this vector. Among the $`w_b`$, choose a basis of their span of maximum absolute determinant in fixed coordinates of that span. In the zero-dimensional case use the empty basis. Each $`w_b`$ is a combination of this basis with all coefficients of modulus at most one, by replacing a basis vector in the determinant.

Let $T$ consist of the common indices and the additional indices of the basis **representations**. Thus $`|T|\le u+s\dim W`$. Subtract from a given unit vector the corresponding combination of the basis unit vectors. The result has norm at most $`1+\dim W`$ and is a linear combination of at most $`|T|+s`$ of the $`v_l`$, with no $W$ term. By (31), $`|T|+s\le q_0`$ when $`\dim W\ge1`$, and we require that inequality explicitly when $W=0$. On $B$ the columns of this combination, divided by $H$, tend to independent vectors by (29). There are finitely many such subsets for fixed $n$. Hence for all large $H$ every coefficient in the subtraction is bounded by $`C_n'/H`$, uniformly in all choices. For example take the minimum of the positive smallest singular values of the limiting nonempty subsets, then use half that minimum after the perturbation. The coefficients outside $T$ in the original unit vector are unchanged by the subtraction.

Delete from $G$ the data indices of the positions in $T$. On the remaining coordinates each original vector $b$ is a member of the restricted $W$ plus an error of norm at most $`C_n''\|b\|/H`$. This uses the bounded signal coefficients $`c_l`$ and the fact that all $`n_l`$ vanish there. The first part of the proof now implies

```math
 \sqrt g/128 \le (C_n''/H)\left(\|b_0\|+\sum_{\ell,r}\|b_{\ell r}\|\right).
```

By feasibility $`\|b_0\|\le 2\sqrt d+\sum_{\ell,r}\|b_{\ell r}\|`$. Absorb the first summand by taking $H$ large. Cauchy–Schwarz over at most $R$ positions proves (32). Finite infima require no uniform bound on the number of summands. The conclusion applies on almost all allowed paths by a union bound over $t$ stages when $`g\gg\log n`$ and $J$ is polynomial.

The normalized choices of signed coefficients, shared spaces and companions in this argument are made **after** the mask. Only the menu is fixed before it. At full path coverage (28) is $`a+O(n^3/\log n)`$. At the smaller free-set size it is $`a+O(n^2\log n)`$ but the mass under the full law is $`(2/3)^{(d-f)t}`$. These are separate coverage statements. Neither proves an obstruction for every cheap presentation.

## 4. Why simultaneous minimization removes the example

Compare [the supervisor's grouped test (1)](../../reports/2026-12-31-140500-ray-payments.md) at `b5ed0993914a0901ac2e6e828d7e8acf58b7e6b6`. For the **full tree**, take $f=d$ and use DESIGN's scaled padding after the same segment addition. Apply [the transfer](transfer.md#2-paying-for-genuine-lifts) at `ee30f34b4f48ea8266a663ccea319ed43674c795` to (28). This retains genuine lifts at a total cost at most $`3a+2b+O(n^3/\log n)`$ including the two dictionaries. It need not preserve a sharp finite cap. Use all matched component preimages supplied by the joint list, the same price weights as $H$ grows, and the extra dictionary's multipliers on the sample. Sufficient weights can be fixed on the original bodies since the segment endpoint choices persist at all positive scales. This comparison uses the grouped linear minimization only and needs no adaptive selection theorem.

Although the new left columns within a group are pairwise nonproportional for $`m\ge2`$ by the independent cumulative payload coefficients and the distinct nodes, the total perturbation in (30) lies in the kernel of the **whole** left matrix. At every matched terminal average, changing $H$ to zero in the word functions while retaining the same constant $C$ has no effect on **any** averaged coordinate. Each orientation gate is fixed over that end's components, and the data and payload marginal is exactly the one used for centering. These alternate values are nonnegative. Thus projected identities and averaged payments are unchanged even across the tree. The case of proportional copies in [ENERGY](../pr-energy/tilt.md) at `b1bc1c958ea0bdabd6a8c39f3b562e2b1b0319fa` is one way to have this invariance. Here the linear dependence spans many distinct columns.

Normalize each negative multiplier column by its maximum across the fixed price tree and group proportional columns as there. Sum the **unperturbed** mixed arrays within each group, multiplying each by its own maximum. This is feasible in the supervisor's (1). The projection equations follow from (29) and the entry bounds from nonnegativity and unchanged component averages. Its norm stays bounded as $H$ grows at fixed $n$. In fact the growing left coefficients from the segment reserves have identically zero mixed arrays. The signal coefficients on the left of (30) are independent of $H$, and after unperturbing, the growing constant $C$ has zero mixed difference. The old losses are constant across the component words. This bound is uniform even if some group memberships change, by the triangle inequality before grouping.

The minimum-norm solution is consequently bounded too. Whenever the grouped reconstruction on eligible incidences is justified by the supervisor's hypotheses, using the normalized left coefficients divided by the padding scale bounds its cost at fixed $n$. No inference on the order in $n$ follows. The short-combination obstruction in (32) does not survive this optimization over the entire kernel. In particular one cannot infer a lower bound on the adaptive graph from it.

## 5. Checks and limits

[Spans.lean](Spans.lean) proves the word identity from the two moment conditions and invariance of the average after centering. With Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero both statements report only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](spans_check.py) checks 3,072 centered readings, 480 mixed entries and all 4,960 triples of the 32 leading directions for four groups at $`d=5,m=q_0=3`$. The surrounding price identities are tested in [the preceding replay](many_check.py). The interpolation, conditioning, projections, path count and grouped optimization comparison are hand arguments. This application uses elementary interpolation and the cited local projection and grouping arguments. No priority or independent verdict.

```sh
p="$PWD/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-joint"
python3 -B "$p/spans_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/Spans.lean")
```
