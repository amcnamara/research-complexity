# The exact functional and its error budget

**SHARE · reuse.** Work on all tournaments on $n$ labels with one independent Boolean comparison per unordered pair. A column $W$ fixes every win of a vertex or the three comparisons of an oriented triangle, and any further comparisons of either sign. Use no extension variables. Drop contradictions, remove repeated literals and merge equal columns even across labels. For arbitrary real coefficients write

```math
F=\sum_W c_W W,\qquad
T=\#\{W:c_W\ne0\},\qquad M=\sum_W |c_W|.
```

The new requirement is $`\|1-F\|_\infty\le\epsilon`$ on **all** orientations, in particular $`\epsilon=1/3`$. There is no requirement that the contribution of a particular label preserve a given selector's choice. All signed laws below have total mass one. Write $`V(Y)=\sum_x|Y(x)|`$ for their absolute mass, with no factor of one half.

## What follows from a fixed functional

Suppose $`\max_W |Y(W)|\le \gamma`$. Pairing with $`1-F`$ yields

```math
\gamma M\ge 1-\epsilon V(Y). \qquad (1)
```

The exact positive tolerance for this **norm estimate** is $`\epsilon\lt 1/V(Y)`$. The supremum of $`Y(e)`$ over all errors of sup norm at most $`\epsilon`$ is exactly $`\epsilon V(Y)`$, by choosing $`\epsilon`$ times the sign on each atom. For $`\epsilon=1/V(Y)`$ that residual can even be realized as $`1-F`$ when support and mass are unrestricted. Every atom is an allowed refined column because every tournament has some violation. This does not give an inexpensive approximation. Likewise, if $Y$ kills each member of a proposed support, the contradiction from the norm estimate needs the very same strict inequality.

## Cost of the reviewed law

Use the [review of the first quadratic logarithmic bound](https://github.com/amcnamara/research-complexity/blob/499b4c7c01a23efe920cc08283def77f3d4a9c78/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seven/review.md) at `499b4c7c01a23efe920cc08283def77f3d4a9c78`, SHA-256 `8bdbea4ea78e6497e75c46be892395d5faaa29e6b892c2d3312c424a4a9fc149`. Its placement uses a uniform leading $m$-set $B$, $`m=2^d`$ as in the pin, with $`k\ge2`$ available covering rows. It assigns a signed law $`\mu_B`$ to its internal edges, deletes winner atoms, points all cross edges out of $B$ and appends an independent uniformly ordered tail. Denote the resulting law by $`Y_0`$. Its internal inverse sign expansion assigns moments $`a_{B,H}`$ to characters $`\chi_H`$, for $H$ a set of edges in $B$.

For precision the threshold in (1) for this law is the reciprocal of the following **exact finite sum**. With $`e=\binom m2`$,

```math
V(Y_0)=\frac{2^{-e}}{\binom nm}
\sum_{|B|=m}
\sum_{\substack{x\ \mathrm{on}\ B\\[0pt] x\ \mathrm{winnerless}}}
\left|\sum_{H\subseteq\binom B2}a_{B,H}\chi_H(x)\right|. \qquad (2)
```

Indeed two distinct sets of equal size cannot both beat their complements. The choice of leading block is therefore visible in the resulting tournament. Tail averaging does not reduce the absolute mass either. In (2) the pin's membership procedure gives zero on rejection and the moment of the indicated marked permutation law on acceptance. The fixed-block law used before averaging has the corresponding single summand with factor $`2^{-e}`$. There is no need to evaluate exponentially many entries to decide whether $`1/3`$ works.

**A large negative event.** Count whether some vertex has exactly $`m-1`$ losses. Every outside vertex has at least $m$ losses. Inside, the event says that a vertex is a sink of $B$, and at most one such vertex exists. On each specified sink event, deleting winners leaves the signed value unchanged. Indeed its intersection with a specified winner is covered by two rows and has mass zero by the pin's marginal agreement and first-rank cutoff.

Here is the explicit magnitude from [the pinned gap construction](https://github.com/amcnamara/research-complexity/blob/7dc259d7786f0365906407946d239a1175225214/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-peak/gaps.md). At one marked vertex the low difference prescription gives

```math
P_1(z_0,z_1)=\sum_{j=0}^{m/2-1}\binom m{j+1} z_0^{m-1-j}(z_1-z_0)^j .
```

The coefficient of $`z_0^{m-1}`$ corresponds to the last rank. The alternating binomial sum is $`1-(-1)^{m/2}\binom{m-1}{m/2}`$ by Pascal's rule. Divide by $m$ for a specified vertex and sum over the $m$ mutually exclusive sinks. Thus for $`4\mid m`$ the event has signed value $`1-D`$ with $`D=\binom{m-1}{m/2}`$. Its complement has value $D$. In particular

```math
V(Y_0)\ge 2D-1=\binom m{m/2}-1,\qquad
\frac1{V(Y_0)}\le\frac1{\binom m{m/2}-1}. \qquad (3)
```

This upper bound on tolerance also holds for each deleted fixed block. At $`m=64`$ the signed value of the specified sink before summing agrees with the reverse-star check in the review. The rank parameter of the asymptotic pin is much larger. Its absolute mass bound for exact identities cannot be carried to constant error by (1). Neither can the exact zero test from its fixed block. This calculation targets the **specified** completion of the gap law. It gives no universal lower bound on the variation of other completions or other functionals.
