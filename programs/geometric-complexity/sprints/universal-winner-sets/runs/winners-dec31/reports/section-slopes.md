# A fixed list of horizontal sections can be expensive even with error

**Supervisor test · faces · candidate.** A single pair of heights would suffice to recover a virtual formulation of the base from two sections of a projected body. The precise obstruction below concerns the **supplied body**. Adding a box image with only $`O(d^2)`$ inequalities can force $`2^{\Theta(d^2)}`$ different pairs, even with additive slope error one at unit prices. This remains true starting from any nonempty polytope in the display. The example with a matching upper bound comes from a genuine full tagged sum.

## The proposed transfer

For a nonempty polytope $H$ in height and tail coordinates write $`H_t=\{x:(t,x)\in H\}`$ and $`f_w(t)=h_{H_t}(w)`$ on feasible heights. Let $`B=C_d`$ in its $`m=d(d+1)/2`$ singles and unordered pair coordinates. Put $`K=\mathrm{conv}(\{0\}\cup(\{1\}\times B))`$. A chord means any two fixed feasible heights $`s\lt t`$. Its slope in the price $w$ is

```math
             \frac{f_w(t)-f_w(s)}{t-s}.                              \qquad (A)
```

If one chord has slope $`h_B(w)`$ for every $w$, then $`H_t=H_s+(t-s)B`$ by equality of supports. Intersect the given lift twice by the respective height equations and rescale both outputs by $`1/(t-s)`$. This proves $`V(B)\le 2\mathrm{xc}(H)`$ with arbitrary real coefficients, free equations and possibly unbounded fibers. In particular it suffices that both heights occur among maximizers of $`(-h_B(w),w)`$ for every $w$. Subtract their equal values. This recovers the [two-layer observation](../tickets/uw-cones-boundary/boundary.md#3-which-costs-survive) when the heights are zero and one. In that case $H=K$ already works, including ties.

Allow instead a list of chords fixed after seeing the whole body. At every price one may use any listed chord, even one whose endpoints are not global maximizers. Could every supplied body from a projected sum be covered this way at polynomial list size? A short list alone would still need a separate argument to pay for selecting a chord consistently.

## An obstruction with an exact count

Fix $`d\ge2`$ and any nonempty polytope $`H^0`$ in these coordinates. Translate its heights to $`[0,W]`$ with both extremes attained. Bound all absolute tail scores on the unit max-norm ball by $M$. Define

```math
 \begin{aligned}
 p&=m-1,\quad J=2^p,\quad L=4J,\quad D=16(1+W+M),\\[0pt]
 a_i&=D\,2^i\quad(0\le i\lt p),\qquad T=\sum_i a_i=D(J-1),\\[0pt]
 Z&=\sum_{i=0}^{p-1}[0,(a_i,4La_i(e_i-e_*))],\qquad H=H^0+Z .
 \end{aligned}                                                       \qquad (B)
```

Here $`e_*`$ is the last tail coordinate vector and the other $p$ are indexed from zero. The spacing $D$ is unrelated to the tagged coordinate count $`D_n`$. Each segment costs two bounds. I claim that any list attaining error at most one in (A) when estimating $`h_B(w)`$ at every $`\|w\|_\infty=1`$ needs at least $J$ chords. For $`H^0=K`$ exactly $J$ suffice even at **zero** error on all real prices.

**Step 1. Explicit prices.** Set $`w_*=-1/2`$ and independently set each $`w_i=-1/4`$ or $`-3/4`$. The zero word uniquely maximizes over $B$, so $`h_B(w)=0`$. A successful chord at the unit normalization of this price satisfies $`|f_w(t)-f_w(s)|\le t-s`$ by homogeneity. Put $A$ equal to the sum of $`a_i`$ over the first choice. Every multiple of $D$ from zero through $T$ occurs exactly once.

At added height $`x\in[0,T]`$ the maximum tail score in $Z$ is exactly $`L(A-|x-A|)`$. Indeed write $x=u+v$ for the height used in first-choice and second-choice intervals. The score is $L(u-v)$ with $`0\le u\le A`$ and $`0\le v\le T-A`$. Both intervals are filled continuously by the corresponding segments. The upper value occurs for $`u=\min(x,A)`$, including either extreme pattern.

**Step 2. Every passing chord has a constrained midpoint.** Write $`F=f_w/L`$. At any feasible $h$, the old height $y$ of a decomposition lies in $`[0,W]`$ and the added height is $`h-y`$. The preceding exact formula and the bound $M$ give

```math
 \big|F(h)-(A-|h-A|)\big|\le E,\qquad E=W+M/L .                       \qquad (C)
```

For the lower bound use any feasible decomposition and maximize the added score at its fixed height. For the upper bound apply the formula to every decomposition.

If $`t\le A`$, fix the old component of an optimizer at $s$ and raise the added height by $t-s$. The added height stays between zero and $A$, so $`f_w(t)-f_w(s)\ge L(t-s)`$. If $`s\ge A+W`$, fix the old component of an optimizer at $t$ and lower the added height to $s-y$. It remains at least $A$ and gives $`f_w(s)-f_w(t)\ge L(t-s)`$. Thus any passing chord has $`t\gt A`$ and $`s\lt A+W`$. This argument covers arbitrarily short chords.

Consequently $`|t-A|=t-A`$, and $`|s-A|`$ differs from $A-s$ by at most $2W$. Subtracting (C) at the two heights gives

```math
 |s+t-2A|\le 2E+(T+W)/L+2W\lt D .                                    \qquad (D)
```

Indeed $`T/L\lt D/4`$ and $`4W+(2M+W)/L\lt 3D/4`$. The open intervals for the midpoints are disjoint. A single chord therefore answers at most one of these $J$ normalized tests. Even a proposed list of individual heights from which any two can be paired needs at least $`\sqrt{2J}`$ heights.

**Step 3. Sharpness.** For $`H^0=K`$, take all the chords $`(A,A+1)`$. For every real $w$, both the apex and a base maximizer win at $`(-h_B(w),w)`$. Choose a maximizing endpoint in each segment of $Z$, with either choice on ties. Its total height is some $A$ in the list. Adding that same point to both pyramid winners gives the claimed chord by the equal-value argument for (A). This choice is existential. The cost of the list does not imply that any positive number of rows must be spent on choosing its entries.

## Scope and comparison

For a prescribed list in [the tagged model](../../../SPRINT.md), the [per-list projection](../tickets/uw-cones/cones.md#3-getting-a-full-identity-without-assuming-one-at-the-limit) gives $`H^0=P(R^u)=K+P(Q^u)`$, $`d=n-2\lfloor\log_2 n\rfloor-1`$ sufficiently large. It uses only real prices with exactly $k$ winning words in the perturbation. No identity at the limiting price $u$ is assumed. The [right inverse](../tickets/uw-cones-boundary/boundary.md#3-which-costs-survive) into the kernel of $u$ works for height as well as tail. Differences of first-face words from a list word realize the base vectors, spanning by the zero, singleton and doubleton words. Pull $Z$ back along this map and add it to **both** original terms for $4p$ extra inequalities. The common addition is exposed in full at $u$. Any translation of the old heights just relabels chords. Every eligible real price retains both full face inclusions on the same fixed pair, even with changing optimizers. A full sum remains a full sum.

Take $`R=U_n`$ with vertex weights and $Q$ a point at zero before padding. Then $`H^0=K`$, $W=1$, and $M=m$ suffices. The padded full sum has supplied cost at most $`2^n+4p`$. The required chord count exceeds every polynomial in that budget and in $`D_n`$ along growing lengths. In this example the coefficients in (B) have $`O(m)`$ bits. The right inverse can use the zero and singleton differences and the four-term doubleton differences with bounded integer entries. No coefficient bound is assumed for arbitrary old bodies. The obstruction is to this operation on the supplied body. Removing the addition restores the chord $`(0,1)`$ here. Even the lower tests all have the same correct scalar zero. There is no lower bound on the number of rows of an arbitrary redesign, or on a different way of obtaining those values.

The earlier [endpoint obstruction](../tickets/uw-cones-boundary/endpoints.md) prices the hull of selected locations and the [one-price test](../tickets/uw-cones-boundary/payments.md) retains selected payment vectors. Both use horizontal additions. Here the heights vary and the test retains only two slice support values per price. The proof uses no external extension bound. The guarantee $`V(B)\le 2\mathrm{xc}(H)`$ from a universal chord already follows for the two-layer case from the earlier comparison. For a projected **pair**, its two top faces already supply a virtual formulation of the base. The new obstruction concerns recovering it by sections of the **positive body alone**. To reopen this approach one needs a justified cheap change of body or another use of the two terms that survives common additions. No conclusion follows for the minimum in (1), the minimum for full sums or any class separation.

## Verification

Internal inputs are pinned at `b2cd1a8e0ffab761b91d24dc2e9a45e7e1f7af51`. [Exact replay](section_slopes.py) checks the two small pyramids and a five-level old body, with 143,520 price and chord tests. It checks 756 boundary prices on the two pyramids, including 141 prices with a tied segment, using proportional heights for the sign calculation. [Five Lean lemmas](SectionSlopes.lean) check support subtraction, the interval bound, the outer slope exclusion, midpoint localization and disjointness. They use only standard axioms. Attainment, the polyhedral application, parameter bounds and comparison are hand arguments. Independent review and priority remain open.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/reports
python3 -B "$d/section_slopes.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/SectionSlopes.lean"
)
```
