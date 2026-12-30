# A near-cubic obstruction with an explicit translation cost

**Author theorem.** This is a numerical lower bound in the [all-column model (2)](variation.md), using one split, whole endpoints, and weights in $[1-\delta,1+\delta]$ for any $0\lt\delta\lt1$. Use only the $`2^{pq}`$ matrices

```math
 X_{aj}=1+\delta\sigma_{aj},\qquad \sigma_{aj}\in\{-1,1\},
```

and at each selector $i$ independently choose a subset $A_i$ of left labels to precede all right labels, paying the later endpoint as in (3). Use a fixed penalty above the largest total. Let $r$ be common factor width. In particular $r$ can be the inequality count of any lift containing the actual sum with exact tested supports. Write

```math
 K=\ln(4096rp/\delta).
```

For each tuple $A$ choose one translation $z_A$ maximizing the added support on a set $E_A$ of at least $`2^{0.99pq}`$ sign matrices at that tuple. Suppose this is possible. This does **not** require a common maximizing vertex across different tuples. It holds, for example, when $Q$ has at most $`2^{0.01pq}`$ vertices, by assigning each sign matrix to one winner. A lift of the addition with at most $0.01pq$ inequalities is sufficient for that example by counting preimage faces. No negative lift is charged in the conclusion.

Use column $c(i,S,j,z)$ with only selector $i$ active, left subset $S$, all right labels **except** $j$, translation $z$. Let $g_\ell$ be the column function of factor $\ell$. At translation $z$ record a binary array

```math
 B_{\ell,z}(i,S)={\bf1}\{\exists j:\ g_\ell(c(i,S,j,z))\gt0\}.
```

Let $M_\ell$ count the distinct such arrays as $z$ ranges over the chosen translations. This counts support changes alone. Then

```math
 \boxed{\displaystyle
 \sum_{\ell=1}^r(1+\ln M_\ell)
      \ \ge\ c\,\frac{\delta^2tpq}{K^3}}                            \qquad (20)
```

for an absolute $c\gt0$. No factor is charged more than once in $r$. This yields the following bounds.

* If one translation works throughout, $r=\Omega(n^3/\log^3 n)$ for fixed contrast and balanced sizes. This includes **no addition**. It also suffices to have one common optimizer on a large sign set for each tuple, possibly with different sign sets, provided the very same optimizer is used.
* If there are polynomially many possible translations, or just polynomially many arrays per factor with the stated cell sizes, the bound is $\Omega(n^3/\log^4 n)$ under the same size and contrast assumptions.
* For arbitrary redesign at $r=O(D\log D)$, fixed contrast and balanced sizes, either some tuple admits no such large cell and therefore requires more than $`2^{0.01pq}`$ winning points to cover the sign cube, or **every** such choice of large cells and winning translations has average $\ln M_\ell=\Omega(n/\log^4 n)$. A point may be selected at ties.

The polynomial-width consequences may assume $r\le n^3$ since otherwise the stated lower bounds already hold. The exponent loss in (20) comes from a real nonnegative representation with simultaneous queries. The coefficients have no bit restriction. The proof first treats a fixed tuple, then shows how much of the expense can be shared between selectors.

## Positive representations on one large cell

Fix $A$, abbreviate $E=E_A$, $z=z_A$, and take the uniform probability space on $E$. Use just the row factors at $A$ on that space. Discard zero rows of the factor dictionary, meaning individual coordinates identically zero on $E$. Normalize each remaining scalar function $f_\ell$ to have maximum one on $E$, rescaling its column function inversely. Call such coordinates active for $A$. The rescaling is only used in this calculation and leaves all support arrays unchanged.

For **every** selector $i$ with $A_i=\varnothing$, every subset $S$ and every $j$, the actual column $c(i,S,j,z)$ gives the identity

```math
 \frac1p\sum_{a\in S}(1+\delta\sigma_{aj})
       =\sum_{\ell\ \mathrm{active}} d_{\ell,S,j} f_\ell(\sigma),
 \qquad 0\le d_{\ell,S,j}\le2 .                                     \qquad (21)
```

Indeed all edges at this selector pay left, and the only loss is on edges from $S$ to $j$. The added deficit is zero on the entire cell. The coefficients are the rescaled column values divided by $p$. Evaluate at a maximum of each $f_\ell$ and use nonnegativity for the bound two. The **same** function $f_\ell$ is used at every $S,j$ and selector.

We will show that at each such $i$, for a uniform subset $S$,

```math
 \mathbb E_S\#\{\ell\ \mathrm{active}:B_{\ell,z}(i,S)=1\}
       \ \ge\ c_1\delta^2pq/K^3.                                    \qquad (22)
```

Allowing signed coefficients in (21) without control of their total size would lose the argument.

## Keep the independent variation after conditioning

Order the signs by columns, then by left labels within each column. For position $u$ put $`\mu_u=\mathbb E[\sigma_u\mid\mathrm{past}]`$ and $\xi_u=\sigma_u-\mu_u$, with past denoting all earlier signs. For each $j$ let $C_j$ be the $p$ by $p$ matrix with entries $`\mathbb E[\xi_{aj}\sigma_{bj}]`$ in row $a$, column $b$. It is upper triangular by conditioning. The diagonal entries are $`1-\mathbb E\mu_{aj}^2`$.

At least $q/2$ of the matrices have diagonal at least $1/2$ except at at most $p/8$ positions. Indeed the conditional binary entropy deficits sum to $`pq-\log_2|E|\le0.01pq`$, by expanding the log of each sign-string probability as a sum of conditional logs. A bit with conditional mean $\mu$ in sign notation has entropy deficit at least $\mu^2/(2\ln 2)$ bits, by twice differentiating the binary entropy and using continuity at the endpoints. Thus $\sum_u\mathbb E\mu_u^2\le0.02(\ln 2)pq$. Fewer than $pq/16$ diagonal entries can fall below $1/2$. Call the stated columns good.

For each active coordinate set $m_\ell=\mathbb E f_\ell$ and $v_\ell=\mathbb E[f_\ell\xi]/m_\ell$. Then

```math
 \|v_\ell\|_2^2\le2\ln(1/m_\ell).                                     \qquad (23)
```

For a unit vector $u$, the expectation of $\exp(su^\top\xi)$ is at most $\exp(s^2/2)$. Condition successively from last to first. Each conditional log moment generating function is zero with zero derivative at zero and second derivative at most one, since it is the tilted variance of a variable on an interval of length two. Now apply Jensen with density $f_\ell/m_\ell$ and use $f_\ell\le1$ to get $s u^\top v_\ell\le s^2/2+\ln(1/m_\ell)$. Taking $u$ along $v_\ell$ and $`s=\|v_\ell\|_2`$ proves (23), with zero immediate.

## A short list cannot reproduce a typical subset

Fix a good column $j$. Denote blocks of vectors by a superscript $j$. Correlating (21) with $\xi^j$ gives

```math
 y(S)=\frac\delta p C_j{\bf1}_S
       =\sum_\ell \beta_\ell v_\ell^j,\qquad
 \beta_\ell=d_{\ell,S,j}m_\ell\ge0,\qquad\sum_\ell\beta_\ell\le2 .      \qquad (24)
```

Call a coordinate heavy if $m_\ell\ge\delta/(4096rp)$. Dropping the others changes (24) by at most $\delta/(1024\sqrt p)$ in Euclidean norm, using $`\|\xi^j\|_2\le2\sqrt p`$ and (21). Every heavy coordinate has full norm at most $`\sqrt{2K}`$ by (23). Call it informative for $j$ when $`\|v_\ell^j\|_2\ge\tau`$, where

```math
 \tau=\frac{\delta}{65536\sqrt K},\qquad
 k=\left\lfloor\frac p{256K}\right\rfloor .
```

Assume at most $k$ informative coordinates have positive coefficients in (24). We count how many subsets this permits.

1. Round those coefficients down to multiples of $`\delta/(4096p^2\sqrt{2K})`$. This contributes error at most $\delta/(4096\sqrt p)$, since $k\le p$. Record up to $k$ index and value pairs, padded by nulls.
2. The remaining heavy contribution is twice a convex combination of vectors of norm at most $\tau$ and zero. If $k\ge1$, approximate it by twice the average of $k$ of them. Independent samples from the combination have expected squared error at most $4\tau^2/k$ by expansion, so a choice with norm error at most $2\tau/\sqrt k$ exists. Since $k\ge p/(512K)$ in this case, this is at most $\delta/(1024\sqrt p)$. If $k=0$, use zero with error at most $2\tau$, which meets the same bound since $p\lt256K$. Record just the sample indices, allowing zero.
3. The total approximation error is less than $\delta/(64\sqrt p)$. There are at most $\exp(6Kk)$ records, since the first alphabet has size at most $`1+r(1+8192p^2\sqrt{2K}/\delta)\le\exp(5K)`$ and the second at most $r+1\le\exp K$.
4. For a fixed approximate vector, additionally specify the bits at the at most $p/8$ bad diagonal positions. Specify also positions where the approximation error is at least $\delta/(4p)$ in absolute value and their bits. There are at most $p/256$ such positions by the squared norm bound. This costs at most $`2^{p/8}`$ possibilities beyond the bad diagonal bits, since $`\sum_{a\le p/256}\binom pa 2^a\le 256^{p/256}(1+2/256)^p\le2^{p/8}`$. Now recover all other bits in **reverse** order. At each step later bits are known, earlier ones have zero coefficient, and the two remaining predictions are separated by at least $\delta/(2p)$. The residual error is strictly below half that separation.

Consequently at most $`e^{6Kk}2^{p/4}\le 2^{p/2}`$ subsets have such a short informative list. For uniform $S$ the expected number of contributing informative coordinates is at least $`(1-2^{-p/2})(k+1)=\Omega(p/K)`$. Sum over the good columns. A heavy coordinate can be informative for at most $2K/\tau^2=O(K^2/\delta^2)$ columns by its **full** norm bound. Each contributing coordinate has $`B_{\ell,z}(i,S)=1`$. This proves (22) without charging the same coordinate separately at each right label.

## Share the cost across selectors

For each fixed $\ell,z$ let $`p_i(z)=\Pr_S[B_{\ell,z}(i,S)=1]`$ under a uniform subset and put $u(z)=\sum_i p_i(z)$. Sample the tuple $A$ independently at each selector, taking the empty subset with probability $1/2$ and a uniform subset with probability $1/2$. Use **one** previously chosen $z_A,E_A$ for the entire tuple. All columns $c(i,A_i,j,z_A)$ are tight on this cell. Hence if $\ell$ is active, $`B_{\ell,z_A}(i,A_i)=0`$ at **all** selectors by nonnegativity.

For any fixed array the probability that all these bits vanish is at most $`\prod_i(1-p_i(z)/2)\le e^{-u(z)/2}`$. Even though $z_A$ depends on all the sets, a union bound over the $M_\ell$ distinct arrays yields

```math
 \Pr[\ell\ \mathrm{active},\ u(z_A)\ge x]\le\min(1,M_\ell e^{-x/2}).
```

Integrating gives $`\mathbb E[{\bf1}_{\ell\ \mathrm{active}}u(z_A)]\le2(1+\ln M_\ell)`$. Sum over factors. In the opposite direction, (22) applies simultaneously at every empty selector and their expected number is at least $t/2$. This proves (20). All probabilities here are counting arguments for deterministic exact factors.

## What the assumptions buy

For $\delta=0$ the left side of (21) is constant and the [uniform construction](uniform.md) is cheap. For $\delta$ of order $1/n$ the bound (20) loses its advantage, consistent with the [finite-menu ceiling](thresholds.md). For a fixed positive contrast it differentiates dense perturbations from the uniform case **under the stated translation restrictions**. The [single-edge deficit estimate](../paired-slack/edges.md) at `78a4dee43789f983ea8a8558456de85fb10e7b5c` uses different rows and a small-deficit hypothesis. Here no edge is absent, and deficits away from the chosen cells can be arbitrarily large.

These hypotheses are substantive. A box in the payload-pair coordinates centered by subtracting the common weight via the selector price can have a different unique winner at every sign pattern with only $2pq$ lift inequalities. Explicitly take the sum over edges of segments with evaluations $`\pm(X_{aj}-\lambda)`$, using the penalty to read $\lambda$. Then every sign cell for a single optimizer has size at most one. Likewise separate segments with evaluations $`\pm(b_{ia}-q(1-\delta)\lambda/2)`$ distinguish every repeated tuple by its left totals, even uniformly over the sign cube. This second example gives many candidate translations. It does not force every factor to use many arrays. Adding these segments is cheap in a lift, so a bound on their number of winners alone cannot justify (20) for all redesigns. The open step is a lower bound on cost **even when** translation information encodes the coefficient signs or coordinates the selector responses.
