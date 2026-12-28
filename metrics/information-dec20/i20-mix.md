# The component rate with bounded groups of parity triples

MIX · 20 December 2026 · i20-mix · Handwritten derivation. [Question](https://github.com/amcnamara/research-complexity/blob/2c9d8f1c1e20f6acb5d8d0965ce2af1fc79aa38e/PROGRAM.md#cost-of-mixing-simple-models-mix) · [Envelope](../../branches/pairwise-menus-for-positive-triples.md) · [Dense obstruction](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md). No class obligation changes.

Let $`p=(1+\rho)/2`$ lie strictly between one half and one. Each independent triple is even with probability $p$ and uniform within either parity. There are $n$ triples. A component is a product over a partition into groups of at most $k$ triples, with an arbitrary positive pairwise Gibbs law on the visible bits inside each group. Both the partition and parameters may change with the component. Mixture weights are unrestricted probabilities. Charge the log count of components in nats. No auxiliary sites are allowed.

**Result.** For $`1\le k\le7`$ the minimum log count divided by $n$ at global cost $`\sum_x P(x)^2/Q(x)\le2`$ converges to the finite optimization below. For $`k=1`$ the same rate permits cost tending to one. This gives an exact benchmark for trying cross edges, including groups of two. Equality between this benchmark and the unrestricted rate remains open.

## Optimization

Let $S$ count even triples and put $`F(a)=\log 4+h(a)`$ with binary entropy $h$. Write $`d(a)=D(\mathrm{Ber}(a)\Vert\mathrm{Ber}(p))`$. For each $`1\le j\le k`$ pick any law $u$ on $j$ triples and any $q$ in the closure of their pairwise family with finite $`D(u\Vert q)`$. Form the three coordinates

```math
 (a,b,e)=\frac1j(\mathbb E_u S,D(u\Vert q),H(u)).
```

Take convex combinations, weighted by fraction of triples. Write $`G_k(a,B)`$ for the greatest resulting $e$ at mean $a$ and average $`b\le B`$. The answer is

```math
 R_k=\sup_{0\le a\le1}\{F(a)-G_k(a,2d(a))\}. \qquad (1)
```

Four terms suffice by convex geometry in three dimensions. Compactness of the simplices and lower semicontinuity of divergence give attainment and upper semicontinuity of $`G_k`$ in its two arguments. In taking limits drop terms of vanishing weight, which lose bounded entropy and mean contributions and can only save divergence. Point masses in the closure ensure feasibility. Entropy subadditivity and concavity give $`e\le F(a)`$ for every combination. At $`a=p`$ all positive-weight terms must have $`u=q`$. At other counts one can spend a strictly positive divergence budget. The factor two comes from squaring the target mass.

## Posterior converse

Let $T$ be the slice $`S=na`$ for integral $na$, with uniform law $U$. Under the target it has probability $w$. Jensen on the slice gives

```math
 D(U\Vert Q)\le\log\sum_x U(x)^2/Q(x)
 \le\log 2-2\log w\le 2nd(a)+O(\log n).
```

Lift $U$ to the component index $J$ using the exact posterior under $Q$. The joint divergence to the proposal and its label equals the original divergence. By the chain rule it bounds the average conditional divergence given $J$. For each label this dominates the sum of divergences of the separate group marginals to the corresponding factors by entropy subadditivity. The same group marginals have summed entropies at least $`H(X\mid J)`$ after averaging. Thus they witness

```math
 \log M\ge I(X;J)\ge\log |T|-nG_k(a,2d(a)+O(\log n)/n).
```

Here $M$ is the number of labels and $`\log |T|=nF(a)+O(\log n)`$ uniformly by binomial counting. Approximate any real $a$ by slices and use upper semicontinuity.

For unrestricted edges the same proof gives a lower bound replacing $`G_k(a,B)`$ by its upper semicontinuous relaxation over all finite group sizes, namely the supremum over all sizes and nearby means and budgets followed by shrinking the neighborhood to zero. In particular the zero-budget boundary requires care.

## Turning random components into finite lists

Fix rate $`R>R_k`$. Choose uniform random permutations of triples and independent uniform translations by even bit strings within each triple. These preserve admissibility and act transitively on each slice. Given any random allowed component $`q_n`$ and a random retained submeasure $`0\le L\le q_n`$, transform both together. At a word in $T$ the transformed retained mass has expectation $`\mu=\mathbb E L(T)/|T|`$. If it is bounded above by $`\mu\exp(n(R-\eta))`$ for fixed $`\eta>0`$, averaging $`\lceil e^{nR}\rceil`$ independent transformed components achieves at least $`(1-1/n)\mu`$ simultaneously at every such word for all large $n$. Indeed the lower-tail Chernoff bound for the rescaled retained variables gives failure probability at most $`\exp(-e^{n\eta}/(2n^2))`$ per word. This accommodates all $`8^n`$ words. Use the full normalized components in the mixture. The retained submeasures only certify lower bounds.

We may work in the closure for each finite $n$. Once the cost is strictly below two and every word is covered, a sufficiently close positive approximation preserves the bound by continuity, with no additional labels.

## Slices away from the mean

Fix any small $`\delta>0`$. For each slice with $`|a-p|\ge\delta`$ choose a combination in (1), then mix in a small fixed fraction of point masses with the same average parity. This costs arbitrarily little entropy and gives uniform positive slack in both

```math
 F(a)-e\lt R,\qquad b\lt 2d(a).
```

Scale term weights by $`n/j`$ and round down to integer numbers of groups. Within each term round down the expected number of occurrences of every group word under $u$. Use only the groups thus counted. The unused triples number $`O_k(1)`$. The residual required count of even triples is an integer between zero and the number unused, since the discarded fractional word counts have exactly these totals. Fill with point masses.

Use $q$ independently in the designated groups. Retain just the arrangements with the prescribed counts per term, all on the required slice. Multinomial counting and continuity of finite entropy give at least $`\exp(ne-o(n))`$ such arrangements uniformly. Their individual proposal probabilities are equal and at least $`\exp(-n(e+b))`$ since rounding down only deletes nonnegative surprisal. Their retained mass is at least $`\exp(-nb-o(n))`$. The ratio to the transformed expectation is bounded by $`|T|`$ divided by the number of arrangements. Hence the list argument applies. Give each such list weight $`1/(n+1)^2`$. The total contribution to the cost is bounded by a polynomial times the maximum of $`\exp(n(b-2d(a))+o(n))`$, which vanishes.

## Central slices and the constant two

Take a finite zero-budget combination at mean $p$ with entropy $`e>F(p)-R`$. We build a fixed length $L$ random product of allowed groups, called a packet. Its random label $A$ specifies the factors. Under its marginal output let $Y$ count even triples. Put $`V=p(1-p)`$. We arrange

```math
 \mathbb E Y=Lp,\quad \mathrm{Var}(Y)=LvV,\quad 1\le v\le k,\quad
 H(X_{\rm packet}\mid A)/L=e_0>F(p)-R.
```

First take a large deterministic packet with rounded group counts. Reserve a small fixed fraction of singleton triples so the mean can be adjusted exactly by choosing their even probabilities near $p$. This is possible with independent bits, using two pinned bits and one biased bit. The rounding error before adjustment is bounded independently of $L$ relative to the desired mean on the unreserved part. Leave at least one singleton nondegenerate. The strict entropy inequality survives. By independence the variance is at most $kLV$, since a count on $j$ triples of mean $jm$ has variance at most $`j^2m(1-m)`$ and $`m(1-m)`$ is concave.

If this variance is below $LV$, randomize between the packet and a packet that chooses with probabilities $`p,1-p`$ between two deterministic outputs of counts $`L,0`$. The latter has variance $`L^2V`$ and the same mean. A fraction at most $`1/(L-1)`$ suffices to reach $LV$. Include this choice in $A$. The conditional entropy loss per triple vanishes as the chosen packet size increases. Fix a sufficiently large size once and for all. The count has lattice span one because of the nondegenerate singleton.

For $n$ divisible by $L$ take iid packets. Retain only words of conditional surprisal at least $`n(e_0-\epsilon)`$ for a small fixed $`\epsilon>0`$. Under the joint law the loss is exponentially small by bounded iid concentration on the finite positive support. Denote the original count probability by $`s_n(a)`$. With

```math
 K(t)=L^{-1}\log\mathbb E e^{tY},\quad K'(t)=a,\quad I(a)=ta-K(t)
```

we have uniformly in a fixed small neighborhood of $p$

```math
 s_n(a)=(1+o(1))\frac{\exp(-nI(a))}{\sqrt{2\pi nK''(t)}}.
```

Indeed tilt each packet by $`e^{tY}`$ and apply Fourier inversion at the tilted mean. On a compact interval of tilts the centered characteristic functions are $`1-LK''(t)z^2/2+O(|z|^3)`$ uniformly near zero with variance bounded below. Off any neighborhood of zero in $`[-\pi,\pi]`$ their moduli are uniformly below one by span one. Scaling by the square root of the number of packets and using Gaussian domination gives the displayed estimate. The binomial target satisfies the same formula with $`I=d`$ and $`K''=a(1-a)`$.

Shrink $`\delta`$ so throughout $`|a-p|\le\delta`$ the retained count expectation is $`(1-o(1))s_n(a)`$ by the exponential loss bound, and $`F(a)+I(a)-e_0+\epsilon\lt R`$ with uniform slack. Thus the retained word bound $`\exp(-n(e_0-\epsilon))`$ permits one common list for the entire central interval. Give it all remaining weight $`1-o(1)`$.

Here $`I''(p)=1/(vV)`$, so $`2d-I`$ has a strict quadratic minimum at $p$. Shrink $`\delta`$ again if necessary. The central cost is bounded above by $`1+o(1)`$ times

```math
 \sum_{|a-p|\le\delta}\frac{w^2}{s_n(a)}
 \longrightarrow \int_{\mathbb R}\frac{\sqrt v}{\sqrt{2\pi}}
 \exp(-(2-1/v)z^2/2)\,dz
 =\frac{v}{\sqrt{2v-1}}.
```

The sum runs over available slices. Use $`z=(na-np)/\sqrt{nV}`$, Taylor expansion on bounded intervals and the uniform quadratic bound for Gaussian tails. This limit increases from one to at most $`7/\sqrt{13}\lt2`$ for the claimed range. The far lists use the final choice of $`\delta`$. Any bounded leftover length outside full packets can be represented exactly in the closure by point masses at constant count overhead and unit moment factor. This proves (1).

The threshold seven is a sufficient variance bound. The proof also works for any fixed larger groups when near-optimal zero-budget packets have variance ratio strictly below $`4+2\sqrt3`$ and at least one. It gives no obstruction at eight.

## Related work and the remaining comparison

[Lei Yu, arXiv:2407.06132v1, 8 July 2024, Theorem 1 part 3](https://arxiv.org/pdf/2407.06132v1#page=4) gives bounds on negative-order Rényi common information. Order minus one corresponds to reverse order two after changing sign and reversing arguments. That distributed simulation model allows two conditional output streams with arbitrary internal dependence. Its factorization and vanishing criteria differ from visible Gibbs factors and our fixed global budget. This preprint is context only. No priority or independent verification is claimed.

The sharp [single-triple envelope](../../branches/pairwise-menus-for-positive-triples.md) controls a stronger decomposition property. Formula (1) instead prices posterior entropy on each count slice. Testing two-triple groups now amounts to comparing the two finite optima. For unrestricted groups a sufficient equality test is an additive upper bound on $`H(u)+c\mathbb E_u S-tD(u\Vert q)`$ for every real $c$ and nonnegative $t$, with the single-triple optimum as coefficient. These are supporting planes of the feasible region after allowing entropy decreases and budget increases. A strict failure at an irrelevant plane alone would leave the operational question open.
