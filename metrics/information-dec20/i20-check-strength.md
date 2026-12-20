# Adaptive information costs for capped pair mixtures

CHECK · `i20-check-strength` · 20 December 2026 · start `394710c32`. I confirm (1)–(3) of [MIX](i20-mix-strength.md) at `0b69a5f69`. Prior exposure was the assignment and my [uncapped converse check](i20-check-completion.md) of `942dfa98f` and [Gaussian check](i20-check-gram.md). Before opening the proof I flagged selection leaking future values, charging the same information twice, large fields multiplying mean errors, isolated strong hubs and logarithmic losses at the square-root threshold.

Let $P$ repeat a fixed strictly positive dependent sign pair $p$ independently $n$ times. Let $Q$ have arbitrary unary log terms and only cross-pair quadratic terms, with absolute coefficient at most $a$ per distinct sign monomial after combining terms. A single label chooses such a component. Write $M$ for minimum label count at fixed global TV tolerance $`0\lt\epsilon\lt1`$. All logs are natural. Put

```math
L(n,a)=\int_0^n (1+ta^2)^{-1}\,dt .
```

Then $`\log M=o(n)`$ exactly when $`a\sqrt n\to\infty`$. For every fixed $`\beta\gt0`$, uniformly in $`0\le a\le n^{-\beta}`$, the log count has order $`L(n,a)`$ up to constants depending on $`p,\epsilon,\beta`$. At $`a=C/\sqrt n`$ for fixed positive $C$ the scale is $`n\log(1+C^2)/C^2`$, still linear, and at zero it is $n$. Arbitrarily slow divergence of $`a\sqrt n`$ suffices for subexponential count. This review excludes any finer fixed positive cap threshold.

## An induction on all conditional laws

Use $`b=\min(1,a)`$. In a section on $m$ pairs let $q$ be a positive allowed component and $u$ **any** probability law, including singular laws. Define the potential

```math
F(u,q)=D(u\Vert p^{\otimes m})+D(u\Vert q)+T(u),\qquad T(u)=\sum_i H(u_i)-H(u).
```

Here $`T(u)`$ is total correlation. It lies between zero and the first divergence by the product chain identity. Choose any index $j$ from the current section. Write $`d_j=D(u_j\Vert p)`$ and $`U_j=\sum_{i\ne j} I_u(X_i;X_j)`$, with $`X_i`$ a whole sign pair. On observing $`X_j`$ under $u$, the exact expected drop of $F$ is

```math
d_j+D(u_j\Vert q_j)+U_j .
```

This follows by the two divergence chain rules. Joint entropy drops by $`H(u_j)`$ in expectation and the sum of marginal entropies drops by that amount plus $`U_j`$. Only positive children under $u$ enter. Conditioning $q$ changes constants and linear coefficients and preserves every surviving quadratic coefficient. For a randomized rule, condition first on the chosen address. The address kernel is the same under all reference laws and depends only on the current history. Its likelihood thus cancels. This verifies the history step in the pin, including the budget $`\sum\mathbb E U_j=T(u_{\mathrm{initial}})`$ on running to exhaustion. A rule inspecting unrevealed samples would lack this justification.

I claim $`F(u,q)\ge c\sum_{\ell=1}^m(1+\ell b^2)^{-1}`$ for a fixed positive $c$ depending only on $p$. The empty section is immediate. If $`D(u\Vert q)\ge hm`$ for a fixed small $h$ the whole sum is covered. Otherwise we need just one address with $`d_j+U_j\ge c/(1+mb^2)`$. Apply induction to every positive child and use the drop identity. If some $`d_j\gt\delta`$ choose that address. The remaining case follows below.

## Two product laws suffice for the variational comparison

Write $w$ for the signs, $`\mu=\mathbb E_u w`$, $A$ for the symmetric matrix of quadratic coefficients with diagonal blocks zero. Set $`s^2=\sum_{r\lt t} A_{rt}^2`$ and $`z^2=\sum_{i\lt j}I_u(X_i;X_j)`$, with nonnegative roots. The quadratic score above its value at $`\mu`$ under $u$ is at most $`\sqrt8 sz`$. Indeed each cross covariance is bounded by $`\sqrt{2I_u(X_i;X_j)}`$ by Pinsker, with four scalar terms per block pair.

For independent uniform signs $v$ put $`Z=\sum_{r\lt t}A_{rt}v_rv_t`$. Then

```math
\mathbb E Z=0,\qquad\mathbb E Z^2=s^2,\qquad\mathbb E Z^3=\mathrm{tr}(A^3)\ge-3s^3.
```

Only triangles have all degrees even in a triple of loopless edges, each counted six times. The absolute trace is at most $`(\mathrm{tr}(A^2))^{3/2}=2\sqrt2 s^3`$. Since $`\mathbb E(Z+3s)^2=10s^2`$ and $`\mathbb E[Z(Z+3s)^2]\ge3s^3`$, some deterministic sign vector $v$ scores at least $`3s/10`$. At $`s=0`$ any vector works.

Take the equal mixture of independent sign laws with mean vectors $`\mu+\eta v`$ and $`\mu-\eta v`$. At $`u_i=p`$ and $`\eta=0`$, the sum of the two single-sign entropies exceeds the pair entropy by a fixed positive amount. By continuity, for sufficiently small fixed $`\delta,\eta\gt0`$ and all $`d_i\le\delta`$, both choices of perturbed means are interior and retain a gap $`\gamma\gt0`$ over $`H(u_i)`$. By conditioning on the mixture coin and subadditivity for $u$, entropy rises by at least $`\gamma m`$. Linear terms cancel exactly even at unbounded strengths. The quadratic score above its value at $`\mu`$ is at least $`3\eta^2 s/10`$. This comparison need not itself be an allowed component.

Nonnegativity of divergence from the trial to $q$ now gives

```math
D(u\Vert q)\ge\gamma m+3\eta^2 s/10-4sz .
```

Take $`h\le\min(\gamma/2,3\eta^2/10)`$ positive. In the remaining case, $`h(m+s)\le4sz`$. As $`s\le2ma`$, we have $`s\le2b(m+s)`$. Zero cap makes this case impossible. Otherwise $`z\ge h/(8b)`$ and an address at least as good as the average has

```math
U_j\ge 2z^2/m\ge h^2/(32mb^2)\ge h^2/(32(1+mb^2)).
```

This completes induction with $`c=\min(h,\delta,h^2/32)`$ and avoids charging a large residual divergence at multiple stages. The original Gaussian comparison also works. Its perturbation matrix $`I+A/(\sqrt2s)`$ is positive semidefinite for $`s\gt0`$ by the Frobenius bound and has unit diagonal. The angle formula gives each sign correlation $`2\arcsin(A_{rt}/(\sqrt2s))/\pi`$, with the sign of the corresponding coefficient. Both trials preserve means exactly.

At the root choose $`u=\sqrt{PQ}/\mathcal A(P,Q)`$ with affinity $`\mathcal A`$. Since $`F\le2(D_P+D_Q)=-4\log\mathcal A`$ and the sum dominates half the integral for $`b\le1`$, this proves (2). Continuity gives the same bound for limits. Affinity of a mixture is at most $`\sqrt M`$ times its largest component affinity and for an admissible approximation at least $`1-\epsilon`$. This yields the claimed lower bounds along every bounded subsequence of $`a\sqrt n`$ and throughout the polynomially small regime.

## Uneven coefficients

For the full matrix let $`v_{ij}=\min(1,\|A_{ij}\|_F^2)`$ on distinct block pairs, zero on the diagonal. Put $`t_i=(1+\sum_j v_{ij})^{-1}`$ and $`W=\sum_i t_i`$. Independently keep each vertex with probability $`t_i/2`$. The expected total selected weighted degree is

```math
\frac14\sum_{i,j} v_{ij}t_it_j\le\frac14\sum_i t_i^2\sum_j v_{ij}\le W/4
```

by symmetry. Delete all selected vertices of selected degree at least one. From an expected $`W/2`$ selected there is a realization with at least $`W/4`$ survivors. No retained edge has been clipped. Every induced restriction has $`s^2\le m/2`$, so in the low-divergence case above $`2z^2/m\ge h^2m/(8s^2)\ge h^2/4`$. The same induction pays a constant per vertex. Condition on all exterior pairs and sum affinities with geometric marginal weights of sum at most one. This proves the additional $`-\log\mathcal A\ge c_p W`$ test even with arbitrarily strong hubs.

## Upper bound and scope

For $`\log p(x,y)=c_0+h_1x+h_2y+Jxy`$ take unit columns of $B$ in dimension $`d\le n`$, with Gram $G$ of off-diagonal magnitude at most $`a/|J|`$. The [real frames](i20-synth-frames.md) at `264764470` achieve $`d=o(n)`$ for $`a\sqrt n\to\infty`$ by putting orthogonal Walsh rows on each affine line. The same-line inner products vanish. Different lines meet at most once. Independently, polynomial graphs alone suffice for both upper bounds. For a fixed $`k\ge2`$ use the least power of two $q$ at least $`\max(k+1,k|J|/a,n^{1/(k+1)})`$. In dimension $`q^2`$ put $`1/\sqrt q`$ on the graph of each degree at most $k$ polynomial over the field of size $q$. There are $`q^{k+1}`$ graphs and at most $k$ coincidences between distinct graphs. Use the identity if cheaper or at zero cap. For $`k=2`$ this gives $`d=o(n)`$ in the stated regime. For $`\beta(k+1)\ge1`$ and $`0\lt a\le n^{-\beta}`$ it gives $`d\le C_{p,\beta}/a^2`$.

For each word take $`f_i=\sqrt{|J|}(x_i+\mathrm{sign}(J)y_i)`$ and attach a standard Gaussian shifted by $`Bf`$. In the conditional log score, $`-f_i^2/2`$ cancels the missing interaction and the remaining cross coefficients have magnitude $`|JG_{ij}|`$. To discretize, use proposal covariance $`I+(n/d)BB^\top`$. Completing the square on its positive excess modes bounds the shifted density ratio by

```math
R=\det(I+(n/d)BB^\top)^{1/2}\exp(d\|f\|^2/(2n))\le(1+n^2/d^2)^{d/2}\exp(2|J|d).
```

Null modes have zero shift. The determinant bound uses trace $n$. With a sufficiently large constant times $`R(n+1)^3`$ independent proposal draws, multiplicative concentration on ratios divided by $R$ and a union bound over $`4^n`$ words give simultaneous average ratios within $`1/(n+1)`$ of one. Weight each sampled conditional law by its unconditional field density divided by proposal density, then normalize once. Uniform relative error is $`O(1/n)`$. Hence $`\log M=O_p(d\log(1+n/d))`$, increasing in the dimension bound. This is sublinear whenever $`d=o(n)`$ and at most constant times $`L(n,a)`$ in the indicated power range. The uncapped graph theorem `942dfa98f` alone does not imply capped necessity. The independent induction does. No priority assessment or changing-target claim.

## Reproduction

[Lean](i20-check-strength.lean) checks the maximum inequality given the three moments and the conditional budget algebra, with standard axioms only. [Python](i20-check-strength.py) checks the moment identity and two-product score under 8,192 coefficient profiles with fields of magnitude at least $`2^{300}`$ by integer arithmetic. A singular five-pair law selects the next address from a uniform first outcome, forcing the second value. Forgetting that history undercharges by $`\log 4`$ in the floating entropy test. All 256 masks for an uneven weighted star are integrated with rational probabilities. Parent Python and Lean checks also replayed for MIX and SYNTH. The general entropy, concentration and representation arguments are by hand.

```sh
python3.13 -B metrics/information-dec20/i20-check-strength.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-strength.lean)
```
