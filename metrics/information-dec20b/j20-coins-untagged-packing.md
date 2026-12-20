# The pair coefficient matrix must lose its normalized nuclear norm

**COINS · j20-coins-untagged · 20 December 2026.** In the [untagged experiment](j20-coins-untagged.md) at `33bfbb239` suppose sublinear worst-length conversation achieves vanishing joint input-report TV. Split the sites into two arbitrary deterministic groups $L,R$. Form a rectangular matrix for each input

```math
A_{ij}(X)=\sqrt n\,\widehat g_X(\{i,j\}),\quad i\in L,\quad j\in R .
```

Then, writing $`s_j`$ for singular values and $`\|\cdot\|_*`$ for their sum,

```math
\frac1n\mathbb E\|A\|_*\to0,\qquad \frac1n\mathbb E\sum_{s_j\le K}s_j^2\to0\quad\text{for every fixed }K\gt0 .\qquad (1)
```

These two conditions are equivalent because $`\sum s_j^2\le n C^2`$. In one direction use $`s^2\le Ks`$ below the threshold. In the other use Cauchy–Schwarz below it and $`s\le s^2/K`$ above. The result is uniform over public splits by choosing a worst sequence. The full symmetric pair matrix with zero diagonal has the same conclusion, since the directed restriction to a fair random split, padded with zeros, averages to one quarter of that matrix. The converse restriction follows by contraction. Parallel block diagonal composition concatenates the spectra, hence gives site-weighted averages with unchanged entries. A common scalar rescaling multiplies nuclear norm by its absolute value. Orthogonal changes of bases preserve both quantities. Adding a matrix of Frobenius norm $`o(\sqrt n)`$ changes normalized nuclear norm by $`o(1)`$.

There is no bound on the input information in the matrix, or on how the interacting parties select their messages. In particular a moving matching with coefficients of order $`1/\sqrt n`$ on linearly many pairs is ruled out if its matrix consists of those entries. Even if the matrix contains additional entries, a matching with nonvanishing normalized absolute sum is ruled out by testing against its signed partial permutation matrix, of operator norm one. The matching can depend arbitrarily on the input.

## Premises and proof outline

Use iid fair input signs $X$, potential labels $W$ after independent crossover with fixed $`0\lt q\lt1/2`$, and observation $Y$ after independent fair erasures to zero. Write $`\rho=1-2q`$ and $`\sigma=\sqrt{1-\rho^2}`$. The bounded density of the target $Z$ relative to this reference preserves all proper projections given each input. It is therefore $`1+\chi(y)\mathbb E[g_X(W)\mid X,Y=y]`$, with $`|g_X|\le C`$ and $`\chi`$ the blank parity sign. The hats use the conditional orthonormal products of $`(W_i-\rho X_i)/\sigma`$. Alice sees $X$, Bob sees $Y$ and outputs the simulated report $`Z'`$. Independent public and private coins are free. Only input and report are scored.

The [tensor test](j20-coins-untagged-tensor.md) at `ae5e7652b` excludes correlation with every diffusely weighted short menu. The [response prediction lemma (2)](j20-coins-untagged-derivative.md#a-response-vector-on-independent-observations) at `0720b6bf7` supplies such menus for a **vector** of transcript derivatives on independent observations. We apply it to just the left group after independently probing the right group. A packing argument below shows that a menu predicting probe images would already detect pair matrices. All menu constructions here are existence arguments without computational guarantees.

Work along any subsequence. Pass further so the expected squared singular mass divided by $n$ below each positive integer threshold converges to $`m_K`$. Write $`m=\lim_K m_K\le C^2`$. A quantity is negligible below if its absolute value has zero $`\limsup_{K\to\infty}\limsup_{n\to\infty}`$ on this subsequence. All length limits first fix the positive integer $K$. A sublinear budget or a bound uniform in length may depend on $K$. Our goal is $`m=0`$.

Write $`B=B_K(X)`$ for the part of $A$ retaining singular values at most $K$ and discarding the rest. We use operator norm $`\|\cdot\|`$, Frobenius norm $`\|\cdot\|_F`$ and the entrywise inner product. Thus $`\|B\|\le K`$, $`\|B\|_F\le C\sqrt n`$. The following tail estimate is important since small and large singular values may coexist.

```math
\limsup_n \frac K n\mathbb E\|A-B\|_*\le m-m_K .\qquad (2)
```

For any fixed integer $`J\gt K`$, charge $`K s`$ to $`s^2`$ on $`(K,J]`$ and to $`K s^2/J`$ above $J$. Then let $J$ grow.

## Short menus and random images

Fix a public subset $I$ of sites, possibly chosen by fresh independent coins. Write $`L'=I\cap L`$, $`R'=I\cap R`$. Fix bounded local functions $`a_i(X_i),b_j(X_j)`$ with a common bound independent of $K$. Set

```math
D_{ij}(X)=a_i(X_i)B_{ij}(X)b_j(X_j),\qquad (i,j)\in L'\times R'.
```

Thus $`\|D\|\le c K`$, $`\|D\|_F\le c\sqrt n`$ for a fixed $c$. Suppose a menu of matrices $F$ on this rectangle can use $I$, fresh public coins and $`X_{I^c}`$ as parameters. Let its cardinality be $`\exp(o(n))`$ uniformly and $`\|F\|\le c K`$. Then

```math
\mathbb E\max_F|\langle D,F\rangle|/n\quad\text{is negligible}. \qquad (3)
```

Indeed with $A$ replacing $B$ this follows at each fixed $K$ from [the tensor test (2)](j20-coins-untagged-tensor.md#quantities-and-statement), choosing a maximizing index from the input. Include the local factors for all assignments in the coefficient array. The uniform operator bound on $F$ bounds every row and column squared norm, hence every slice energy at fixed $K$. As in [the hardwired extension (7)](j20-coins-untagged-derivative.md#orthogonality-and-edits), fix outside pairs for applications of [the selected-direction theorem](j20-synth-directions.md) at `982cda858`. Both active legs lie in $I$. The tensor proof's lower-order probes also use only active sites and the same advice. The edit and TV estimates are unconditional. Replacing $A$ by $B$ costs at most a constant times the left side of (2) by trace duality, since multiplying $F$ by the two diagonal factors and padding with zeros preserves an $`O(K)`$ operator bound.

Let $z$ now be a fresh vector of independent centered bounded real variables on $`R'`$ with common variance $`v\gt0`$, with bounds and variance fixed. A menu of vectors $p$ on $`L'`$ of norm at most $`M\sqrt n`$ for fixed $M$ can use the same parameters **and the full probe** $z$. With cardinality still $`\exp(o(n))`$ uniformly,

```math
\mathbb E\max_p |\langle Dz,p\rangle|/n\quad\text{is negligible}. \qquad (4)
```

Here is a packing proof. Fix $`\epsilon\gt0`$ and hardwire all the menu parameters except $z$. Assume $`M\gt0`$. Call a possible matrix $D$ good if the probe has probability at least $`\epsilon`$ of giving a maximum normalized absolute inner product at least $`\epsilon`$. Choose $`\eta\gt0`$ so small that $`M^2(v+1)\eta\le\epsilon^2/2`$. Consider good matrices with pairwise absolute inner products at most $`\eta n`$.

For any fixed pair of such matrices, including the diagonal for concentration, the inner product of their images differs from $`v\langle D,D'\rangle`$ by at most $`\eta n`$ except with probability $`2\exp(-c_{K,\eta} n)`$. Apply [Rudelson and Vershynin, v3, Theorem 1.1](https://arxiv.org/pdf/1306.2872v3#page=2) to $`D^\top D'`$ whose operator norm is at most $`c^2K^2`$ and Frobenius norm at most $`c^2 K\sqrt n`$. The subgaussian hypothesis holds by boundedness. This is a fixed-matrix estimate before choosing the probe. Use a union bound for any subexponential number of fixed candidates.

On the simultaneous event the normalized image vectors $`Dz/\sqrt n`$ have squared norm at most $`H=vc^2+\eta`$ and pairwise absolute inner products at most $`(v+1)\eta`$. A single $`p/\sqrt n`$ can have absolute inner product at least $`\epsilon`$ with at most $`2M^2H/\epsilon^2`$ of them. Indeed orient their signs towards that vector and sum. For $r$ such vectors Cauchy–Schwarz gives

```math
r^2\epsilon^2\le M^2(r H+r^2(v+1)\eta).
```

If the vector menu size is bounded by $`N_n`$, we cannot have $`\lceil(2+4M^2 H/\epsilon^3)N_n\rceil`$ such candidates for large $n$ at fixed $K$. For that many the union bound applies, and the expected fraction reached by any menu vector would be at most $`\epsilon/2+o(1)`$, contrary to goodness. Thus a maximal separated list is itself subexponential. Include also the possibility of the matrix itself when testing a list member. For a good matrix with squared norm at least $`\eta n`$ there is a list member with absolute inner product at least $`\eta n`$, by maximality. We may reduce $`\eta`$ if needed so the squared norm condition always holds on good matrices, since $`\mathbb E_z\|Dz\|^2=v\|D\|_F^2`$ and goodness implies $`v\|D\|_F^2\ge\epsilon^3 n/M^2`$.

Use the list as a matrix menu in (3), determined before $z$. Good matrices have negligible probability in the two limits. For every matrix the second moment over $z$ of the maximum in (4) is bounded by $`M^2 v c^2`$, independent of $K$. On other matrices apply Cauchy–Schwarz above threshold $`\epsilon`$ and then send $`\epsilon`$ to zero. This proves (4).

## Derivatives of the conversation

Define the score, with zero on blanks in each factor, by

```math
U_i(y)=2\mathbf1_{\{y_i\ne0\}}(y_i-\rho X_i)/\sigma,\qquad V(y)=n^{-1/2} U_L(y)^\top B U_R(y).
```

For every family of tests $G$ bounded by one available to Alice given her input and arbitrary sublinear conversation, we have

```math
\mathbb E[G V(Y)]\quad\text{negligible}. \qquad (5)
```

The tests and conversations may vary with $K$ and $n$. As in the one-site calculation let $`\nu`$ be uniform on the three letters and $`P_i`$ the positive row given $`X_i`$. For fixed label contrasts $`e(y)=\mathbf1_{\{y=c_1\}}-\mathbf1_{\{y=0\}}`$, $`f(y)=\mathbf1_{\{y=c_2\}}-\mathbf1_{\{y=0\}}`$ for $`c_1,c_2\in\{\pm1\}`$, set

```math
r_{ij}=\sqrt n\sum_{s,t}\nu(s)e(s)\nu(t)f(t)\mathbb E[G\mid X,Y_i=s,Y_j=t].
```

Use $`a_i=3P_i(c_1)U_i(c_1)`$ and $`b_j=3P_j(c_2)U_j(c_2)`$ with the scalar notation for the local score. By centering given the input it suffices to show negligible expectation of $`n^{-1}\sum_{i,j}a_i B_{ij}b_j r_{ij}`$ for each of the four choices.

Take fresh independent flags with probability $`\delta`$ small and fixed, giving $I$. Construct auxiliary observations with row $`\nu`$ on $I$ and $`(P_i-\delta\nu)/(1-\delta)`$ elsewhere, preserving the actual observation law after averaging. The conversation and test ignore the flags. Let $`r_{ij}^I`$ use the same formula conditioning also on $I$ when both sites are flagged. Then uniformly over inputs,

```math
\mathbb E_I\frac1{\delta^2 n}\sum_{i\in L',j\in R'}(r_{ij}^I-r_{ij})^2=O(\delta).
```

For detail, expand the mean test given $X,Y$ on orthogonal product supports under the original row, at fixed $X$. The two contrasts act by bounded linear functionals killing constants, so only supports containing both indices matter. Every additional coordinate is conditioned on its flag, which contracts squared norm of a centered function by $`u=O(\delta)`$ and keeps zero mean over that flag, as in [the one-site estimate (5)](j20-coins-untagged-derivative.md#passing-to-the-actual-observation). This preserves orthogonality between different supports after removing the two tested sites. The pair itself cancels from the difference. A support of size $`s\ge3`$ is charged at most a constant times $`s(s-1)u^{s-2}\le6u`$ for $`u\le1/2`$, and the starting squared energy is at most one.

Insert both flags into the sum of interest and divide by $`\delta^2`$. Since $`\mathbb E_I\|D\|_F^2\le c^2\delta^2 n`$, changing to the flagged derivatives costs $`O(\sqrt\delta)`$. It remains to bound $`\mathbb E\langle D,r^I\rangle/n`$ at fixed $`\delta`$.

In the auxiliary experiment hardwire the uniform right letters $`Y_{R'}`$, and take $`z_j=f(Y_j)`$ in (4). Conditional on flags and outside input these are independent probes, of variance $`2/3`$. Put

```math
w_i=\sqrt n\,\mathbb E[G e(Y_i)\mid X,I,Y_{R'}],\qquad i\in L'.
```

Then $`r_{ij}^I=\mathbb E[w_i z_j\mid X,I]`$, hence the desired quantity is $`\mathbb E\langle Dz,w\rangle/n`$. Also $`\|w\|^2\le n`$ by orthogonality on the independent left letters.

For any fixed clipping threshold $M$, the clipped entries $`[w_i]_M`$ have a predictor $p$ of entry bound $M$ and vanishing expected squared error divided by $n$, using exactly the menus permitted in (4). Indeed the left letters are independent of the active input and the outside letters can be sampled locally given hardwired $`X_{I^c}`$. Apply [the derivative prediction lemma (2)](j20-coins-untagged-derivative.md#a-response-vector-on-independent-observations). If $f$ were not injective, include the extra right-letter randomness among the public parameters by using an independent tape to sample the right letters conditional on $z$ after the probe is drawn. Here $f$ already distinguishes the three letters. The predictor's independent menu coins can be fixed as parameters before $z$. Its prediction error times $`Dz`$ is negligible by Cauchy–Schwarz. Formula (4) handles the predicted terms.

To remove clipping **uniformly in the iterated limit**, fix a smaller spectral threshold $J$ and form $`D_J`$ from $`B_J`$. For $`K\ge J`$,

```math
\limsup_n\mathbb E\|(D-D_J)z\|^2/n\le c' (m_K-m_J).
```

Thus its contribution against the clipping error is bounded in limsup by $`\sqrt{c'(m-m_J)}`$. Each entry of $`D_J z`$ has uniformly bounded fourth moment depending on $J$ by the row norm bound and independence. At most $`n/M^2`$ entries of $w$ exceed $M$ in magnitude. Cauchy–Schwarz on that set, then on the fourth moments, bounds the remaining normalized contribution by $`O_J(M^{-1/2})`$. First choose $J$ large, then $M$. This finishes the flagged estimate for every fixed $`\delta`$. Letting $`\delta`$ decrease proves (5).

## Transferring the score through the edits

At each fixed $K$ the score change $`\Delta=V(Z')-V(Y)`$ has an estimator available to Alice at additional sublinear worst cost, accurate up to a term tending to zero in probability. Here the bound on the operator norm replaces the lower-degree induction in [the tensor argument (5)–(7)](j20-coins-untagged-tensor.md#the-edit-induction).

Indeed only $`o(n)`$ letters are edited in probability by [the empirical loss bound](j20-coins-untagged.md#hidden-scores-and-edited-sites). Write $`a,b`$ for the old left and right score vectors and $`a',b'`$ for the new ones. Form

```math
E_{ij}=B_{ij}(a'_i b'_j-a_i b_j).
```

Then $`\|E\|_F^2/n`$ vanishes in probability by the bounded row and column norms, bounded letters and edit count. The sum of squares of all row sums divided by $n$ also vanishes. The row sums are $`a'_i(B(b'-b))_i+(a'_i-a_i)(Bb)_i`$. The first vector has norm $`o(\sqrt n)`$ in probability by the operator norm. The second uses an edited set of rows of vanishing fraction, and the original $`(Bb)_i`$ have uniformly bounded fourth moments at fixed $K$ by independence given the input. Truncate their squares to bound the mass on any vanishing fraction of rows. Column sums work identically.

Independently sample each site with probability $p$, estimating $`\Delta`$ by the sum of $`E_{ij}/(\sqrt n p^2)`$ over pairs with both sites sampled. The estimator is unbiased given both words. Its conditional variance is $`(p^{-1}-1)^2\|E\|_F^2/n`$ plus $`p^{-1}-1`$ times the sum of the two normalized row and column quantities, by expanding the independent centered sampling weights. Choose $`p\to0`$ sufficiently slowly that the variance tends to zero in probability and $`np\to\infty`$. Bob sends both old and new letters on the public sample with an abort above $`2np`$ sites, and also the simulated parity. Conditional Chebyshev and the vanishing abort probability give the claimed estimator.

Now $`V(Y)`$ has fourth moment bounded independently of $K$ by the bilinear moment bound in [the tensor proof](j20-coins-untagged-tensor.md#hidden-score-and-moment-controls), using $`\|B\|_F\le C\sqrt n`$. Target fourth moments are bounded by density, and second moments agree exactly with the reference for $`n\gt4`$ by proper projections. Thus $`\Delta`$ is tight in the iterated limit. Take a continuous cutoff $`0\le l\le1`$ equal to one on $`[-H,H]`$ and zero outside $`[-2H,2H]`$. By (5) applied to the estimator composed with $`t\mapsto t l(t)/(2H)`$, and replacing the estimate by $`\Delta`$ via bounded continuity and the reference moment bound,

```math
\mathbb E[V(Z')^2 l(\Delta)] = \mathbb E[V(Y)^2 l(\Delta)] + \mathbb E[\Delta^2 l(\Delta)] + o(1)
```

in the iterated limit. As in [the derivative proof](j20-coins-untagged-derivative.md#orthogonality-and-edits), the left side is at most the reference second moment up to negligible excess. Truncate the square before using TV and bound the tail with the fourth moment of $`|V(Y)|+2H`$ on the cutoff. Taking $H$ large shows that $`\Delta`$ tends to zero in probability in the two limits by tightness and Cauchy–Schwarz.

Finally apply (5) with the simulated parity. Truncation, vanishing shift and TV give negligible $`\mathbb E_{\mathrm{target}}[\chi(Z)V(Z)]`$. The reference term vanishes because each tuple misses a parity bit. In the perturbation term the masks average independently given $X,W$, leaving precisely $`\mathbb E\langle A,B\rangle/n=\mathbb E\|B\|_F^2/n`$. Thus $`m=0`$, proving (1).

## Controls and scope

A direct target control has halves of size $m$ and arbitrary permutations $`\pi_X`$ from the input. With $`\zeta_i=X_i(W_i-\rho X_i)/\sigma`$ put

```math
g_X(W)=\tfrac12\,\mathrm{sign}\sum_{i\le m}\zeta_i\zeta_{m+\pi_X(i)} .
```

Take zero at ties. Testing the matrix against the signed permutation with signs $`X_i X_{m+\pi_X(i)}`$ gives $`\sqrt n/2`$ times the conditional absolute first moment of the indicated sum. That moment has order $`\sqrt n`$ by variance and fourth moment of independent centered bounded terms given the input. Therefore (1) fails regardless of how the permutation is chosen. Unlike the public graph argument this permits a different graph for every input, even when the list of possibilities has exponential size.

Conversely take two matrices on halves of size $`k^4`$. An identity and a block diagonal matrix with $`k^2`$ constant blocks of size $`k^2`$ and entries $`1/k`$ have identical row and column norms, all one. Only the second has vanishing normalized nuclear norm, because its nonzero singular values are $k$ with multiplicity $`k^2`$. This is a control on the matrix criterion. It makes no feasibility claim about prescribed Fourier arrays. Indeed a public low rank test with spread slices still falls under the earlier tensor obstruction. Reopening the unrestricted comparison requires treating diverging singular values with no short public description and higher-order terms. In particular (1) alone cannot imply simulation. A third-degree obstruction can have no pair coefficients at all. Take independent variables $`\zeta_i`$ in pairs and half the sign of the sum of products of three independent within-pair differences per six-site group. Flipping an untouched pair in each group preserves any fixed two sites and negates the sum, so all pair coefficients vanish. The group sum divided by $`\sqrt n`$ has constant variance and bounded fourth moment. Its expanded bounded-degree polynomial is detected by the [graph test](j20-coins-untagged-graph.md).

**Checks.** [Python](j20-coins-untagged-packing.py) verifies 1744 mixed flagged derivatives, 72984 image cap tests and 4158 spectral cuts. Of 69904 cyclic sign probes across lengths 4, 8, 12 and 16, 24328 satisfy the simultaneous threshold in that test. An initial expectation of a good probe at every tested length failed at 8 and 12, where none meet the quarter threshold. The asymptotic concentration step fixes its constants before increasing the length. [Lean](j20-coins-untagged-packing.lean) checks the Gram sum identity, diagonal and off-diagonal bound, cap arithmetic and flag power inequality using `propext`, `Classical.choice` and `Quot.sound`. Packing selection, spectral and probability arguments are handwritten. Prior exposure included the parent derivative and tensor proofs. The bounded operator prediction and then the spectral escape test were recorded before their respective checks. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-untagged-packing.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-untagged-packing.lean)
```
