# An unrestricted criterion using one component at a time

DEPEND · `cr-two-marks`. Hand proof for arbitrary real visible quadratic Gibbs laws, all cross terms allowed. Same setting as [counts.md](counts.md) at `332d02e3e0857b3c96ee097344009e6690e6cab2`.

A cell is a pair of parities. Write $A$ for uniform measure on the words, $`U_c`$ for uniform measure on cell $c$, and $`P=\sum_c p_c U_c`$ with $`p=(9,3,3,1)/16`$ in order $`++,+-,-+,--`$. Fix $`\epsilon=1/100`$. Write $`K_n`$ for the minimum list length at **at most** this error. If component limits are allowed the conclusions are unchanged.

## The test

For $`h\ge1`$ and one normalized quadratic component $q$ record four numbers

```math
 b_c(q,h)=\sum_{z\in c}\min(q(z),hA(z)).
```

Do not renormalize. Missing mass matters. Put

```math
 D_n(h)=\min_{b\in\overline{\mathrm{conv}}\{b(q,h)\}}\sum_c(p_c-b_c)_+
 =\max_{a\in[0,1]^4}\left(a\cdot p-\sup_q a\cdot b(q,h)\right). \qquad (6)
```

The second form follows by finite-dimensional bilinear minimax on the compact convex sets, choosing the larger of zero and the deficit in each coordinate. The inner optimization refers only to one Gibbs law. No efficiency for solving it is asserted. The maximizing test may be symmetric in the middle two cells by swapping blocks and averaging.

Uniformly for $`1\le h\le n`$, with absolute constants at the assigned error,

```math
 \frac{4h}{9}(D_n(h)-\epsilon)_+\le K_n\le
 C n\left((h/n)^{1/3}+(D_n(h)-\epsilon)_+\right). \qquad (7)
```

In particular, along any sequence of growing lengths,

```math
 K_n=o(n)\quad\Longleftrightarrow\quad
 \text{there exists }1\le h_n=o(n)\text{ with }D_n(h_n)\le\epsilon+o(1). \qquad (8)
```

Equivalently $`K_n=\Theta(n)`$ on all large lengths if and only if there exist fixed $`0\lt\gamma\le1`$ and $`\delta\gt0`$ such that $`D_n(\gamma n)\ge\epsilon+\delta`$ eventually. For necessity here take $`\gamma`$ small enough in the upper bound of (7). In (8) one may take $`h_n=\sqrt{nK_n}`$ in the forward direction. These tests handle irregular sequences and a limiting deficit **equal** to the assigned error.

## Proof of (7)

**Necessary.** Given a feasible list, cap every normalized component before weighting. The set where any cap is used has $A$-mass at most $`K_n/h`$ by the union bound. On its complement the list is unchanged. The total deficit to $P$ there is at most $`\epsilon`$ since the original list is normalized. The deficit on the exceptional set is at most its $P$-mass, at most $`9K_n/(4h)`$. Summing within each cell can only decrease the positive part of the deficit. This proves the lower bound. The cap here is on individual **unweighted** densities, unlike the cap in (2).

**Constructing the list.** Put $`\eta=(h/n)^{1/3}`$ and $`D=D_n(h)`$. We may assume both $`\eta`$ and $`(D-\epsilon)_+`$ are less than $`\epsilon^2/200`$ by using the linear-size upper bound otherwise. Choose a finite convex combination of actual profiles with deficit $`d\le D+\eta`$. Its vector $b$ gives the subprobability template $`T=\sum_c b_c U_c`$.

For each list slot choose an independent component from this combination and multiply its spin coordinates by a uniformly random word of positive parity in both blocks. These permutations act transitively within each cell. They preserve quadratic scores by changing signs of coefficients. The expected **capped** law is $T$. With $k$ slots and their equal-weight average $`T_k`$ of capped laws,

```math
 \mathbb E\lVert T_k-T\rVert_1
 \le\left(\mathbb E\sum_z A(z)\big((T_k(z)-T(z))/A(z)\big)^2\right)^{1/2}
 \le\sqrt{h/k}. \qquad (9)
```

Indeed a capped density $f$ has $`f^2\le h f`$ and integral at most one. Take $`k=\lceil h/\eta^2\rceil`$ and freeze a realization with absolute error at most $`\eta`$. The actual normalized mixture $`Q_k`$ of those same slots dominates $`T_k`$ pointwise. There is no free random permutation during generation. The selected signs are part of each prechosen component.

**Recovering the exact error.** If $`d\le\epsilon-2\eta`$, this list suffices. Otherwise set $`\lambda=1-(\epsilon-2\eta)/d`$. Some cell $c$ has $`p_c-b_c\ge d/4\ge\epsilon/8`$. We have

```math
 0\lt\lambda\le(2/\epsilon)((D-\epsilon)_++3\eta)\le\epsilon/25.
```

Under $`U_c`$ take a union $F$ of $`O_\epsilon(1+n\lambda)`$ count pairs of total probability at least $`8\lambda/\epsilon`$. Indeed the joint count window of [the upper bound](counts.md#one-list-of-linear-size) has $`O(n)`$ pairs and conditional mass above one half in every cell, by Chebyshev and $`U_c\le4A`$. Take a sufficient number of its heaviest pairs using their average as a lower bound on the average of the chosen ones. Set $`R=U_c(\cdot\mid F)`$. It is a mixture in closure with one label per chosen pair. Everywhere in that cell $`\lambda R\le(p_c-b_c)U_c`$. Therefore

```math
 \sum_z\min(P(z),(1-\lambda)T(z)+\lambda R(z))
 \ge (1-\lambda)(1-d)+\lambda=1-(1-\lambda)d.
```

Scaling the old template loses at most the scaling fraction of its overlap. All added mass fits under the target. Substitute $`T_k`$ at loss at most $`\eta`$, then replace by $`Q_k`$ at no loss. Finite penalties for $R$ can use the remaining $`\eta`$ of slack. The final law is normalized, so its missing overlap is exactly its TV error. The total label price is at most

```math
 \lceil h/\eta^2\rceil + O_\epsilon(1+n\lambda)
 =O_\epsilon(n(\eta+(D-\epsilon)_+)).
```

This argument avoids a hidden assumption that one can approximate the target to vanishing TV using a vanishing fraction of the usual list. Only a small mass in one deficient cell is required.
