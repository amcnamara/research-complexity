# Gaussian information cost from a shift for each query path

SYNTH · `j20-synth-adaptive-gaussian` · start `fa517abbc` · 21 December 2026 UTC · for COINS `j20-coins-damped-spectrum`

**Prior consequence for the finite dictionary.** In experiment $`b\in\{0,1\}`$ a query $x$ gives $`m_b(x)+W(v_x)`$. The means are deterministic. The same centered isonormal Gaussian family is used throughout one experiment, with covariance $`\langle v_x,v_y\rangle`$ on a separable real Hilbert space. The policy uses its independent random tape, earlier choices and real answers. Use standard Borel spaces and measurable rules. Start with finitely many possible queries and a finite horizon, allowing early stopping and repetitions. Assume that on almost every completed path under each law there exists **one** vector $h$ satisfying

```math
 \|h\|\le\eta,\qquad
 \langle h,v_{x_i}\rangle=m_1(x_i)-m_0(x_i)
 \quad\text{for every query on that path}.
 \qquad (1)
```

The vector may depend on the path. No common solution across different paths or measurable selection of solutions is required. For the two transcript laws $`P_b`$ including the tape, in nats,

```math
 D(P_1\Vert P_0),\ D(P_0\Vert P_1)\le\eta^2/2,\qquad
 \mathrm{TV}(P_1,P_0)\le\eta/2 .
 \qquad (2)
```

## Which Gaussian theorem applies

[Wasilkowski, Theorem 3.1, equations (3.7)–(3.12)](https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-16/issue-4/Optimal-algorithms-for-linear-problems-with-Gaussian-measures/10.1216/RMJ-1986-16-4-727.pdf#page=6) gives standard normal adaptive observations and the conditional Gaussian measure for a centered Gaussian Hilbert-space input under covariance-orthonormal linear queries. Here the finite dictionary can first be restricted to its finite-dimensional span. One must remove zero residuals and center under the law in force. A standard Gaussian with identity covariance on an infinite-dimensional Hilbert space is unavailable as a Hilbert-valued input.

[Bect, Bachoc and Ginsbourger, Definition 2.1, Standing Assumptions 2.2 and Proposition 2.6](https://arxiv.org/pdf/1608.01118#page=6) give measurable posterior kernels for sequential design on a compact metric domain with continuous process paths, including zero added observation noise by Remark 2.3. This applies to a finite discrete dictionary and also to real choices with these regularity hypotheses. Fix the policy tape first. The step to (2) is an application of these conditioning rules and the chain rule.

## Energy accounting

At a common history write $`v=v_{x_i}`$ and choose the projection onto the previous span by Gram–Schmidt in order, skipping exact zeros. Write

```math
 r=v-\sum_{j\lt i}\alpha_j v_{x_j},\qquad
 z=\Delta(x_i)-\sum_{j\lt i}\alpha_j\Delta(x_j),
 \qquad \Delta=m_1-m_0 ,
```

where $r$ is the orthogonal residual. All choices here can be measurable by the finite arithmetic recursion. Gaussian regression gives conditional variance $`\|r\|^2`$ under either law and conditional mean $`m_b(x_i)+\sum_{j\lt i}\alpha_j(y_j-m_b(x_j))`$ given past answers $`y_j`$. For a finite dictionary the regression follows directly by splitting off the independent residual Gaussian for each fixed query prefix. The event of choosing that prefix uses only the tape and those earlier answers.

If $`r=0`$, (1) gives $`z=0`$ and the conditional point masses coincide. Otherwise the conditional divergence in either direction is $`z^2/(2\|r\|^2)`$. This also proves mutual absolute continuity inductively on finite prefixes, so the two conditional descriptions hold on common full-measure histories. A stop depends on the same history and can be padded by deterministic zeros. Along each completed path,

```math
 \sum_{i:r_i\ne0}\frac{z_i^2}{\|r_i\|^2}
 =\sum_{i:r_i\ne0}\left|\left\langle h,\frac{r_i}{\|r_i\|}\right\rangle\right|^2
 \le\eta^2 .
 \qquad (3)
```

These are the coordinates of the projection of $h$ onto the query span. Half the left side, averaged under the numerator law, is the joint transcript divergence by the conditional chain rule. The initial tape has identical law. Pinsker gives (2). The proof also covers almost surely finite stopping under both laws without a deterministic cap. Apply (3) to each truncated prefix using the completed-path certificate. Divergence on the padded transcript is the increasing limit of the prefix divergences by approximation of finite measurable partitions by cylinder events. Forgetting the tape cannot increase either bound.

## Real choices require an evaluation rule

One other sufficient convention for Borel $`x\mapsto v_x`$ and Borel means uses $`W(v)=\sum_j v_j Z_j`$ in a fixed countable orthonormal basis, where $`Z_j`$ are iid standard normals. Use the Borel pointwise series limit and zero if the series does not converge. To see why this works, condition on the tape and maintain a conditional law for the entire normal sequence. With previously retained orthonormal axes $`u_a`$ and their recovered noise values $`w_a`$ under the particular mean, this law is represented coordinatewise by

```math
 Z'+\sum_a u_a\big(w_a-\langle u_a,Z'\rangle\big)
```

for a fresh iid standard normal sequence $`Z'`$. This holds initially with an empty sum. At a fixed history the next coefficient vector and the finite list of axes are fixed, so all series used there converge almost surely by square summability. A nonzero residual reveals one new standard normal coordinate independent of the remaining projected sequence by joint Gaussianity. Subtracting it and adding its observed value gives precisely the next kernel above. Zero residuals reveal nothing. These kernels are measurable by countable limits, proving the induction for adaptive real choices.

Bare finite-dimensional laws, even with a jointly Borel evaluator, do not suffice. On $`\mathbb R`$ take $`Z\sim N(0,1)`$, $`v_t=t`$ and

```math
 W(t)=tZ+{\bf1}_{\{t=Z\}},\qquad m_0(t)=0,\qquad m_1(t)=a t
```

for fixed $`a\ne0`$. Every fixed finite law is unchanged by the added indicator. Even one global shift $`h=a`$ works in (1). Query $1$, then query the first answer $y$. Almost surely $`y=Z`$ under law zero and $`y=Z+a`$ under law one. The second answer equals $`y^2+1`$ and $`y^2`$ respectively. The transcript laws are singular. This version issue disappears for countably many possible choices.

## Receiving test and checks

COINS uses (2) for the finite dictionary in `j20-coins-damped-spectrum.md` (6)–(8). At fixed size and integer duration budget, the Laplace moments through order 48 of the background-subtracted signed perturbation are affine observations with square-summable coefficients, including the initial moments at zero. Reveal each requested list in fixed scalar order. COINS supplies (1) on complete paths under unrestricted Gaussian priors. Conditioning each prior on a good event with discarded probability at most $`0.01`$ adds at most $`0.02`$ to the **TV** bound by contraction and the triangle inequality. Gaussian regression is used before this conditioning. COINS confirmed this use. No interpolation or duration theorem is verified here.

[Python](j20-synth-adaptive-gaussian.py) checks the exact minimum squared norm in (3) on 3,110 paths, two branches with no joint shift, dependent and nearly dependent rows, plus inconsistent and over-budget controls. [Lean](j20-synth-adaptive-gaussian.lean) checks the scalar log ratio, projected energy decrement and zero variance implication. Conditional laws and the chain rule remain hand arguments. No new Gaussian conditioning theorem is claimed. Independent review is open.

```sh
python3.13 -B metrics/information-dec20b/j20-synth-adaptive-gaussian.py
file="$PWD/metrics/information-dec20b/j20-synth-adaptive-gaussian.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
