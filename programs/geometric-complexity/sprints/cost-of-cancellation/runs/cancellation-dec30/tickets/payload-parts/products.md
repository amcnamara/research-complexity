# How many translated product slices can cover the ties?

This is a separate adverse test of the [unrestricted product (5)](splits.md). It allows a different fixed translation and positive rescaling of each input in each trial. A trial can serve prices chosen **after** seeing all the trials. We count trials. We do not count repeated use of an inequality as multiple physical inequalities.

## A single common minimizer can give the wrong values

Take one selector, one left label per half, two right labels, unit weights and $P=6$. Both left receipts are one. Take the global right vector $(2,0)$. An algebraic split has first right vector $(v,1-v)$ and second $(2-v,v-1)$. Legality forces $v=1$. Center the actual local word hulls. Their supports for a half with first right entry $u$ are

```math
 f(u)=\max(0,u-1,-u).
```

Indeed a right subset contributes $`-\sum_{j\in J} R_j`$ plus the positive part of $`|J|-1`$ from choosing the left label. All zero-selector words lose. At $u=1$ there are four tied payloads.

Add a segment of support $`4|v-\lambda/2|`$ on side one, with zero addition on side two. Take actual local sums as positives. The only added expense is two inequalities. On this unit price the unrestricted negative minimum is zero at $v=1/2$. The positive minimum is

```math
 \min_v \left(4|v-1/2|+f(v)+f(2-v)\right)=1/2,                       \qquad (18)
```

also at $v=1/2$, since $f(2-v)\ge 1-v$. The legal minimum is two for both. Even coincidence of the two optimizing splits can give a strict gap. Deleting the segment fixes the test.

## Many trials on the full balanced box

Take any fixed local polytopal positive outers $`T_s^0`$ and additions $`Q_s^0`$ for the full domains. This includes the bounded projections from local optimal factorizations at one extra inequality per side. Assume at least two left labels per half and two right labels. Choose one selector, nonempty proper subsets $`S_s`$ of both halves, and a nonempty proper right subset $J$. Write $`L_s`$ for the two local losses in (2), $L$ for the combined loss. In each half take the same hidden change $d$ transferring one unit in that selector from a right label outside $J$ to one inside. Thus $`L_s(d)=1`$. No actual price is changed by the kernel vector $(d,-d)$.

Given $b\ge1$, put $`N=2^b`$. Append a single common summand on both sides of each local comparison at a cost of $2b+2$ positive inequalities per half. The two new local polytopes on each side are fixed before the trials. For each trial independently translate and positively rescale the two local pairs, then form the positive slice (5) with $G=E$. Ignore empty slices.

**Claim.** At least $N+1$ trials are necessary under either of the following requirements.

* At each global price some trial gives the finite equality $`H_Q=H_T`$ from (4).
* The Minkowski sum of the chosen positive slices is an outer polytope with exact tested supports for the target plus **any new global addition**. It suffices to require containment for the one-selector words. A fixed translate or a positive multiple of the result is harmless.

The count survives retaining the sum as an actual polytope with any new lift. This does not preclude sharing the calculations, changing the local polytopes or replacing the output by another polytope agreeing only on the tested prices. In particular $b=D$ gives an exponential number of required trials from a quadratic local perturbation.

## The summands

Use one weight per side to read $`y_s=(X_{a,j}-\lambda)/\delta`$. The weights may vary independently. For constants $\epsilon,M\gt0$ chosen below use the polygon with support

```math
 \frac{M}{\epsilon}\max_{0\le k\le N}
   \left(s_k(y_s+\epsilon L_s)-\tfrac12s_k^2\lambda\right),
 \qquad s_k=-1/2+k/N .                                               \qquad (19)
```

The lift bound is [Bogomolov, Fiorini, Maksimenko and Pashkovich, v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) ([journal](https://doi.org/10.1007/s00454-015-9682-1)) on the consecutive parabolic grid, with an affine readout. Explicitly start with $(v,v)$ for $0\le v\le1$. At each step replace $(v,w)$ by $(v/2+u,w/4+u)$ with $0\le u\le1-v$. At the endpoints this maps each old parabola point to the two reflected grid points on the new parabola. The endpoint maps are affine and interpolation gives the hull. After $b$ steps shift the grid by $-1/2$ in the first coordinate and adjust the second by the affine correction for the square. This is the [prior folded construction](../planar-limits/retention.md#an-upper-bound-of-the-same-order). Use the product lift and sum output with one fixed presentation per sum.

For every face of $`T_s^0`$ exposed by some price of scale one, consider the span of differences of its points. This span cannot contain the form $\lambda$, since differences evaluate to zero there. Consequently at most one scalar $c$ satisfies $`L_s+c\lambda`$ in that span. Take $`C_0\ge1`$ bounding the absolute values of these finitely many possible scalars on both sides. Choose $`\epsilon C_0\lt1/(8N)`$. Let $`B_0\ge1`$ bound the absolute evaluations of all old points on $d$. Choose $`M\gt2NB_0`$. All choices are made at fixed size. They do not impose bit bounds.

## Where each trial must bend

On the wall $L=0$ take the relatively open region of interior weights and all other nontrivial cuts strict. It exists over **every** interior weight matrix by the connected-shore construction in [the simplex proof](selection.md). For $k=0,\ldots,N$ take open patches there satisfying

```math
 |y_1-s_k|\lt 1/(8N),\qquad |y_2+s_k|\lt 1/(8N).
```

At each such price either requirement in the claim forces at least one trial to expose a nontrivial segment parallel to $L$ at generic points of that patch. For the first requirement use (5) and (2). Scaling up both sides of a trial together first if necessary ensures containment for the original one-selector words. At equality a maximizing translation added to the two tied words gives the segment. For the second requirement the same argument gives a segment in the sum. The exposed face of a sum is the sum of the exposed faces by separate maximization. Some trial thus exposes two distinct vertices. Exclude the finitely many equality hyperplanes of trial vertices that do not contain the wall. At the remaining points every such difference is parallel to $L$, because the scale-one open wall spans the linear hyperplane $L=0$.

Fix a trial with this segment and one unrestricted minimizing price split $`(u_1,u_2)`$ for its positive supports, available by (5). Any presentation of either endpoint by a pair of local points uses only optimizers at this same split. Indeed the sum of the two nonnegative support gaps is zero. Pulling back the difference of the endpoints by $`\pi^\top`$ and using (2) shows that the span of differences of each local optimizing face contains

```math
 L_s+c_s\lambda .                                                     \qquad (20)
```

The only freedom in extending a form from $E$ to the full product is a multiple of the difference of the two scales. This proves (20) even under arbitrary local translations and positive rescalings. In particular $`L_s(u_s)=-c_s`$.

For the enlarged local polytopes the possible $`c_s`$ are still finite by the same face argument, though the bound $`C_0`$ has not yet been justified for them. If the polygon has a tie, $`y_s-\epsilon c_s`$ must equal a midpoint between consecutive grid values. This forbids only finitely many values of $`y_s`$ to avoid such a tie. Exclude those values for (20) on each open patch, which is possible by free weight variation. At the remaining points the polygon optimizer is unique. Thus (20) already holds in the old face span and $`|c_s|\le C_0`$. By the choice of $\epsilon$ the nearest grid values are respectively $`s_k,-s_k`$. The two polygon points read $`M s_k,-M s_k`$ on $d$.

Write $`\alpha_1,\alpha_2`$ for the positive trial scales and $`v_1,v_2`$ for the translations after scaling. Every pair in (5) agrees on $d$. Consequently

```math
 \left|\frac{v_2(d)-v_1(d)}{\alpha_1+\alpha_2}-M s_k\right|
       \le B_0 .                                                      \qquad (21)
```

These intervals are disjoint as $`M/N\gt2B_0`$. One trial can serve at most one of the chosen generic points. This proves the count. The obstruction uses the specified unguarded slices. The separate [ordinary-width result](retention.md) addresses imposing legality and then changing the entire lift while keeping its values on the tests.
