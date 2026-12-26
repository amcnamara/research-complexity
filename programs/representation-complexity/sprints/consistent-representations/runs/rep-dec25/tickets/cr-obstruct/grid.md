# How much a path amplitude must change at fixed count

**COINS · cr-obstruct · simulation · 26 December 2026.** The original complete Boolean path counter forces a tradeoff on **every** exact sum of compatible real squares. With polynomially many edges, redistributing a count between two parts of the input produces exponentially many linearly independent arrays of amplitudes. In particular, no vector of functions of the count alone works at polynomial cost, even with arbitrary functions, unlimited degree, a redesigned common tree and DAG sharing. The variation itself can be cheap. This leaves [Open Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) open.

## A finite grid

Let $g$ assign an arbitrary real vector with finitely many entries to each pair of integers $`0\le a,b\lt 2N`$, with $`\lVert g(a,b)\rVert^2=a+b`$. Write $D$ for the rank with row $a$ and column $`(b,k)`$ for output coordinate $k$. For $`0\le s\lt N`$ form the arrays

```math
G_s(i,j)=g(2N-2-i-s,j+s),\qquad 0\le i,j\lt N .
```

For fixed $`i,j`$ the argument sum is independent of $s$. Let $L$ be the dimension of the real span of these **whole arrays**, with all coordinates included. Then

```math
N\lt (LD)^2+2 .\qquad (1)
```

In fact $D$ need only bound the individual row ranks of a basis chosen among the translates. Each translated matrix is a submatrix up to ordering. Stack the row features of the $L$ basis matrices. A column of any translate uses this same list of at most $LD$ features. In particular take column $`N-1-j`$ of translate $j$, keeping all output coordinates. This forms the vector Hankel matrix

```math
H(i,j)=h(i+j),\qquad h(t)=g(2N-2-t,N-1),\qquad \lVert h(t)\rVert^2=3N-3-t .
```

### Why finite Hankel rank suffices

Suppose $`H(i,j)=Y_j x_i`$ for $`0\le i,j\lt N`$ with vectors $`x_i`$ in a real space of dimension $r$ and linear readouts $`Y_j`$. If $`r\ge N`$ we are done. Otherwise take the first $b$ with $`x_b`$ in the span $U$ of the preceding vectors. Thus $`b\le r\lt N`$. Define a linear shift $T$ by $`T x_i=x_{i+1}`$ for $`0\le i\lt b`$, extending arbitrarily off $U$. This is well defined by independence. It preserves $U$, and $`x_0\in U`$ even when $b=0$. On its basis, $`Y_{j+1}=Y_j T`$ whenever $`j+1\lt N`$, by equality on the antidiagonals. Hence $`h(j)=Y_0 T^j x_0`$ for the first $N$ indices. No invertibility or infinite Hankel extension was assumed.

Start with the bilinear form $`Q(u,v)=\langle Y_0u,Y_0v\rangle`$ and scalars $`c=3N-3`$ and $`e=1`$. Apply the linear update and scalar readout

```math
(B,c,e)\longmapsto (B(T\,\cdot,T\,\cdot),c-e,e),\qquad (B,c,e)\longmapsto B(x_0,x_0)-c .
```

The state space has dimension $`r^2+2`$. The first $N$ readings vanish. If $`N\ge r^2+2`$, the span of the states before their first linear dependence contains the initial state and is invariant under the update. Every reading would then vanish. At time $`3N-2`$ this would make a squared norm equal to $`-1`$. This proves (1) with $`r=LD`$. The same argument works for any nonnegative integer intercept in place of $`3N-3`$.

## The grid occurs across every common tree

Use the [complete layered chain, equation (2)](../../../../../../../../metrics/information-dec20b/j20-coins-monotone.md) at `c2bc923ad874277db32fc9a3329ed97e755e965a`, with $n$ internal positions, $`q\ge5`$ states, one start, one sink, and $K$ private bits per possible edge. An edge is present iff all its bits are one. There are $`d=K(2q+(n-1)q^2)`$ bits. The output $F$ is the number of paths. The nonnegative forward recurrence with padded full-layer edge tests has $`O((n+1)K q^4)`$ edges on a common tree.

Take $`m=\lfloor(n-1)/6\rfloor\ge2`$. Reserve $3m$ two-transition steps between internal positions, with one marked bit in each. Five states suffice. Use persistent states $`U,A,B`$, with counts initially $`1,0,0`$, and two temporary states $`V,W`$ initially empty. The marked bit controls $`U\to V`$ on the first transition, with any other private bits there pinned to one. Given the step's choice of counter $`C\in\{A,B\}`$, use the following edges, disabling all others.

1. Copy $`U,A,B`$ to themselves, duplicate $C$ to $W$, and use the marked edge.
2. Copy $`U,A,B`$ to themselves, and send both $V$ and $W$ to $C$.

The step replaces the chosen count $c$ by $`2c+x`$ for bit $x$, leaving the other count alone and clearing the temporaries. An unused step just copies the persistent states twice with its bit pinned off and the duplicate disabled. Pad spare layers by identities. The final edges to the sink come from $`A,B`$ only.

Fix any target tree. Weight its leaves by the marks. Descend through children of weight greater than $2m$ until none exists, then take a heaviest child. The subtree has between $m$ and $2m$ marks. Use $m$ marks on that side to write $a$ to $A$ in chronological binary order and $m$ on the other side to write $b$ to $B$. Set $`N=2^{m-1}`$. All remaining inputs are pins that can depend on the cut but are independent of the two integers. This realizes the whole grid on one source, without choosing its wiring after the tree. It includes inputs with exponentially many simultaneous paths.

### Edge cost

Use [Loconte, Mengel and Vergari, Definitions 1–4 and Algorithm A.1](https://arxiv.org/pdf/2408.11778v3), with smooth full-scope sums, compatible explicit squares and size in edges. Let $S$ count the entire target. Each of at most $`S+1`$ amplitudes has at most $`S+1`$ reachable gates, using the diagonal calls of the square compilation. Stop each amplitude at the subtree scope. The functions there span its columns across the cut because higher sums are linear and higher products multiply by functions of the complement. Reusing a gate only adds coefficients. Stacking the lists gives the safe bound $`D\le(S+1)^2`$, even with arbitrary real singleton tables. This is the [common row argument](../../../../../../../../metrics/information-dec20b/j20-check-socs.md) at `9bbb569411ccac31ab7fdb25bad4b331107dfc21`. It uses no signed source or PSD lower bound.

For polynomially bounded $`q,K`$ and polynomial $S$, (1) forces $`L\ge\sqrt{N-2}/(S+1)^2=2^{\Omega(n)}`$. Conversely, polynomial $L$ forces exponential $S$. If $`g(a,b)=u(a+b)`$ then $L=1$. This excludes every interpolation in the count, even distributed over many squares. The same obstruction applies if the vector after each shift is obtained from a single array by a shift-dependent linear map on the $p$ outputs, constant across entries. In that case $`L\le p^2`$. Fully input-dependent phases or directions need not satisfy this premise.

## Sharp rank scale on the grid

For count-only amplitudes, the optimal row rank on this grid is $`\Theta(\sqrt N)`$. Here is the upper bound. Work on the cyclic group of order $`M=8N`$. The indicator $f$ of the first $`M/2`$ residues has normalized Fourier coefficients $`\widehat f(k)`$ for characters $`\chi_k(t)=\exp(2\pi\mathrm i kt/M)`$. The symmetric difference with a translate by $`0\le t\le M/2`$ has size $2t$. Parseval gives

```math
t=\frac{M}{2}\sum_{k=0}^{M-1}|\widehat f(k)|^2|1-\chi_k(t)|^2 .
```

Put $`u=\lceil\sqrt M\rceil`$. The residues of $`0,\ldots,u-1`$ and $`0,u,2u,\ldots,u^2`$ form a set $J$ with $`|J|\le2u+1`$. Every $k$ is a difference $`a_k-b_k`$ from $J$ by rounding up to a multiple of $u$. Replace $`1-\chi_k`$ in modulus by $`\chi_{b_k}-\chi_{a_k}`$. Take real and imaginary parts with the indicated square-root weights. All outputs are real linear combinations of at most $`2|J|`$ features, so factoring their Gram matrix also reduces the output dimension to at most $`2|J|`$. At $`t=a+b`$ each feature separates by the character addition law, using the same real and imaginary row list. This prices rank on the grid only.

With no count-only requirement, $`g(a,b)=(\sqrt a,\sqrt b)`$ has $`D\le2`$ and high variation by (1). Rank on a single grid leaves open whether one small circuit can realize all choices on the full chain.

## Checks and comparison

[Lean](Rank.lean) proves the finite propagation, Hankel bound and (1), given factorizations of the basis arrays and the linear combinations for the shifts. The use of rank to choose these data, Boolean circuit embedding and Fourier upper bound are hand arguments. The three printed declarations depend only on `propext`, `Classical.choice` and `Quot.sound`. Independent verification is open.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-obstruct
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Rank.lean")
node graph/github_math.cjs "$ticket/grid.md"
```

Finite Hankel rank and recurrence are classical, see [Elkies, NYJM 8 (2002), pp. 85–86](https://nyjm.albany.edu/j/2002/8-5.html). [Fawzi, Saunderson and Parrilo, Theorem 1, v1 (2015)](https://arxiv.org/pdf/1503.01207v1#page=3) translate Fourier supports of squares via a chordal cover. The half-interval identity above uses termwise translations and an elementary difference basis. Neither external result is needed as a premise. The new tests here concern opposite shifts at fixed count, their realization after the tree is fixed and the rank price of exact vector postprocessing. Priority remains open.

The [23 December screen](../../../../../../../../metrics/2026-12-23-literature.md) at `c662bba31cd8ee07de7cf95ef6b61984d015932c` was supplemented by local semantic, title, full-text and citation queries and public searches for compatible squares, Hankel recursions and sparse Fourier squares. The local snapshot included S2AG CS 2026-11-10, arXiv metadata through 23 December, and 26 December OpenAlex updates under 2408.11778 and the AAAI DOI. A broad metadata query exhausted temporary storage after returning the full-text hits. Title and direct citation queries completed, with incomplete coverage of published references and stale vectors in some shards. No inference of absence follows.
