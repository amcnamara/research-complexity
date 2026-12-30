# Exact coordinate cubes on one price fiber

This is the geometric step of the independent check of [the visible rank implication (28)](../overlapping-columns/rank.md) at `d7fe044e5952f3a7bb0bf08daf3a3dd2079c81f5`. It suffices to leave a positive fraction of exactly free edges in each tested block. The other weights can depend on these edges. We first show how to prescribe the distribution of the free coordinates across many blocks.

## A cube section with a choice of coordinates

For every $`\eta\gt0`$ there is $`a(\eta)\gt0`$ with the following property for all sufficiently large $N$. Let $A$ be any linear map on $`\mathbb R^N`$ of rank $`b\le a(\eta)N`$. Exclude any family of at most $`2^N e^{-\eta N}`$ subsets of the coordinates. There is a remaining set $U$ such that

```math
 \mathop{\mathrm{proj}}\nolimits_U\big([-1,1]^N\cap\ker A\big)=[-1,1]^U .           \qquad (1)
```

The exclusion may depend on $A$. In particular, no bound on a coefficient or a condition number is required.

**Counting facts.** A family of subsets shatters $S$ if its traces realize all subsets of $S$. The number of shattered sets is at least the family size. Indeed split at the last coordinate and remove that coordinate from both parts. A set shattered by the union of the traces is shattered in the original family. A set shattered by their intersection is shattered with the last coordinate adjoined. The two kinds are disjoint and the two family sizes after union and intersection sum to the original size, proving the assertion by induction from the empty ground set.

Write $`H(x)=-x\ln x-(1-x)\ln(1-x)`$. For $`0\lt x\le1/2`$ the count of subsets of size at most $`xN`$ is bounded by $`e^{NH(x)}`$. Weight each term of the binomial expansion of $`(1+u)^N`$ with $`u=x/(1-x)`$ and use $`u^m\ge u^{xN}`$ on the specified sizes.

Choose $`0\lt\rho\lt1/4`$ with $`2H(\rho)\lt\eta/2`$. Choose $`0\lt a(\eta)\lt\rho/2`$ so that $`H(2a(\eta))\lt \rho^2/4`$. Let $V$ be the row space of $A$. For $`v\in V`$ and $`t\in[-1,1]`$ consider the signs that are positive on $`\{i:v_i\ge t\}`$ and negative elsewhere. Such sets are nonnegative loci in $`V+\mathbb R\mathbf1`$. If a set of positions is shattered, the coordinate evaluations there are linearly independent on that space. Indeed, given a putative nonzero dependence, realize the signs of the coefficients and the opposite pattern, choosing ties arbitrarily. Subtract the second realizing vector from the first. Every nonzero coefficient now multiplies a coordinate strictly of its own sign, a contradiction. Thus at most $`b+1`$ positions can be shattered. For large $N$ this is at most $`2a(\eta)N`$, and the number of threshold patterns is at most $`\exp(N\rho^2/4)`$. See [the threshold lemmas](Patterns.lean).

**From signs to vertices.** A uniform sign vector $`\sigma`$ has inner product at least $`\rho N`$ with a given sign vector with probability at most $`e^{-\rho^2N/2}`$. Use the exponential moment at parameter $`\rho`$ and $`\cosh t\le e^{t^2/2}`$, which follows term by term from the series. See [the finite moment calculation](Signs.lean). By the union bound at least $`2^{N-1}`$ signs have inner product at most $`\rho N`$ with every threshold pattern.

Fix such a sign vector. Averaging the threshold signs of $v$ over uniform $`t\in[-1,1]`$ gives $v$ clipped to $`[-1,1]`$ coordinatewise. Hence for all $`v\in V`$,

```math
 \|\sigma-v\|_1\ge\|\sigma-\mathrm{clip}(v)\|_1
    =N-\langle\sigma,\mathrm{clip}(v)\rangle\ge (1-\rho)N .
```

The maximum of $`\langle\sigma,z\rangle`$ over the cube section in (1) equals the distance on the left minimized over $V$. For the upper bound subtract any $`v\in V`$ in the pairing. For the lower bound, at distance $d$ define a functional by $`v+c\sigma\mapsto cd`$ on $`V+\mathbb R\sigma`$. The distance definition gives norm at most one in the $`\ell_1`$ norm. A norm-preserving extension has coefficient vector $`z\in[-1,1]^N`$ orthogonal to $V$, attaining $d$. This uses only finite-dimensional Hahn–Banach.

Take a maximizing vertex $`z(\sigma)`$. At most $b$ coordinates are strictly between the bounds. Otherwise a nonzero kernel vector supported on the interior coordinates permits a small step in both directions. Every wrong saturated coordinate costs two in $`N-\langle\sigma,z(\sigma)\rangle`$. Therefore the set $`B(\sigma)`$ where the coordinate differs at all has size at most $`b+\rho N/2\le\rho N`$.

Group the good signs by $`B(\sigma)`$ and by the positive signs on that set. There are at most $`\exp(2NH(\rho))`$ records, counting each of the two small subsets separately. Some class has size at least $`2^{N-1}\exp(-2NH(\rho))\gt2^N e^{-\eta N}`$ for large $N$. Using the count of shattered sets again, this class shatters some nonexcluded $U$. None of the coordinates in the common exceptional set can be in $U$, since their signs are fixed in the class. Thus the vertices agree exactly with the signs on $U$ and realize every corner there. Convexity proves (1). See [the erasure and shattering lemmas](Corners.lean).

## Applying the section twice

Use the assignment's full family with three selector groups and two payload parts $`L,R`$ of sizes at least $`\alpha n`$ each. Write $t$ for the total number of selectors, $`m=|L|+|R|`$, and $`h=|L||R|`$. The price is affine in the weight matrix $X$ and endpoint totals $`b_{iv}`$. Fix a linear observation $M$ on the price space. We will keep $`Mw`$ fixed on a simultaneous experiment. Set

```math
 c_*=\alpha(1-\delta)/32,\qquad s=\lfloor c_* n\rfloor,\qquad
 \eta_1=\alpha^2/64,\qquad \eta_2=c_*^2/64,\qquad
 \gamma=\tfrac12\alpha^2\min\{a(\eta_1),a(\eta_2)\}.
```

Suppose $`\mathrm{rank}(M)\le\gamma n^2`$. All subsequent lower thresholds on $n$ depend only on $`\alpha,\delta`$.

**Selector totals.** On the $`N=tm`$ total coordinates take the linear observation induced by $M$ on changes of totals with fixed weights. Append the $t$ sums of the changes, one per selector across both parts. The resulting map has rank at most $`\gamma n^2+t\le a(\eta_1)N`$ for large $n$, using $`N\ge6\alpha^2 n^2`$.

Exclude coordinate sets where, in some group, fewer than half its selectors contain at least a quarter of each part. In a uniformly random coordinate set a particular selector fails with probability at most $`2e^{-\alpha n/8}`$, by the fair sign tail used above. The selectors use disjoint coordinates. The probability of the exclusion is therefore at most

```math
 3\cdot 2^n (2e^{-\alpha n/8})^{\alpha n/2}\le e^{-\eta_1 N}
```

for all sufficiently large $n$, since $`N\le n^2`$. Use (1). Keep the successful selectors, numbering $`T\ge\alpha n`$ altogether, and trim their selected positions to blocks $`L_i,R_i`$ of size $s$ on each side. Discard the selected positions on unused selectors. The projection property persists on this smaller set.

At any fixed $X$ define center payments by splitting internal edges of each block and of its complement equally, paying every crossing wholly to its complementary end. On unused selectors take the block empty. Let $`w_0(X)`$ be this center price. Fix any assignments on all the active blocks simultaneously. Their changes from the center have absolute value at most $`s(1+\delta)/2\le s`$ per endpoint and sum zero in each block. By (1) scaled by $s$ they extend to changes on all totals of magnitude at most $s$, annihilating the observation and the appended sums. On each complement the required changes sum to zero.

**Realizing the extension.** On one complement let $`p',q'`$ be the left and right sizes and $`l_a,r_j`$ the required total changes there. Add to the left half payment and subtract from the right half payment the quantity

```math
 d_{aj}=\frac{l_a-\bar l}{q'}-\frac{r_j}{p'},\qquad
 \bar l=\frac{1}{p'}\sum_a l_a .                                      \qquad (2)
```

Row sums are $`l_a`$ because $`\sum_j r_j=-\sum_a l_a`$, and negated column sums are $`r_j`$. Both sizes are at least $`\alpha n/2`$. Thus $`|d_{aj}|\le 2s/q'+s/p'\le6s/(\alpha n)\le(1-\delta)/2`$. Every payment stays nonnegative. This construction, verified in [Routing.lean](Routing.lean), preserves every crossing and works also on unused selectors. All these completions satisfy $`Mw=Mw_0(X)`$. They may depend on the entire tuple.

**Weights.** The map $`X\mapsto Mw_0(X)`$ is affine. Its linear part on $h$ edges has rank at most $`\gamma n^2\le a(\eta_2)h`$. Exclude edge sets containing fewer than $`s^2/4`$ edges in any retained block. A uniform random edge set fails with probability at most $`n e^{-s^2/8}\le e^{-\eta_2 h}`$ by a union bound using $`s\ge c_*n/2`$ for large $n$. No independence between blocks is needed.

Apply (1) to get a set $F$ of edges outside this exclusion. For each sign choice $`\sigma\in\{-1,1\}^F`$, fix one kernel completion $`z(\sigma)\in[-1,1]^h`$ with these signs on $F$ and put

```math
 X(\sigma)=\mathbf1+\delta z(\sigma).
```

Then $`Mw_0(X(\sigma))=Mw_0(\mathbf1)`$, the weights are admissible, and **all** simultaneous block assignments at **each** such matrix have completions on that same fiber. At each retained selector at least $`s/8`$ of its right labels have at least $`s/8`$ selected edges to its left block. Otherwise even counting every possible edge at those right labels and fewer than $`s/8`$ per other label would give fewer than $`s^2/4`$ selected edges. The blocks, selected edge locations and matrices are fixed before choosing any selector symbols.
