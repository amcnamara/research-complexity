# Transferring a gate event on one common mask

Use the laws and signs of the [partition argument](kernel.md). At a hidden position write $`Y^+`$ for offering both signs, and $`Y^-`$ for offering neither. The circuit in the question receives $`Y^+`$ only. We use $`Y^-`$ to describe a test of what the known positions already force. Both words use the **same** mask and the same known signs.

## A rectangle where the witness can depend on one side

Fix $`1\le w\le d=\lfloor K/2\rfloor`$, take weight one through level $d$ in the signed kernel, and put

```math
M=\sum_{j=0}^{w}\binom dj,\qquad
q_*=\max_{|S|=d-w+1} r_S,\qquad
\theta^2=8^w M q_* .
```

Consider a rectangle $`U\times V`$. Suppose **either** Alice can select at most $w$ positions from her own input alone such that every $`y\in V`$ disagrees on at least one selected known sign, **or** Bob can select at most $w$ known positions from his input alone with the analogous guarantee against every $`x\in U`$. The selected positions need not be communicated. Then

```math
|T(U,V)|\le\theta\sqrt{\nu(U)\pi(V)} .
\qquad (13)
```

This works with an arbitrary mask law independent of the signs. For a partition into $L$ such rectangles, both inequalities (2) of the partition argument hold with $`\theta`$ in place of $`\Delta`$. This prices the list in terms of $d$ rather than the ambient number $N$ of positions.

**Proof.** Write $W$ for the selected set. At any pair there is some $`i\in W`$ with $`x_i y_i=-1`$. Among the summands with $`|S\setminus W|\le d-w`$, every toggle of $i$ stays in range, including the total cutoff $`|S|\le d`$. Hence these summands cancel. To deal with the remaining summands expand the selector at $`H=S\cap W`$ as

```math
\mathbf1_{|S|-|H|\gt d-w}
=\sum_{D\subseteq H} c_S(D),\qquad
c_S(D)=\sum_{J\subseteq D}(-1)^{|D|-|J|}
\mathbf1_{|S|-|J|\gt d-w} .
```

Indeed the coefficient of the indicator indexed by $J$ in the expanded sum is zero unless $J=H$, by the binomial identity. We have $`|c_S(D)|\le2^w`$ for $`|D|\le w`$, and the coefficients vanish when $`|S|\le d-w`$.

In the case where Alice selects, write $`U_D=U\,\mathbf1_{D\subseteq W(x)}`$. The signed integral is a sum over $`D\subseteq S`$, $`|D|\le w`$, $`d-w\lt |S|\le d`$, of

```math
c_S(D)\mathbb E_\nu[U_D x_S]\mathbb E_\pi[V y_S].
```

The sum of squares of the row factors over these pairs is at most $`\sum_D\nu(U_D)\le2^w\nu(U)`$ by Bessel at fixed $D$. The sum of squares of the column factors is at most $`M q_*\pi(V)`$ by Bessel in the normalized column system. Each $S$ is repeated at most $M$ times and $`r_S\le q_*`$. Apply Cauchy–Schwarz. When Bob selects, replace $V$ by $`V_D`$ and leave $U$ alone. The two bounds become $`M\nu(U)`$ and $`q_* 2^w\pi(V)`$. This proves (13) in either direction.

This selection argument adapts the inclusion–exclusion in [Sheshadri, version 2, section 3.2, Lemma 10](https://arxiv.org/pdf/2608.07611v2#page=15), a comparison suggested by the supervisor. Here the cancellation is for signs on positions with a uniform conditional law given the whole mask. There is no product assumption on the mask, no term-count bound, and no independence between the two rails of a position.

## A simultaneous one-sided consequence

Let $`G_1,\ldots,G_m,F`$ be monotone DNFs on the rails, each term involving at most $w$ positions. They can share arbitrary terms. Let $A$ be the singleton event that all $`G_j`$ hold and $F$ fails. Then

```math
\sqrt{\nu(A)}
\le
\sqrt{\Pr[\forall j,\ G_j(Y^+)=1,\ F(Y^-)=0]}
+\sqrt{m+1}\,\theta .
\qquad (14)
```

On the complementary column event first split off $`F(Y^-)=1`$. Bob has a term on known signs and all rows in $A$ must disagree somewhere on it. On the remaining columns use the first failed $`G_j(Y^+)`$. Alice has a satisfied term for this $`G_j`$ on her row. Some position in it must be known and opposite, since both signs are offered at stars. This gives at most $m+1$ rectangles, so apply (2) with (13). In particular if $F$ is identically false, (14) is a direct simultaneous transfer to the starred input in the question.

For a uniform linear number of stars, $`q_*\le(1-h/N)^{d-w+1}`$. For $w/d$ a sufficiently small fixed positive constant, $`\theta`$ is exponentially small in $d$ since $`M\le 2^{dH_2(w/d)}`$ when $`w\le d/2`$. Thus for linear $K$ the transfer uses a common mask for the conjunction of even $`2^{\gamma N}`$ tests for small enough $`\gamma\gt0`$. With probability one on the left, the failure probability on the right is at most $`(m+1)\theta^2`$ by the stronger full-row version of (2). No erasures are added between tests.

The same argument applies to [proof pieces](reuse.md). In (7), after sending the output set and picking the first failed piece, Alice already has a list of at most $w$ positions witnessing disagreement against every column in that rectangle. Use (13) instead of sending the ordinary rails. In the reverse protocol Bob's list contains only known positions. Thus one can use $`L\le q\sum_{j=0}^q\binom sj`$ and $`\theta`$ for either direction. No bound on the number of earlier outputs available at a stop is needed.

## Why both gates cannot generally receive stars

[Sheshadri, Theorem 8](https://arxiv.org/pdf/2608.07611v2#page=12) transfers a width $w$ DNF difference at $202w$-wise independence by **reducing** the density on independent indicators. Besides the failure of independence of complementary rails, there is a directional problem. Even for the fully uniform singleton law there is no analogous bound of the form

```math
\nu[G=1,F=0]\le 2^{O(w)}\Pr[G(Y^+)=1,F(Y^+)=0]+o(1)
\qquad (15)
```

at a fixed positive star rate, even with consistent terms only.

Take $`N=w2^w`$ and $G$ constantly true. Let $F$ ask for an all-plus block among $`2^w`$ disjoint blocks of length $w$, using the plus rails. The left side is $`(1-2^{-w})^{2^w}\to e^{-1}`$. For independent stars of probability $`p\gt0`$ the failure probability on the right is

```math
\left(1-((1+p)/2)^w\right)^{2^w}\le\exp(-(1+p)^w).
```

For a uniform mask of size $`h=\lfloor\eta N\rfloor`$ use $`p=\eta/2`$ and a uniform ordering of the positions. Conditional on the independent star count being at most $h$, adding stars up to $h$ can only decrease failure, and that count event has probability at least one half for large $N$ by Markov's inequality. Thus the bound changes by at most a factor two. The example defeats (15) even if the mask is permitted to maximize $F$. If a comparison chooses a particular mask to **preserve failure**, that is a different quantifier.

So (14) controls a collection of required true tests and the absence of a witness for the forbidden test using only **known** positions. Replacing $`F(Y^-)`$ by $`F(Y^+)`$ would be needed for a direct charge of that gate difference on the starred circuit. The example rules out that step. It gives no polynomial solution of the original robust acceptance problem.
