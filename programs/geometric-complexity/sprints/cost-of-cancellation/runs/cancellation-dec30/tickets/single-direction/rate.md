# A large gap forces spread perpendicular to every line

**Consequence after arbitrary redesign.** Fix one size in the [one-direction theorem](ends.md). Assume $W$ is also semialgebraic, $\dim U\ge1$, and arbitrarily fine finite nets admit width at most $r$. Let $r(W)$ be the least full width. Let $`B_r(\eta)`$ be the infimum of transverse radii over all finite $\eta$-nets, all width at most $r$ witnesses and all affine lines in $U$. Use Euclidean distances. Each witness and its line may depend on the entire net.

If $r(W)\gt 2r+2$, there is a rational $\alpha\gt0$ such that

```math
 B_r(\eta)=\Theta(\eta^{-\alpha})\qquad(\eta\downarrow0).                \qquad (11)
```

The lower bound holds on **every** such net. The matching upper optimizes the net too. Thus a single successful sequence with transverse radii $`\eta^{-o(1)}`$ gives a full witness at width at most $2r+2$. If $r(W)\le r$ restriction immediately bounds $`B_r`$. In the intermediate range $r\lt r(W)\le 2r+2$ the theorem does not decide boundedness at budget $r$.

## Quantifying over lines and finite menus

Adapt [the fixed-list mesh argument](../finite-diameter/mesh.md) at `6f1ef588c3cd80fb4a1dee7e9e9d72e1b6391693`. By compression in [the proof](ends.md#reduce-the-labels-before-taking-limits) take $`N=2^r`$ labels $`z_j`$ and columns $`g_{xj}\in[0,1]^r`$, each coordinate normalized to have maximum zero or one. Choose a unit vector $v$ and impose

```math
 \|z_j-(z_j\cdot v)v\|_2^2\le R^2 .
```

Translations have already been removed. No condition is placed on $`z_j\cdot v`$. For fixed data let $S\subseteq W$ be the set of prices at which some $f\ge0$ satisfies

```math
 f\cdot g_{xj}=\max_l w\cdot z_l-w\cdot(x+z_j)
 \qquad(x\in X,\ 1\le j\le N).
```

For this fixed list the rows can be bounded by $`\max_{w\in W}\|w\|_2(\max_x\|x\|_2+2\max_j\|z_j\|_2)`$ using the normalized columns and setting unused coordinates to zero. Hence $S$ is compact. Interpolation gives a witness on all of $S$. This bound on rows need not be uniform across lists.

Let $b(\eta)$ be the infimum of $R\ge0$ for which such an $S$ comes within distance $\eta$ of every price in $W$. This is a finite real first-order description, including lower-bound and approximation conditions for the infimum. Its number of variables is independent of menu length. [Tarski–Seidenberg in Coste, Theorem 2.6](https://perso.univ-rennes1.fr/michel.coste/polyens/SAG.pdf#page=29) gives a semialgebraic graph. In particular, unbounded axial coordinates cause no problem for this step. As in the mesh argument,

```math
 b(\eta)\le B_r(\eta)\le b(\eta/2).
```

Compression on a finite net gives the first inequality. For the second take a finite $\eta/2$-net inside any qualifying $S$ for $\eta/2$ and approach the infimum. If $b$ stays bounded along a sequence, the same is true of $`B_r`$ at twice the mesh, contradicting the hypothesized gap by the one-direction theorem. Thus $b\to\infty$.

For completeness, the graph of $u=1/b(\eta)$ near zero lies in the zero set of a nonzero polynomial. Otherwise at some graph point all nonzero polynomials of a finite sign description would keep their signs on a neighborhood, impossible for a graph. Take their product. At a root with $\eta,u\gt0$, a largest monomial in absolute value must have some other monomial within a fixed factor, by cancellation. There are only finitely many pairs and each comparison holds on a semialgebraic subset of the line, a finite union of points and intervals. One pair therefore works throughout a sufficiently small interval at zero. Their $u$ exponents differ because distinct powers of $\eta$ alone cannot stay comparable. Comparing the two monomials gives $`u=\Theta(\eta^\alpha)`$ with rational $\alpha$, positive since $u\to0$. The two inequalities give (11).

Where $X$ spans $U$, choose $c\gt0$ below the lower constant in (11). On every sufficiently fine net, for **every** realizable row list and **every** chosen axis there is a violation of [the transverse balance bound (9)](cylinder.md) at $`R=c\eta^{-\alpha}`$. It is witnessed with at most $2r+1$ rows including the anchors. Here $T\gt0$ because feasibility at some finite radius precludes any violation with $T=0$. The small sublist and the decomposition may depend on the rows and axis. This supplies no single sublist that defeats independent redesign on it.

## Fixed-contrast fractional prices

Use the author budget $`r_*(n)`$ from [the finite construction (28)](../dense-mixtures/contraction.md) at `a0c320a9119cef4bd00340f5f7f9a1380935db55` with the quadratic allowance in [mesh (4)](../finite-diameter/mesh.md). Its order for $0\lt\delta\le1/128$ is

```math
 O\left(n^{(3+\log_2 7)/2}\log^2(2n)\right).
```

The construction sees the list before choosing the addition. At each size with $`r(W)\gt2r_*(n)+2`$, every width $`r_*(n)`$ witness at resolution $`O_n(2^{-b})`$ needs radius $`2^{\Omega_n(b)}`$ even around its best line. The [earlier projected size bound](../finite-diameter/mesh.md#apply-this-at-the-finite-fractional-budget) also gives $`2^{O_n(b)}`$ as an upper bound on dyadic parameter grids, conditional on that finite construction. The lower bound uses only finite feasibility and the assumed gap. The constants and exponent may depend on the size.

Consequently a near-cubic lower bound $`n^3/\log^c n`$ for fixed $c$ on the full box would require this transverse growth at each sufficiently large size where that bound holds. Conversely, subexponential transverse radius in depth along some fine sequence at this budget for every large size would preclude such a lower bound. The finite control by itself supplies no such sequence.
