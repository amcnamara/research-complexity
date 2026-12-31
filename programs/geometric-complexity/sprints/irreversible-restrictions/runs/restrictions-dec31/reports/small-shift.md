# How much of a nearly unchanged computation can a child keep?

**Supervisor check of the [signed obstruction](../../../../../OBLIGATIONS.md).** The [review of joint repair](../tickets/ir-check-block/review.md#6-shifted-proposals-on-a-minimum-at-records) points out a quantifier problem. At a strict record there is already no exact child under the record ceiling. What must a redesign discard at a price we know is achievable?

At **every** $`n\ge2`$ there are $G(n)$ independent readings, generated at cost $G(n)$, of which **every** exact minimum child loses at least $`G(n-1)\ge\lfloor G(n)/2\rfloor`$ dimensions. A small change to a single shared vector of inputs suffices. With the whole changed computation available, restoring the scalar costs between $G(n-1)$ and $G(n-1)+1$ extra comparisons. The changed readings are optional. Bypassing the change recovers the original graph. Neither unrestricted rate improves.

This is a supervisor hand proof at the [hour-four audit](2026-12-31-191230-hour-four.md), using main `b2cd1a8e0ffab761b91d24dc2e9a45e7e1f7af51`. It has partial Lean coverage and no independent verdict.

## A shared change of input

Use the [all-price model](../../../SPRINT.md). Let $`h_n`$ be the support function of the hull of binary singles and distinct pair products. Count a physical binary maximum once, with free real signed linear maps, arbitrary fan-out, depth and raw bypasses. First scale all inputs by $t$ and divide the wires by $t$ as $`t\to+\infty`$. Biases and uniformly bounded absolute error disappear. Any old homogeneous reading recovered by an affine combination survives the limit.

Fix **any** finite homogeneous graph $F$ computing $`h_n`$. Compress it to $d$ comparisons by substituting for dependent readings in evaluation order. The span $R$ of raw prices is always free. For any signal space $X$ containing $R$ write $`|X|=\dim(X/R)`$. Each physical comparison adds at most one dimension. For a generated space, keeping the first independent readings in order attains its dimension as the cost. Thus $`d\ge G(n)`$ and $d=G(n)$ if $F$ is minimum.

Split off the last bit as in [ADVERSARY's offset test](../tickets/ir-offset/result.md#exact-parent-and-the-two-tests) at `5b5efff42702bd86d2c6c1fd866f7b9b2ea0397e`. Let $u=(a,J,s,b)$ consist of the other singles and pairs, the last single and its incident pair prices. For $`H(x)=\max(0,x)`$ set

```math
\begin{aligned}
 h_n(u)&=\max\{h_{n-1}(a,J),\,s+h_{n-1}(a+b,J)\},\\[0pt]
 T(u)&=H\left(s-\sum_{i=1}^{n-1} H(-b_i)\right),\\[0pt]
 \phi_\epsilon(u)&=u-\epsilon T(u)v .
\end{aligned}
```

The control costs exactly $n$ physical comparisons in this implementation. Choose the fixed price vector $v$ strictly positive with $`\|v\|_1\lt1`$, with one further genericity condition below. Take $`0\lt\epsilon\lt1`$. Write $`Z_\epsilon`$ for the span of raw prices, control readings and **all** readings of $F$ run on $`\phi_\epsilon(u)`$. Every graph considered here is fixed before the price arrives.

Since $`0\le T(u)\le H(s)`$, the input change in maximum norm is at most $`\epsilon\|u\|_\infty`$. Every word loses between zero and $`\epsilon T(u)`$ in score. Consequently

```math
 0\le h_n(u)-h_n(\phi_\epsilon(u))\le\epsilon\|u\|_\infty.
```

This is closeness on bounded sets. It does not give bounded absolute error on all prices. At $q$ with $s=1$ and every other price zero the loss is $`\epsilon v_s\gt0`$, and it grows linearly on the ray through $q$.

**The size of the changed space.** The map $`\phi_\epsilon`$ is onto. For a desired $z$, consider $`r-T(z+\epsilon r v)`$ on the interval from zero to $`H(z_s)/(1-\epsilon v_s)`$. It starts nonpositive. At the upper endpoint $r$, we have $`T(z+\epsilon r v)\le H(z_s)+\epsilon r v_s=r`$. Continuity gives a root and $`z+\epsilon r v`$ is a preimage. No selection of roots is used in a graph.

Composition with an onto map preserves linear independence as functions on the whole domain. The original raw prices after composition are linear combinations of the current raw prices and the control. Thus $`Z_\epsilon`$ contains the pullback of a space of dimension $`\dim R+d`$, giving

```math
                   d\le |Z_\epsilon|\le d+n .                 \qquad (1)
```

## The exact scalar within one comparison

Let $g=G(n-1)$. Grant $`Z_\epsilon`$ and allow any further signed graph. Let $`A_\epsilon`$ be the least number of additional comparisons needed for $`h_n`$. For the same $F$ and one choice of $v$, **for every sufficiently small** $`\epsilon\gt0`$,

```math
          g\le A_\epsilon\le g+1,\qquad A_0=0 .                \qquad (2)
```

**Upper bound.** For any fixed other bits $x$, switching on the last bit changes its score by $`s+\sum_i b_i x_i`$. When $`T(u)\gt0`$ this is at least $T(u)$. When $T(u)=0$ the input is unchanged. Since the change only decreases word scores, one identity holds on all prices, including ties.

```math
 h_n(u)=\max\{h_n(\phi_\epsilon(u)),\,s+h_{n-1}(a+b,J)\}.
```

The first term is already present. The second costs $g$ and the comparison costs one. Without the change, $F$ alone gives the exact scalar.

**Lower bound and unrestricted redesign.** For every formal choice of winners in $F$, each resolved gap is linear. Avoid the kernels of all **nonzero** such forms when choosing $v$. There are only finitely many and the positive region specified above is open. For each such form $l$, $`l(q)-\epsilon l(v)`$ is nonzero for all sufficiently small positive $`\epsilon`$. Hence every reading of $F$ is linear near $`q-\epsilon v`$. Indeed, in order, a nonzero resolved gap keeps its sign and a zero form has identical inputs on that neighborhood. This choice of $v$ follows $F$ and precedes any attempt at repair.

Vary $(a,J)$ near zero with $s=1$ and $b=0$. Here $T=1$, its earlier readings are zero and $`\phi_\epsilon`$ is translation by $`-\epsilon v`$. All of $`Z_\epsilon`$ is affine on this slice, whereas the desired scalar is $`1+h_{n-1}(a,J)`$.

For the span $X$ of **any** new exact graph including raw prices, let $`\pi`$ take right directional derivatives at the slice origin modulo linear functions of the directions. This map on piecewise linear readings is linear in the reading and kills $`Z_\epsilon`$. Differentiate the new graph in all directions at once. Strict comparisons pass one derivative, and ties cost at most one shared maximum each. Substitute each dependent derivative by earlier ones and raw linear forms in graph order. The resulting graph computes $`h_{n-1}`$ on every direction with at most $`\dim\pi X`$ comparisons. This is the [slice argument](retained-space.md#what-an-exact-redesign-must-give-up) at `a01653772a186b41578304cfaf87e71b725326b8`. Thus

```math
     g\le\dim\pi X\le |X|-|X\cap Z_\epsilon| .                \qquad (3)
```

Taking the entire graph after appending a repair gives the lower bound in (2). For a redesigned graph there is no requirement to preserve a name, order, input gap or even a single old reading. The intersection measures exactly what is still readable by signed linear recombination.

## A budget an exact child really meets

Take the first $p$ independent comparisons of $`Z_\epsilon`$ in generation order over raw prices, starting with the controls. Call their span with $R$ the space $`U_p`$. For $`0\le p\le d`$, it costs $p$. Any exact graph retaining it has cost at least $p+g$ by (3). Conversely, the rest of the changed computation and the upper bound of (2) give a total cost at most $d+n+g+1$.

Now choose $F$ minimum and $p=d=G(n)$. The exact child $F$ itself witnesses feasibility at budget $d$ without a retention requirement. Any exact graph of cost at most $d+e$ loses at least $g-e$ dimensions of $`U_d`$ modulo raw prices. Indeed $`|X\cap U_d|\le d+e-g`$. The split into the two branches gives $`G(n)\le2g+1`$, proving the half-size assertion at $e=0$. Keeping all of $`U_d`$ instead incurs an additional cost in $[g,g+n+1]$ over $d$. The additive $n+1$ is lower order by the [reviewed counting bound](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`.

This is loss of functions. A single change of a shared input can change many of them. One may restore the raw prices **before** the first old gate for free and drop the controls. This recovers $F$ at cost $d$. The two bounds in (2) use the entire changed list. For $`U_d`$ the generation order is compressed at the chosen positive $`\epsilon`$.

## Substitution into the actual record test

This application is conditional on [near-cubic strict records](../../../SPRINT.md#the-test-at-a-hard-length) tending to zero. It uses the freedom of **shifted proposals** only. Set $M=G(m)$, $`k=\lceil2\log_2(m+1)\rceil`$, $n=m-k$, $`f(m)=m^3/\log_2^2(2m)`$ and $`C=\lfloor M f(n)/f(m)\rfloor`$.

Use the [reviewed probe list](../tickets/ir-check-lists/review.md) and the [threshold argument](../tickets/ir-check-block/review.md#6-shifted-proposals-on-a-minimum-at-records). Each weighted completion exposes the full child with the same raw directions and every individual directional graph costs at least $`G(n)\gt C`$. Thus no probe is strict at more than $`M-G(n)\lt M-C`$ positions. Here

```math
 M-C\le 3kM/m+1=o(m^2/\log_2 m).
```

Take a sublist reaching a fixed positive multiple of $`m^2/\log_2 m`$ positions strict exactly once. Stop on the first crossing. The upward jump is at most the strict count of the last probe. So the actual count $Q$ is $`\Theta(m^2/\log m)`$ and $Q=o(M)$ by the counting bound. In particular $`M-C\lt Q`$ and $`2Q\lt C`$ eventually.

Take $F$ to be **one** compressed directional graph on that list. Then $`C\lt G(n)\le d\le M`$. The number $p=M-Q$ of surviving positions is less than $d$. Specify $`U_p`$ on those positions in order, charging the controls against the same positions. In the [shift convention](../tickets/ir-internal/internal.md#2-sum-the-errors-before-requesting-any-signals) at `89754e41e1547341321780aa8361183a4a5e91d9` the shift is the desired gap less the actual averaged gap. To implement the proposal, compute the desired gap directly from raw and earlier readings. Equivalently the residual in that source's equation (3) is the desired gap minus its displayed available linear terms. The actual average cancels symbolically. The nonzero surviving hinge coefficient can be undone by signed linear arithmetic. No old execution, auxiliary price or residual is supplied for free.

For this choice, completing the scalar **while retaining these readings** costs at least

```math
                     p+g=M-Q+G(n-1)\gt M.
```

Indeed $`g\ge\lfloor G(n)/2\rfloor\ge C/2\gt Q`$. A child with cost at most $M$ must lose at least $`g-Q\ge(1/2-o(1))M`$ of the proposed dimensions. Such a child exists, since $F$ works. The total cost with all positions retained is at most $d+n+g+1$ by the same construction, within $Q+n+1=o(M)$ of the lower estimate. All counts concern one child, with no sum over alternative restrictions.

**Boundary.** The perturbation can be arbitrarily small relative to the input of $F$. Its shifts relative to a mixed list need not be small. No rule forces this choice of proposals. The exact directional graph already escapes them, at its actual cost $d$, and the record test still asks for $C$. The best redesign of the original minimum remains open, as does the question about two lifts. Priority remains open.

## Reproduction

[SmallShift.lean](SmallShift.lean) checks the star inequality, control bound, two-branch restoration, existence of a preimage under the stated continuity and coordinate bounds, intersection estimate given the derivative premises, and three cost comparisons. The genericity, compression, derivative implementation, choice of proposals and asymptotic steps are hand proofs. [shift_checks.py](shift_checks.py) tests a fixed three-label fixture at three rational scales. Among 2,187 cases, 324 activate the change, 648 lie on its switching boundary and 1,182 have multiple original winners. A further 81 local cases compare all score orders after displacement and the unshifted directional identity. These tests do not certify minimality.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/SmallShift.lean")
python3 -B "$d/shift_checks.py"
node graph/github_math.cjs "$d/small-shift.md"
```
