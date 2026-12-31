# How many prescribed prices can a change of factors exclude?

**BALANCE · Author result.** [All-law obstruction](orders.md) · [Formal moment correction](Moments.lean) · [Sprint](../../../../SPRINT.md)

Fix a large family of prices **before** the lifts. For each list of factor choices, one allocation realizes almost all of those prices **exactly and simultaneously**. The exceptional set can depend on the list. In particular no one price is guaranteed to remain. This answers the quantifier challenge in [SYNTH, Sections 2–4](https://github.com/amcnamara/research-complexity/blob/72334fc7699e5816daaaae853f14c071a04ad56e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-synth/prices.md).

## 1. An explicit family and a cost for excluding it

Use any panel with $m=4k$ data labels, $`k=\lceil24\log_2 D\rceil`$, $D=n(n+1)/2$, and a separate bit $z$. Use the sprint's linearized prices $`w_A`$ reading $`-(z-\sum_{i\in A}x_i)^2`$ on binary words. Let

```math
u=\lceil 5k/4\rceil,\qquad v=k,\qquad N=\binom{4k}{k},\qquad t=\frac65,\qquad \epsilon=1/k,\qquad \kappa=\frac1{1+(1+2t)\epsilon}.
```

Write $`P_j`$ for the uniform joint law of $`|A|=u`$, $`|B|=v`$, $`|A\cap B|=j`$ for $j=0,1$. Use their common row marginal $\pi$ and common column marginal $\sigma$. In particular $\sigma(B)=1/N$. These replace the equal sizes in the first note. The row law passes the mass test. A family shattering no $k$-set has at most $`\sum_{i\lt k}\binom{4k}i`$ rows by the [sprint shattering argument](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md). From level $k$ through $u$ the successive binomial ratios are at least two for large $k$. Hence its mass is at most $`k2^{-k/4}\lt1/D`$.

Define the prescribed prices

```math
P_B^*=(1+t)\mathbb E_1[w_A\mid B]-t\,\mathbb E_0[w_A\mid B]. \qquad (6)
```

The selector-one point $`c_B`$ with data support $B$ and other bits zero has score $t$ at this price, since its scores are zero on single hits and $-1$ on disjoint pairs. This makes every ray positive on $`C=C_n`$.

**Theorem.** Give the rows any $r$ orders. For all sufficiently large $n$ there is a set $G$ of column labels and one signed allocation with

```math
\frac{|G^c|}{N}\le r D^{-6},\qquad \sum_B f_B=\pi,\qquad f_B(L)\ge0,\qquad p_B:=\sum_A f_B(A)w_A=\frac{\kappa}{N}P_B^*\quad (B\in G).       \qquad (7)
```

The prefix inequalities hold for every label and every prefix $L$ of every order. The sum includes an extra origin label. Use zero on all other rows and column labels. Each non-origin label pairs positively only on single hits and negatively only on disjoint pairs. Thus the objective is at least $`\kappa t(1-rD^{-6})`$. It exceeds $1-1/D$ for subcubic total width. The explicit coefficient in (7) is common to all good labels.

Sort each nonnegative factor column in decreasing order as in [Section 1](orders.md#1-quantifiers-and-cost). This gives the following consequences.

* Any portfolio of arrays of total width $r$ has one simultaneous split meeting (7). Extra prices outside the layer, disjoint blocks, affine outputs, free equations and arbitrary coefficients are allowed. For original optimal support multipliers in any one positive lift, $`U^\top f_B`$ also gives a physical redistribution. Nonnegativity follows from prefixes, the totals are $`U^\top\pi`$, and the price equation holds by linearity. This is [SYNTH's condition (8)](https://github.com/amcnamara/research-complexity/blob/72334fc7699e5816daaaae853f14c071a04ad56e/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-synth/prices.md#3-general-allocations-on-the-physical-inequalities).
* If one such choice **excludes** a fraction $\alpha$ of the prescribed rays from every allocation, its width is at least $`\alpha D^6`$. Even a proof that every single allocation misses this fraction **at the amounts in (7)** suffices. Thus a fraction $`D^{-4}`$ would force $`D^2`$ rows. For a candidate sequence with $`a+b=o(D^{3/2})`$, even testing the original and coupled padding together costs at most $2a+3b$ orders, so their joint exceptional fraction is $`o(D^{-9/2})`$. The claim applies afresh to arbitrary replacements at their actual widths. A different replacement for every priced direction spends the sum of their widths in this argument.
* For **every** polytope $0\in K\subseteq C$ of extension complexity $h$, at most a fraction $`hD^{-6}`$ of the prescribed prices can satisfy $`h_K(P_B^*)\gt0`$. Indeed the support slacks $`-w_A\cdot y`$ for all $y\in K$ factor through $h$ nonnegative columns by support duality. The support on these rows is zero. Using those orders alone in (7) yields $`-P_B^*\cdot y\ge0`$ for all $y\in K$ on every good label. This argument has **no hypothetical pair premise**. Appending those columns to a portfolio costs $h$ more orders. This shows quantitatively why protecting a small list of words can leave almost the entire prescribed family available.

## 2. The unequal sizes

For the prefix estimate in [Section 2 of the first proof](orders.md#2-an-estimate-for-one-order) use $m,u,v$ as here. The entropy and rectangle argument is the same through (3) since both sizes are imposed separately. Let $`\pi_0`$ be the probability of these two sizes in that fair experiment, and let $p,q$ be acceptance probabilities on the disjoint and single-hit laws. For $p\gt(7/4)q$, the four corner counts give

```math
\ln\frac{2(m+1)^3}{p\pi_0}\ge \frac{3(u+v)-m}{4}-\frac{uv}{m-u-v+1}\frac qp \ge \frac{219}{784}k-\frac{16}{49}.
```

Indeed the disjoint pairs have $u+v$ one-sided ones and $m-u-v$ double zeros. There are $uv/(m-u-v+1)$ times as many single-hit pairs. The first term is at least $11k/16$, the ratio of counts at most $(5k+4)/7$. These are the [fixed-size counts of the earlier comparison](https://github.com/amcnamara/research-complexity/blob/3e28deb14438430c7361ed2b2c5d4d914af62aa8/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/caps.md#put-the-slices-into-the-entropy-estimate).

At sizes $k,k$ the probability is at least $1/((4k+1)(2k+1))$. Increasing the first size to $k+j$ multiplies the preceding probability by $(2k-j+1)/(2(k+j))$, at least $2/3$ for $1\le j\le\lceil k/4\rceil$ and large $k$. Hence the weighted prefix estimate holds with error

```math
\delta=2(4k+1)^4(2k+1)(3/2)^{k/4+1} \exp(16/49-219k/784).
```

In particular $`D^6\delta`$ tends to zero even after multiplying by any fixed polynomial in $k$, since $219/784-\ln(3/2)/4\gt(\ln 2)/4$ by $\ln 3\lt219/196$. The latter follows already from the first six terms of the exponential series at $219/196$.

Apply [the simultaneous deletion and fixed point](orders.md#3-balancing-all-the-orders-at-once). Only common marginals across the two laws were used. Denote by $`z_j(A,B)`$ the remaining densities with respect to $`P_j`$ before applying $1+t$ and $-t$. They lie in $[0,1]$. For every column and prefix, and separately for every row, we have

```math
\mathbb E_0[z_0 1_L\mid B]\le (7/4)\mathbb E_1[z_1 1_L\mid B],\qquad (1+t)\mathbb E_1[z_1\mid A]-t\mathbb E_0[z_0\mid A]=1
```

The average of
$`\Delta_B=\mathbb E_0[1-z_0\mid B]+\mathbb E_1[1-z_1\mid B]`$
is at most $(1+2t)r\delta$ by (4)–(5) of that proof. A small average by itself would not justify replacing prices by their means with unbounded coefficients. We next restore them exactly.

## 3. Restoring the prices

Put $d=1+m+\binom m2$. Call $B$ good if $`\Delta_B\le 1/((k+1)d)`$. By the preceding bound its failure probability is at most $`(k+1)d(1+2t)r\delta\le rD^{-6}`$ eventually.

For a good $B$ and each of the two conditional uniform measures $`\mu=P_j(\cdot\mid B)`$, let $V$ be the restrictions of polynomials of degree at most two in the membership bits of $A$. It contains constants and all coordinates of $`w_A`$. Its dimension $d'$ is at most $d$. The permutations preserving $B$ as a set act transitively on the conditional sample space and preserve $V$. For any orthonormal basis $`e_i`$ of $V$ in $`L^2(\mu)`$, the sum of squared evaluations $`\sum_i e_i(A)^2`$ is independent of the basis, hence independent of $A$. Its mean is $d'$. Cauchy–Schwarz gives for every $`v_0\in V`$

```math
\|v_0\|_\infty^2\le d'\mathbb E_\mu v_0^2 \le d\|v_0\|_\infty \mathbb E_\mu|v_0|.
```

With $`z=z_j(\cdot,B)`$ the deleted absolute moment therefore satisfies

```math
|\mathbb E_\mu(1-z)v_0|\le\mathbb E_\mu(1-z)|v_0| \le \frac1{k+1}\mathbb E_\mu|v_0| \quad\Longrightarrow\quad |\mathbb E_\mu(1-z)v_0|\le\epsilon\mathbb E_\mu z|v_0|.
```

Include the zero function directly. The rightmost bound is the support of the compact convex set of changes to the moments on $V$ by additive densities $a$ satisfying $`|a|\le\epsilon z`$. It holds in **every** direction on the moment vector. By separation there is one such $a$ with $`\mathbb E_\mu(z+a)v_0=\mathbb E_\mu v_0`$ simultaneously on $V$. In particular the corrected density is nonnegative, integrates to one and restores each price coordinate. This proof is insensitive to the magnitudes of coefficients. It requires the transitive conditional space. Arbitrary representatives for a trace in the first note may vary on extra coordinates, so that proof alone would restore only the selected coordinates.

Apply this correction in both layers for every good column. Leave the others unchanged. Write $`\widehat z_j`$ for the resulting densities. Even the worst relative changes preserve nonnegative prefix sums, since for $k\ge43$,

```math
t(1+\epsilon)\frac74\le(1+t)(1-\epsilon).
```

In a row, the signed mass divided by $\pi(A)$ increases by at most $(1+2t)\epsilon$, since each original density was at most one. Use

```math
f_B(A)=\kappa\big((1+t)P_1(A,B)\widehat z_1(A,B) -tP_0(A,B)\widehat z_0(A,B)\big)
```

and assign the nonnegative remainder in each row to the origin. This proves conservation. For good columns the two restored price means give exactly (7). The other columns contribute nonnegative objective since the promised slack is zero on positives and one on negatives. This proves the theorem.

## 4. An obstruction expressed only with support values

The fixed prices can test the bodies without identifying good labels from their factors. Let $`\bar w=\mathbb E_\pi w_A`$ and take $q\in Q$ maximizing $\bar w$. Put $`F_B=h_R(P_B^*)-q\cdot P_B^*\ge t`$. Then for $R=C+Q$ and **positive cost alone** $b=\mathrm{xc}(R)$,

```math
\mathbb E_\pi h_Q(w_A)-h_Q(\bar w) \ge\frac{\kappa}{N}\min_{G:\,|G^c|\le bND^{-6}}\sum_{B\in G}F_B.       \qquad (8)
```

To see this, take the $b$ orders of optimal multipliers on $R$ at the row prices. Each column of the resulting split pairs nonnegatively with **every** slack $`h_R(w_A)-w_A\cdot y`$, $y\in R$. On these rows $`h_R=h_Q`$. Hence $`f_B^\top h_Q\ge h_R(p_B)`$ separately for every label. Subtract $`q\cdot p_B`$, sum and drop the exceptional labels and origin, since $q\in R$. The result with the actual $G$ implies (8). This uses a support inequality for a feasible split as in [MATRIX, Section 4](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md#4-both-support-inequalities). The minimum deletes a prescribed number of largest terms. The deletion is essential to the argument, as support values on a tiny exceptional set need not be bounded.

If (8) fails on one panel even with a $`D^{-4}`$ deletion allowance in place of $`bD^{-6}`$, then $`b\gt D^2`$ there. One such panel per pair along a putative subcubic sequence would contradict its cost. We have no reason to assume this inequality fails. Padding changes the actual supports, and large spread of the added body can increase the left side. The theorem excludes inference of one good distribution merely from low width or from the ability to protect selected rays. It does not resolve the unrestricted cubic question.

## Verification

[Moments.lean](Moments.lean) proves the cost estimate and simultaneous moment restoration by separation from a compact box image, assuming the stated bound on each linear functional. The reference and retained weights there are $\mu(A)$ and $\mu(A)z(A)$. [Balance.lean](Balance.lean) proves the deletion identities, fixed point accounting, reserve inequality and row budget. With the pinned Lean 4.19.0, trust zero and warnings fatal, the eight printed declarations report only `propext`, `Classical.choice` and `Quot.sound`. The transitivity argument, entropy estimate, use of Brouwer, asymptotics and geometric consequences are hand proofs. This is author evidence with priority open.

```sh
p=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-balance
(cd lean &&
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$p/Moments.lean")
node graph/github_math.cjs "$p/prices.md"
```
