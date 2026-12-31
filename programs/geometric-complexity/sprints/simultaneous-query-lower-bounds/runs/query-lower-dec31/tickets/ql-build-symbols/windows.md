# A nonlinear control against both estimates

The [direction test](tests.md) and the [joint address estimate](joint.md) each give a barrier to the requested growth. Here is a common adverse example. It also illustrates how much can depend on **which** word receives a given tuple of symbols.

Let $`u=2^{20a}`$, $`m=2^{11a}`$, $`j=u`$, $`d=\sqrt u`$ as the positive integer $a$ tends to infinity. Use the $`3u`$ directions in [the splitting control](limit.md). Thus $`m/(\sqrt u\log u)\to\infty`$. I construct symbol partitions with the following properties for all sufficiently large $a$.

1. For every nonempty set $Y$ of sign words, the number of distinct slot-letter pairs used on $Y$ is at least $`u\min(|Y|,m)`$. This meets even the largest possible basic rank requirement on such a set. Indeed the data-space demand is $`u\dim\mathrm{span}(Y)`$ as follows by taking the sum of the requested row spaces.
2. With nonvanishing multipliers, no partition of the slots into groups, taking one event per whole joint letter of each group and the span of the restricted slot response functions there, makes the right side of [the joint estimate (2)](joint.md#a-bound-for-any-regrouping) less than $`mu/2`$. This holds for **every** word law and every feasible overlap charge. The directions also fail the oblique criterion under the operations proved in [the direction control](limit.md).
3. Nevertheless a permutation of the words preserving these properties gives genuinely non-affine partitions for which **no** choice of stored forms, multipliers, directions, or output tags permits full sign recovery. The last argument allows zero multipliers and even arbitrary output decoding from the designated slots.

Thus these tests do not decide the full model. Property 2 addresses whole-slot grouping. It does not exclude finer support decompositions in the quantitative estimate, adaptive masking or another method.

## Window data and the subset count

Place $u$ binary variables on the $`d\times d`$ discrete torus. Use one arbitrary map from the $`2^m`$ input words to these bit arrays. At the slot at site $s$ of each of the three direction families, read as address the $`r\times r`$ window starting there, with $`r=\lfloor\sqrt{\log_2 u}\rfloor`$ and wraparound. This uses $`2^{r^2}\le u`$ letters. Choose the map by independent uniform arrays at every input. We only need existence of one fixed choice.

With probability tending to one **all** sets of at most $`3m/4`$ bit positions have every pattern of length $l$ on them occurring with frequency between $`2^{-l-1}`$ and $`2^{1-l}`$. For a fixed pattern the count is binomial with mean at least $`2^{m/4}`$. The probability of failure is at most $`2\exp(-2^{m/4}/12)`$ by exponential moments. Indeed for binomial count $N$ of mean $b$, $`\mathbb E \exp(tN)\le\exp(b(e^t-1))`$ and one can use $`t=\pm\log 2`$. There are at most $`3^u`$ patterns including unspecified positions, so the union bound suffices.

Property 1 holds simultaneously with probability tending to one. It suffices to check $`l=|Y|\le m`$. If the property fails, the sum of window alphabet counts over the first $u$ slots is less than $`ul/3`$. At least half the sites then have fewer than $`2l/3`$ distinct letters on $Y$. Among these choose $`\lfloor u/(8r^2)\rfloor`$ disjoint windows greedily, since each meets at most $`4r^2`$ possible windows. On a fixed window and ordered input list of size $l$, at least $`l/3`$ letters must repeat earlier values. The probability is at most $`2^l(l/2^{r^2})^{l/3}`$ by designating repeat positions and exposing the letters in order. As $`l\le u^{11/20}`$ and $`r^2=(1-o(1))\log_2 u`$, this is at most $`\exp(-c l\log u)`$ for an absolute $`c\gt0`$ at large sizes. Disjoint windows are independent. The number of lists is at most $`2^{ml}`$, and the number of choices of the disjoint sites is at most $`\binom{u}{\lfloor u/(8r^2)\rfloor}=\exp(o(u))`$ by $`\binom uk\le(eu/k)^k`$. Summing the failure probabilities over $`l\le m`$ gives $o(1)$, since the probability for a specified list and disjoint sites is at most $`\exp(-c' u l)`$ with fixed $`c'\gt0`$. Fix arrays passing both tests.

## All partitions of the slots

Take an arbitrary law $p$ on the words, of relative entropy $H$ from uniform. For any $`l\le3m/4`$ array positions the entropy of their pattern under $p$ is at least $`(l-1)\log 2-H`$. Indeed under uniform words its largest probability is at most $`2^{1-l}`$. The relative entropy of the two pattern laws is at most $H$ by grouping the defining sum using convexity.

Use only the first family, the coordinate directions, to lower bound the costs in [joint (2)](joint.md#a-bound-for-any-regrouping). In each group $g$ let $`T_g`$ be the sites of these slots and $`t_g=|T_g|`$. On every positive-probability joint letter of this group, its function space has dimension at least $`t_g`$. Evaluate on a single word in that letter. The first-family directions are independent and their multipliers are nonzero. Therefore $`s\ge u`$ and

```math
 B\ge\sum_g t_g\big(H+1+\mathcal H(\sigma_g)\big),\qquad
 C\ge\sum_g t_g\sum_{i\ \mathrm{in}\ g}c_i .
```

It suffices to consider $`8B+4uH\lt mu/2`$, so $`H\lt m/24`$. If at least half the sites lie in groups with $`t_g\ge m/4`$, the joint letters of these groups reveal at least $`\lfloor m/4\rfloor`$ starting bits. The entropy bound yields $`8B\ge 8(u/2)(1+(\lfloor m/4\rfloor-1)\log 2)\gt mu/2`$ for large $m$. Thus at least half lie in smaller groups.

There are $`\Omega(u/\sqrt m)`$ nearest-neighbor edges crossing between different groups of the first family. In fact a nonempty set of $`t\lt m/4\lt d`$ sites meets at least $`\sqrt t`$ rows or at least $`\sqrt t`$ columns and fills none. Each such line contributes at least two boundary edges. Sum over the smaller groups using $`\sqrt t\ge t/\sqrt m`$ and count any edge at most twice.

Each crossing edge reveals the same $`l=r(r-1)`$ overlap bits on both sides. Call the edge small if this overlap takes at most $`u^{7/8}`$ different values on the support of $p$. There are $`O(m)`$ small edges. Otherwise take $`t=\lfloor3m/(4l)\rfloor`$ such edges with disjoint overlap regions, greedily, since each conflicts with at most $`8r^2`$ edges. Their joint pattern entropy would be at most $`t(7/8)\log u`$. It is at least $`(tl-1)\log 2-H`$. This is impossible because $`l/\log_2 u\to1`$ and $`(3/4)(1/8)\log 2\gt 1/24`$. More precisely the greedy bound on small edges is $`8r^2 t=O(m)`$. Since $`m=o(u/\sqrt m)`$, a positive fraction of all crossing edges have more than $`u^{7/8}`$ values.

For each such edge between groups $g$ and $h$, fix a shared value of probability $z\gt0$. Sum the pair inequalities over the two sets of joint letters giving that value. Their joint probabilities sum to $z$, and each side has total marginal probability $z$. Hence the charges of those letters on the two sides sum to at least one. Summing over shared values forces a charge above $`u^{7/8}`$ in the two groups together. Each group touches at most $`4t_g`$ crossing edges. Consequently

```math
 4C\ge\Omega\!\left(\frac{u}{\sqrt m} u^{7/8}\right)
       =\Omega(u^{8/5})=\omega(mu).
```

Since $`s\ge u`$, this proves property 2. The exponent uses $`1-11/40+7/8=8/5`$.

## The assignment of tuples to words matters

Keep the entire collection of $N=2^m$ tuples but give them a uniform random permutation of the words. Treat the tuple positions as labeled, even if some coincide. Properties 1 and 2 survive, since the former quantifies over all subsets and the latter over all laws, with the same bit patterns and rank lower bounds on first-family slots.

For any fixed stored forms, each tuple can serve at most eight words. Indeed the span of its at most $`3u`$ selected forms must contain $`x\otimes\mathbb R^u`$ for each served sign vector $x$, even with arbitrary linear output decoding. Thus the served vectors span at most three dimensions and projection on pivot coordinates bounds their number by $`2^3`$. A fixed table of which words can be served at which tuple positions permits at most $`8^N`$ permutations.

There are at most $`\exp(\mathrm{poly}(u))`$ such tables as the real forms vary. To see this, use one free form per slot and letter, so even distinct copies are allowed. There are $`P\le 3u^2 mu`$ real parameters. For each tuple and each word test the rank of the selected forms and the rank after adjoining its $u$ target forms. All minors up to order $`4u`$ suffice. The total count $M$ of polynomials is at most $`N^2 \exp(O(u\log u))`$, each of degree at most $`4u`$. Their zero patterns number at most $`\binom{P+4uM}{P}`$. Indeed take one parameter point for each realized set of nonzero polynomials and form the product over that set. Evaluation at the chosen points, ordered by set size, gives a triangular matrix with nonzero diagonal by set containment. These products are independent in the polynomial space of degree at most $`4uM`$. This proves the count. This is the dimension argument of [Rónyai, Babai and Ganapathy, Theorem 1.1 and its proof](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=5).

The fraction of permutations possibly recoverable is therefore at most $`\exp(\mathrm{poly}(u))8^N/N!=o(1)`$. This even allows redesign of all forms after the permutation. Finally, every window letter has size $`k`$ between $`N/2^{r^2+1}`$ and $`2N/2^{r^2}`$. After permutation its fiber is a uniform $k$-set. For any nonzero binary translation the probability of invariance is zero for odd $k$, and otherwise $`\binom{N/2}{k/2}/\binom Nk\le(ek/N)^{k/2}`$. Union bounding over fewer than $N$ translations and at most $`3u^2`$ letters still gives $o(1)$. Thus one permutation has property 3 and every cell indicator has full binary span of its Walsh support, since a proper span would give a nonzero translation fixing it. This loss of the small-frequency premise does not come from a single exceptional word. It gives no improvement in recovery.
