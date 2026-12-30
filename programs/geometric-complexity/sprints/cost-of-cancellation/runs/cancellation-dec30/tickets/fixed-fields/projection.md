# One component must see every score direction

**SPIN · transfer · candidate.** A sum of arbitrarily many finite spin responses can use different price maps and cancel. For the correlation support on all real prices with bounded error, one connected component of the **price-dependent** interactions must by itself have full price rank. Even dense fixed interactions joining components cannot replace this. Here is a quantitative statement without a smoothness or piecewise linearity assumption. The application to spins is at the end.

## A finite box test for sums through proper projections

Let $`p(x)`$ list the singles and pair products of $`x\in\{0,1\}^n`$, let $`D=n(n+1)/2`$ and write $h$ for the support of $`C_n=\mathrm{conv}\{p(x)\}`$. Take $`n\ge2`$, $`L\ge1`$ and $`R\gt0`$. Suppose

```math
f(w)=\ell(w)+\sum_{i=1}^L f_i(A_i w), \qquad
\mathrm{rank}(A_i)\lt D \text{ for every }i .
```

Each matrix is fixed on the whole test box. The functions are arbitrary real-valued functions on the needed images, with offsets and signs absorbed. The term $`\ell`$ is affine. If $`|f-h|\le E`$ for every real $`\lVert w\rVert_\infty\le R`$, then

```math
E\ \ge\ \frac{R}{800 L^3 4^L}. \qquad (1)
```

In particular no finite such sum works to bounded absolute error on all real prices. The directions missed may all differ, and jointly the matrices may be injective. Terms missing a common direction can be grouped for free. Indeed the proof only needs each group invariant under shifts along its own line. The bound is a worst-case approximation statement with exponential loss in the number of groups. It is independent of $n$ and of the smallest nonzero singular values.

## Proof

**Put one translated test in each kernel.** Choose $`v_i\in\ker A_i`$ with maximum absolute coordinate one. Some singleton or two-element set has indicator $x$ with $`|v_i\cdot p(x)|\ge1/3`$. Each single coefficient is one such evaluation and each pair coefficient is a sum of three signed evaluations. Pick one witness $`p_i`$ per $i$.

Choose positive integers $`b_i\le L+1`$ so that $`P=\sum_i b_i p_i`$ satisfies $`|P\cdot v_i|\ge1/6`$ for all $i$. Indeed for each $i$, after fixing the other choices, at most one integer $`b_i`$ puts this value in the open bad interval of length $`1/3`$. At most $`L(L+1)^{L-1}`$ of the $`(L+1)^L`$ choices fail at least one test. Reorient each $`v_i`$ to make the dot product positive. Write

```math
M=48L(L+1),\qquad d_S=M\sum_{i\in S}v_i\quad(S\subseteq [L]).
```

**Move along one wall.** For $`0\le q\le1`$, set $`w_1(q)=0`$, put $`-2-q`$ on all other singles and $2q$ on all pairs incident to label one. Other entries are zero. For a generator with $k$ other selected labels its value at $`w(q)`$ is $`(-2-q)k`$ when the first bit is zero and $`(-2+q)k`$ when it is one. Only the empty set and the first singleton win. At every nonempty translation $S$ we have

```math
P\cdot(w(q)+d_S)\ \ge\ -6L(L+1)+M/6=2L(L+1).
```

Indeed each witness has at most two labels. Since $`\sum_i b_i\le L(L+1)`$, some generator scores at least two there. This step prevents an unwanted persistent tie of the empty set with the first singleton.

Write $`a_S(q),b_S(q)`$ for the best values with first bit zero and one at $`w(q)+d_S`$, respectively. The second is nondecreasing in $q$. If $`a_S(q')\gt0`$, its winning set has at least one other label. Using the same set at $`q\lt q'`$ gives

```math
a_S(q)\ge a_S(q')+q'-q .
```

Let $`K=2^L`$ and $`\eta=1/(2K)`$. For fixed nonempty $S$, at most one $q$ among $`0,1/K,\ldots,(K-1)/K`$ has $`|b_S(q)-a_S(q)|\lt\eta`$. Otherwise at the later such point $`a_S`$ would be positive because the larger value is at least two. The difference $`b_S-a_S`$ would have increased by at least $`1/K=2\eta`$ between two points in an open interval of that length. There are only $`K-1`$ nonempty subsets. Fix one grid point avoiding them all.

**Cancel the alternatives.** Let $e$ be the price unit at the first singleton. Define

```math
\begin{aligned}
T_\eta g(z)&=g(z+\eta e)+g(z-\eta e)-2g(z),\\[0pt]
\Phi(g)&=\sum_{S\subseteq[L]}(-1)^{|S|}T_\eta g(w(q)+d_S).
\end{aligned}
```

The restriction of $h$ on the tested line has value $`\max(a_S,b_S+t)`$ at displacement $t$. Hence $`T_\eta h`$ is zero for each nonempty $S$, including gaps exactly $`\eta`$. At the empty subset it equals $`\eta`$. For the $i$th competing function, toggling membership of $i$ pairs equal three-point differences with opposite signs, even for coincident translated points. The affine term vanishes separately. Thus $`\Phi(h)=\eta`$ and $`\Phi(f)=0`$.

All prices have maximum norm at most $`3+\eta+ML\le100L^3`$. Scale **every** test point by $`R/(100L^3)`$. The kernel pairings persist for arbitrary functions and homogeneity scales the target difference by the same factor. Summing absolute errors gives $`4KE\ge\eta R/(100L^3)`$, proving (1). There is no randomness in the claim.

**Integer variant.** Suppose each kernel contains a nonzero integral vector of maximum norm at most $H$. Use these vectors without normalization. The witness bound still holds, and now the unscaled radius is at most $`100HL^3`$. Multiply the test points by $2K$ to make all coordinates integral. Dilating by a further integer gives on the integer box alone

```math
E\ge\frac{1}{4K}\left\lfloor\frac{R}{200 K H L^3}\right\rfloor .
```

This version needs the short integral vectors. A single real linear form with rationally independent coefficients can be injective on the entire integer lattice. With unrestricted postprocessing the same proof cannot apply there.

## Transfer to a face and to interacting spins

**The sparse display.** Let $`P'`$ be a finite polytope and $`\pi F_{P'}(u)=C_n`$ for a linear projection. For any real box of radius $R$, a common scalar $T$ exists with

```math
h_{P'}(Tu+\pi^\top w)-T h_{P'}(u)=h(w)
\qquad(\lVert w\rVert_\infty\le R).
```

Each outside vertex has positive primary deficit and uniformly bounded possible secondary advantage over a fixed face vertex. Take $T$ strictly beyond all their ratios. All face ties are retained. The [historical sparse exposure](threshold.md#the-sparse-threshold-and-its-asymmetric-perturbation) gives this premise with $`u=A`$ and the existing projection, including the row conditions. The argument also works with a translated target by changing the affine term.

Now approximate $`h_{P'}`$ on all real prices with one affine term and a fixed finite sum as above, allowing matrices on the larger space. If every $`A_i\pi^\top`$ misses a direction, apply (1) for arbitrarily large $R$. The offsets $`TA_i u`$ are immaterial even though they change with $R$. Thus some component has rank $D$ already on the projected prices. For different face maps the component can change. The same reasoning applies to a common signed addition or to any redesigned pair still satisfying the sum model.

**Spin consequence.** Take any finite number of responses, each on its own full cube of free binary spins, combined by an affine map with arbitrary signed weights. Within a response allow

```math
\max_{\sigma\in\{0,1\}^s}
\left[
\sum_j (u_j\cdot w)\sigma_j+
\sum_{j\lt k}(v_{jk}\cdot w)\sigma_j\sigma_k-c(\sigma)
\right].
```

Here $c$ is any finite function, including many-body penalties, fixed before the price. Affine constants in fields and couplings can be absorbed there. There is no restriction on depth or cost *within* the evaluation of a response. Distinct responses do not feed their values into each other's prices. Identical outputs used with several coefficients can first have those coefficients summed. No multiplicity or chosen spin witness is assumed.

Remove $c$ after normalizing its minimum to zero and absorbing the offset. This changes the combined value by at most $`\Lambda`$, the sum of the cost ranges weighted by absolute output coefficients. Only edges with $`v_{jk}\ne0`$ now join spins. The value splits as a sum over their connected components, counting isolated vertices too. Each such component depends only on its matrix of price rows $`u_j,v_{jk}`$. Thus if all component ranks are deficient, (1) gives $`E+\Lambda\ge R/(800L^3 4^L)`$ on the correlation box, with $L$ the component count or the number of groups sharing missing directions.

On **all real prices** with a fixed finite error, one component must have full rank, also on the sparse face prices in the preceding application. If it uses $`s'`$ spins and $`e'`$ distinct price-dependent edges, then

```math
D\le s'+e'\le 2e'+1 .
```

Thus at least $`\lceil(D-1)/2\rceil`$ variable edges must occur together. Constant couplings, arbitrary sharing of raw linear forms, signs, extra free spins and any number of separate smaller components cannot replace them. No bit-size or construction assumption is used. A hard exclusion involving spins in different components can invalidate the split. A joint nonlinear operation on component answers can invalidate the pairings. For example, the matching triangle's support $`\max(0,x,y)`$ is a single maximum of the two responses $`\max(0,x)`$ and $`\max(0,y)`$. Each input response by itself misses a direction. For a disjoint union of edges the matching support is already a sum of independent single-field terms. The test needs the particular target wall.

## Verification and attribution

[Sweep.lean](Sweep.lean) checks the one-bad-point contradiction, vanishing at and beyond the gap, cancellation with a separate permutation for each summand and the final signed sum estimate. Each uses `propext`, `Classical.choice` and `Quot.sound`. The witness orientation, grid existence, realization by correlation and spin observations, and scaling remain hand arguments. [sweep.py](sweep.py) checks the geometric estimates on 119 fixed two-bit lists including repeated kernels, 122 coincident corners beyond first occurrences and near-parallel directions. It also checks the separate energy test in [the rank note](rank.md). Neither check is an independent verdict.

The signed differences are a classical tool. [Aliev and Ismailov, v3, 27 April 2020, Lemma 4.1 proof, (4.2)](https://arxiv.org/pdf/2002.00587v3#page=11) eliminate individual ridge profiles by shifts orthogonal to their directions. Here one kernel vector suffices even for multivariate profiles. [Koutschan, Ponomarchuk and Schicho, v2, 17 June 2026, Theorem III.5](https://arxiv.org/pdf/2406.02421v2#page=6) characterize exact continuous piecewise linear max arity by critical flags of the gradient. That is an important precedent for the exact case. Neither comparison by itself gives (1) for arbitrary real functions, finite error and a box with an explicit dimension-independent constant. The proposed addition is the common orientation and single varying wall test for all kernel subsets, with its spin application. Priority is unresolved.
