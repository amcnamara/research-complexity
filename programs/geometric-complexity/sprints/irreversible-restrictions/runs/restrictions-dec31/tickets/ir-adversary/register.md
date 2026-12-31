# One graph keeps all original comparisons tied on many nonlinear registers

**ADVERSARY · [signed obligation](../../../../../../OBLIGATIONS.md) · author candidate.** The [sprint](../../../../SPRINT.md) asks how much of a signed graph a short restriction can destroy on one child. Here is a family where every designated restriction misses the rate by an unbounded factor if we use strict gates or even remove the whole extra computation. The [block theorem](readings.md) explains how this is possible. The original gates receive full input rank elsewhere. **Open** for both the unrestricted minimum $G$ and the separate two-lift minimum $V$.

## Scope and cost

Let $`k=\lceil2\log_2(m+1)\rceil`$, $`n=m-k`$, $`D_m=\binom{m+1}2`$ and $`d=D_m-D_n`$, with $m$ sufficiently large. Partition the $n$ retained labels into $t$ nonempty groups, $`1\le t\le n`$, writing $`g(i)`$ for the group of label $i$. Let $`U=\sum_{j=0}^{k-1}2^j z_j`$ use the remaining labels. For every binary vector $`b\in\{0,1\}^t`$ set $`a_i=1+2b_{g(i)}`$. Use the price $`q_b`$ on singles and pairs obtained by expanding

```math
 -\left(U-\sum_i a_i x_i\right)^2 . \qquad (9)
```

As usual squares of bits reduce to singles. Each retained word has a unique zero-penalty completion since $`3n\lt 2^k`$. The low register bit is parity of all $n$ retained labels for **every** member. The completions are distinct across choices of $b$, already on one-hot retained words. The projection $P$ to all retained coordinates maps the exposed face onto $`C_n`$.

Given **any** exact homogeneous parent on $m$ labels with $M$ physical binary maxima and all allowed signs, sharing and skips, construct one equivalent homogeneous graph with $`M+R`$ gates, where

```math
 R=d+5t+\binom t2+2. \qquad (10)
```

The same graph works on **all** real price vectors. At every $`s q_b`$ with $`s\gt0`$ the input to the original graph is zero. Thus all $M$ old maxima tie on all these rays, regardless of their prior activation patterns. At these prices the whole input transformation can be dropped when forming the exact derivative on projected child prices. The remaining graph costs $M$, without additions. A further redesign or simplification remains entirely possible.

## Guard and exact subtraction

Write $J$ for the $d$ coordinates involving any register bit, including pure register coordinates. Let $w$ be any price. Form $`s=[-w_{z_0}]_+`$. Choose one fixed representative $`i_g`$ per group and put

```math
 r_g=(w_{i_g,z_0}-2s)/4 .
```

On $J$ the scaled price $`s q_b`$ is **affine in the scaled bits** for fixed $s$. Define $`Q_J(s,r)`$ by replacing $`s b_g`$ by $`r_g`$ there. The register singles and register pairs are $`-2^{2j}s`$ and $`-2^{j+l+1}s`$ for $`j\lt l`$. The mixed entries are $`2^{j+1}(s+2r_{g(i)})`$. Compute

```math
 \begin{aligned}
 E &= \lVert w_J-Q_J(s,r)\rVert_1
   +4n(2^k-1)\sum_g\min\{|r_g|,|r_g-s|\},\\[0pt]
 \lambda&=[s-E]_+,\qquad c_g=\min\{\lambda,[2r_g-s]_+\}.
 \end{aligned} \qquad (11)
```

For the proof alone, choose $`b_g`$ by rounding $`r_g`$ to the nearer of $`0,s`$, with ties going to zero. The mixed coefficients and the triangle inequality give

```math
 \lVert w_J-s(q_b)_J\rVert_1\le E .
```

Indeed changing one scaled bit affects at most $n$ retained rows, each with total absolute coefficient $`4(2^k-1)`$. Also $`c_g=\lambda b_g`$. If $`E\ge s`$ both sides vanish. Otherwise twice the rounding error is at most $E$, so a zero bit has $`2r_g-s\le0`$ and a one bit has $`2r_g-s\ge s-E`$. No discontinuous rounding is performed by the graph.

Compute $`c_{gh}=\min(c_g,c_h)`$ for $`g\lt h`$, and use $`c_{gg}=c_g`$, with symmetric indexing. These are $`\lambda b_g b_h`$. Subtract $`\lambda q_b`$ from $w$ to produce $`T(w)`$. The signed linear maps use $`Q_J(\lambda,c)`$ on the discarded coordinates. For a retained single in group $g$ the subtracted entry is $`-(\lambda+8c_g)`$. For a retained pair in groups $`g,h`$ it is $`-2(\lambda+2c_g+2c_h+4c_{gh})`$, including when the groups agree. This accounts for the dense retained interactions exactly.

Each absolute value or minimum costs one maximum with free signs. Pay one for $s$, $d$ for the norm, three per group for the two absolute values and minimum, one for $`\lambda`$, two per group for $`c_g`$ and one per distinct group pair. This gives (10). All coefficients are fixed before seeing $w$. No knowledge of the exposing price or maximizing word is supplied to the graph.

### Why it works away from the centers

If $`\lambda=0`$ the old input is unchanged. Otherwise fix **any** retained word $x$. Write the original score as a residual plus $s$ times (9). At $`T(w)`$ it is the same residual plus $E$ times (9). The residual advantage of any register word over the zero-penalty completion is at most $E$ since the retained entries cancel and the other readings differ by at most one. Every different completion pays a penalty of at least one before scaling. Thus the zero-penalty completion attains both conditional maxima, with the same value. When $`E=0`$ this permits extra ties after subtraction. Taking the maximum over $x$ proves $`h_m(T(w))=h_m(w)`$ everywhere.

For every retained price $u$ we have exactly

```math
 T(s q_b+P^\top u)=P^\top u,\qquad
 h_m(s q_b+P^\top u)=h_m(P^\top u)=h_n(u) . \qquad (12)
```

Indeed the entries on $J$ give $`r_g=s b_g`$ and $`E=0`$. This handles every direction and every tie in the child with **one** graph. It proves the asserted derivative construction by replacing $u$ by a positive multiple and scaling back. On the open half-space $`w_{z_0}\gt0`$ the input transformation is the identity. This is the rank restoration allowed by [the block theorem](readings.md#what-this-deletes-and-where-it-fails), even though $`T(s q_b)=0`$ at the centers.

## How many gates must the whole family touch?

The linear span $S$ of the $`q_b`$ has dimension

```math
 s_t=1+t+\binom t2 .
```

Indeed all entries are multilinear polynomials of degree at most two on the group cube. The $`z_0`$ single gives the constant. One mixed entry per representative then gives each bit. One retained pair between each two groups supplies each pair product after removing the lower terms. Evaluation at zero, singletons and pairs proves independence.

In any homogeneous graph on all prices let $I$ be the **union** of the physical comparisons strict somewhere among these centers. Then $`2|I|\ge s_t`$. To see this use raw gap rows $B$ and strictly lower triangular $A$ with $`g=Bw+A[g]_+`$. The matrix $B$ is injective because the answer is linear on its kernel and the target is full dimensional. At the centers, $`Bq_b=g(q_b)-A[g(q_b)]_+`$ lies in the span of the coordinate vectors indexed by $I$ and the corresponding columns of $A$. This argument makes no common-resolution assumption. The union bound gives no permission to subtract $`|I|`$ at any single price.

A sharper bound applies to the particular repair form. Let a homogeneous preprocessing graph using $`R'`$ maxima feed a continuous scalar core as $`T(w)=Bw+Cz(w)`$ with $z$ its list of $`R'`$ positive parts. Suppose $`T(q_b)=0`$ for every $b$ and the scalar core computes the parent from this input alone. Then $`R'\ge s_t`$ for all sufficiently large $m$ whenever $`R'=o(D_m)`$. Indeed $`B(S)\subseteq\mathrm{im}(C)`$ by linearity, so on every open preprocessing cell its linear part maps $S$ into $`\mathrm{im}(C)`$. The [scalar result](levels.md#one-scalar-on-that-level-forces-full-input-rank) forces an injective linear part on some such cell. The spin change there costs at most one extra raw row and transports $S$ invertibly. This gives $`s_t\le\mathrm{rank}(C)\le R'`$. For $`t=n`$ even the union argument already precludes one subquadratic fixed set of outside gates containing every strict comparison. It leaves the largest *individual* strict count open.

## Rate and adverse quantifiers

Take $`t=\lfloor\sqrt{mk}\rfloor`$ for all sufficiently large $m$. The family has $`2^t`$ distinct nonlinear completions on the same retained coordinates. The union of strict comparisons has size $`\Theta(mk)`$ by the span estimate and (10). The order of cost for the extra graph is therefore sharp for this erasure property. Take the original graph to have size $`M=G(m)`$. The [counting review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` gives $`M=\Omega(m^2\log m)`$. The supplied graph has size $`(1+o(1))G(m)`$. At **every** designated price even dropping the entire extra graph, with no repair, gives only

```math
 \frac{\Delta}{M+R}=\frac{R}{M+R}
       =O\left(\frac{k}{m\log m}\right)=o(k/m). \qquad (13)
```

This misses (2) in the [brief](../../../../SPRINT.md#the-test-at-a-hard-length) for every fixed power $`A\ge4`$, for cubic, for near cubic and for the displayed first diverging gain. Each benchmark $f$ has $`f(m)/m`$ eventually increasing, so the required fraction is at least $`k/m`$. It also misses any fixed positive fraction. The comparison uses a single derivative and pays for the whole transformation in the initial size.

This refutes the assertion that **on every supplied graph of asymptotically minimum size**, the strict count at some member of this family, or just removing all extra computation in (12), must suffice. There are three genuine limits.

1. The initial graph has $R$ extra gates. A global minimizer could reject every one. Stripping this particular transformation **before** testing prices recovers the original graph everywhere.
2. We used the specified rays. Other members of their normal cones, other partitions, independent weights on all labels and other allowed faces can give different counts. In particular the span calculation for $`t=n`$ identifies what breaks when the family grows.
3. The $M$ surviving gates need not be indispensable on $`P^\top u`$. A cheaper simultaneous substitution or a redesigned child could meet (2). No bound against the best redesign is proved. There is no inference about the unrestricted lift pair.

The [strict-source control](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) and [pruning example](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/pruned.md) at `a0d3f5667e1b1a1412a0c2d9ce2bded343afdce0` change influence and slot-fixing tests by adding gates throughout a supplied graph. Here every single coordinate of the register centers is nonzero, the added cost is subquadratic for the stated choice and all old comparisons actually tie. This example still admits wholesale stripping. The [outer control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/controls.md) at `aff852ab43671805d238ff7da1cef0db7e3c8d3a` agrees near specified contacts. Equation (11) instead has to preserve the exact value everywhere. The [Boolean comparison and source coverage](levels.md#which-stability-mechanism-fails) distinguish the classical forcing argument from this price calculation. The square penalty is from the sprint. Dominating smaller errors by a penalty is elementary. I also searched the index for conditional penalties, registers, clipping and gates. Priority of the combination is open.

## Verification

[Erase.lean](Erase.lean) checks decoding a scaled bit from the rounding error bound, multiplying two such bits by a minimum, and preserving one conditional maximum under an integer gap of at least one and the residual inequality. Trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The construction of the error budget, span, costs and asymptotics are hand proofs.

[register.py](register.py) uses $`(m,k,t)=(9,7,2),(11,8,2),(11,8,3)`$. It checks every completion on each of 240 price inputs, including arbitrary retained perturbations, extrapolated readings, boundary equality, random integers and both branches of (11). The graph costs are 55, 73 and 80. The ranks are 4, 4 and 7. There is no independent verdict.

**Replay correction.** The third fixture caught an error in the original modular rank checker. It read the input row after elimination had already replaced it. Use [levels.py](levels.py) at `02b10061abed93548054d97c94b957e85a82f0a7` or this delivery. The corrected script reads the current row and tests a dependent triple. I reran the earlier level and switch fixtures and checked their full column ranks also by positive integer Gram determinants with fraction-free elimination. Their reported ranks are unchanged. The hand arguments are independent of these tests.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-adversary
for f in levels switches register; do python3 -B "$d/$f.py" || exit 1; done
for f in CommonLevel Switches Erase; do
  (
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"
  ) || exit 1
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```
