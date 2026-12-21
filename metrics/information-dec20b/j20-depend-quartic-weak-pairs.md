# Weak visible pairs preserve the four-spin address exponent

DEPEND · j20-depend-quartic-weak-pairs · 21 December 2026 UTC · start `5b16bbe49`. Hand proof with finite and partial formal checks. Independent verification and priority open.

## Decision and assumptions

In [the signed quartic model](j20-depend-quartic-address.md) `cd862268d` take $`F(x)=n^{-3/2}\sum_{|e|=4}G_e\prod_{i\in e}x_i`$ on $n$ signs with iid standard normals on the distinct unordered quadruples. The target $P$ has density $`e^{\beta F}/Z`$ relative to uniform $U$, with $`\beta=n^{-1/8}`$ and $`Z=\mathbb E_U e^{\beta F}`$. The full disorder is available when designing a list and its weights. The encoder privately chooses a label and sends only its index. The decoder samples from the named law with independent private randomness. The component law may have arbitrary real fields and its own graph, with

```math
 Q(x)\propto \exp(h^\top x+\tfrac12 x^\top J x),\qquad  J=J^\top,\quad J_{ii}=0,\qquad  \max_i\sum_j |J_{ij}|\le1/4.
```

Limits are allowed. Fitting, description and sampling costs are free. For the least list size $`M_*`$ giving whole-word TV at most $`1/8`$, with probability tending to one,

```math
 \lceil\log_2 M_*\rceil=\Theta(n^{15/16}). \qquad (1)
```

The product upper bound of `cd862268d` applies unchanged. The lower bound below in fact gives TV tending to one below a sufficiently small constant times this bit budget. A polynomial improvement would require leaving the stated coupling class. The unrestricted pairwise optimum remains open.

Before testing I knew the product argument and the Poincaré suggestion. I expected equality of exponents provided the mean correction from dependence was uniformly $`o(n\beta)`$. Centered concentration on its own would not bound that correction. A naive absolute summation over one covariance and two unrestricted means also loses too much.

## Derivatives of the single-site odds

For a finite component write $`b_i=\mathbb E_Q X_i`$ and denote the joint cumulants of orders $`r=2,3,4`$ by $`\kappa^{(r)}`$. We need the uniform bounds

```math
 \max_i\sum_{j_2,\ldots,j_r}|\kappa^{(r)}_{i j_2\cdots j_r}|\le C_r,\qquad 2\le r\le4 .\qquad (2)
```

Repeated indices are included. Here is a finite proof. Work on every induced subgraph with arbitrary fields. Define $`H_i=\frac12\ln[Q(X_i=1)/Q(X_i=-1)]`$. Delete $i$ and order its neighbors. In the graph without $i$, shift each earlier neighbor $k$ by $`+J_{ik}`$ in its field and each later neighbor by $`-J_{ik}`$, leaving the current neighbor $j$ unshifted. Write $`H_j^{(i,j)}`$ for the resulting half log odds at $j$. Then

```math
 H_i=h_i+\sum_{j} g_{J_{ij}}(H_j^{(i,j)}),\qquad  g_a(u)=\tfrac12\big(\ln\cosh(u+a)-\ln\cosh(u-a)\big). \qquad (3)
```

Indeed the ratio after factoring out $`e^{2h_i}`$ is the ratio of the partition functions with all neighbor shifts positive versus all negative. Telescope by changing one shift at a time. The ratio for the current change is $`\mathbb E e^{J_{ij} X_j}/\mathbb E e^{-J_{ij} X_j}`$ in the law with site $j$ unshifted, giving (3). Here positive and negative shifts refer to the signs **multiplying** the coupling, which itself may have either sign.

Let $`D_r(f)`$ be the sum of the absolute values of all ordered partial derivatives of $f$ of order $r$ in the fields. By bounded derivatives of $`\tanh`$ and the mean value theorem,

```math
 |g_a'|\le |a|,\qquad |g_a''|\le 2|a|,\qquad |g_a'''|\le 6|a| .
```

For $`D_1,D_2,D_3`$ the chain rule on a term $`g_a(f)`$ gives bounds $`|a|`$ times, respectively,

```math
 D_1(f),\qquad D_2(f)+2D_1(f)^2,\qquad  D_3(f)+6D_1(f)D_2(f)+6D_1(f)^3 .
```

The field shifts are translations with the deleted coordinate ignored. No derivative multiplicity is introduced by a translation. Induct on the graph size in (3), starting from a singleton. Uniform bounds $`D_1(H_i)\le 2`$, $`D_2(H_i)\le 4`$, $`D_3(H_i)\le 40`$ suffice, since

```math
 1+2/4\le2,\quad (4+2\cdot 2^2)/4\le4,\quad  (40+6\cdot2\cdot4+6\cdot 2^3)/4\le40 .
```

Apply the chain rule once more to $`b_i=\tanh H_i`$. Derivatives of order $`r-1`$ of $`b_i`$ are exactly the cumulants of order $r$ by differentiating the finite log partition function. This proves (2), with $`C_2=2`$ sufficient. Only the moment bounds will be used at limits, where they pass by continuity.

## One covariance and two means

Let $T$ denote the symmetric four-linear tensor with entries $`G_e/(24 n^{3/2})`$ at distinct indices and zero otherwise. By (8) of `cd862268d` and a Gaussian union bound we have with probability tending to one

```math
 \|T\|_{\rm inj}\le K/n,\qquad  \max_{i,j,k,l}|T_{ijkl}|\le K\sqrt{\ln n}/n^{3/2}. \qquad (4)
```

Here the injective norm is the supremum on four real unit vectors. Also, simultaneously for every real matrix $C$ with maximum absolute row sum at most two,

```math
 \left\|\left(\sum_{i,j} C_{ij}T_{ijkl}\right)_{kl}\right\|_{\mathrm{op}}  \le K\sqrt{\ln n/n}. \qquad (5)
```

To see this, consider first the $`(2n)^n`$ matrices with one entry $`\pm 2`$ in each row and the rest zero. For any fixed such matrix and fixed real unit vectors $`v,w`$, the scalar contraction against $`v_k w_l`$ is Gaussian of variance at most

```math
 \frac{24}{24^2 n^3}\sum_{i,j,k,l}C_{ij}^2 v_k^2 w_l^2  =\frac{1}{6 n^2}.
```

The factor 24 groups the possible orderings of each quadruple by Cauchy–Schwarz. Take two $`1/4`$-nets of the unit sphere, each of size at most $`9^n`$ by volume comparison. A Gaussian tail and a union bound give half the bound in (5) on both nets and all the displayed matrices, for a sufficiently large constant $K$. Successively replacing the two vectors costs at most half the operator norm. Every matrix in question is a convex combination of the row choices, since each row is in the scaled $`\ell^1`$ ball. Symmetry of $C$ is unnecessary. This proves (5) **before** any covariance or field is selected.

Expanding the fourth moment by its partitions gives

```math
 \begin{aligned}  \mathbb E_Q F-F(b)  &=6\sum_{i,j,k,l}T_{ijkl}\kappa^{(2)}_{ij} b_k b_l  +4\sum_{i,j,k,l}T_{ijkl}\kappa^{(3)}_{ijk} b_l\\[0pt]
 &\quad +3\sum_{i,j,k,l}T_{ijkl}\kappa^{(2)}_{ij}\kappa^{(2)}_{kl}  +\sum_{i,j,k,l}T_{ijkl}\kappa^{(4)}_{ijkl}.  \end{aligned}
```

For the first term apply (5) using (2) and $`\|b\|^2\le n`$. For the other three apply the entry bound in (4). The sums of absolute products multiplying the tensor entries are $`O(n^2),O(n^2),O(n)`$ respectively by (2). In particular

```math
 \sup_Q|\mathbb E_Q F-F(\mathbb E_Q X)|\le C\sqrt{n\ln n}=o(n\beta).\qquad (6)
```

This is where uniform control of the random tensor matters. Bounding the first term entrywise would give $`O(n^{3/2}\sqrt{\ln n})`$.

### An alternative from averaged comparison

After seeing the selector test, SYNTH suggested the following interpolation from [Rebeschini and van Handel, Corollary 2.6](https://arxiv.org/pdf/1308.4117#page=8). See [the prior comparison](j20-synth-quartic-concentration-prior.md) for the tilt argument and the connection to Föllmer. Put $`D=(I-|J|)^{-1}`$ with absolute values taken entrywise. The covariance estimate for a multilinear $g$ is

```math
 |\mathrm{Cov}_Q(X_i,g)|\le\sum_j D_{ij}\mathbb E_Q|\partial_j g| .
```

Here is a direct verification with single-site conditional expectations $`P_j`$ and their average $L$. For $f$ define $`a_k(f)=\max_x|\partial_k f(x)|`$ using the multilinear extension. The expectation $`P_j f`$ is constant in site $j$. For $`k\ne j`$, changing site $k$ changes the conditional law at $j$ by TV at most $`|J_{jk}|`$ since its mean is a hyperbolic tangent. Comparing first the values and then the laws yields $`a_k(P_j f)\le a_k(f)+|J_{jk}|a_j(f)`$. Consequently

```math
 a(L f)\le R a(f),\qquad R=(1-1/n)I+|J|/n .
```

The row sums of $R$ are at most $`1-3/(4n)`$, so the oscillation of $`L^s f`$ tends to zero. Its mean is unchanged. Telescope $`\mathrm{Cov}_Q(X_i,g)`$ as the sum over $`s\ge0`$ of $`\mathbb E_Q[((I-L)L^s X_i)g]`$. The single-site contribution is a conditional covariance. It is bounded in absolute expectation by $`a_j(L^s X_i)\mathbb E_Q|\partial_j g|`$ because a sign has variance at most one. Use $`a(X_i)=e_i`$ and sum the symmetric matrices $`n^{-1}\sum_{s\ge0}R^s=D`$.

Differentiate $`\mathbb E_Q F(b+t(X-b))`$ for $`0\le t\le1`$. Each term is a covariance with $`X_i`$ and the derivative of $F$ at the interpolated point. Applying the bound gives

```math
 \left|\frac{d}{dt}\mathbb E_Q F(b+t(X-b))\right|  \le t\,\mathbb E_Q\sum_{i,j}D_{ij}|\partial_{ij}F(b+t(X-b))|.
```

The diagonal second derivatives vanish. The off-diagonal sums of $D$ are at most $`1/3`$ by the geometric series. For each fixed point $z$ in the real cube $`[-1,1]^n`$ choose $`C_{ij}=D_{ij}\,\mathrm{sign}(\partial_{ij}F(z))`$ off the diagonal and zero on it. Since $`\partial_{ij}F(z)=12\sum_{k,l}T_{ijkl}z_k z_l`$, (5) bounds the sum by $`12K\sqrt{\ln n/n}\,\|z\|^2`$. Integration gives (6) without cumulant estimates. The average of the absolute derivative in the covariance bound is important. Maximizing over a different word for each pair of sites would lose the common point in (5).

## Concentration and the address

The matrix $`J+I/4`$ has spectrum in $`[0,1/2]`$ by the row bound and symmetry, and the shift changes the log weight only by a constant. [Eldan, Koehler and Zeitouni, Theorem 1, (5)–(6)](https://arxiv.org/pdf/2007.08200v2#page=4) imply, for every multilinear $f$,

```math
 \mathrm{Var}_Q(f)\le  2\sum_i \mathbb E_Q\mathrm{Var}_Q(f\mid X_{-i})  \le 2\mathbb E_Q\|\nabla f(X)\|^2 .
```

The second step uses that the conditional slope is $`\partial_i f`$ and a sign has variance at most one. By (4) the pointwise gradient of $F$ has norm at most $`4K\sqrt n`$. Thus $`\mathrm{Var}_Q(F)\le32K^2 n`$ and $`\mathrm{Var}_Q(b^\top X)\le2\|b\|^2`$, including limits. The Poincaré theorem supplies the variance comparison. We used (2)–(5) separately to locate the center.

Put $`w=n^{-3}\binom n4`$. On the simultaneous typical event of (4)–(5) and (9) in `cd862268d`, the event $`E=\{F\ge\beta w/2\}`$ has $P$-mass tending to one. If $`F(b)\lt \beta w/4`$, then (6) gives $`\mathbb E_Q F\le3\beta w/8`$ eventually. Hence $`Q(E)=O(n/(\beta w)^2)=o(1)`$ by Chebyshev. Otherwise $`K\|b\|^4/n\ge F(b)\ge\beta w/4`$ and so $`\|b\|^2\ge c_0n\sqrt\beta`$ for an absolute $`c_0\gt 0`$. The halfspace $`A_b=\{b^\top X\ge\|b\|^2/2\}`$ then has $Q$-mass at least $`1-8/\|b\|^2`$. Its uniform mass is at most $`e^{-\|b\|^2/8}`$ by the sign exponential moment.

Union these halfspaces over all components of the second kind in a list of length $M$, obtaining $`A_*`$. Since $`Z\ge1`$ by Jensen and $`|F(x)|\le Kn`$ on the cube,

```math
 P(A_*)\le M\exp(K n\beta-c_0 n\sqrt\beta/8)=o(1)  \quad\text{if }\ln M\le c_0 n\sqrt\beta/16.
```

Thus $`E\setminus A_*`$ distinguishes the target from every mixture on the list with TV tending to one. This proves (1) since $`n\sqrt\beta=n^{15/16}`$. The same tensor and moment bounds work for every list on the typical event. The contributions of different labels need no independence.

## Scope and verification

The proof uses the same information and error model as `cd862268d`. Adding label-dependent weak interactions preserves both the upper and lower address powers. The lower proof charges the union of all high-mean halfspaces once and allows the mixture weights to be chosen last. For independent instances one may concatenate separate private addresses, with TV cost at most the sum by product coupling. The lower bound concerns a single tensor drawn on the full set of sites. No efficient decoder or direct sum converse is claimed.

The signed row bound in (5) lets the mean comparison handle adaptive choices of the entire graph. Classical comparison as above handles the covariance part of the second proof. Neither a dimension-free Poincaré inequality alone nor the product identity for the mean supplies (6). Reopen for broader interaction classes if there is a replacement for the summed absolute response, or evidence of a lower address power. Independent verification and literature priority open.

[Python](j20-depend-quartic-weak-pairs.py) compares 1344 exact cumulants including repeated sites against recursively differentiated odds on mixed-sign graphs, zero couplings and large field ratios. It also checks 500000 signed row selections at five common evaluation points. [Lean](j20-depend-quartic-weak-pairs.lean) at trust zero checks the derivative bound recursion, the finite row inequality, the weighted bias combination and the separation threshold with standard axioms. The Gibbs identities, concentration, probability estimates and final theorem are hand proofs.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-quartic-weak-pairs.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-quartic-weak-pairs.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
