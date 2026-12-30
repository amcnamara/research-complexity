# Both payment factors must extend far beyond affine functions

**Author inequality.** In [(6)](completion.md) let $r$ be the actual number of slots, $N=tp$ and $F,G$ the two nonnegative matrices with rows $`f_A^\top,g_A^\top`$. Define the two excesses

```math
 d_F=\mathrm{rank}(F)-(N+1),\qquad d_G=\mathrm{rank}(G)-(N+1).
```

The column spans contain all affine functions of the input bits, by the ordinary row and column spaces of distance. Take $d$ to be **either** excess. Then

```math
 \boxed{\qquad
 2^N\ \le\ \sum_{j=0}^{\min(2d,r)} \binom rj
                          \exp\left(\frac{r-j}{\mathrm e q}\right).
 \qquad}                                                           \qquad (23)
```

In particular if $t=p=q=m$ and $`r=O(N\log m)`$, **both** excesses are $`\Omega(N/\log\log m)`$. This concerns the two actual numerical matrices, even for arbitrary positive magnitudes and incomplete supports. No cut decomposition is assumed.

The proof uses just the repeated maps on the edges and their common distance payments. The [odd-pair comparison](../../reports/2026-12-30-080827-partial-pairs.md) at `9516802e90534ca5e273a11d585ae6c1eba8b133` already meets those conditions with $O(N)$ width in balanced sizes. Accordingly (23) can force high ordinary ranks at low width but cannot alone give a gain over counting.

## What comes from ordinary Hamming rank

[Ashburn, version 2, Proposition 1.4 and Theorem 4.3](https://zenodo.org/api/records/25365350/files/hamming_rank.pdf/content#page=6) gives the affine excess split $`d_F+d_G\le r-N-1`$ and a certificate with at most $2d$ positions. The counting theorem there uses the maximum number of maximal cliques on $r-j$ vertices for the last factor of each summand. The new input for (23) is **multiplicity on each free bit**, using the simultaneous maps. For $q=1$ the clique count already gives a better constant.

Here is a direct way to obtain the needed certificate for $`d=d_F`$. Fix $B$ and let $T$ consist of the positions with $`g_{B\ell}\gt0`$. Every $`f_\ell`$ for $`\ell\in T`$ vanishes at $B$. Denote its class modulo all affine functions by $`w_\ell`$. The vectors for $T$ have a strictly positive dependence with coefficients $`g_{B\ell}`$ since their sum with these weights is distance to $B$. Their cone is therefore their full span. Take $h$ basis vectors from among them, $`h\le d`$. Express the negative of their sum as a nonnegative combination of at most $h$ members of $T$. A representation with minimal support uses independent vectors, by subtracting a multiple of a dependence up to the first zero coefficient.

Let $`S\subseteq T`$ be the union of these two lists. If $h=0$, take $S$ empty. Otherwise their combined positive dependence gives a positive sum of the functions indexed by $S$ which is affine, nonnegative and zero at $B$. Its zeros are their common zero set. A nonnegative affine function with a zero on a cube has as its zeros a subcube, by minimizing each linear term. Thus $S$ alone specifies a face $U$ containing $B$. On $U$ every $`f_\ell`$ with $`\ell\in T`$ is affine, since its class is spanned by those indexed by $S$, and all these functions vanish there. The empty list gives the whole cube.

## Counting a group with the same certificate

Choose one such $S$ for each $B$. Consider a nonempty group $`\mathcal B`$ with the same $S$ of size $j$. Use only the $r-j$ other positions. For every function affine on $U$ and having some zero there, its zero set is a partial assignment to the free bits of $U$. Ignore the other positions. The partial assignments are common to the group.

For a tuple $B$ in the group and any free bit $i$ flip that bit to obtain $A$ in $U$. The map from $(A,B)$ has rank $q$. At least $q$ positions satisfy $`f_{A\ell} g_{B\ell}\gt0`$. None is in $S$. Their functions are affine on $U$, vanish at $B$ and are positive at $A$. Consequently **at least $q$ partial assignments matched by $B$ prescribe its bit $i$**. The same holds for every bit at every member of the group.

Use the uniform law on $`\mathcal B`$ and a fixed order of the free bits. Let $`p_i(B)`$ be the conditional probability of the observed bit given its predecessors, so $`\prod_i p_i(B)=1/|\mathcal B|`$. For one partial assignment prescribing coordinates $I$, define $`z(B)=\sum_{i\in I}-\ln p_i(B)`$ on matches and zero elsewhere. The sum of these charges over the positions is at least $`q\ln|\mathcal B|`$ at every $B$.

On the other hand the expectation of each charge is at most $`1/\mathrm e`$. Follow the ordinary conditional probabilities on unprescribed coordinates and take the prescribed bit with probability one elsewhere. Stop on an impossible prefix. The resulting mass at each matched $B$ is $`\exp(z(B))/|\mathcal B|`$, and these masses sum to at most one. Use $`z\le\exp(z-1)`$ on the matches. It follows that

```math
 q\ln|\mathcal B| \le (r-j)/\mathrm e .
```

Sum over the possible sets $S$ to prove (23). For $`d_G`$ transpose the distance equations and use the opposite edge. The same rank $q$ is required.

For the asymptotic assertion, $r/q=o(N)$ at the stated width. If $`2d\ge r/2`$ the conclusion already follows. Otherwise the binomial sum through $2d$ is at most $`(\mathrm e r/(2d))^{2d}`$ for $`d\gt0`$, by the binomial theorem with weight $2d/r$. The case $d=0$ fails (23) for large $m$. If $`d=o(N/\log\log m)`$, then $`d\ln(r/d)=o(N)`$ by writing $d/N=x$ and using $`x\ln(1/x)=o(1)`$ and $`x\ln\log m=o(1)`$. This contradicts (23), including on any subsequence.

## Limits of the argument

* The coefficient $`1/\mathrm e`$ in natural logs is close to tight for the group argument. Take three of the four two-bit strings and use $q$ copies of each of their full prescriptions. This gives $`\ln(3)/3`$ per position after multiplying by $q$. This is a control for the counting step only.
* In the graph of inconsistent prescriptions the matched prescriptions form an independent set. Any unmatched prescription has a wrong bit, so has at least $q$ neighbors in this set. Distinct strings yield different sets by bit coverage. [Gerbner, Keszegh, Methuku, Patkós and Vizer, v1, Theorems 8–9](https://arxiv.org/pdf/1709.04720v1#page=4) bound counts for general graphs. Their lower example for even $q$ has normalized exponential base at least $`36^{1/9}\gt\exp(1/\mathrm e)`$. The proof here uses coverage of each prescribed bit, a stronger property than domination in the graph.
* After removing zero products, (15) implies that the projected columns of all directed cuts belong to the projected span of the exceptional row factors, and likewise on the column side. Indeed the Gram matrix in (15) has range equal to the projected cut span and its transpose has the same range. Thus both excesses on the full cube are at most the number of noncuts. A direct interval argument can charge actual violations more strongly. The distinct point of (23) is that the excesses are **ranks** even if all products are noncuts.

[Lean](Excess.lean) proves the charge estimate from the mass and coverage inequalities, including the pointwise exponential bound and the summation over bits. [Exact checks](excess.py) test all 6,885 combinations of a nonempty group of three-bit words and a partial assignment, plus eight multiplicities on the three-state example. The certificate, conditional probability construction and passage to excess ranks remain hand proofs.
