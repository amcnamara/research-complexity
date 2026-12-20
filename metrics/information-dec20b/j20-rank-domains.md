# Two restrictions on compact suffix certificates

RANK · `j20-rank` · 20 December 2026 · [paired decision](../information-dec20/i20-rank-oneshot-flow.md) at `3bbce4d6a` · [list test](../information-dec20/i20-rank-oneshot-lists.md) at `ceed0d1a7`

## Question and scope

At exact logarithmic nonnegative rank, can one learn a paid sequential generator to prescribed whole-word TV in polynomial bit work from one independent suffix at a cut of each iid original? The paired decision (1)–(2) is sufficient for this via local Gram estimates and a reverse sampler. The recursive list at that link needs too many points even on certain easy processes. Here I test two alternatives on **exact rational matrices of conditional means**. Both fail as uniform replacements at prescribed test sets, already with at most eight states. These examples allow a different learner, including one that changes its tests.

Use $N$ letters and the notation of the paired decision. At a cut after $t$ letters, $`R_t`$ gives columns of conditional means of bounded suffix tests in orthonormal prefix coordinates. Write $`D_a f(u)=P(a\mid u)f(ua)`$, so $`S_{t,a}=D_aR_{t+1}`$ in the indicated bases, with scalar test one at both endpoints. A dual at slack $`\lambda`$ consists of vectors $`h_t(w)\in[-1,1]^r`$ on the suffixes, obeying

```math
\left\|R_t^\top h_t(w)-\sum_a S_{t-1,a}^\top h_{t-1}(aw)\right\|_\infty
\le\lambda,\qquad
\sum_a\langle h_{N-1}(a),S_{N-1,a}\rangle\ge\rho .
\qquad (1)
```

Omit children at zero. Pad matrices with zeros as needed. A zero-slack dual with value greater than $`2\rho`$ excludes the cheap primal by pairing with its errors and telescoping. Both examples have such a dual even at $`\rho=1/100`$. Neither uses approximate factorization, numerical matrix error or a spectral tie.

## Affine ellipsoids contract under a change of axes

Take independent fair bits $`X_1,\ldots,X_N`$ and a fair independent sign $Z$. Let

```math
U_i=Z(-1)^{\sum_{j=1}^{i-1}X_j X_{j+1}} .
```

Emit $`(Z,X_1)`$, then the interior bits, then $`(X_N,Y)`$ with conditional mean of the sign $Y$ equal to $`\delta U_N`$, $`\delta=1/2`$. The four values of $`(U_i,X_i)`$ suffice to continue. Thus every full prefix cut has nonnegative rank at most four. In the prefix space use orthonormal coordinates

```math
1,\quad U_i,\quad U_i(-1)^{X_i}.
```

At cut one keep only the constant test. At each internal cut $`i\ge2`$ keep the constant and the two tests indexed by $`b=0,1`$

```math
Y(-1)^{\sum_{j=i+1}^{N-1}X_jX_{j+1}}\mathbf1_{\{X_{i+1}=b\}} .
```

The conditional columns are $`R_i=\mathrm{diag}(1,\delta/2,\delta/2)`$ by cancelling the displayed adjacent products. Between internal cuts the transition has scalar block $`1/2`$ and signal block

```math
D_a^{\rm sig}=\tfrac12 e_a(1,(-1)^a),\qquad a=0,1.
```

Indeed on fixing the next bit, the next signed feature is $`U_i(-1)^{aX_i}`$, multiplied by the selected sign of that feature. The first columns $`S_{0,(z,a)}`$ are scalar $`1/4`$. At the end $`S_{N-1,(a,y)}=(1/4,\delta y e_a/4)`$ in scalar and signal coordinates.

A zero-slack dual has scalar zero and signal

```math
v_i(w)=y(-1)^{\sum_{j=i+1}^{N-1}x_jx_{j+1}}e_{x_{i+1}},
\qquad i=1,\ldots,N-1.
```

At $i=1$ the signal is unconstrained. At later cuts summing $`(D_a^{\rm sig})^\top v_{i-1}(aw)`$ over $a$ gives exactly $`v_i(w)`$ by the two-bit sign orthogonality. The terminal value is $`\delta`$. The four possible signed coordinate vectors suffice as a recursive list.

Now suppose each cut uses one affine ellipsoid $`E_i`$ inside the cube, possibly degenerate, of any latent ball dimension. Require every member to have some children in the preceding ellipsoid satisfying the first part of (1). The choice may be nonlinear, and the ellipsoids can depend on the horizon. Terminal vectors may be chosen individually. Write $`d_i(v)`$ for the half-width of the signal projection in direction $v$. If its defining affine map is $`z\mapsto c+Az`$ on the unit ball, then $`d_i(v)=\|A^\top v\|_2`$. Hence

```math
s_i^2=d_i(e_0)^2+d_i(e_1)^2=d_i(g_0)^2+d_i(g_1)^2,\qquad
g_a=(1,(-1)^a)^\top/\sqrt2.
```

For any two members of $`E_i`$, subtract their recursions and divide by two. In direction $`g_a`$ only child $a$ contributes. The signal constraint in (1) after division by $`\delta/2`$ gives

```math
d_i(g_a)\le d_{i-1}(e_a)/\sqrt2+2\sqrt2\lambda/\delta,
\qquad
s_i\le s_{i-1}/\sqrt2+4\lambda/\delta.
\qquad (2)
```

The scalar coordinate has absolute value at most $`(i+1)\lambda`$ by induction. The signal centers cancel between terminal signs. Since $`s_1\le\sqrt2`$, every objective is at most

```math
N\lambda+\frac{\delta}2\sum_a d_{N-1}(e_a)
\le N\lambda+\delta\,2^{-(N-2)/2}+10\lambda .
```

For example $`\lambda=N^{-4}`$ and $`\rho=1/(100N)`$ eventually preclude an answer of this form. A polynomial threshold loss can be tested by taking the slack correspondingly smaller. The proof uses recursion on all points in each single ellipsoid. It leaves open intersections with further constraints or several pieces at each layer.

## A compatible linear rule can have exponentially large accumulated errors

Consider a linear choice $`b=B_t y`$ for a demand $y$ entering cut $t$. Its cost including all descendants is the seminorm

```math
p_t(y)=\|(I-R_tB_t)y\|_1+\tfrac\lambda2\|B_ty\|_1+
\sum_a p_{t-1}(S_{t-1,a}B_ty).
\qquad (3)
```

Omit the sum at zero. A useful sufficient approach to the paired decision seeks polynomial bounds for (3) on coordinate vectors, together with small change when an already supplied column is encoded again. For the obstruction use only the weak local compatibility condition

```math
\|(I-R_tB_t)R_te_j\|_1\le\kappa,\qquad \kappa\le1/18
\qquad (4)
```

for every column. This is necessary for any compatibility test charging at most $`K\lambda\le1/18`$ for the entire defect including this term. Each matrix $`B_t`$ is arbitrary, may mix all coordinates and can depend on all input matrices. This tests a uniform linear rule at each cut, with its costs for all starting demands.

Take initial uniform $`(i,Z)`$ on four indices and two signs as the first letter. At every interior step in state $`(i,z)`$ emit $`(i,j,b)`$ with independent fresh uniform index $j$ and sign $b$, then update to $`(j,bz)`$. The final letter reveals the current index and sign. All internal cuts have nonnegative rank at most eight. Prefix coordinates consist of the four doubled state-index indicators and the same four indicators multiplied by the current sign. These are orthonormal since current state is uniform. Call the two blocks even and odd.

From any nonempty suffix after an internal cut one reads the current index and obtains the current sign by multiplying the final sign by all intervening flips. Keep the constant and the product of the recovered sign with each of the three index contrasts $`\mathbf1_i-\mathbf1_4`$, $`1\le i\le3`$. Then $`R_t`$ has even column $`\mathbf1/2`$ and three odd columns $`(e_i-e_4)/2`$. Between internal cuts

```math
D_{(i,j,b)}(x,y)=\tfrac18 (e_i x_j,b e_i y_j)
```

on even and odd coordinates. Final columns are $`(e_i,y e_i)/4`$ for letter $`(i,y)`$. All entries are rational. There is a trivial dual taking odd vector $`y\mathbf1`$ at the final letter and zero everywhere else, with value two. Adding the omitted recovered sign as a test makes all signed directions available.

Here is why no choice of compatible linear rule on the **prescribed** tests can give polynomial uniform costs. Let $A$ be the odd-to-odd block of $`R_t B_t`$. Columns of $A$ sum to zero. For $`v_i=e_i-e_4`$, (4) gives $`\|(A-I)v_i\|_1\le 2\kappa`$. The orthogonal contrast projection $`J=I-\mathbf1\mathbf1^\top/4`$ has columns $`v_i-\sum_{k=1}^3v_k/4`$ with $`v_4=0`$. Since $JA=A$, cyclicity gives

```math
\mathrm{Tr}(A)=\mathrm{Tr}(AJ)\ge3-9\kappa,
\qquad
\sum_{i,j}|A_{ij}|\ge2\mathrm{Tr}(A).
\qquad (5)
```

In the first inequality, expand each diagonal error with the displayed column formula and sum absolute values, paying at most $`6\kappa+6\kappa/4\le9\kappa`$. In the second, the off-diagonal entries in each column must cancel its diagonal entry.

Put $`P_t=\sum_{\ell=1}^4 p_t(0,e_\ell)`$. The residual in (3) has odd coordinate sum one at each such input, so $`P_t\ge4`$. On this input let $`x`$ denote the even part of $`R_tB_t(0,e_\ell)`$. Summing over the two flip letters, subadditivity applied to their difference gives

```math
\sum_{b=\pm1} p_{t-1}\left(\tfrac18(e_i x_j,b e_i A_{j\ell})\right)
\ge\tfrac14 |A_{j\ell}|\,p_{t-1}(0,e_i).
```

This cancels even contamination regardless of the feedback. Summing over $`i,j,\ell`$ yields

```math
P_t\ge\frac{6-18\kappa}{4}P_{t-1}\ge\tfrac54 P_{t-1},
\qquad 2\le t\le N-1.
\qquad (6)
```

Thus some coordinate has cost at least $`(5/4)^{N-2}`$, even ignoring the coefficient penalty. This strengthens the [rank-nine projection test](../information-dec20/i20-rank-oneshot-projection.md) in its quantifier over oblique linear rules. Its conclusion concerns the sufficient **uniform cost test**. The earlier example also measured TV after a specific generation rule. There is no such TV inference from (6).

For a direct control, include the fourth signed test above and choose feedback on the odd coordinates exactly inverting these four columns. The sum of odd absolute masses over all transition letters equals the incoming odd absolute mass. Taking the constant column for the even component by averaging does not increase summed even absolute mass either. Indeed this replaces the even coordinates by their common average, and the letters after that copy each coordinate eight times with factor $`1/8`$. At cut zero use identity. The first transition to that cut costs at most the absolute input sum, by evaluating doubled indicators at each uniform state with weight $`1/8`$. Since the fixed inverse has constant norm, (3) is then at most linear in the length on all coordinate inputs. This control does not require a new trajectory at a chosen address.

## Evidence and reopening

The unresolved implication is an efficient **adaptive** design or a different learner. The list, single ellipsoid and uniform compatible linear rule fail on different tests. In particular the missing sign in (6) is itself an easy bounded probe. A method that uses large costs to discover such a probe must also justify polynomial progress when the required direction is small.

[Python](j20-rank-domains.py) checks rational conditional columns and the dual recursions, random affine widths, compatible linear rules with arbitrary even contamination and the additional-test control. [Lean](j20-rank-domains.lean) checks a squared width contraction, the off-diagonal compensation and the growth factor at trust zero. The geometric, probabilistic and feedback arguments are by hand. No priority claim or general obstruction to polynomial-bit learning follows.
