# A constructive memory upper bound for the stationary size-three process

RANK · `i20-rank-upper` · 20 December 2026 · starting revision `c44fd5752` · [target instrument](i20-rank-minimal.md#one-stationary-realization-exhibiting-all-the-matrices) · [lower bound](i20-rank-growth.md)

**Claim.** For $`N\ge1`$ and $`0\lt\varepsilon\lt1`$ a sequential quantum generator produces the 21-letter law through time $N$ within total variation $`\varepsilon`$, with total memory dimension

```math
O\!\left((N/\varepsilon)^{3/14}\right).
```

The maps may be chosen time independent for the given budget. This counts every classical label as a separate sector. Each sector has dimension one or two. The generator starts with its own fixed initial state, uses fresh randomness and never rereads earlier outputs. We bound dimension only. No gate count or coefficient precision bound is claimed. The gap to the fourth root of log length remains open.

We split the process at outcomes that prepare a fresh state. Truncating all long intervening runs works, but overcharges runs with a short description from either end. Instead keep exact integer vectors from both ends until they grow large. Only when both exceed a threshold do we approximate the middle. A choice among planes gives second-order error in the inverse number of plane labels. A qubit then carries the information within a plane exactly.

## Decomposing the target

Write $`P_v=vv^{\mathsf T}/\|v\|^2`$ for a nonzero real vector. Temporarily remove the labeled identity map, which has probability $`1/1024`$ and leaves the state unchanged. Multiply the remaining maps by $`1024/1023`$. At the end, independently insert an identity step with probability $`1/1024`$ at each site, consuming no symbol of the reduced process. A TV guarantee for $N$ reduced symbols carries over by randomization and truncation.

There are 17 active labels in the reduced process. They are congruences by the 16 digit matrices and the central positive map $C$, each divided by 1023. For $`a,b\in\{0,1\}`$ use

```math
A=\begin{pmatrix}2&0&a\\0&2&b\\0&0&1\end{pmatrix},
\qquad B=\begin{pmatrix}1&0&-a\\0&1&-b\\0&0&2\end{pmatrix}
```

and their transposes. The map $C$ doubles trace, as does its adjoint. It negates off-diagonals and replaces each diagonal by its sum with the previous one cyclically. Its adjoint uses the next diagonal. For digit matrices $D$ including multiplicities,

```math
\sum_D D^{\mathsf T}D=\sum_D DD^{\mathsf T}
=\begin{pmatrix}44&2&0\\2&44&0\\0&0&48\end{pmatrix}.
```

Thus in either direction the active sum sends PSD inputs to outputs of trace at most $`p=50/1023`$ times input trace.

The reset and test prepare $`P_{e_3}`$ and have effects $`I/1023`$ and $`P_{e_3}/1023`$. The remaining completion label also splits into finitely many outcomes preparing known states. For PSD input $X$ write its reduced output as $`Y/(6\cdot1023)`$, where

```math
Y=2048\,\mathrm{tr}(X)I-6S(X).
```

Here $S$ sums the **unscaled** 16 congruences, $C$, reset, test and identity. Indeed the original maps sum to $`\mathrm{tr}(X)I/3`$. We have $`\mathrm{tr}(S(X))\le53\,\mathrm{tr}(X)`$. Put $`b=192\,\mathrm{tr}(X)`$. Expand $Y$ using the following normalized projectors and weights.

| Prepared state | Weight before dividing by $`6\cdot1023`$ |
|---|---|
| $`P_{e_i}`$ | $`Y_{ii}-2b`$ |
| $`P_{e_i\pm e_j}`$ for $`i\lt j`$ | $`b\pm Y_{ij}`$ |

These reproduce every entry. The weights are nonnegative by the trace bound and $`|S(X)_{ij}|\le\mathrm{tr}(S(X))/2`$ off the diagonal. The effects are rational PSD matrices, integral after multiplying by $`6\cdot1023`$ since the factor six clears off-diagonal halves as well.

Call these nine outcomes and the reset and test **boundaries**, with effects $`F_b`$ and subsequent states $`\sigma_b`$. The hidden distinction among the nine is erased. The first state is $`I/3`$. Starting from any of these states $`\sigma`$, the law of one run of active letters $w$ and the next boundary is

```math
K_\sigma(w,b)=\mathrm{tr}(F_b T_w(\sigma)).
```

The maps in $`T_w`$ are the reduced active operations in reading order. This sums to one since the chance of at least $l$ active letters is at most $`p^l`$. As a baseline, replacing runs longer than $h$ by an immediate boundary costs at most $`Np^{h+1}`$ TV. A direct prefix tree uses $`O(17^h)`$ states. We improve that bound below.

## Exact integer states and a fourth moment

Use primitive nonzero integer vectors, identifying opposite signs. An active letter sends a normalized projector $`P_v`$ to a weighted sum of such projectors. For a digit take the primitive direction of $`Dv`$ with weight $`\|Dv\|^2/(1023\|v\|^2)`$. For the central map use the following integral decomposition, also valid for its adjoint.

**Integral ternary decomposition.** Every integral PSD matrix $G$ of order three is a sum of $`c ww^{\mathsf T}`$ with positive integers $c$ and primitive integer $w$. Here is the obtuse superbase argument (Selling reduction), including the singular case. Start with an integer basis and its negative sum as a fourth vector. If $`v_i^{\mathsf T}Gv_j\gt0`$ for a pair, negate $`v_i`$, keep $`v_j`$ and add the old $`v_i`$ to the other two. The sum remains zero. Any three vectors still form a unimodular basis, by elementary column operations on a triple containing $`v_i,v_j`$ and the zero-sum relation. The sum of the four squared lengths in $G$ drops by $`2v_i^{\mathsf T}Gv_j`$, so this terminates. In coordinates of the last three vectors, with auxiliary coordinate $`x_0=0`$, the form is

```math
\sum_{0\le i\lt j\le3}(-v_i^{\mathsf T}Gv_j)(x_i-x_j)^2.
```

The identity follows from zero row sums of the four-vector Gram matrix. Transform back by the integral inverse and absorb common divisors into the coefficients.

Apply this to $`C(vv^{\mathsf T})`$ or its adjoint counterpart, using weights $`c\|w\|^2/(1023\|v\|^2)`$. Similarly decompose the starting states and boundary effects into weighted normalized projectors. Thus the forward recursion follows an active letter, and the backward recursion follows its adjoint. The outgoing weights in either direction sum to at most $p$.

**Drift inequality.** In either recursion, with $`V(v)=\|v\|^4`$ and transition weights $`K(v,w)`$ summed over letters, we have

```math
\sum_w K(v,w)V(w)\le V(v).
```

For the central part, after multiplying by $`1023\|v\|^2`$, its contribution is bounded by

```math
\sum_w c_w\|w\|^6\le\left(\sum_w c_w\|w\|^2\right)^3=8\|v\|^6
```

by integral multiplicities. For each digit put $`g_D=2`$ if $`Dv`$ is even in all coordinates and one otherwise. Dividing by the full common divisor only decreases the potential. The [exact polynomial certificate](i20-rank-upper.py) proves

```math
\sum_D\frac{\|Dv\|^6}{g_D^4}\le1015\|v\|^6.
```

Specifically freeze any of the seven nonzero parity classes to determine the denominators. Substitute $`v=(s x,t y,z)`$ with $`s,t\in\{-1,1\}`$ and $`x,y,z\ge0`$, allowing a global sign reversal. Multiply the right side minus the left by $`16(x+y+z)^{46}`$. In all 28 cases all 1,431 degree-52 coefficients are nonnegative, checked by integer convolution. This covers unbounded integer inputs. Transposition permutes the digits. The two bounds sum to 1023 as needed.

Fix an integer $`R\ge200`$. Stop upon first reaching $`\|v\|\gt R`$. Before this, rows of the weight matrix are substochastic and missing mass dies. By the drift inequality, total weight of first crossings from $v$ is at most $`V(v)/R^4`$. Indeed the bound holds for crossing by zero steps and propagates by induction for each finite horizon, then take increasing limits. Every first crossing vector has length at most $`4R`$ by the digit Frobenius norms and the central trace identity.

The initial mixture in the forward recursion has potential at most four. For the backward recursion sum over all boundary labels and all their starting rays. The sum of initial masses is at most three since $`\sum_b F_b\preceq I`$. Each primitive vector in the decomposition of $`(6\cdot1023)F_b`$ has squared length at most $`18414`$ by its trace. Thus the two total first-crossing masses are at most $`4R^{-4}`$ and $`H R^{-4}`$ respectively, with $`H=3\cdot18414^2`$.


## Where approximation enters

Expand the run weight by linearity in this order.

1. Expand the starting mixture forward along $w$ up to and including the first crossing. If a path exhausts the letters without crossing, pair its final projector directly with $`F_b`$.
2. On each crossed path expand $`F_b`$ backward along the remaining letters until the first backward crossing. If the remainder is exhausted without this crossing, pair its backward projector with the forward crossing projector.
3. For two crossings, keep the unexpanded middle word $u$ of length $j$, possibly empty. Given endpoint rays $`v,w'`$, the remaining factor is $`\mathrm{tr}(P_{w'} T_u(P_v))`$.

Every stopping choice is forced once the branches of the decompositions have been chosen. The forward crossing consumes its letter even if that was the last letter. The backward recursion is confined to the remaining word. Thus this is an exact partition of weighted paths. For case 3 one can sum separately over both first-crossing paths and all middle words, since any such triple concatenates to a valid expansion.

**Approximate each known crossing projector by a mixture in a fan of planes.** Take $q$ equally spaced azimuths around the third axis. Each gives a plane through that axis. For a real unit vector written $`(a\cos\theta,a\sin\theta,b)`$, keep $a,b$ fixed and mix the two projectors at the adjacent azimuths in linear interpolation proportions, allowing wraparound. This is done on known classical rays. No measurement of an unknown qubit is used. For the projector as a function of angle, the second derivative has trace norm at most four by the product rule. Taylor expansion at the original angle cancels the linear terms, so the trace norm error is at most $`8\pi^2/q^2`$ even for $`q=1`$.

In case 3 choose

```math
q_j=\left\lfloor R^3(2/9)^j\right\rfloor.
```

If zero, omit that middle length. Otherwise replace both endpoint projectors by the interpolated mixtures with $`q_j`$ angles. An active layer satisfies $`\sum_a\|T_a(Z)\|_1\le p\|Z\|_1`$ on real symmetric $Z$ by splitting into positive and negative parts. Hence the sum of absolute errors over the $j$-letter words for a fixed pair of rays is at most $`16\pi^2p^j/q_j^2`$ by telescoping the endpoints. For omission it is at most $`p^j`$. In both cases it is at most

```math
1024 R^{-6}\left(\frac{81p}{4}\right)^j.
```

Indeed a nonzero floor retains at least half the argument, and a zero floor has argument below one. Since $`81p/4=4050/4092\lt1`$, multiplying by the two crossing masses and summing gives an absolute sum error on the entire run, uniformly in the starting state from our finite list, at most

```math
C_0 R^{-14},\qquad C_0=\frac{4096H}{1-81p/4}.
```

## How a qubit advances inside the middle

On any real plane with orthonormal embedding $`U:\mathbb R^2\to\mathbb R^3`$, an active map $T$ acts on $`UXU^{\mathsf T}`$ by at most six real Kraus matrices of size three by two. This also holds for the adjoint. The digit case needs just one matrix. Here is a proof of the general two-input fact used for $C$.

A nonnegative biquadratic in a two-vector $x$ and a three-vector $y$ is a sum of at most six bilinear squares (the two-variable case of [Calderón's theorem](https://doi.org/10.1016/0024-3795(73)90052-9)). To see this, the cone of sums of squares is the image of PSD Gram matrices on $`x\otimes y`$. It is closed because the sum of the six coordinate-pair evaluations is the Gram trace, so convergent outputs admit bounded lifts. A linear functional nonnegative on squares has a PSD moment matrix

```math
\begin{pmatrix}A&B\\B&D\end{pmatrix}
```

with real symmetric blocks, by evaluating the functional on all products of the six monomials. For invertible $A$ whiten both blocks by $`A^{-1/2}`$ and diagonalize the new cross block $B'$ by the same orthogonal change in each block. The resulting matrix is the sum of outer products of $`(1,B'_{ii})\otimes e_i`$ and a PSD remainder supported on the second block by the Schur complement. That remainder also splits into product vectors. Undo the congruences. Singular $A$ follows by adding a positive multiple of the full identity and passing to a limit in evaluations. Thus the functional is nonnegative on every nonnegative biquadratic, since those products span all its monomials. Separation proves the assertion and Gram diagonalization gives the six squares. Apply this to $`y^{\mathsf T}T(Uxx^{\mathsf T}U^{\mathsf T})y`$ and polarize.

For each resulting matrix $K$ choose a plane embedding $`U'`$ containing its image, extending a line if necessary. Use $`(U')^{\mathsf T}K`$ on the qubit and store the new plane as the next discrete label. These weighted CP steps recover the exact real matrix after summing the embedded branches. The argument applies separately in the backward direction to adjoint operations. There are only 14 distinct digit matrices because both zero-digit matrices equal their transposes. Keep both labels and both weights for duplicates but use one child plane. Thus each plane has at most $`14+6=20`$ children.


## From weighted paths to instruments

For each allowed starting mixture build the following finite directed graph for a run. A vertex holds a scalar or a two-dimensional memory. Edges have completely positive weights and emit either one label or none. At this stage their sum need not preserve trace.

- The forward ray graph reads active letters with the transition weights above, stopping at crossing vertices. From each noncrossed vertex a boundary edge with weight $`\mathrm{tr}(F_b P_v)`$ may end the run, implementing case 1.
- Make a copy of the backward ray graph for each boundary $b$. Build it from the mixture for $`F_b`$ toward its crossing vertices. Reverse the arcs, keeping scalar weights, so they emit suffix letters in chronological order. In this orientation the initial mixture weights for the backward construction sit on the **last**, boundary-emitting edges. From a forward crossing insert silent scalar edges to all noncrossed backward vertices weighted by the trace pairing for case 2.
- In case 3 branch silently to the planes for each retained $j$ using the interpolation weights on the forward ray, preparing the corresponding qubit state. For that $j$ grow a tree of forward plane labels for $`\lfloor j/2\rfloor`$ active steps, and a backward tree for $`\lceil j/2\rceil`$ steps from the fan at the opposite end. As with the scalar graph, reverse the backward tree, this time taking **CP adjoints** of its edge maps. The initial interpolations of backward crossing rays become silent qubit effects with interpolation weights leading into the corresponding backward crossing vertices.
- Connect every pair of midpoint planes $U,V$ at that $j$ by a silent Kraus edge $`V^{\mathsf T}U`$. Indeed the desired pairing of embedded matrices $X,Y$ on the two qubits is $`\mathrm{tr}(Y V^{\mathsf T}U X U^{\mathsf T}V)`$. This proves the path formula even for $`j=0`$. All pairings are edges. No pair of tree labels has to persist as a memory state.

The graph before the first letter also includes the initial mixture. Its silent edges are acyclic. Sum all finite silent paths followed by the next emitted edge into one CP transition for that letter, separating the terminal boundary cases. This charges no extra output time. Every complete path emits a boundary. Contributions converge from all vertices: the active forward ray matrix has row sums at most $p$, and the reversed ray matrix is the transpose of such a matrix. The plane trees and joins have finite depth for fixed $R$. No cycle returns from the backward part to the forward part of this single run.

For a vertex $v$ let $`G_v`$ be the sum of effects of all paths from there to a terminal scalar, with terminal effect one. Equivalently solve the finite linear system

```math
G_v=\sum_{e:v\to w} K_e^* G_w K_e,
```

splitting CP edges into their Kraus matrices $`K_e`$. Convergence follows from the preceding geometric bounds. Remove zero sectors. On the supports replace $`K_e`$ by $`G_w^{1/2} K_e G_v^{-1/2}`$. The kernel at $v$ maps into the kernel at $w$ by the displayed equation. The new transitions jointly preserve trace at each vertex, and products telescope. Thus from the scalar start the law of each completed path is its weight divided by the total run mass. This mass is positive because immediate boundaries are available. Normalizing a nonnegative approximation to a probability law increases its absolute sum error by at most a factor of two. Consequently the run TV is at most $`C_0R^{-14}`$.

On the terminal edge, start the next run at the scalar start for $`\sigma_b`$. Only the visible symbol is emitted. This realizes the normalized kernels without postselection. The first run uses the start for $`I/3`$. A direct sum of the vertex spaces with the edge maps as separate Kraus operators implements the classical control and qubits together. Real matrices define complex CP maps. The tree factorizations, basis choices and weights are fixed in advance. If exact construction is desired, the fan rotations are algebraic, the Gram feasibility problems have real algebraic solutions by real closed field elimination, and the remaining finite matrix operations can be performed algebraically.

## Cost and handback

There are $`O(R^3)`$ integer vector labels including all crossings. The fan trees use at most a constant times

```math
\sum_{j:q_j\ge1}q_j\,20^{\lceil j/2\rceil}
\le \sqrt{20}\,R^3\sum_{j\ge0}(2\sqrt{20}/9)^j=O(R^3).
```

This sum includes all length and depth choices. Copies for starting mixtures and boundaries cost a fixed factor. At most $N$ runs suffice for $N$ symbols since each emits at least its boundary. Couple successive complete runs while their boundaries agree. Failure probability is at most $`NC_0R^{-14}`$, including the run straddling the horizon by coupling it to completion first. Forget hidden labels, truncate and reinsert identities. This coupling is a proof device. The task scores only the observed law. Taking

```math
R=\max\{200,\lceil(NC_0/\varepsilon)^{1/14}\rceil\}
```

proves the claimed bound.

[Lean](i20-rank-upper.lean) checks the finite-horizon crossing induction with drift as hypothesis. `UpperRank.crossing` reports only `propext`, `Classical.choice` and `Quot.sound`. The [integer certificate](i20-rank-upper.py) checks all 40,068 coefficient signs needed in the drift proof, the digit Gram sum, 1,156 central decompositions and the nine completion effects. The decomposition samples are controls. The remaining argument, including fan approximation, path realization and normalization, is handwritten. Independent review and priority are open. Reproduce with the [same pinned environment](i20-rank.md#comparison-and-verification).

```sh
python3.13 -B metrics/information-dec20/i20-rank-upper.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-upper.lean)
```
