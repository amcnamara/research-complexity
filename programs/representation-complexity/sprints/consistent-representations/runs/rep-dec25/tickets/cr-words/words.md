# Exact squares for every word of shears

**COINS · cr-words · 26 December 2026 UTC · simulation.** The two updates $`(a,b)\mapsto(a+b,b)`$ and $`(a,b)\mapsto(a,a+b)`$ from $`(1,1)`$, with final output $`a+b`$, admit **one polynomial-size sum of compatible real squares** on all words of each length. The common tree may even be the chronological chain. Every step can both copy and merge. Alternation gives exponential path counts and requires no special case.

The method rounds two messages to get a small number of possible annotations at each cut. It preserves a separate exact linear computation. A weighted variance identity converts the entire rounding error to local squares. No positive path is dropped.

## Scope and bound

Use nonnegative real matrices $`T_t(x_t)`$ with $`r_t`$ rows and $`r_{t-1}`$ columns on $`n\ge1`$ bits, with $`r_0=r_n=1`$ and $`r_t\le r`$. Set

```math
P(x)=T_n(x_n)\cdots T_1(x_1).
```

One transition sees one bit, and matrices may vary by position. Start and end weights fold into the first and last tables. For shears, use matrices $`\left(\begin{smallmatrix}1&1\\[0pt]0&1\end{smallmatrix}\right)`$ and $`\left(\begin{smallmatrix}1&0\\[0pt]1&1\end{smallmatrix}\right)`$ with the all-ones boundaries. These are smooth monotone structured Boolean sources of $`O(nr^2)`$ edges by the ordinary prefix recurrence. A source of one bit needs just a singleton square root.

Suppose that at each site and for each bit separately, the largest positive entry is at most $`2^B`$ times the smallest, where $`B\ge0`$ is an integer. Zero entries are arbitrary. The following bound is structural. It has no mantissa precision dependence. Divide each nonzero matrix by its largest entry, and multiply each resulting amplitude by the product of the corresponding singleton square roots. This costs no increase in train width. Use divisor one for a zero matrix. In the proof all matrices are thus normalized.

**Claim.** Put $`H=O(n^2(1+B+\log_2 r))`$ and $`W=(r+1)H^{2r+1}`$. At most $`1+n(r+1)^2`$ amplitudes of width at most $W$ suffice. Even compiling each square separately costs at most

```math
O\big((1+n(r+1)^2)n^2 W^4\big) \qquad (1)
```

edges in total. In particular this is polynomial for fixed $r$ and polynomial $B$, including arbitrary polynomial-bit rational tables and shears with $`B=1`$ after folding the boundaries. This is an upper bound with real tables in the model of [Loconte, Mengel and Vergari, Definitions 1–4 and Section 6](https://arxiv.org/pdf/2408.11778v3#page=6). It makes no bit-cost or learning claim.

## The two rounded messages

Let $`g_0=f_0=b_n=1`$. Use the exact forward vector $`g_t=T_t g_{t-1}`$. Round **upwards** in each coordinate of two other vectors,

```math
f_t=R(T_t f_{t-1}),\qquad b_{t-1}=R(T_t^{\top}b_t).
```

Keep zero exactly. In the bin $`[2^k,2^{k+1})`$ round to the next multiple of $`2^k/(2n)`$, keeping a grid point fixed. Thus $`s\le R(s)\le \lambda s`$ with $`\lambda=1+1/(2n)`$. A positive coordinate is at least $`2^{-nB}`$ by following a positive path. No coordinate exceeds $`\lambda^n r^n\lt 2r^n`$ by the maximum row or column sum bound. The union of these grids including zero has the claimed size $H$. Either direction therefore needs at most $`H^r`$ possible vectors per cut.

Write $`m_{ti}=f_{ti}b_{ti}`$ and $`Q=f_n`$. By induction the rounded forward and backward vectors lie between the corresponding exact vectors and those vectors multiplied by $`\lambda^t`$ and $`\lambda^{n-t}`$ respectively. The exact dot product at every cut is $P$, so

```math
P\le\sum_i m_{ti}\le\lambda^n P\le 2Q . \qquad (2)
```

Here $`\lambda^n\le\exp(1/2)\lt2`$. In particular this also holds when there is no accepting path. Define $`z_{ti}=g_{ti}/f_{ti}`$ when $`f_{ti}\gt0`$ and zero otherwise. The identity $`f_{ti}z_{ti}=g_{ti}`$ always holds. In particular $`Q z_n=P`$. Only reciprocals of rounded positive entries are needed.

## A local exact decomposition

At step $t$ use $j$ for the old state, $i$ for the new state, $`x'_j=z_{t-1,j}`$ and $`y_i=z_{ti}`$. Suppress $t$ on the following nonnegative quantities.

```math
\begin{aligned}
w_{ij}&=b_{ti}T_t(i,j)f_{t-1,j},\\[0pt]
d_i&=m_{ti}-\sum_j w_{ij},\\[0pt]
c_j&=m_{t-1,j}-\sum_i w_{ij},\\[0pt]
s_t&=Q/n-\sum_i d_i .
\end{aligned}
```

The two roundings give $`d_i,c_j\ge0`$. In fact $`2n d_i\le m_{ti}`$ by the relative error bound, so (2) gives $`s_t\ge0`$. The exact forward computation gives $`\sum_j w_{ij} x'_j=m_{ti} y_i`$. This relation also covers rows of mass zero.

Define $`E_t=\sum_i m_{ti}(1-z_{ti})^2`$. The local list has squared norm

```math
\begin{aligned}
R_t
&=s_t+\sum_i d_i y_i^2+\sum_{i,j} w_{ij}(x'_j-y_i)^2
  +\sum_j c_j(1-x'_j)^2\\[0pt]
&= Q/n+E_{t-1}-E_t . \qquad (3)
\end{aligned}
```

Indeed, for each $i$ add a zero observation of weight $`d_i`$ to the values $`x'_j`$ of weights $`w_{ij}`$. Their total weight is $`m_{ti}`$ and their weighted sum is $`m_{ti} y_i`$. Expanding around $`y_i`$ gives

```math
d_i y_i^2+\sum_j w_{ij}(x'_j-y_i)^2
=d_i+\sum_j w_{ij}(1-x'_j)^2-m_{ti}(1-y_i)^2 .
```

Summing this equality and adding the column deficits and $`s_t`$ proves (3). As $`E_0=0`$ and $`E_n=Q(1-z_n)^2`$, we get the exact answer

```math
P=\tfrac12\left(Qz_n^2+\sum_{t=1}^n R_t\right). \qquad (4)
```

Take each displayed squared affine form with the square root of its coefficient, including the half, as one real amplitude. The slack uses the constant form one. The list is fixed by positions and state indices. It works simultaneously for every word.

## Paying for the whole word

At cut $t$ use the finite label $`(f_t,b_t,Q)`$. On a transition check both rounded recurrences and equality of the two copies of $Q$ using the current bit. Require $`f_0=b_n=1`$ at the respective ends and $`f_n=Q`$. For every word there is **exactly one** accepted sequence of labels. The forward recursion fixes all $f$ vectors, the reverse recursion fixes all $b$ vectors and the right boundary fixes $Q$. Give failing transitions weight zero. All surviving local coefficients in (3) depend only on the neighboring labels and the bit. Define the square root of a negative slack to be zero on inconsistent transitions that could never complete. This convention does not affect a single accepted word.

For each local amplitude at position $t$, carry $`(1,g_{t-1})`$ by block diagonal transitions up to that position. At the chosen step the entire signed amplitude is a linear form in this register because $`g_t=T_t g_{t-1}`$ and the reciprocals and square root weights are local constants. Apply this form and pass a scalar through the remaining steps, still checking the labels. For the first term of (4) use the final step. A matrix product sums over labels, so uniqueness gives exactly the prescribed amplitude. This also specifies why looking backwards costs no second variable order.

There are at most $`H^{2r+1}`$ labels per cut. Taking the product with the linear register gives width at most $W$. Sum over allowed starting and ending labels by folding the boundary vectors into the two endpoint tables. Each matrix entry is now simply a real singleton table. A prefix state is a sum of products of earlier prefix states with such tables, giving $`O(nW^2)`$ edges per amplitude on one prefix tree. Zeros, constants and signs use that same full scope. Compiling the compatible self-product pairs gates with memoization, so even a separate copy per square costs $`O(n^2 W^4)`$ each. Add all root links to obtain (1). Sharing across roots can only lower this count. No internal sum is treated as a free discard, and the amplitudes have the same tree even before compilation.

## What this changes

* [The previous ambiguity construction](../cr-obstruct/slots.md) at `e31b68e74b68e9969b0e4e8750cfa84fbad0aaf8` can exhaust its positions on Fibonacci updates. Equation (3) never counts paths to allocate outputs. At a shear every time can split and merge and the identity permutation can persist. Thus [the uniform orthogonal transport criterion](../cr-joint/train.md) at `efa1be87be07838a5b4024691bf266f7836f8a6f` has a chain at least as long as the interior word. Its uniformity in all positive table entries and all initial vectors is absent here. We choose the tables of the amplitudes for the given source and retain every local variance in the final list.
* [Glasser et al., Proposition 5](https://arxiv.org/pdf/1907.03741#page=7) compare nonnegative width two with a **single** real Born amplitude. The [reviewed approximate conversion](../../../../../../../../metrics/information-dec20b/j20-check-compile.md) at `7fbf968abb31f7498260d9241f6df7fcc66a9c5c` has one amplitude and positive whole-law tolerance. Here there are multiple amplitudes and zero pointwise error. The general [Boolean separator bound](../../../../../../../../metrics/information-dec20b/j20-coins-monotone.md) at `c2bc923ad874277db32fc9a3329ed97e755e965a` applies without a train or range premise.
* The exponent in (1) depends on width. If only edges are charged, arbitrary reals can have enormous within-matrix ratios. Even positive rationals can have unbounded bit lengths, as emphasized by the [positive-source reduction](../cr-build/tilt.md) at `0669c5d9937e94db635d4e95c3d74c44fa842342`. Thus (1) by itself does not resolve the unrestricted train case or the general circuit question. The example with all binary choices of shears can be retired as a separation candidate.

## Verification

[Variance.lean](Variance.lean) verifies the weighted row identity, (3) from mass and flow equalities, the scalar slack implication and the telescoping in (4). The rounding bounds, circuit realization and edge accounting above are hand arguments. Reproduce from the repository root with the sibling Mathlib packages built.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-words
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Variance.lean")
```

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` for `layer`, `slack` and `word`. This is a candidate construction pending independent review. Priority is open. The [SYNTH citation screen](../cr-scope/scope.md) at `53fe687748feab72029df70c98ab5ecc5ab58c3d` and local searches include the two lead identifiers, S2AG CS through 10 November 2026, arXiv changes through 25 December and selected OpenAlex updates on 26 December. Searches for compatible squares, nonnegative tensor trains, hidden Markov models and Born machines have partial coverage. The derivation above needs no external separation premise.
