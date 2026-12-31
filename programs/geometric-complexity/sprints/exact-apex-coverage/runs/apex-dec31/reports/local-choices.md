# A fixed price outside the high cone passes many local gate tests

**Supervisor candidate on [signed reuse](../../../../../OBLIGATIONS.md).** In any small exact cover one can prescribe a price violating a specified apex inequality, yet keep simultaneous, mutually consistent first moments of prices and wire values on small sets of gate choices. Each local piece obeys all the linear gate inequalities and its prescribed choices. A full set of choices would force the price back into the high cone. This is a lower bound on how much local consistency can detect. A size bound needs a further implication.

The proof uses [SUBTRACT's layer calculation](../tickets/ac-subtract/layers.md) at `039415ad3efb8bbfbba007871c6793593f21e009`. A second ingredient keeps the price identical across all systems with the same marked column, subject to an exceptional set depending on the system.

## A distribution with prescribed first and second moments

Write $`n=4r`$, $`1\le t\le n/8`$ integral, $`m=\lfloor n/(8t)\rfloor`$. Rows $`B`$ and columns $`X`$ are subsets of $`[n]`$ of size $`2r`$. For a given column use two uniform distributions on rows

```math
 \mu_X:\ |B\cap X|=r,\qquad \rho_X:\ |B\cap X|=r-t.
```

Use $`p(B)`$ for the incidence vector of singletons and unordered pairs. There are absolute constants $`C>1`$ and $`c>0`$ with the following property. For **any** $`b`$ fixed nonnegative functions $`f_i`$ of the row, outside a fraction at most $`O(b\exp(-cm))`$ of uniformly weighted columns, there is a probability $`\nu_X`$ supported on the second layer such that

```math
 \mathbb E_{\nu_X}p(B)=\mathbb E_{\rho_X}p(B),\qquad
 \mathbb E_{\nu_X} f_i\le C\mathbb E_{\mu_X} f_i\quad(1\le i\le b).       \qquad (1)
```

The functions may be unbounded in size. The one distribution works for all of them. It can depend on the column and the functions.

**Input from the two layers.** For a sum $`U(B,X)`$ of $`b`$ nonnegative products of separate row and column functions,

```math
  \tfrac34\,\mathbb E_{X,\rho_X}\min(U,1)
     \le \mathbb E_{X,\mu_X} U + b E_m,
  \qquad E_m=\exp(-m/512+O(\log(m+1))).                               \qquad (2)
```

Indeed apply the capped inequality (1) in [layers.md](../tickets/ac-subtract/layers.md#1-a-bound-in-both-directions-between-two-interior-layers) with its first replication map. Disjoint input sets land on the second layer here, and a single shared element gives the marked layer. A simultaneous permutation gives precisely these laws. The map on either side depends only on its own set for a fixed permutation. No pointwise hypothesis on $`U`$ is needed before the cap. The uncapped rectangle estimate is [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) with parameter $`1/4`$. The cap and replication are project inputs. Only the forward map is needed here.

**Quadratic tail.** There is an absolute $`p_0>0`$ such that every affine function $`Q`$ of $`p(B)`$ satisfies

```math
 \rho_X\{Q\ge \mathbb E_{\rho_X}Q\}\ge p_0.                            \qquad (3)
```

Inside $`X`$ and outside it after complementing the latter bits, the two halves are independent slices with density $`(r-t)/(2r)\in[1/4,1/2]`$. This substitution preserves degree at most two. By [Keller and Klein, v1, Definition 2.10 and Lemma 3.5](https://arxiv.org/pdf/1901.08839v1#page=12), the fourth norm is at most an absolute $`K`$ times the second norm on each slice for such functions. Their eighth moment bound implies this by monotonicity. For the product, apply this in the second variable, interchange the outer fourth and inner second norms by Minkowski's inequality, then apply it in the first variable. The factor is at most $`K^2`$. For $`Y=Q-\mathbb E Q`$ with nonzero second norm, interpolation gives $`\|Y\|_1\ge \|Y\|_2^3/\|Y\|_4^2\ge K^{-4}\|Y\|_2`$. The mean positive part is half the first norm. Cauchy–Schwarz gives (3) with $`p_0=1/(4K^8)`$ taking $`K\ge1`$. The constant case is immediate.

**Separation.** Put $`C=4/p_0`$. At any column failing (1), separate the compact convex hull of $`(p(B),f(B))`$ on the second layer strictly from

```math
 \{\mathbb E_{\rho_X}p\}\times
 \{v:v_i\le C\mathbb E_{\mu_X}f_i\ \text{for all }i\}.
```

The coefficient vector $`\lambda_X`$ on the last coordinates is nonnegative when the compact side has larger readings, since the other set is unbounded downwards. For some linear functional $`\ell_X`$ and some $`a_X>0`$ this gives, on every second-layer row,

```math
 F_X(B)=\lambda_X\cdot f(B)
   \ \ge\ s_X+\ell_X(\mathbb E_{\rho_X}p-p(B)),\qquad
 s_X=C\mathbb E_{\mu_X}F_X+a_X.
```

Use $`U(B,X)=F_X(B)/s_X`$ in each failing column and zero elsewhere. This is still a sum of only $`b`$ nonnegative products on the entire table. On each failing column its marked average is at most $`1/C`$, while its capped second-layer average is at least $`p_0`$ by (3). If the failing fraction is $`h`$, then (2) gives $`p_0 h\le 2b E_m`$. Absorb the logarithmic factor by decreasing $`c`$ to prove (1).

## A common price and consistent partial choices

Use the [sprint model](../../../SPRINT.md) with $`k\ge n`$, $`g`$ physical maxima and all physical wires. Let $`H_x=e-c_x`$ and $`\mathcal X=\{w:H_x\cdot w\ge0\ \forall x\}`$. Take the [canonical balanced prices](../tickets/ac-subtract/endpoints.md#limiting-prices-without-any-fixed-margin) $`w_B`$ with height $`r^2`$, singleton coefficient $`2r-1`$ on $`B`$, pairs $`-2`$ within $`B`$, zero elsewhere on the first $`n`$ labels and spare singles $`-1`$. They lie in $`\mathcal X`$. For the word $`X`$ extended by zeros the apex gap is $`(|B\cap X|-r)^2`$. The displayed price below is **fixed independently of the graph**.

```math
 w_X^*=(1+C^{-1})\mathbb E_{\mu_X} w_B-C^{-1}\mathbb E_{\rho_X}w_B,
 \qquad H_X\cdot w_X^*=-t^2/C.                                        \qquad (4)
```

At each row choose one binary resolution of **all** maxima having a full-dimensional chamber contained in $`\mathcal X`$ and containing $`w_B`$ in its closure. Existence for a full cover follows by approaching from above as in [the strict count](strict.md#why-a-ternary-record-determines-the-tight-words). A full chamber crossing from the high interior to the exterior would contain a simple wall patch with no nonpoint maximum. This uses actual generic coverage on arbitrarily small neighborhoods. A tied gate receives one common choice across all its uses.

Fix $`0\le q\le g`$. A cell $`E`$ prescribes one choice at each of up to $`q`$ maxima and retains all rows with that record. Different prescriptions may retain the same rows. Use as nonnegative row features the indicator of every cell, and each indicator multiplied by each of the $`2g`$ physical slot slacks, meaning the actual maximum value minus that input value. This costs at most

```math
 b=(1+2g)\sum_{i=0}^q\binom gi 2^i .                                 \qquad (5)
```

Let $`Z_B`$ be the full row consisting of a leading one, the price and all wire values. At a column passing (1), use the signed weights $`\sigma_X=(1+C^{-1})\mu_X-C^{-1}\nu_X`$. For every cell give the single vector

```math
                     Z_E=\sum_{B\in E}\sigma_X(B)\,Z_B .                \qquad (6)
```

These vectors have the following properties simultaneously.

* The empty prescription has mass one and price (4), because each price coordinate is affine in $`p(B)`$.
* The vector of a prescription is the sum of the two extensions at any additional gate within budget. The vectors therefore agree on all common restrictions.
* All masses and all slot slacks of the vectors are nonnegative by (1). A cell of positive marked mass has positive mass in (6), at least its marked mass divided by $`C`$. If the marked mass vanishes the entire vector is zero by (1) for the indicator.
* Raw coordinates and additions obey all their linear equations. At every prescribed gate the chosen input equals the maximum coordinate. Both slot inequalities hold at **every** maximum, including those outside the prescription. A surviving record has a real high chamber supporting its prescribed choices. These constraints only assert exact gate equalities at the specified maxima. They do not assert that a normalized vector is a genuine graph evaluation.

The same proof allows any predeclared finite list of extra affine inequalities on a cell that hold on its actual retained rows. Include each slack times the indicator in (1) and add the number of such features to (5). They must be fixed before the column is chosen. This allowance even includes inequalities with unrestricted real coefficients. A column-specific exponential list can exhaust the estimate.

At $`q=g`$, a nonzero cell fixes a complete high resolution. After dividing by its mass every gate evaluates exactly by induction. Its price satisfies the weak comparisons of that high chamber, hence lies in $`\mathcal X`$. Summing cells gives a contradiction to (4). At smaller $`q`$ the unconstrained excess at unprescribed maxima is the problem. The witnesses are consistent **first moments**, without a common nonnegative law on full resolutions.

## What a size proof would need

If the conditions on the vectors exclude (4) on a fixed positive fraction of columns, (1) and (5) require

```math
                        (q+1)\log(2+g)=\Omega(n/t).
```

Here the feature count can also include $`(2+g)^{O(q+1)}`$ extra inequalities, and the exceptional set may depend on the graph and all these inequalities. With $`n`$ the largest multiple of four at most $`k`$, $`t=1`$ and $`q\le k^{1-\delta}`$ for fixed $`0<\delta<1`$, such exclusion would force $`2^{\Omega(k^\delta)}`$ physical maxima. Conversely polynomial-size covers would admit these false prices for almost all columns whenever $`(q+1)\log k=o(k/t)`$. The graph supplies no proved small $`q`$ for exclusion. Full consistency alone yields only a weak bound.

This conditional route uses the whole graph including sharing and irrelevant breaks. It does not sum costs of alternative witnesses. Nor does it price the intersection in exact subtraction. A high-compatible resolution is guaranteed by exact coverage, with no inference from a prescribed support tolerance. No output or class conclusion is involved.

**Comparison and checks.** [PRICE's fixed-point argument](../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-price/point.md) at `8a3deba0cc0064038a5211fa33b6cfd2798586e1` concerns one point derived at the disjoint boundary for quadratic columns of a lift. Here (1) prescribes moments on separated interior layers while controlling arbitrary nonnegative row features, and (6) applies it to joint gate choices. SUBTRACT supplies the canonical rows and capped estimate. The slice norm bound is an external input. The projection and local consistency deductions are supervisor work. Priority and independent review are open.

[Lean](LocalChoices.lean) checks the normalized separator inequalities and mean, the capped lower estimate from a threshold event, the exceptional fraction algebra, the signed linear combination, cell nonnegativity and strict negativity of the combined gap. All six reports use only `propext`, `Classical.choice` and `Quot.sound`. Separation, the external estimates, the full moment and coverage arguments, and the asymptotics are written mathematics.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/reports
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/LocalChoices.lean")
```
