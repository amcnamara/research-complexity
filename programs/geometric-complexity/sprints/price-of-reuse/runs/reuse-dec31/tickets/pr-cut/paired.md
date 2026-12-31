# A cut estimate that cancels paired perturbations

**CUT · [recourse](../../../../../../OBLIGATIONS.md) · author result.** [ENERGY's test](../pr-energy/tilt.md) at `b1bc1c958ea0bdabd6a8c39f3b562e2b1b0319fa` makes the cost (26) arbitrarily large without changing the graph. The following strengthening survives that test on the **supplied** columns. The opposite perturbations can be removed inside the estimate, keeping each component preimage, every raw payment and the entire graph fixed. Only the geometry of the estimate uses auxiliary vectors. In particular no slack is transferred to a different physical position.

## 1. Cost on the unchanged adaptive graph

Use [the adaptive cut](adaptive-cut.md) at `9a6d2e431fd2697e1a6ebd8b745cb81326ed0531` with the same choices, high-probability event, stage separation, $`k=\lfloor d/(256\log_2 n)\rfloor`$, $`I=tm`$, true incidences $`E_p=\{\ell:\beta_{p\ell}\bar z_\ell^{V_p}\ge1\}`$ and demands. The possibly different ends $`V_p`$ are selected after the start. At each end keep the original mixed vectors $`D_{p\ell}`$ for the corresponding step. Write $`x_p=A_h-v_p`$. The inputs from [DESIGN](../pr-design/adaptive.md) at `42d91187e36af7a0418cebdeb1d03a87e68b59e1` remain author results, with the review scope given in the adaptive cut.

Choose an integer $`1\le s\le k/4`$. Set $`L_s=\lfloor k/(4s)\rfloor`$. The following choices are allowed **after** seeing the incidences and all mixed vectors.

* Per source $p$, choose a common subspace $`U_p`$ spanned by at most $`\lfloor k/4\rfloor`$ original mixed vectors of this step and end. Use any $`b_{p0}\in U_p`$.
* For each $`\ell\in E_p`$, take a vector $`b_{p\ell}`$ in the sum of $`U_p`$ and the span of at most $s$ such original mixed vectors. For example one may use the position itself and a single companion at $`s=2`$. The companions can be nonedges. They are used only as directions in a proof of a bound on the graph.
* Require $`\|x_p-b_{p0}-\sum_{\ell\in E_p} b_{p\ell}\|_\infty\le1/4`$. Put

```math
 C_s=\frac1{Id}\min\sum_\ell
               \left(\sum_{p:\ell\in E_p}\|b_{p\ell}\|_2\right)^2.    \qquad (34)
```

All subspace choices are from finite sets. For fixed subspaces the objective bounds all the charged vectors on each sublevel, and feasibility bounds the remaining $`b_{p0}`$. Thus the minimum exists. In fact $`C_s\le C`$ from (26). Use $`b_{p\ell}=\eta_{p\ell}D_{p\ell}`$ and zero common correction. For each position, Cauchy bounds its squared sum of lengths by $`(\sum_p\eta_{p\ell}^2)(\sum_p\|D_{p\ell}\|_2^2)`$, using only incident steps. The new estimate can only improve if opposite large terms are canceled first within one allowed span.

## 2. Resource bound

For an integer cap $`B\ge\max(1,2^{32} C_s)`$ the graph admits $`I L_s/2`$ edges or more, with source cap $`L_s`$. There is one legal reselection and split paying more than $`2^{d/256}`$ per retained edge. In particular fixed $s$ costs only a constant in the edge count, and one would win from choices with

```math
                    s(1+C_s)=o(n/\log^3 n) .                       \qquad (35)
```

This uses the same paid padding $`\lambda=n^9`$ and requires the constant-factor presentation budget of the brief. It gives no unconditional upper bound on (34).

**Proof.** Fix an actual cut with source side $X$ and recipient side $H$. Let $`P=\{p\in X:|E_p\setminus H|\le L_s\}`$. For $`p\in P`$, seed the projection in [Section 3](adaptive-cut.md#3-the-cost-inside-a-cut) with the generators of $`U_p`$ and of the chosen representations of $`b_{p\ell}`$ for all $`\ell\in E_p\setminus H`$. This uses at most $`k/2`$ original vectors. As there, project $`x_p`$ onto the current span plus the cube of coordinate radius $`1/4`$. For residual $r$, if

```math
      |r\cdot b_{p\ell}|\gt \sqrt{2sd/k}\,\|b_{p\ell}\|_2,
```

add all generators for that vector and project again. At most $s$ new original vectors are needed. Since the new span contains $`b_{p\ell}`$, the best multiple of that vector improves the squared error by more than $`2sd/k`$. Fewer than $`k/(2s)`$ additions are possible, so at most $k$ original vectors suffice throughout. The exceptional mask count (27) already covers **all** such spans. There is no additional coloring or probability loss for the choices made here.

The final residual annihilates the common correction and every term outside $H$. The projection inequality and nonexceptionality give

```math
 \frac d{2^{16}}\le \|r\|_2^2
  \le \sum_{\ell\in E_p\cap H}r\cdot b_{p\ell}
  \le \sqrt{2sd/k}\sum_{\ell\in E_p\cap H}\|b_{p\ell}\|_2 .
```

Sum over $P$ and use Cauchy on $H$ only. For every feasible representation,

```math
 \frac{|P|^2 d k}{2^{33}s}
  \le |H|\sum_{\ell\in H}\left(
                \sum_{p\in P:\ell\in E_p}\|b_{p\ell}\|_2\right)^2 .    \qquad (36)
```

If the exact cut $`L_s(I-|X|)+B|H|+\sum_{p\in X}|E_p\setminus H|`$ is less than $`I L_s/2`$, then $`|P|\gt I/2`$ and $`|H|\lt Ik/(8sB)`$. With (36) this forces $`C_s\gt B/2^{32}`$, a contradiction. Integer flow and the same simultaneous interval reselection as [before](adaptive-cut.md) now apply. A selected edge always uses its actual owner $`\ell`$ with its own capacity. A nonedge used in a vector span earns no edge and consumes no payment. No representative, lift, witness or crossed loss has changed.

## 3. Sensitivity to preimages

In [ENERGY (16)–(20)](../pr-energy/tilt.md) the common additions and splitting cost $`a+4b`$ on the two sides combined. Use its actual centered perturbations and keep its positive witnesses. At any chosen step and end, let $`D^+,D^-`$ be the two supplied mixed vectors of one old position. Let $`D^{\mathrm{eq}}`$ denote the mixed vector on **each** half in the comparison with equal division. Then

```math
                        D^{\mathrm{eq}}=\tfrac12(D^++D^-).
```

The centered perturbations leave each average slack fixed. Thus the set of actual raw edges is identical for both divisions with the same multipliers. Keep the original perturbed preimages. Given any feasible signed coefficients for the equal-division comparison, put the corresponding multiple of $`D^{\mathrm{eq}}`$ on each incident half in (34). It lies in the span of the two **supplied** vectors, including when only one member is used. This also works with unequal coefficients on the two halves. Leave any unmodified positions alone. Therefore

```math
                C_2(\text{perturbed})\le C(\text{equal division}) .
```

This uses (26) on the right as a comparison, without requiring simultaneous nonexceptionality of the two arrays. For the particular line perturbation $`h=(1/2,1,\ldots,1)`$ the same bound holds already at $`s=1`$ for $`k\ge8`$. When there is any nonzero tilt, its line is spanned inside the span of two original vectors by taking the difference of the two halves. Use their span as $`U_p`$. Subtracting the perturbation from any one of the supplied vectors now costs no extra generator on that edge. If every tilt is zero the statement is immediate.

For fixed input and $n$, the equal-division comparison has no divergence as the first padding scale tends to infinity with the other choices fixed. Indeed on the negative side $`D^{\mathrm{eq}} =\lambda D^0/(2M)`$ in the notation of ENERGY (16)–(17), with $`M=(1+\lambda)L+\lambda`$ and $L$ the first padding scale here. The coefficient on each copy can be taken as $`-M\beta^{\mathrm{old}}/\lambda`$ from the $R$ block. The original $Q$ block has zero mixed difference. Every required nonzero product eventually has raw average at least one, by finiteness and positive average slack at a nonzero mixed vector. The scale cancels also in the product of the coefficient and each measured length. This comparison permits the same chosen ends and original graph as the perturbed version at the given scale. It gives no useful asymptotic estimate in $n$ on the remaining old coefficients or lengths. The [fixed-menu JOINT test](../pr-joint/many.md) at `44c1da91880bb871a68d6bd066969f918b492cfa` has different quantifiers.

**Limit.** Even a large value of (34) on a particular path does not upper-bound the available flow. One would need to bound (34) after making compatible choices, prove sufficient flow by other means, or show that a failed cut implies a large physical cost elsewhere.

## 4. Checks

[Paired.lean](Paired.lean) verifies cancellation, the length comparison, retained correlation summation and the generator budget. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](paired.py) checks 2,403 centered component splits and verifies scale independence of the paired reconstruction and its cost comparison in the small examples. The adaptive input, convex projection, counting and flow deductions remain author arguments. This is a change to the earlier proof using [ENERGY's primary comparison](../pr-energy/tilt.md), with the [same external search limitations](adaptive-cut.md#5-comparisons-and-verification). No priority claim.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cut
python3 -B "$d/paired.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Paired.lean")
node graph/github_math.cjs "$d/paired.md"
```
