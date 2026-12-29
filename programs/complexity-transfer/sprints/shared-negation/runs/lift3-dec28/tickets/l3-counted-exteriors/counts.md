# The displacement paid by an exterior count

**GUARD · reuse · candidate.** Fix [the matrix and two laws](slices.md) with $`d=g-1`$. The exterior consists of the positions retained for the count. The omitted block is its complement. The designer can choose both and the cutoff after seeing both laws. Costs are relaxed throughout this estimate.

Allow a common history revealing any pattern on at most $`cM/8`$ bits, with $`c=2^{-16}`$. Condition each law on this same pattern. There are $n$ remaining positions with bottom weight $k$ and top weight $`k+d`$, where $`k/n\in[0.49,0.51]`$. Write $`\mu',\nu'`$ for the conditional laws. Choose any $r$ of the remaining bits and let $X$ be their sum. Old positions in a proposed count simply shift the cutoff. For integers $i$ and $`w\ge1`$, force rejection when $`X\lt i`$, force acceptance when $`X\ge i+w`$, and allow **arbitrary** decisions on the intermediate $w$ counts, including perfect knowledge of the answer. Hence the largest possible advantage is

```math
    \mu'(X\ge i)-\nu'(X\ge i+w). \qquad (5)
```

A single tied count means $`w=1`$. Even if the completion reads the entire mask with arbitrary signs, it cannot exceed (5).

**Bound.** Fix $`0\lt\eta\lt1`$. Uniformly in all those choices, whenever

```math
             1\le w\le(1-\eta)dr/n,
```

the advantage (5) is at most $`M^{-\Omega_\eta(d)}`$. In particular **every** single-tie count with $`r\ge(1+\delta)n/d`$ fails the requested margin for any fixed $`\delta\gt0`$. The exponent improves along every diverging sequence of widths. No union over selected exterior sets will be necessary.

## Counts on uniform slices

Denote by $`p_k(j)`$ the hypergeometric probability of $`X=j`$ on a uniform $k$-set of the $n$ positions. Use probability zero outside the support. Adding a uniform absent position takes that set to a uniform $`(k+1)`$-set. The chance of crossing $i$ is $`p_k(i-1)(r-i+1)/(n-k)`$. Thus the uniform analogue of (5) is exactly

```math
   A(i,w)=\sum_{j=i}^{i+w-1}p_{k+d}(j)
       -\sum_{l=0}^{d-1}p_{k+l}(i-1)\frac{r-i+1}{n-k-l}.       \qquad (6)
```

For $`w=1`$ equivalently use

```math
       A(i,1)=p_k(i)-\sum_{l=0}^{d-1}p_{k+l}(i)\frac{r-i}{n-k-l}. \qquad (7)
```

These hold also for vacuous cuts, interpreting terms with zero probability as zero.

Set $`u=n-r`$, $`a=\min(r,u)`$. If $`u\lt M^{1/3}`$, (3) transfers both count events with exponentially small error by inspecting the omitted bits and using the fixed weights for analysis. Under the uniform coupling a positive contribution in (5) requires that more than $`d-w`$ of the $d$ added positions were omitted. Its probability is bounded by $`2^d(3u/M)^{\eta d}`$ since $`d-w\ge\eta d`$. This includes $`u=0`$. Hence we may suppose $`a\ge M^{1/3}`$, since $`r\ge n/d`$ in the bound.

We record two elementary slice estimates for this range.

1. Outside $`|i-rk/n|\le a^{2/3}`$, both cuts lie on the same side of their respective means by at least $`a^{2/3}/2`$ for large orders. The tails there are $`\exp(-\Omega(a^{1/3}))`$. Indeed for the count on the smaller side sample $a$ positions without replacement, with success fraction $p$. The factorial moments divided by $`j!`$ are at most $`\binom{a}{j}p^j`$. Expanding $`(1+z)^X`$ for $`z\ge0`$ thus bounds the upper moment generating function by the binomial one. For the lower tail count failures. Centering and using $`e^s\le1+s+s^2`$ for $`0\le s\le1`$, choose $s$ equal to the departure divided by $`2a`$. For the larger side use the fixed total. The same proof gives this tail bound when the distance in the hypothesis is multiplied by any fixed positive constant.
2. Inside that range, uniformly for $`0\le l\le d`$ and $`|j-i|\le 4a^{1/8}+2d`$,

```math
              p_{k+l}(j)=(1+o(1))p_k(i),\qquad
             \frac{r-i+1}{n-k-l}=(1+o(1))\frac rn.               \qquad (8)
```

Indeed the adjacent probability ratios are

```math
 \frac{p_k(j+1)}{p_k(j)}=\frac{(r-j)(k-j)}{(j+1)(u-k+j+1)},\qquad
 \frac{p_{k+1}(j)}{p_k(j)}=\frac{(u-k+j)(k+1)}{(k-j+1)(n-k)} .
```

The factors with main scale $r$ or $u$ are separated from zero and differ from their mean values by $`O(a^{2/3})`$, so the ratios are $`1+O(a^{-1/3})`$. Only $`O(a^{1/8}+d)`$ factors are multiplied. The displayed estimates follow, including positivity at the central integers.

Consequently (6) in the central range is at most $`-(\eta/2)(dr/n)p_k(i)`$. If $`a\le cM/2`$, the two sign laws give exponentially accurate transfers of the count events by (3) on the smaller side. For $`a\gt cM/2`$ there are too many possible sets for the preceding cylinder estimate applied directly. We next pay an error that is small relative to the atom even when the atom is in a tail.

## Smoothing with a price relative to the local probability

For either uniform slice and the corresponding sign law, let $`p(j)`$ be the uniform probabilities. At an integer cutoff $z$ the difference of the two upper tails has absolute value at most

```math
 C_0 b\, p(z)+M^{-\Omega(b)} \qquad (9)
```

for $`2\le b\le d`$ and $`a\gt cM/2`$, with $`C_0`$ fixed independently of $b$. We give the details because an additive error of order $`M^{-1/2}`$ alone does not suffice in the tails. It is enough to consider $`0\le z\le r`$, since outside this range both tails agree.

Put $`H=\lfloor cM/(4b)\rfloor`$. Draw an independent angle $V$ on $`[-\pi,\pi]`$ with density proportional to

```math
       \left|H^{-1}\sum_{l=0}^{H-1}e^{ilv}\right|^{2b}.
```

This is an even trigonometric polynomial of degree at most $`b(H-1)`$. Its integral before normalization is at least $`1/(2Hb)`$ by using $`|v|\le1/(Hb)`$, where the real part of the average is at least $`1-1/(2b^2)`$. Its base absolute value is bounded above by $`\pi/(H|v|)`$ by the geometric sum. Integration gives a fixed $C$ with

```math
      \Pr(M|V|\ge t)\le f_b(t)=
       \min\{1,16(Cb/t)^{2b-1}\},\qquad t\gt0.
```

Use $`f_b(0)=1`$. Perturb the count to

```math
        Y=M\big(1+\cos(\arccos(X/M-1)+V)\big).
```

It moves at most $`M|V|`$. For every interval the conditional probability of $Y$ belonging to it is a bounded even trigonometric polynomial of the original angle, by convolution with the density. Thus the probabilities for $Y$ agree to within $`2^{-M/70}`$ by (4), under the two input laws. The angle is an analytic device only.

Take $`R=a^{1/8}`$ and $`q=\lceil C_1 b\rceil`$ with $`C_1`$ a fixed sufficiently large multiple of $C$. The probability of a move at least $`R/4`$ is $`M^{-\Omega(b)}`$. For any integer within $`3R`$ of $z$, the uniform atom there is at most $`2p(z)+M^{-\Omega(b)}`$ by (8) applied at this slice and cutoff, or by the tail estimate if the cutoff is noncentral.

Consider an interval $I$ of length at most $q$ inside $`[z-R,z+R]`$. Under the sign law a count in $I$ gives probability at least half to a perturbed count in the enlargement by $q$ on either side. Compare the latter probability to its uniform value by (4). On the uniform side, positions farther than $`3R`$ from $z$ contribute at most $`M^{-\Omega(b)}`$ in total. For nearer positions, the sum over integer starting points of the probabilities of moving into the enlargement is $`O(q)`$. At distance less than $q$ count the points. At distance between $`j q`$ and $`(j+1)q`$ for $`j\ge1`$ use $`O(q)f_b(jq)`$, summable with an absolute constant by the choice of $`C_1`$. It follows that the unperturbed mass of $I$ under **either** law is at most $`C_2 b\,p(z)+M^{-\Omega(b)}`$.

Split the points within $R$ of $z$ on either side into intervals of length $q$, starting at $z$. The chance that perturbation changes the cutoff test is bounded by their masses times the same summable factors, plus $`M^{-\Omega(b)}`$ for farther points. Comparing the perturbed tests gives (9). All estimates use $`b\le d=O(\log M)`$, so powers of $b$ do not affect the stated negligible remainders.

## Finish the bound

Use (9) at the two cuts with $`b=\lfloor\beta d\rfloor`$, for a sufficiently small constant $`\beta\gt0`$ depending only on $\eta$ and the fixed $c$. In the central range (8) bounds both displayed errors together by $`3C_0\beta d\,p_k(i)+M^{-\Omega_\eta(d)}`$. Here $`r/n\ge c/4`$, so take $`3C_0\beta\lt\eta c/8`$. The negative term of (6) absorbs this cost. In the noncentral range the local probabilities themselves are exponentially small in $`a^{1/3}`$. This proves the bound (5) for the two actual laws on every allowed history, for arbitrary divergent $g$. It uses only count behavior, with no limitation on the work performed at an exceptional count.
