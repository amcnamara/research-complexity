# Equal supports with persistent memory

I checked the use of the [stationary realization argument](https://github.com/amcnamara/research-complexity/blob/49385012028e1b064ff4faa53e7d2ffecc52b561/metrics/information-dec20b/j20-check-stationary-noise.md) and [cut conversion (1)](https://github.com/amcnamara/research-complexity/blob/e57e3ff8140217cbf5dd6c3bd9c2451c9abe0305/metrics/information-dec20b/j20-rank-born-upper.md) in the pinned parent. The clean past and future probabilities pair through Hermitian register matrices, giving finite real Hankel rank. Invariance gives stationarity. Deleting globally impossible outputs of $K$ gives a strictly positive rectangular matrix. Only the forward realization implication is needed. Its one fixed hidden state count bounds all nonnegative cut ranks. The conversion uses those cuts at zero error and approximates one amplitude on the full word.

Here is a separate derivation for instrument inputs. It bypasses hidden Markov realization. A global lower bound on conditional likelihood ratios would be false. For example, store a fair bit forever and pass each copy through a binary symmetric channel of crossover $`0\lt a\lt 1/2`$. Given $m$ zeros, the probability of $m$ further ones divided by its unconditional value is

```math
\frac{4[a(1-a)]^m}{[a^m+(1-a)^m]^2}\longrightarrow 0 .
```

## Conditional comparison within a phase

Write $`\Phi(X)=\sum_j A_j X A_j^*`$ for the register channel ignoring the clean output. Index the Kraus matrices of all outcomes separately. Restrict to the support of an invariant density. Each Kraus matrix preserves it, since the sum of the positive output terms has that support. Split this density into a finite convex combination of invariant densities minimal by support inclusion. Indeed if a normalized invariant state on a proper subspace exists, subtract the largest possible positive multiple of it. The remainder is positive, nonzero and of smaller rank. Normalize and recurse on both summands. The component supports need not be orthogonal.

Within such a support let $`\rho`$ be the faithful invariant density. The fixed matrices of $`\Phi`$ are spanned by $`\rho`$. Otherwise take a nonzero traceless Hermitian fixed direction, which exists by taking Hermitian parts and removing the trace. Moving from $`\rho`$ until positivity first becomes singular contradicts minimality. The unital adjoint $U$ thus has only scalar fixed matrices by equality of nullities.

I use the cyclic decomposition of a finite quantum channel, as in [Carbone and Jenčová, v1, Proposition 5 and Corollary 2](https://arxiv.org/pdf/1905.00857v1#page=10). To check the hypotheses and the action of the individual observations, suppose $`U(V)=\zeta V`$ with $`|\zeta|=1`$ and $`V\ne0`$. Then

```math
\sum_j (VA_j-\zeta A_j V)^*(VA_j-\zeta A_j V)
= U(V^*V)-V^*V .
```

The right side has expectation zero under $`\rho`$, so the differences vanish separately and $`V^*V`$ is a positive scalar multiple of identity. Normalize to a unitary. The rule extends to products by multiplication and to adjoints by taking the inverse of the normalized unitary. Thus the corresponding eigenvalues multiply and conjugate. Two such unitaries for the same eigenvalue differ by a scalar. The peripheral eigenvalues form a finite cyclic group. There are no peripheral Jordan blocks since the powers of the trace preserving positive map are bounded on Hermitian matrices in trace norm, hence bounded on all matrices.

Use a generator $`\zeta`$ of order $h$, with unitary $V$ scaled so $`V^h=I`$. Its eigenspaces indexed by $`\zeta^i`$ advance by one under every $`A_j`$. All occur because the channel preserves trace. Conjugation by $V$ commutes with $`\Phi`$, so uniqueness gives $`V\rho V^*=\rho`$. The normalized diagonal blocks $`\rho_i`$ have equal initial weights and advance cyclically under $`\Phi`$. An observed update also advances the phase whenever its mass is positive.

For any density $X$ in block $i$, the difference $`X-\rho_i`$ pairs to zero with each power of $V$. These span the entire peripheral space of $U$. Thus $`\Phi^{hn}(X)`$ tends to $`\rho_i`$ uniformly on that block's state space, by finite-dimensional spectral decomposition. Each block density is faithful there. For one common multiple $g$ of the finitely many periods, sufficiently large, we therefore have

```math
\tfrac{1}{2}\rho_i\ \preceq\ \Phi^g(X)\ \preceq\ \tfrac{3}{2}\rho_i
```

in positive matrix order in every component and phase.

Let $m$ be the smallest entry of the reduced observation channel. The update for any $g$ observed letters lies between $`m^g\Phi^g(X)`$ and $`\Phi^g(X)`$, by summing positive clean histories with their likelihoods. Apply the same remaining suffix update and trace to compare two starting densities in the same block. Shorter suffix probabilities are in $`[m^g,1]`$. In particular for any cut, conditional on the initial component and phase $i$, the probability $`p_i(v\mid u)`$ of suffix $v$ given prefix $u$ satisfies

```math
c b_i(v)\le p_i(v\mid u)\le C b_i(v),\qquad
c=m^g/3,\quad C=3/m^g ,
```

where $`b_i`$ is that phase's suffix marginal at this cut. Both prefix preparations end in the same current block, whether the prefix is observed or ignored. No lower bound independent of the channel or the source is used.

## Combining the phases in one square root

Let $l$ count the initial component and phase choices, with posterior weights $`w_i(u)`$ and prefix marginal $`\mu(u)`$. On a cut of the whole law $P$, drop weights at most $`\tau=2^{-J}`$ without rescaling. This loses at most $`l\tau`$ in mass and hence at most $`\sqrt{l\tau}`$ in Euclidean distance between probability roots. Call the retained table $R$. Divide rows into at most $`(J+1)^l`$ cells by recording either a drop or a dyadic upper endpoint $`t_i`$ with $`t_i/2\lt w_i(u)\le t_i`$.

Within a cell let $`B(v)=\sum_{i\ \text{retained}} t_i b_i(v)`$. For $`\tau\lt1/l`$ this is positive. Then

```math
\frac{c}{2C}\le X(u,v)=\frac{R(u,v)}{C\mu(u)B(v)}\le1 .
```

The ordinary real matrix rank of $X$ is bounded by a constant $r$ independent of cut and length. Indeed each retained joint table with its prior weight factors through its Hermitian register space. The retained set is fixed in the cell and both additional scalings are diagonal.

Truncating the binomial series for $`\sqrt{1-z}`$ with $`z=1-X`$ after degree $b$ costs at most $`(1-c/(2C))^{b+1}`$ uniformly, since the absolute nonconstant coefficients sum to one by taking the limit from below at $`z=1`$. Multiply by the separated scale $`\sqrt{C\mu(u)B(v)}`$. Its squared sum across all cells is at most $`2C`$ since each retained endpoint is at most twice its weight. A degree $b$ polynomial in $X$ has rank at most $`\binom{r+b}{b}`$ by expanding in a rank factorization. Extend each cell by zero and add. Taking $`J,b=O(1+\log(N/\delta))`$ sufficiently large gives an approximant to $`\psi=\sqrt P`$ of Frobenius error at most $`\delta/(2N)`$ and polylogarithmic rank on every cut for fixed $`0\lt\delta\lt1`$.

Let $`H_t`$ project the first $t$ sites onto the column space of that cut's approximant. Apply $`H_{N-1}`$ first and proceed **backwards** down to $`H_1`$. Each projection imposes its rank bound and subsequent ones act on the row side of every cut already handled. Telescoping the product against the identity and using contractions gives total vector error below $`\delta/2`$, even without commutation. The output is nonzero. Normalizing costs at most the same error again. Cauchy–Schwarz on the difference of squares then gives whole-word TV at most $`\delta`$.

Successive real matrix factorizations of this one tensor in chronological order give a real scalar train of the claimed widths. Equivalently, each final prefix space is contained in the preceding prefix space tensored with the new letter space, by slicing off that letter. Express bases in those spaces and close the final leg. For $`N=1`$ take the exact root. Extend absent letters by zero. Attaching identity leaves costs at most the observation alphabet size and gives degree at most three. This proves both guarantees with one term.
