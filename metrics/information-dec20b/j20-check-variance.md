# Adaptive variance after deleting rare outcomes

CHECK · `j20-check-variance` · 20 December 2026. **Confirmed** [COINS (1), (4), (11)](j20-coins-untagged-variance.md) at `eefa45829`. Exposure before opening included the title, ticket, [first-degree check](j20-check-derivative.md) `933565256` and [interactive failures](j20-synth-directions.md#how-interaction-breaks-selection) `982cda858`. This review is retrospective. I recorded the excess-square, lattice, flag and sparse-support tests before trying them. The maximum version of (4) and the pointwise energy bound already imply (11).

## Variables and scope

Keep the parent's notation. For at most $n$ independent sites with fair signs $X$ and fixed positive ternary rows $`p_{X_i}`$ on $Y$, condition the protocol on independent parameters $L$ including tapes. Its deterministic leaves $T$ are rectangles and number $`\exp(o(n))`$ uniformly. Allow a normalized pruned law $Q$ retaining $`1-o(1)`$ of the original law $P$ by arbitrary fractional deletion. Pick $`v_i(y)`$ from $`X,L,T`$ centered under $`p_{X_i}`$ and put

```math
B_i=\max_y |v_i(y)|,\quad \sum B_i^2\le Cn,\quad D=\frac1n\sum_i\mathbb E_{p_{X_i}} v_i^2,\quad W=b(X,L,T)+\frac1{\sqrt n}\sum_i v_i(Y_i).
```

With $`\mathbb E_Q W^2=O(1)`$ and the maximum orthogonality condition below,

```math
\mathbb E_Q\mathrm{Var}_Q(W\mid X,L,T)\ge\mathbb E_Q D-o(1).
```

Thus an additional upper budget $`\mathbb E_Q W^2\le\mathbb E_Q D+o(1)`$ forces the conditional mean to vanish in second norm. Without that budget adaptive signs can convert a negligible fraction of sites into a fixed shift as at `982cda858`. Independent groups concatenate by adding energies before normalization with joint transcript length sublinear in total size. This variance lemma does not itself extract a panel from a protocol. The scored law in the intended experiment is joint input and report, integrating out actual observations. Auxiliary disclosures in this proof do not strengthen that TV requirement.

## Which orthogonality is needed

Append independent flags given the original record, with probabilities $`\delta l_i(Y_i)`$, $`l_i(y)=1/(3p_{X_i}(y))`$. Independently draw $t$ uniformly on $`[a,2a]`$ and disclose each site with probability $t$ into $R$, for small fixed $`a,\delta\gt0`$. Denote the flagged set by $I$, put $`J=I\setminus R`$, $`F=(X,L,T,I,t,R,Y_R)`$, and erase $`X_J`$ from $F$ to get $`F^-`$. All selections and pruning precede these experiments. For every $`F^-`$-measurable list of $`\exp(o(n))`$ vectors of norm at most one assume

```math
\mathbb E_Q\max_c\left|n^{-1/2}\sum_{i\in J,y} c_i(y)p_{X_i}(y)v_i(y)\right|=o(1).
```

For uniformly bounded arrays centered given each letter with a subexponential menu given $L$, this follows by trying all leaves, entries and vectors before imposing any leaf under $P$. Indeed $`X_J`$ are then independent fair given the remaining parameters without $T$, and centering given the observation cancels each mean. Hoeffding gives exponential tails at fixed threshold since the squared ranges sum to $`O(1/n)`$. Boundedness permits transfer to $Q$. This is an aggregate estimate even when selection is interactive.

**Sparse supports.** Fix any diverging $`M_n`$. At most $`k=\lfloor Cn/M_n^2\rfloor`$ sites have $`B_i\gt M_n`$. Include a half-net of the unit sphere on every support of at most $k$ sites in $J$, taking zero on empty supports. The list has size at most $`1+\sum_{j=1}^k\binom nj5^{3j}=\exp(o(n))`$ and uses no hidden signs. The maximum controls at least half the Euclidean norm of the tested vector restricted to the actual large sites in $J$. The norm is bounded, so its second moment vanishes. Given the original record, every site belongs to $J$ with probability at least $`\delta(1-2a)/3`$. The row floor therefore gives

```math
\mathbb E_Q\frac1n\sum_{i:B_i\gt M_n}B_i^2=o(1).
```

This for every diverging threshold implies (11) by diagonalization. Testing a single vector instead of the maximum would lose this inference.

## Retaining energy on a large subspace

Before pruning, conditional on $F$, the undisclosed letters have product law $`\pi`$ restricted to Bob's side of the leaf. The product uses uniform rows on $J$ and adjusted rows $`(p_x-\delta/3)/(1-\delta)`$ elsewhere. The restricted law $`\mu`$ and $`\pi`$ are both given by $`F^-`$, since Alice's side is satisfied and only the observation restriction remains. The expected divergence to $`\pi`$ is bounded by transcript entropy. Outside a negligible event use a common $`o(n)`$ bound, valid also on typical retained records by domination. Given $F$ the pruned law $`\mu'`$ deletes $`o(1)`$ conditional mass on typical records by Markov. It may depend on $`X_J`$.

Write $U$ for the concatenated centered orthonormal site coordinates under $`\pi`$, bounded in each two-dimensional block. For any orthogonal projection $A$, under $`\pi`$ the squared projected norm deviates from its rank by any fixed fraction of $n$ with exponentially small probability. The diagonal site blocks are independent bounded summands. For cross blocks randomly bipartition sites, retaining left-to-right terms. Their average over partitions equals one quarter the cross sum and the absolute value is bounded by $`Cn`$ by operator norm. A linear deviation forces a linear deviation on a positive fraction of partitions. At fixed partition and fixed left coordinates the right side is a centered sum of independent blocks with total squared ranges $`O(n)`$ since the coefficient vector has norm $`O(\sqrt n)`$. Hoeffding suffices. This bypasses the scalar independence condition of [Rudelson–Vershynin v3, Theorem 1.1](https://arxiv.org/pdf/1306.2872v3#page=2), which the parent's component split also respects.

Binary divergence and bounded squared norm transfer the projected expectation to rank plus $`o(n)`$ uniformly. Remove the spectral spaces of $`\mathbb E_\mu UU^\top`$ outside $`[1-\eta,1+\eta]`$ and the mean direction. Their combined dimension is $`o(n)`$ for fixed $`\eta\gt0`$.

Here is a separate proof of the rare-event protection. For any orthonormal list $`h_j`$ of length $k$, put $`Z_j=h_j^\top U`$. For small absolute $`\lambda\gt0`$ depending only on the floor,

```math
\mathbb E_\pi e^{\lambda\sum_{j\in B}Z_j^2}\le C^{|B|}.
```

Indeed integrate a standard Gaussian vector against the linear form with coefficients $`\sqrt{2\lambda}\sum_{j\in B}G_j h_j`$. The product subgaussian bound from Hoeffding costs $`\exp(C_0\lambda\|G\|^2)`$ before Gaussian averaging. Thus by expanding the product of $`1+\exp(\lambda(Z_j^2-H))`$,

```math
\mathbb E_\pi\exp\!\left(\lambda\sum_{j=1}^k(Z_j^2-H)_+\right)\le(1+Ce^{-\lambda H})^k .
```

For arbitrary events $`E_j`$ of $`\mu`$-mass at most $`\alpha`$, Jensen applied after dividing by the likelihood ratio gives

```math
\sum_j\mathbb E_\mu Z_j^2\mathbf1_{E_j}\le k\left(\alpha H+C e^{-\lambda H}/\lambda\right)+D_{\rm KL}(\mu\Vert\pi)/\lambda .
```

Choose $H$ large then $`\alpha`$ small for bracket below $`\eta/2`$. Greedily removing orthogonal directions each violating the rare energy bound $`\eta`$ removes only $`o(n)`$ directions. This reasoning permits arbitrary dependence among the projections. Denote the remaining projection by $A$ and the exceptional one by $B$. Both can be selected from the unpruned laws alone, for instance by fixed choices for each finite table at each length. Under $`\mu'`$, covariance compressed to $A$ differs from identity there by $`O(\eta)+o(1)`$ in operator norm. Split deletion weights at the square root of their mean, using the rare energy bound on the high part and Cauchy–Schwarz for the mean change.

## Disclosures and clipped directions

Let $`S=(\delta\sqrt n)^{-1}\sum_{i\in I}v_i(Y_i)/l_i(Y_i)`$. Given $F$, write $`S,W`$ as constants plus forms in $U$ with coefficients $`s,w`$, bounded in norm at fixed $`\delta`$. Put $`b_*=\mathrm{Cov}_{\mu'}(U,W)`$. The negative derivative of the expected posterior variance with respect to independent disclosure probability is the sum of one-site reductions with the other sites disclosed at that probability. This follows by differentiating each Bernoulli parameter separately. For still-undisclosed sites the expected sum of reductions acquires a factor $`1-t`$. Integration gives

```math
\mathbb E_Q\sum_{i\notin R}\mathrm{Var}_Q(\mathbb E_Q[W\mid F,Y_i]\mid F)\le\mathbb E_Q W^2/a,\qquad \mathbb E_Q\|b_*\|^2=O(1/a).
```

The second estimate uses one-site Cauchy–Schwarz. This controls the actual covariance vector even after pruning.

The vector $s$ lives on $J$ and its inner products with known unit directions have the form (4) up to fixed factors by uniformity of flagged rows. A half-net gives $`\mathbb E_Q\|Bs\|=o(1)`$ on typical records, hence also second-mean decay. On excluded records use Cauchy–Schwarz with the disclosure bound. We may further restrict to conditional variance of $W$ below a large constant with arbitrarily small integrated loss. The good-good term is controlled by compressed covariance. For the cross term, center $`(Bw)^\top U`$ under $`\mu'`$. Its second moment is bounded by the conditional variance cutoff and the good part's bound. Clip at fixed height sufficiently large that its tail has $`\mu`$-probability at most $`\alpha`$, using closeness to $`\mu'`$. Pairing with $`(As)^\top U`$ costs $`O(\sqrt\eta)`$ for this change by rare energy and Cauchy–Schwarz. With the clipped factor one may revert to $`\mu`$ at vanishing cost by bounded second moment of the good form.

For a list known before revealing $`X_J`$, round the coefficients of $`Bw`$ in a fixed orthonormal basis of $B$ independently and without bias to mesh $`\gamma/\sqrt n`$. Expected squared error of the form under $`\mu`$ is at most $`\gamma^2\mathbb E_\mu\|U\|^2/n=O(\gamma^2)`$. Thus a deterministic grid point suffices. For rank $`k=o(n)`$ the bounded coefficient ball enlarged by one rounding step per coordinate contains at most $`[C_\delta(1+\sqrt{n/k}/\gamma)]^k`$ points by cube volume, using one point at zero rank. Discretize the $`O(\sqrt n)`$ intercept to mesh $`\gamma`$ and clip each function. This entire list has sublinear log size. Each resulting $f$ gives a known vector $`A\mathbb E_\mu[Uf]`$ of bounded norm. Apply maximal (4), then send $`\gamma`$ and $`\eta`$ to zero at fixed state cutoff before removing the cutoff. This proves $`\mathbb E_Q|s^\top(b_*-w)|=o(1)`$.

The baseline $`s^\top w`$ is the sum of the selected row variances over $J$ divided by $`\delta n`$. Its expectation equals $`(1-\mathbb E t)\mathbb E_Q D+o(1)`$. Indeed truncate to $`B_i\le M`$, try every transcript at fixed $`X,L,t`$ before enforcing the leaf under $P$, and apply Hoeffding to the inclusion indicators. Transfer the bounded comparison to $Q$ and use (11) at fixed $`a,\delta`$.

## Removing a flag

Under $Q$ condition on $F$ except the flag of site $i$. Write $p$ for its conditional flag probability, $`r_j,w_j`$ for the conditional means of $`v_i,W`$ at flag value $j$. The conditional expectation of the difference of the two site covariances in (10), before dividing by $`\sqrt n`$, is exactly

```math
(1-p)r_0(w_0-w_1).
```

Indeed inverse weighting recovers the original mixed moment minus the original mean of $`v_i`$ times $`w_1`$. Subtracting the ordinary conditional covariance cancels both mixed moments. Under the zero-flag law set $`u=l_i/(1-\delta l_i)`$. Then $`w_1-w_0=\mathrm{Cov}_0(u,W)/\mathbb E_0u`$. This leaves only unflagged expectations, with denominator uniformly bounded below. Disclosed sites cost zero.

The sum of expected marginal divergences of undisclosed coordinates from their adjusted product rows is $`o(n)`$. Without $T$ it is bounded by the pruned joint divergence $`o(1)`$ via chain rule and product tensorization. Adding $T$ costs at most its entropy. At unflagged sites row centering gives baseline mean $`O(\delta B_i)`$. Pinsker for $`B_i\le M`$ and (11) above that threshold give average unflagged squared mean $`O(\delta^2)+o(1)`$ after taking length first. Apply Cauchy–Schwarz with the disclosure bound for $u$ to obtain limsup total error $`O(\delta/\sqrt a)`$. Therefore the expected conditional variance given $F$ is at least $`(1-\mathbb E t)\mathbb E_QD-O(\delta/\sqrt a)-o(1)`$ in the iterated limit. Removing disclosures and flags increases expected conditional variance. Send $`\delta`$ to zero before $a$.

## Controls and evidence

A generic covariance test uses $k$ uniform ternary sites with a mixture replacing the word by all positive with probability $`1/k`$. Its divergence to product is at most $`\log3`$ by convexity. The standardized sum has variance $`5(1-1/k)/2`$. Deleting precisely the excess atom and normalizing restores variance one. Thus a vanishing deleted mass can change an individual directional variance by a constant.

[Python](j20-check-variance.py) also checks 13,392 flag identities with 4,800 nonzero corrections and 6,480 cells with posterior zeros. [Lean](j20-check-variance.lean) verifies the sparse inclusion inequality, excess bound and signed subtraction at trust zero with standard axioms. Parent Python and five Lean checks replayed. Archive comparison covered conditional covariance, disclosure and thresholded squares. Probability and asymptotic steps are handwritten. No higher-order application or priority verdict.

```sh
python3.13 -B metrics/information-dec20b/j20-check-variance.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-variance.lean)
```
