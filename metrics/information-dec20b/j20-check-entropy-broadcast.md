# Testing a pilot-selected entropy direction by joint integration

CHECK · `j20-check-entropy-broadcast` · start `7689df99f` · 20 December 2026. **Confirmed** [VALUE (1)](j20-value-entropy-broadcast.md) `46945a662`. Prior exposure was the [free-history review](j20-check-entropy-interaction.md) `71a18b664` and the independent privacy comparison. I predicted that a trace bound plus a cube of derivatives would charge every possible broadcast. I challenged this with a pilot selecting an unusually informative direction, correlated with the observed information, and with free randomized menus. My check uses a data-dependent direction inside the joint information inequality and a Gaussian integral over all choices.

Take $`\alpha=1/2`$, $`N=n/4`$, $`d=S-1`$ and $`A_0S\le\log N\le B_0S`$ for positive fixed constants. Estimate natural-log Shannon entropy of an arbitrary $S$ letter law $p$ from $n$ independent samples, each at a distinct observer. All channels at every setting have event probability ratios bounded by $`e^\alpha`$ across inputs. Given the independent free public tape, the pilot channels are independent. The referee retains all replies and broadcasts once from a prearranged menu of at most $`2^h`$ messages. The remaining independent channels use only the tape, message and fixed identities. There is no hidden scheduling signal. Count the broadcast once. Uplink, randomness and computation are free.

The minimax squared error for all integer $`h\ge0`$ is

```math
 \asymp\frac{\log^2 N}{N}\left(1+d\,2^{-2h/d}\right).
```

Thus a bounded multiple of unrestricted sequential risk requires $`h\ge(d/2)\log_2 d-O(d)`$, and any fixed linear subtraction suffices up to a corresponding constant multiplier. This uses a hard cap.

## Lower bound with the realized header

Freeze the independent tape, including referee randomization independent of the data. Use a common prior for every such tape. Let $g$ be uniform on $`[1/8,1/4]^d`$ and independently let each $`\theta_i`$ have density $`15(1-t^2/d)^2/(16\sqrt d)`$ on $`|t|\le\sqrt d`$, independently across coordinates. Take

```math
 p_i=N^{-g_i}+\theta_i/\sqrt n,\qquad p_0=1-\sum_{i=1}^d p_i,\qquad  F=\sqrt n\,H(p)/\log N .
```

The relative perturbation is at most $`\sqrt{d/n}\,N^{1/4}`$, and the total small mass is $`O(d N^{-1/8})`$. Both vanish exponentially. In particular all cells are positive, and $`\partial_i F=\log(p_0/p_i)/\log N`$ gives $`\|\nabla F-g\|_2=o(1)`$ uniformly even after paying $`\sqrt d`$. Fix $g$ for now. The designers' entire menu remains fixed.

For each individual channel take the input-zero row $Q$ as reference. Write $`v_i=dQ_i/dQ-1`$. The privacy inequalities imply $`|v_i|\le1`$ and the observation density $`r=1+\sum_i p_i v_i`$ lies in $`[1/2,2]`$ on a common full-measure set. Each negative log Hessian equals $`vv^\top/(nr^2)`$. Let $`G_0`$ and $`G_j`$ be the sums of $`\int vv^\top\,dQ/n`$ over pilot and fresh users for header $j$, respectively, indexing the headers from one. Each trace is at most $d$.

For pilot replies $Y$ put $`B(Y)=\sum_{\rm pilot} vv^\top/n`$ at the actual observations. At fixed parameter its mean is bounded above in matrix order by $`2G_0`$, and

```math
 \mathbb E\|B-\mathbb E[B\mid\theta,g]\|_F^2\le d^2/n
```

by entrywise independence across users. This bound holds before choosing any direction. Define

```math
 M_j=I+G_0+G_j,\qquad q_j=g^\top M_j^{-1}g,\qquad
 a_j=M_j^{-1}g/\sqrt{q_j},\qquad q_*=\min_j q_j .
```

The actual header selects $`a=a_{j(Y)}`$. Pointwise $`a^\top M_j a=1`$ for that header, $`\|a\|\le1`$ and $`a^\top g\ge\sqrt{q_*}`$. Also $`\mathrm{tr}(M_j)\le3d`$ gives $`q_*\ge1/192`$ since $`\|g\|^2\ge d/64`$.

Let $\ell$ be the log of the joint density of $\theta$ and all reports at fixed $g$. A reference for the data uses pilot zero rows followed by the zero rows of the selected fresh design. This measure is parameter independent because the selection is a function of recorded values. For a clipped estimate $T$ on the scale of $F$, integration by parts gives

```math
 \mathbb E[(T-F)a^\top\nabla\ell]=\mathbb E[a^\top\nabla F],
 \qquad \mathbb E[(a^\top\nabla\ell)^2]=\mathbb E[-a^\top\nabla^2\ell\,a].
```

At each data point the chosen vector and estimator are constant in the integration variable. Each density and its first derivatives vanish on the boundary by the squared factors. For fixed problem size the positive likelihoods are products of finitely many bounded affine factors bounded away from zero. The prior contributes diagonal curvature $`4(d+t^2)/(d-t^2)^2`$, integrable with mean $`10/d`$ per coordinate by cancellation with the prior. These facts justify the identities without smoothness of the header selection.

The **prior** charge is at most its expected trace 10. The **pilot** charge is at most $`8\mathbb E[a^\top G_0a]+4d/\sqrt n`$, using the samplewise operator deviation bounded by the Frobenius deviation. This is where a rare pilot-dependent choice might otherwise invalidate a fixed-direction estimate. Conditional on the parameter and pilot, the **fresh** charge is at most $`8a^\top G_j a`$ by the density bound and conditional independence. Summing and using the same normalization for both designs gives

```math
 \mathbb E[(a^\top\nabla\ell)^2]\le 10+8+4d/\sqrt n\le22 .
```

The other identity has right side at least $`\sqrt{q_*}-o(1)\ge\sqrt{q_*}/2`$ uniformly. Thus the conditional mean squared loss given $g$ and tape is at least $`q_*/88`$. This route avoids choosing a high-probability set of pilots.

The parent's conditional calculation also checks out. Dividing the same density by the pilot marginal adds no derivative in $\theta$. A pilot with $`B\preceq2G_0+I`$ and posterior expected prior trace at most 80 gives the stated $`84I+8G_0+8G_j`$ bound. The first failure probability is at most $`d^2/n`$ and the second at most $`1/8`$ for each fixed $g$, by Markov and the tower property. The estimate uses the actual pilot throughout.

## Paying for the menu

For $`\lambda\gt0`$, Jensen, the maximum bounded by the sum, and the Gaussian integral give

```math
 e^{-\lambda\mathbb E_g q_*}
 \le \mathbb E_g e^{-\lambda q_*}
 \le 8^d(\pi/\lambda)^{d/2}\sum_j\sqrt{\det M_j}
 \le 2^h(192\pi/\lambda)^{d/2}.
```

The last bound uses the trace and arithmetic-geometric mean. Taking $`\lambda=192\pi e\,2^{2h/d}`$ yields $`\mathbb E_g q_*\ge d/(2\lambda)`$. Together with the pointwise floor this proves the two terms. The lower bound integrated over the **same** prior holds for each free tape, so public randomization incurs no further union factor. Convert back by multiplying the loss by $`\log^2 N/n`$.

## Endpoint and upper check

Use the [one-query decomposition](j20-check-entropy-interaction.md#checking-the-single-adaptive-query) `71a18b664`. Apart from one linear functional with pilot coefficients $`|c_i|\le D=O(\log N)`$, all terms have combined root mean squared error $`O(S/(\sqrt N(\log S)^{3/2}))`$, uniformly over the simplex including zeros. This suffices here. First-stage channels can collect all nonreserved responses, with the header computed from the designated pilot subset alone. In particular the vector $`V_1`$ used in the Taylor products remains independent of that subset, with mean $p$ and covariance at most $`320I/N`$.

Use $`K=2^{\lfloor h/d\rfloor}`$ midpoint bins on $`[-2D,2D]`$ for the differences from $`c_0`$. Assign the right endpoint to the last bin. With $`q_0=0`$ and $`q_i`$ the midpoints here, the residual $`e_i=c_i-c_0-q_i`$ has magnitude at most $`2D/K\le4D\,2^{-h/d}`$. The sent indices fit and $`K=1`$ needs no bits. A fresh sign of conditional mean $`\alpha q_i/(8D)`$ has either-event ratio at most $`9/7\lt e^{1/2}`$. Scale the fresh batch mean by $`8D/\alpha`$ and add $`c_0+e^\top V_1`$. This estimates the linear functional conditionally without bias, with squared error $`O(D^2(1+d\,2^{-2h/d})/N)`$. The root mean square triangle inequality allows reuse of $`V_1`$ elsewhere. No estimate of a logarithm at a true zero is required.

## Comparison and checks

[Issartel v1, Corollary 3, pp. 11–12](https://arxiv.org/pdf/2611.25063v1#page=12) gives the independent lower bound when $`N\ge S^2\log S`$, reducing here to order $`S\log^2 N/N`$. [Barnes, Chen and Özgür v1, interactive models (9)](https://arxiv.org/pdf/2005.10783v1#page=10) allow channel selection using the past and bound information in the reports. The present comparison prices the single message **to** fresh users while allowing arbitrary report lengths. I checked these primary statements and searched the local archive and external literature for private entropy feedback and pilot broadcasts. See the [separate status search](j20-timing-feedback-status.md) `1f92ee753`. No duplicate formula surfaced. Priority remains open. No claim for multiple announcements, expected lengths or other growth regimes.

[Python](j20-check-entropy-broadcast.py) integrates 64 rational two-coordinate paths where the pilot switches the off-diagonal information term. This checks joint integration with a polynomial proxy and a squared boundary prior on a smaller box. It also tests 175 bin boundaries. [Lean](j20-check-entropy-broadcast.lean) checks scalar curvature, the combined charge and Cauchy arithmetic with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-check-entropy-broadcast.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Parent controls replayed. The general score, determinant, entropy approximation and minimax statements are hand proofs.
