# Arbitrary overlapping subset thresholds

Use the [fixed seed](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/result.md#the-claim-and-its-witnesses) and let $`t\ge1`$ and $`\sigma\gt0`$ be fixed. Each observer $`j\in[t]`$ is supplied with at most $`m-\sigma k`$ bits. Each bit is constant or has the form

```math
[\,|A\cap x|\ge b\,],\qquad
A\subseteq\mathbb F_m,\quad 1\le b\le |A|. \qquad (5)
```

There is no bound on how many supports use the same position. The answer $`F_j`$ is any increasing Boolean function of the supplied bits. Assume also an increasing control $g$ with $`g\le h`$, computed by a positive circuit of polynomial size in the ambient length $n$.

**Claim.** There is a single winner and loser as in [(3)](colors.md#the-comparison) with $`G=g`$ zero on both, at every sufficiently large length. In fact each winning witness used in (2) will be an actual polynomial image.

## Select a short list from each vector

Delete the constants. For one observer let $q$ count the positions **not** supplied as singleton wires. At least $`m-q`$ slots are wires. Hence

```math
q\ge\sigma k,\qquad
\#\{\text{slots with } |A|\ge 2\}\le q-\sigma k. \qquad (6)
```

Wire repetitions can only improve the second inequality. Retain the subscript $j$ on $q$ when needed.

Fix a sufficiently small constant $`u\gt0`$ for [background extraction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background). Use an independent product background $R$ of density $u$. Write $`D=\lceil C\ln m\rceil`$ with $C$ sufficiently large depending only on $u$. Call a slot short when $`|A|\le D`$. For each unwired position $x$ give it charge

```math
\sum_{A\ni x,\ 2\le |A|\le D,\ b=1} \frac1{|A|}
```

with multiplicity. The total charge is at most $q$ by (6), so at least $`q/2`$ unwired positions have charge at most two. Call them eligible. On such a position take the test $`J_x(R)`$ requiring that **every** short OR containing $x$ hits $R$ elsewhere. This test reads at most $`2D^2`$ bits, excluding $x$, since each occurrence costs at least $`1/D`$.

Under the product law its success probability is at least a constant $`v\gt0`$. In detail, the events of hitting $`A\setminus\{x\}`$ are increasing, so the probability of their conjunction is at least the product of their probabilities, as in [Aldridge v2, Lemma 4](https://arxiv.org/pdf/1801.08590v2#page=2). For two increasing functions the covariance is nonnegative by induction conditioning on the last bit, since both conditional means are increasing functions of that bit. Iterating gives the stated product inequality. Set

```math
M_u=\sup_{d\ge2} -d\ln(1-(1-u)^{d-1})\lt\infty .
```

The expression tends to zero, and the charge bound gives $`v=\exp(-2M_u)`$. This handles arbitrarily many shared arguments.

Draw disjoint lists $`H_j`$ of common length $`h_0=\lfloor\sigma k/(4t)\rfloor`$, in observer order, uniformly without replacement among that observer's remaining eligible positions. Use independent randomness from the sampling experiment below. At least $`q_j/4`$ choices per draw remain, so for every field point

```math
\Pr[x\in H_j]\le 4h_0/q_j . \qquad (7)
```

For **each fixed realization** of the lists, each list has expected passing fraction at least $v$, thus probability at least $`v/2`$ of passing fraction at least $`v/2`$. Those events too are increasing. All occur with probability at least $`(v/2)^t`$. Eligibility and the law of the lists were specified without observing the mask.

## Embed once and keep the order of sampling

Use [the embedding, (5)–(7)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/embedding.md) for these tests with the row count in [(1)](colors.md). We spell out which of its conclusions are used. Sample a sufficiently large fixed number $L$ of independent uniform polynomial images $`Y_i`$, independently of $R$. Set $`U=\bigcup_i Y_i`$. With probability $`1-o(1)`$ the [overlap estimate](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/overlap.md) and [private set construction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/controls.md#preserving-long-private-sets-over-a-background) give $X$, one witness $`W_i`$ per row and the private sets in [(4)](colors.md#the-form-used-for-the-seed). Resolve all those choices as functions of the original images and background only. On failure use empty witnesses for estimates.

Apply one independent uniform invertible affine map to all these objects, denoting the relabelled sets by primes. This preserves $h$ by postcomposition. The [incidence estimate](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/incidence.md) and embedding give, with probability at least a constant $`\kappa\gt0`$, at least $a$ retained rows with choices

```math
x_{ij}\in K'_i\cap H_j,\qquad J_{x_{ij}}(R')=1 \qquad (8)
```

for every observer. The constants are uniform over the lists. The proof of the embedding works for every sufficiently large subset of each successful row, hence allows the indicated choice of witnesses **before** applying the map. We only use (8), so we need no constancy of surrounding bits on an interval. Averaging over the lists preserves the lower bound $`\kappa`$.

## Where an unweighted threshold could fall

We will compare $`W'_i`$ with $`N_f`$ for $`j=f(i)`$, using the relabelled version of (4). A slot can fall only if it contains $`x_{ij}`$. Wires cannot fall by eligibility and short ORs cannot fall by (8). Any other short slot that falls needs at least **two** points of $`W'_i`$ in its support. For a long slot that falls we must have

```math
|A\cap W'_i|\ge b\gt |A\cap N_f|\ge |A\cap R'| . \qquad (9)
```

The product law of $`R'`$ implies $`|A\cap R'|\ge u|A|/2`$ simultaneously for every long slot except with probability $`o(1)`$. Indeed the lower tail is at most $`\exp(-u|A|/8)`$, summable over at most $`tm`$ slots for $`C\gt24/u`$. Hence (9) requires $`|A|\le 2k/u`$ and more than a fraction $`u/2`$ of its support in the witness.

For each row and nonsingleton slot declare an exceptional intersection if

* it is short and contains at least two points of $`W'_i`$, or
* $`D\lt |A|\le 2k/u`$ and $`|A\cap W'_i|\gt u|A|/2`$.

The witness can depend on the **entire** background and all the sampled images. It need not be a uniform polynomial. Conditional on these objects before relabelling, however, any ordered pair of distinct points of the field has uniform distinct inverse images. Writing $`d=|A|`$ and $`Z=|A\cap W'_i|`$, we have

```math
\mathbb E[Z(Z-1)\mid R,Y_1,\ldots,Y_L]
=\frac{d(d-1)|W_i|(|W_i|-1)}{m(m-1)}
=O(d^2/k^2). \qquad (10)
```

Thus the probability of exception is $`O(D^2/k^2)`$ on short slots and $`O_u(1/k^2)`$ on long ones, since in the second case $`Z(Z-1)\ge u^2d^2/8`$ on exception for large $m$. This alone could leave exceptions among order $m$ slots.

## Only exceptions containing a selected private point matter

The original relabelled rows $`Y'_i`$, unlike $`W'_i`$, still have the uniform polynomial image law. For every tested support with $`d\le2k/u`$ and every row, simultaneously except with probability $`o(1)`$,

```math
|A\cap Y'_i|\le M,\qquad M=\lceil\ln m\rceil . \qquad (11)
```

Indeed $`M\le c`$ and any $M$ evaluations at different arguments are independent uniform values. The probability of at least $M$ hits is at most

```math
\binom{k}{M}(d/m)^M\le (O_u(1)/M)^M ,
```

which beats a union bound over $`Ltm`$ choices. This also bounds distinct hits.

Expose the experiment except for the random lists, **without conditioning on (8)**. On (11), for every exceptional slot in row $i$ of observer $j$, the chance its support meets $`Y'_i\cap H_j`$ is at most $`4Mh_0/q_j`$ by (7). This is the point where we use the private point's membership in the original row. By (6), (10) and a union bound, the probability that (11) holds and there is any such meeting is at most

```math
\sum_{j=1}^t L q_j\cdot O_u(D^2/k^2)\cdot
  \frac{4Mh_0}{q_j}
=O_{t,L,u,\sigma}\!\left(\frac{(\ln m)^3}{k}\right)=o(1). \qquad (12)
```

The opposite orders of exposure in (8) and (12) refer to the same product experiment. The $`q_j`$ cancellation covers both nearly all wires and no wires. In particular we imposed no incidence bound on the high thresholds.

## One outcome with all the comparisons

For the auxiliary control, conditional on $`R'`$ use [the positive transfer estimate (11)–(12)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md) at density $u$ on the circuit $`z\mapsto g(R'\cup z)`$. Its size is polynomial in $n$, so $`\log n=o(c)`$ suffices for that estimate with fixed $L,u$. The conditional law of $`U'`$ is the required union law, since both original laws are invariant under each fixed affine map and independent. For an independent product mask $`R''`$ of density $u$ we obtain

```math
\Pr[g(R'\cup U')=1]\le
\Pr[h(R'\cup R'')=1]+O(m^{-2})
\le m^c(2u)^s+O(m^{-2})=o(1). \qquad (13)
```

Here choose $u$ initially small enough using $`c\log m=O(k)`$. The bound uses $`g\le h`$ on the full cube.

Consequently the positive probability in (8) survives all the exceptions above. Fix that outcome. On **every** $`N_f`$, the vector supplied to observer $`j=f(i)`$ dominates the vector on $`W'_i`$, by the fall analysis and (12). Its increasing readout gives (2). The control is zero on all these inputs by (13). Now (3) gives the claim.

The estimate concerns increasing readouts. A short OR can register a change from zero to one, and dense threshold supports can also gain on the losing input. No equality of data vectors is asserted.
