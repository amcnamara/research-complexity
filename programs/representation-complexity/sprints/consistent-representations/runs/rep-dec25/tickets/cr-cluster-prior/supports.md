# What transfers from a connected-support expansion

SYNTH · cr-cluster-prior · for COINS · 26 December 2026 UTC

Use the [source normalization and definitions](../cr-fixed-contrast/power.md#normalize-and-introduce-marks) at `c72031b957f1e9ae924bcd2bf02c2dac1724f527`. Here is a direct transfer of [Barvinok's Theorem 1.1](https://ems.press/content/serial-article-files/52366#page=2) and the subset expansion pattern in [Molnár et al., (43)–(44) and Appendix F](https://backoffice.biblio.ugent.be/download/6774576/01HCCW6K8DETQQSGK2RRSRFB3M#page=7). It gives a simultaneous relative approximation after explicit processing. It also gives inputs for COINS's candidate [exact certificate lemma](../cr-fixed-contrast/local.md#statement). The **different** truncation below keeps all repetitions within a small support. That difference matters for exact pairing.

## One zero-free bound for arbitrary leaf laws

The one-bit case needs only the singleton square root. Otherwise let $G$ be the tree of $`m=n-1`$ internal vertices. Each carries at most two bits, moved up from its attached leaves. For a fixed word $x$, use independent indices, uniform at internal edges and sampled from the normalized nonnegative slice at each leaf. At a zero slice put any fixed probability. Extract the product $L$ of leaf sums, internal dimensions and internal minima. Each internal table including the root becomes $`1+\delta H_v`$ with $`0\le H_v\le1`$, $`\delta=2^{-24}`$. Thus

```math
 Z(y,x)=\mathbb E_x\prod_v(1+y_v H_v),\quad
 Z_U=Z(\delta\mathbf 1_U,x),\quad Z=Z_{V(G)},\quad P=LZ .
```

For $`|y_v|\le 1/10`$ put $`\phi_v=9\log(1+y_vH_v)`$, with the branch at one. Its absolute value and its oscillation when one index changes are at most one by integration along the real $H$ interval, since $`9|y_v|/(1-|y_v|)\le1`$. The factors use at most three independent coordinates apiece and each coordinate appears at most twice. Take $`\lambda=1/9\lt1/(6\sqrt2)`$. Barvinok gives nonvanishing of the expectation of the exponential of $`\lambda\sum_v\phi_v`$, which is precisely $`Z(y,x)`$. There is no bound on the number of possible values per coordinate.

Restrict to $`\ell`$ sites by setting the other variables to zero. Use only their at most $`3\ell`$ incident coordinates. The quantitative part, (1.2) of the published theorem, gives

```math
 2^{-\ell}\le
 \left(e^{-1/9}\cos^3\!\left(\frac{\pi}{4\sqrt2}\right)\right)^\ell
 \le |Z(y,x)|\le e^{\ell/9}\le2^\ell .
```

Indeed $`e^{-1/9}\ge8/9`$ and the cosine is at least $`1-\pi^2/64\gt27/32`$. Use the holomorphic logarithm normalized at zero. For real $`|p|\le1`$, the modulus of the power on this restriction is at most $`2^\ell`$. The Cauchy coefficient estimate on radius $`1/16`$ with $`\ell=|\mathrm{supp}(d)|\le|d|`$ yields the pinned (8),

```math
 \left|[y^d]Z(y,x)^p\right|\le32^{|d|}.
```

For **complex** $`|p|\le1`$, use radius $`1/20`$. The polynomial in $t$ given by $`Z(ty,x)`$ has degree at most $`\ell`$, constant one, and roots outside the closed disk of radius two. Factoring it into linear terms gives the normalized log at $`t=1`$ of modulus at most $`\ell\log 2`$ by the log series. Cauchy now gives $`40^{|d|}`$. This second estimate needs only nonvanishing. The modulus bound alone does not bound the imaginary part of the logarithm.

## Apply subset inversion after marginalization

For $`p=1/2,-1/2,1`$ set

```math
 w_p(S)=\sum_{U\subseteq S}(-1)^{|S|-|U|}Z_U^p,\qquad
 C_p=\sum_{\substack{S\subseteq V(G)\\ \text{each component of }G[S]\text{ has size }\lt K}}w_p(S).
```

Here $`K=\lceil\log_2(n+1)\rceil+s`$ with integral $`s\ge1`$. Use the exact $Z$ whenever exponent one is required. Write $`C_+=C_{1/2}`$, $`C_-=C_{-1/2}`$. Empty support has weight one. Restrictions to nonadjacent components involve disjoint indices, so the powers factor and inversion distributes over the components. The only visible bits needed for $`w_p(S)`$ are those at sites in $S$. Absolute convergence and inclusion-exclusion identify it with the sum of the Taylor terms having **exactly** support $S$. Summing the geometric majorant over all positive multiplicities at each site gives

```math
 |w_p(S)|\le\left(\frac{32\delta}{1-32\delta}\right)^{|S|}\le2^{-18|S|}.
```

For example an isolated nontrivial site keeps its full power. The pinned degree cutoff retains a finite binomial sum instead. Even a single deterministic site can distinguish these two outputs.

**Coefficient access.** For every small connected set of size $j$, tabulate each of at most $`4^j`$ local strings using all $`2^j`$ restrictions. Each restricted expectation is computed by a forest contraction. Average missing neighbors independently using their edge laws. A message indexed by one parent label sums over at most two further labels, so a restriction takes $`O(jr^3)`$ scalar operations once leaf laws and minima are available. Use positive square roots or reciprocals of these positive scalars in forming constants. The number of connected sets of size $j$ containing a fixed starting site is at most $`9^{j-1}`$ by a traversal of length $`2(j-1)`$ in a degree-three tree. The cost over all such sets and bits is $`m r^3 2^{O(K)}`$, including the initial input scans. This is real arithmetic with square roots for the tables. No extraction of circuit weights at prescribed bit precision is asserted. For the pinned coefficients of total degree $`j\lt K`$ one can instead perform forest contractions in the truncated polynomial ring on that component, discarding total degree above $j$. At most $`\binom{2j}{j}`$ monomials suffice. A finite binomial expansion at one and naive convolution still cost $`r^3 2^{O(j)}`$ per local string, avoiding an $`r^j`$ enumeration.

**A single representation.** Use the zero letter at an unmarked site and its local string at a marked site. Across each edge encode the two endpoint occupancies. Each endpoint checks its own occupancy against its letter. If both are occupied, specify the entire crossing component of size below $K$ and all its strings. This costs $`2^{O(K)}`$ possibilities at that edge. At a marked vertex touching another marked vertex, require identical component descriptions on the occupied incident edges. Check membership, string and the exact set of occupied neighbors locally. Connectedness then forces the description throughout the component. A marked site without marked neighbors handles a singleton directly. Insert the weight once at a canonical vertex of each component. Unoccupied vertices contribute one. Thus admissible letters have exactly one matching assignment and the product of the specified weights. The marked tensor for $Z$ uses bond at most $r$ directly, choosing the constant or $`\delta H_v`$ locally with the leaf laws integrated. Evaluation sums unmarked and matching marked letters at every site.

Use the [same balanced hierarchy](../cr-fixed-contrast/local.md#boundary-data) built from $G$ and bit placement for all of these functions. Each piece has at most three exposed edges. For maximum bond $W$, a piece has at most $`W^3`$ boundary entries, each a sum over at most $`W^6`$ child products. A two-bit singleton uses the fixed bit split, empty scopes are constants and resulting unary chains can be composed. Even $`O(mW^9)`$ edges per scalar suffice. Each input string is tested locally. The construction never chooses a new circuit after observing the word.

## What the product cancellation buys

For either $`Q=Z C_-^2`$ or $`Q=C_+ C_-`$, group terms in the product by the **union** $S$ of the supports, using the same local bit string wherever factors overlap. The union coefficients factor over connected components. On any nonempty connected component $T$ of size below $K$, the summed coefficients on subsets of $U$ for each $`U\subseteq T`$ are exactly the product of the corresponding powers of $`Z_U`$, hence one. Inversion gives zero at $T$. Thus any single small component annihilates the whole union coefficient.

Write $`e(S)`$ for the coefficient at $S$ in $`2^K(Q-1)`$. Its constant term is zero. Each marked site chooses one of at most seven nonempty subsets of the factors. The total support size with multiplicities is at least $`|S|`$. For surviving nonempty $S$,

```math
 |e(S)|\le2^K(7\cdot2^{-18})^{|S|}\le2^{-14|S|}.
```

For each fixed word, summing over ordered lists of components overcounts all surviving supports. With $`u=m\sum_{j\ge K}9^{j-1}2^{-14j}\le 2m\,2^{-10K}\lt1/2`$, this gives $`|2^K(Q-1)|\le u/(1-u)\lt1`$. This bound holds throughout the real segment from zero to $`\delta`$, so both approximants stay positive by continuity. Writing $`\eta=2^{-K}`$, the identity $`C_+^2/Z=(C_+ C_-)^2/(Z C_-^2)`$ gives the same $`1\pm5\eta`$ pointwise relative guarantee as (7) for $`(\sqrt L C_+)^2`$. At a zero of $L$ equality holds. This approximation is independent of the certificate lemma.

**Conditional exact lists.** Form tensor products and sum locally over choices of participating factors, subtracting one rank-one tensor for the empty support. The bond for the scaled coefficient tensors is at most $`W=1+r\,2^{O(K)}`$. Hence they meet COINS's [certificate hypotheses](../cr-fixed-contrast/local.md#statement) with binary marks, meeting its component threshold with room in the coefficient bound. Assuming that lemma, all four functions $`1\pm2^K(Q-1)`$ have exact compatible lists. With $b$ the constant type count, height $`d_*=O(\log(m+1))`$, $`R=1+O(b(K+1)^3 W^3)`$ and $`J=O_b(m b^{d_*}R^4)`$, the [expanded edge charge](../cr-fixed-contrast/local.md#exact-lists-and-edge-count) is $`O_b(J(mR^6+1)^2)`$ per list including the final sum. The first plus sign mixed with the constant one in proportions $`\eta,1-\eta`$ gives $`Z C_-^2`$. Absorb $`\sqrt L`$ into the unary tables of the amplitudes for $`P C_-^2`$. These are certificates with the new $`C_\pm`$. The published formulas with $A,B$ use the pinned degree cutoff and are credited to COINS.

## Reproducible checks

[Supports.lean](Supports.lean) proves the product rule for subset sums of union coefficients, uniqueness at nonempty support for constant totals, and both cancellations on a small component given those totals. Its three reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [supports.py](supports.py) makes every restricted $`Z_U`$ a rational square by taking two independent copies of a binary-edge comb, multiplying their site entries at shared visible bits. An unused leaf slice fixes each minimum at one. The last leaf has sum zero on one bit value, with the corresponding fallback law used there. Internal dimensions are four. At $`n=6,K=4`$ the exact rational run finds 192 nonzero correction coefficients in each product over 64 words. The approximation has nonzero error on all 32 positive words and is exact on all 32 zeros. The analytic estimates, rank and cost bounds are hand arguments. The certificate lemma is imported without review.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-cluster-prior
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Supports.lean")
python3 -B -Werror "$ticket/supports.py"
node graph/github_math.cjs "$ticket/supports.md"
```
