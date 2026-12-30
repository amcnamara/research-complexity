# A shallow restriction for parallel nonlinear observations

Here the class is specified by a representation of the **value** of the negative support. There need be no Minkowski decomposition of the output into the individual observations. The observation ranks below are separate. Their joint rank can already be the entire input dimension.

## Statement

Fix the pair $`C_n+Q=R`$ and an arbitrary real lift of $R$ with $b$ inequalities, free equations and possibly unbounded fibers. Use $N=n+1$, $`D=\binom N2`$, $`2\le t\lt N`$. Use one representation on **all real prices** $w$ approximating $`h_Q`$ to some fixed finite absolute error. Its independent observations are

```math
f_j(A_j w+a_j),\qquad j=1,\ldots,J.
```

Each $`f_j`$ is a globally Lipschitz function on the attained affine space with values in a finite-dimensional real space. No bound on its Lipschitz constant, internal complexity or output dimension is needed. A common function at different input maps counts as separate observations. The observations are followed by an arbitrary signed affine and maximum network which may also use the original prices, biases, constants and bypass wires. Allow arbitrary sharing. Count its ordinary depth $d$ and physical slot pair budget $`B\ge1`$ as in [the image test](image.md#cost-of-the-surviving-support). No observation receives earlier nonlinear results.

Suppose there are integers $`k_j\ge t`$ satisfying

```math
D-\mathrm{rank}(A_j)\ge128Nk_j,\qquad
\sum_j4t^2\exp(-k_j/(16t))\lt1 . \qquad (9)
```

Then a single price $u$ and principal selector $`\pi`$ retain $m=t-1$ bits on the target, and $`h_{\pi F_Q(u)}`$ has an **exact** signed affine and maximum network of depth at most $d$ and comparison budget at most $B$, with no observations left. Thus

```math
t-1\le d\lceil\log_2(2(t-1)B+1)\rceil+\log_{3/2} b .
```

For polynomial $J,b,B$ and $d=O(1)$, some observation must have rank $`D-O(n\log^2 n)`$ for large $n$. Choose $t$ just a sufficiently large constant times $`\log n`$ and all $`k_j=\lceil16t\log(8\max(1,J)t^2)\rceil`$. The right side of the depth inequality is $`O(\log n)`$ with leading coefficient bounded independently of that sufficiently large constant. For $`d=o(n/\log^2 n)`$ one gets $`D-o(n^2)`$ by taking $t$ a sufficiently small constant times $`n/\log n`$ for each proposed fixed fractional deficit. For fixed $`\delta\gt0`$ and deficits at least $`n^{1+\delta}`$ the same calculation as in [the large image statement](image.md) keeps $`\Omega(n^\delta/\log n)`$ bits whenever this deficit is feasible.

## One direction of differentiability for every observation

First make the output exact. Feed $`\lambda w`$ to the network and divide all ordinary signals by $`\lambda\gt0`$. This divides biases by $`\lambda`$ and replaces each observation by $`g_{j,\lambda}(A_j w)`$ with

```math
g_{j,\lambda}(x)=f_j(\lambda x+a_j)/\lambda,\qquad x\in\mathrm{im}(A_j).
```

These functions have the original Lipschitz bounds and converge to zero at $x=0$. Along an increasing sequence of positive integers tending to infinity choose one subsequence converging for every $j$ at a countable dense set of inputs for each map. This follows by boundedness at each point, finite output dimensions and a diagonal subsequence. The common Lipschitz bounds imply convergence everywhere to Lipschitz functions $`g_j`$ by approximation on the dense sets. All ordinary operations pass to the limit by continuity. The uniform error divided by $`\lambda`$ vanishes and $`h_Q`$ is positively homogeneous, giving an exact output on all real prices. The $`g_j`$ themselves need not be homogeneous.

Apply the [simultaneous restriction](blocks.md) to $`V_j=\mathrm{im}(A_j^\top)`$ in the target point space, identifying price and point duals by coordinates. Use the cut change of variables on points and the dual change on prices. Write $W$ for the resulting face direction space back in the original coordinates. Then

```math
W\cap V_j=\{0\}\quad\Longrightarrow\quad A_j(W^\perp)=\mathrm{im}(A_j).
```

Indeed any functional on the image vanishing on the left image pulls back to a vector in the intersection, hence to zero. The exposing prices for this precise target face contain a nonempty relatively open set in $`W^\perp`$.

Use **Rademacher's theorem** on the attained linear space of each $`g_j`$. Its exceptional set of nondifferentiability has Lebesgue measure zero there. Under the surjection from $`W^\perp`$ the inverse image still has measure zero in $`W^\perp`$, by splitting off the kernel and taking products with bounded boxes there, then a countable union. A zero-rank input just gives a constant. Thus choose a single exposing price $u$ in the open set with every $`g_j`$ differentiable at $`A_j u`$. Merely knowing differentiability almost everywhere in ambient price space would not justify this choice on a lower-dimensional cone.

On $`u+\epsilon\pi^\top v`$ for $`\epsilon`$ decreasing to zero from above, each observation now has derivative

```math
Dg_j(A_j u) A_j\pi^\top v.
```

At an ordinary maximum take the maximum of incoming derivatives over **all** slots tied at the zeroth order. A strict loser has a positive gap, and taking a maximum of finitely many expansions with remainders $`o(\epsilon)`$ preserves that remainder bound for each fixed $v$. This argument uses no piecewise linearity of the observations. At affine gates take the linear part. At the output the derivative is $`h_{\pi F_Q(u)}(v)`$ by the same argument on the vertex forms. The derivative graph uses one real linear map per observation, without copying shared maxima. For output length $`q_j`$ this costs at most $`q_j\binom t2`$ dense scalar coefficients and that many input wires before any sharing. The restriction is existential. A bound on the bits of arbitrary real derivatives or on the cost of locating $u$ does not follow. Now apply (4)–(5) of [the image proof](image.md) with the whole remaining negative side in the ordinary network.

The only analysis input beyond finite-dimensional compactness and null-set operations is the established [Rademacher theorem](https://encyclopediaofmath.org/wiki/Rademacher_theorem). The precise version used is [`LipschitzWith.ae_differentiableAt` in pinned mathlib](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Analysis/Calculus/Rademacher.lean#L390-L393) for finite-dimensional normed real spaces and additive Haar measure on the domain. I checked the declaration at trust zero with `#print axioms`, which reported `propext`, `Classical.choice` and `Quot.sound`. The application is a hand proof.

## Affine consumers need no regularity

If the outer calculation is affine, **arbitrary** finite real-valued observations on those same images suffice for the conclusion. No measurability or growth condition is needed. In fact every edge direction of $Q$ must lie in the union of the $`V_j`$. Here is an elementary argument independent of Rademacher.

Suppose an edge of direction $e$ lies outside each $`V_j`$. Take $e$ to be the difference of its endpoints, and choose $u$ exposing exactly the edge, allowing zero for a segment. For each observation choose $`z_j\in\ker A_j`$ with $`e\cdot z_j=1`$, possible by orthogonality. Pad to at least two steps with arbitrary vectors evaluating to one. Write $q$ for the number of steps. The mixed difference over all subsets of the steps kills each observation, by pairing terms differing just in its own step. It kills affine terms since $`q\ge2`$. This mechanism is classical for ridge functions, compare [Aliev and Ismailov, v3, Lemma 4.1 and (4.2)](https://arxiv.org/pdf/2002.00587v3#page=11), which use differences perpendicular to the other scalar directions.

Choose $`z_0`$ with $`e\cdot z_0=1/2-q`$. Near $u$ the support is a linear form plus $`\max(0,e\cdot w)`$ by the finite gap to all other vertices. On the prices

```math
w_I=u+\epsilon\left(z_0+\sum_{i\in I} z_i\right),\qquad I\subseteq\{1,\ldots,q\},
```

for sufficiently small $`\epsilon\gt0`$ that hinge is zero except at the full set, where it equals $`\epsilon/2`$. The mixed difference has that magnitude. Scale all prices and steps together by $`\lambda`$. The observation difference is still zero, while the required difference now has magnitude $`\lambda\epsilon/2`$, impossible at bounded absolute error since there are only $`2^q`$ samples. Thus the edge cover holds, and (9) yields a point via [the edge test](image.md).

## Where the assumption is used

The earlier [support-gate bound](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/oracles.md) at `5fa90d8781604d1cb9def8634c617d121f171b10` handles nested polytopal gates with a stage cost controlled by square roots of dimensions. Here parallel calls of polynomial count face an individual near-full rank requirement despite unrestricted complexity, provided only a shallow affine and maximum graph combines them. A bound on the **joint** rank of a batch, as in [the two-batch review](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/review.md) at `3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3`, allows reading every coordinate separately at once. It cannot by itself imply the individual rank bound.

The Lipschitz claim permits an arbitrary finite family of separately projected support functions, including support values on unbounded lifts with bounded projected polytopes. If the observations can call one another at no charge, separate rank-one readings can hand the entire price to a final unrestricted map. Even for a segment a comparison of two scalar readings can produce a new edge direction outside both individual lines. Such a maximum is charged in the first statement, and excluded from the affine-consumer statement. No conversion of a general polynomial LP to the stipulated observations and shallow consumer is assumed.
