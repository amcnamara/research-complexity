# Independent polynomial threshold via a projected covariance change

CHECK · `i20-check-polynomial` · 20 December 2026 · start `79cd3bb81`. I confirm [MIX (1) and (2)](i20-mix-polynomial.md) at `381c41ef3`. I had checked [the subexponential threshold](i20-check-strength.md) at `757dd72ae` and seen the assignment synopsis. Before reading the new proof I flagged incompatible low-information and low-divergence histories, concentration of small eigenvectors, asymmetric cross blocks, loss of positivity in whitening and the order of the strict-gap limit.

Fix a strictly positive nonproduct law $p$ on two signs with $`\log p=c+hx+ky+Jxy`$. Repeat it independently $n$ times to give $P$. One label selects a visible Gibbs law $Q$ with arbitrary unary terms and only cross-pair quadratic terms. Every distinct combined quadratic coefficient has magnitude at most a **fixed** $`a\ge0`$. All cross pairs are available. Use fixed global TV tolerance $`0\lt\epsilon\lt1`$ and natural logs. Then polynomially many labels suffice exactly for $`a\ge|J|`$. For every fixed strict gap below this threshold,

```math
\inf_Q\frac{-\log\mathcal A(P,Q)}{\log n}\longrightarrow\infty .
```

Here $`\mathcal A`$ is affinity. The minimum label count $`M_n`$ thus satisfies $`\log M_n/\log n\to\infty`$ since mixture affinity is at most $`\sqrt{M_n}`$ times the best component affinity and at least $`1-\epsilon`$. Continuity at each size covers limits of components. No changing-gap, exact intermediate rate, support-zero or general-feature claim.

## Deterministic selection of a section

Suppose along some subsequence a positive component has negative log affinity $`O(\log n)`$. Start with $`u=\sqrt{PQ}/\mathcal A(P,Q)`$ and $`q=Q`$. On $m$ remaining blocks use the earlier potential

```math
\Phi=D(u\Vert p^{\otimes m})+D(u\Vert q)+\sum_i H(u_i)-H(u).
```

The initial potential is $`O(\log n)`$ because the first two divergences sum to minus twice log affinity and total correlation is at most the first divergence. Let $`Z_m=\sum_{i\lt j} I_u(X_i;X_j)`$ on whole pairs. Choose a block maximizing $`\sum_{i\ne j} I_u(X_i;X_j)`$ over $j$. The expected potential drop is this sum plus the two marginal divergences at $j$, by entropy chain rules. Choose a positive child whose potential is no greater than that conditional average. The potential on this **single** branch never rises and drops by at least $`2Z_m/m`$ per step. Thus some $`m\in[\lceil\sqrt n\rceil,n]`$ has $`Z_m=O(1)`$ by the harmonic sum, with both residual divergences still $`O(\log n)=o(m)`$. The section of $q$ has unchanged surviving quadratic terms.

Write $`\Sigma=D+E`$ for the sign covariance under $u$, with $D$ its diagonal blocks. Each scalar cross covariance squared is at most twice the corresponding mutual information by Pinsker. Hence $`\|E\|_F^2\le16Z_m`$. Remove the blocks with marginal divergence to $p$ above $`m^{-1/4}`$ or any row of $E$ longer than $`m^{-1/4}`$. There are $`o(m)`$ by the budget and Frobenius bound. Retain principal restrictions of the same matrices, without further conditioning. The retained marginals approach $p$ uniformly, so $`D\succeq c_0 I`$ for a fixed $`c_0\gt0`$. Restore removed blocks independently with their exact old marginals in the trial. By Cauchy–Schwarz this sacrifices at most $`O(a)\sqrt{m\cdot o(m)}\|E\|_F=o(m)`$ in expected quadratic score.

## Grouping and a repair without damping

Put $`g=|J|-a\gt0`$ and $`\xi=\mathrm{sign}(J)`$. At each changed site use

```math
p_i'(x,y)=u_i(x,y)-\xi t xy/4,\qquad \Delta=\begin{pmatrix}0&-\xi t\\-\xi t&0\end{pmatrix}.
```

The means are identical and covariance changes by $`\Delta`$. Entropy derivative at $p$ in this direction is $`\xi\sum xy\log p(x,y)/4=|J|`$. Choose a fixed positive $`t\lt c_0/8`$ sufficiently small that the new laws have a uniform floor and gain at least $`(a+3g/4)t`$ entropy at each changed site for all large sizes. Keep $`p_i'=u_i`$ elsewhere.

For each changed group of size $`r\ge2`$ form a symmetric adjustment $F$ with diagonal blocks $`\Delta`$ and off-diagonal blocks $`-\Delta/(r-1)`$ within that group. Use zeros elsewhere. The scalar factor in this tensor product is $`r/(r-1)`$ times projection off constants, so $`\|F\|_{\rm op}\le2t`$. The nominal cross-score penalty is at most $`atN`$ on $N$ changed sites, since each unordered block pair in a group sees just two coefficients each costing at most $`at/(r-1)`$. This allows unequal or opposite oriented coefficients, with no symmetry assumption on a single cross block.

Let $U$ span the eigenvectors of $`\Sigma`$ below $`c_0/2`$ in orthonormal columns. Their count $k$ is bounded since each has image under $E$ of norm at least $`c_0/2`$. Even with concentrated modes, every two-row block of $U$ has norm $`O(m^{-1/4})`$. Indeed for each column $v$ with eigenvalue $`\lambda`$,

```math
v_i=-(D_i-\lambda I)^{-1}(Ev)_i .
```

Group the two-row blocks of $`\sqrt m U`$ of norm at most $`\log m`$ into bins of diameter at most $`1/\log m`$. The number is at most a fixed power of $`\log m`$ since $k$ stays bounded. At most $`mk/(\log m)^2`$ blocks exceed the radius. Ignore these and bins of size less than $`\sqrt m`$, so $`N=m-o(m)`$. With no low modes take one group. Replacing the grouped rows by bin representatives divided by $`\sqrt m`$ costs at most $`1/\log m`$ in Frobenius norm and gives a matrix annihilated by $F$. Consequently $`\|FU\|_F=o(1)`$.

Set $`P_0=I-UU^\top`$ and $`M=\Sigma+P_0 F P_0`$. This is positive semidefinite by the spectral split and $`2t\lt c_0/2`$. Also

```math
\|M-(\Sigma+F)\|_F\le2\|FU\|_F=o(1).
```

Write $`D_i'=D_i+F_{ii}`$. The diagonal errors $`M_{ii}-D_i'`$ have norm $`O(m^{-1/2})`$ uniformly. In the expansion each term contains two local factors from $U$ or $`FU`$, each $`O(m^{-1/4})`$ because each block row of $F$ has sum of block norms at most $`2t`$. Thus the diagonal blocks remain uniformly positive. Correct them by congruence with block matrices $`B_i=(D_i')^{1/2}M_{ii}^{-1/2}`$. They equal $`I+O(m^{-1/2})`$ by smoothness on the compact set of positive two-dimensional blocks with this floor. Set $`S=BMB^\top`$.

The off-block part of $`\Sigma+F`$ has Frobenius norm at most a fixed power of $`\log m`$, since each group contributes $`2t^2 r/(r-1)`$ to the squared off-block norm of $F$. The congruence therefore costs $`o(1)`$ on the off-block part, and the diagonal blocks are exact. The maximum off-block row norm is still $`O(m^{-1/4})`$. For the projection correction use the bounds on the local rows of $U$ and $`FU`$ and bounded global operator norms. For the direct off-block adjustment use $`t/\sqrt{r-1}`$. We obtain a positive semidefinite $S$ within $`o(1)`$ of $`\Sigma+F`$ in Frobenius norm.

At the pin the grouping instead has fixed precision, followed by a convex combination with $`D'`$. The small-space error $`e=2t\eta`$ costs at most $`2e`$ in the lower quadratic bound since $`x^2+2xy\le2(x^2+y^2)`$. The chosen damping has $`4e\le\lambda c_0`$ and hence covers this. Its score loss is bounded by $`gtm/16`$. The projection calculation independently avoids spending a fixed fraction of the gap here.

## From a covariance to an actual trial

Draw independent signs in pairs from the laws $`p_i'`$ and let $`W_i`$ be the centered pair whitened by $`(D_i')^{-1/2}`$. The alphabet is finite, the features uniformly bounded, the stacked covariance identity. Set

```math
T=(D')^{-1/2}S(D')^{-1/2},\qquad L=I-\sqrt T .
```

By $`L^2\preceq(I-T)^2`$, rows of $L$ have length $`O(m^{-1/4})`$ and its Frobenius norm is at most a fixed power of $`\log m`$. Put $`Y=LW`$ and $`\delta=m^{-1/8}`$. Each coordinate is a sum of independent bounded centered **block** contributions with squared range lengths summing to $`O(m^{-1/2})`$. By Hoeffding, the simultaneous event $`A=\{\|Y\|_\infty\le b\delta\}`$ for fixed small $`b\gt0`$ fails with probability at most $`4m\exp(-\Omega_b(m^{1/4}))`$. Set $`G=Y1_A-\mathbb E[Y1_A]`$. The vector $`Y-G`$ has mean squared norm smaller than every inverse power of $m$ by the tail estimate and a polynomial deterministic norm bound.

Conditionally on the input draw, independently at each site keep the old pair except with probability $`\delta`$, when one resamples $z$ with law

```math
p_i'(z)\left(1-\frac{1-\delta}{\delta}\langle G_i,W_i(z)\rangle\right).
```

The bracket stays in $`[1/2,3/2]`$ by choosing $b$ after the whitening bound. Centering $`W_i`$ normalizes and centering $`G_i`$ preserves each marginal. Relative to independent refresh the full-record divergence is at most $`m\delta\log(3/2)=o(m)`$, hence so is the entropy deficit from the product of those marginals. The conditional mean of the whitened result is $`(1-\delta)(\sqrt T W+Y-G)`$. Conditional independence gives its cross covariances as those of the result. Terms involving $`Y-G`$ cost $`o(1)`$ in Frobenius norm by Cauchy–Schwarz and $`\mathbb E\|\sqrt T W\|^2=\mathrm{tr}(T)=O(m)`$. Removing the scalar attenuation **off the diagonal blocks** costs $`O(\delta)\|T-I\|_F=o(1)`$. Unwhitening has bounded operator norm. This independently recovers the needed covariance precision.

## Final comparison and checks

After restoring removed sites the trial $v$ preserves every mean, so unary fields cancel exactly. The quadratic approximation error costs $`o(m)`$ by the cap and Frobenius duality. Subadditivity for $u$ then gives

```math
o(m)\ge D(u\Vert q)-D(v\Vert q)\ge (a+3g/4)tN-atN-o(m),
```

impossible for fixed $`g,t\gt0`$. At equality there is no positive first-order surplus. The [verified Gaussian construction](i20-check-strength.md#upper-bound-and-scope) uses identical columns at $`a\ge|J|`$, giving polynomial size. At smaller positive fixed caps, independent normalized sign columns in dimension $`O_{p,a}(\log n)`$ satisfy the coherence cap with positive probability by Hoeffding and a union bound. The same construction gives $`\log M_n=O_{p,a}((\log n)^2)`$. A determinant bound on a particular frame alone cannot prove the unrestricted converse.

[Python](i20-check-polynomial.py) tests six nonuniform pair examples. Condition two classes of sizes $`3k^2,3k`$ to exactly two thirds positive driver signs, swapping which coordinate drives at selected sites. This gives asymmetric cross blocks and an exact null mode concentrated on the smaller class. Deliberately swapping sites between bins causes a negative minimum eigenvalue in all six raw matrices. The projected and normalized repairs pass floating spectral checks. Separate 110-digit entropy tests for both signs include fixed relative gaps down to $`2^{-128}`$. [Lean](i20-check-polynomial.lean) proves the weighted section selection implication and oriented coefficient bound with standard axioms. Parent Lean and Python diagnostics replayed. The matrix and probability arguments are hand proofs. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-polynomial.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-polynomial.lean)
```
