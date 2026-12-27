# Many sparse accepted patterns and an arbitrary decoder

**Density · candidate hand proof.** The [moment comparison](moments.md) can transfer a whole output distribution after controlling a tail on **all distinct lists**, including the errors. No polynomial representation of the decoder is needed here. The additional condition concerns a count of active representatives. It can hold with more than polynomially many images.

Use the same seed, common prefix and notation as in the moment comparison. The center for the representatives may be chosen separately on each prefix cell. Let $S$ count disagreements with it. It suffices that for some fixed $`0\lt\theta\le1`$,

```math
\mathbb E_{U\mid D}(1+\theta)^S=m^{o(1)}.\qquad (23)
```

Then $`W\ge m^{2-o(1)}`$. In fact the conditional failure probability at this seed can be any fixed constant below one, provided the success mass is bounded below and false acceptance remains zero. The proof handles $`r=2w-1`$ and a prefix of depth $`m^{1-\zeta}`$ for any fixed $`\zeta\gt0`$ including the affine outputs. It does not use the image cap otherwise.

A more flexible sufficient condition, used in the proof, is that along a sequence of integers $`k\to\infty`$ with $`k=o(w)`$,

```math
M=\mathbb E_{U\mid D} A_{2k}(S)=\exp(o(k)),
\qquad A_t(s)=\sum_{j=0}^t\binom sj\theta^j .\qquad (24)
```

For (23) take $k$ growing faster than one plus the logarithm of that moment, for instance the ceiling of the geometric mean of this quantity and $w$. Also (24) holds if successful inputs have $`S\le j=o(w)`$ and errors have $`S\le R`$ with $`(j+1)\log(R+2)=o(w)`$ and $`\alpha\le m^{-3}`$. Choose $k$ growing faster than $`j+1`$ but slower than $`w/\log(R+2)`$. Then the success contribution is at most $`(1+\theta)^j`$ and the error contribution is at most $`\alpha(R+1)^{2k}`$, by encoding subsets as padded lists. This includes bounded success weight and subpolynomial error weight.

## Compare the intersections of many active paths

Suppose $`W\le m^{2-\varepsilon}`$ along a subsequence, for fixed $`\varepsilon\gt0`$. Use the prefix **without** additional sampling. In the setup of (19) take $`J=10w`$, $`b=2J+2`$ and $`B=(2kr+1)b`$. Project out positions of short prefix rows as before and partition by their labels. The removed set has size at most $`Bm^{1-\zeta}=o(m)`$. Choose a cell where $`u(A)`$ is bounded below by a positive constant and $`\mathbb E_u[\mathbf1_D A_{2k}(S)]\le C M`$ for a fixed $C$. Indeed the original success mass is bounded below. Cells with expectation above $CM$ have total probability at most $`1/C`$. Fix $C$ large enough and average over the rest. A cell with positive success mass has distinct fixed labels.

For each collection $T$ of at most $`2k`$ representative paths we can ensure $`F_T\subseteq I`$ has at most $`|T|rb`$ positions and is **nested**. Starting from the empty set delete the support of any nonzero projected row on at most $b$ positions, and stop when none exists. At most $`|T|r`$ deletions are possible by the independence argument before (19) and the choice of $B$.

This rule gives the least closed set of positions. In fact, fix any larger row span and any terminal set for that span. If the deletions so far are contained in this terminal set, a row justifying the next deletion has at most $b$ nonzero positions outside it. It has none there by terminality. Therefore the new deletion also lies inside. This proves nesting for all subcollections at once and avoids adding the costs of their closures.

Use the finite planted measure $`\nu`$, the factors $`\rho,\eta`$, the hit monomials $`Z_T`$ and the distinct masses $`p_T`$ of (19)–(20). Here $`\Delta=\binom B2/\binom{|I|}2=m^{-2+o(1)}`$. Those two comparisons hold for the present nested sets, using (20) up to one extension of a set of size $`2k-1`$.

Let $G$ require externality to every active subset of size at most $k$. Put $`q_T=\nu[Z_T;G]`$. For $`|T|\le k`$ we have

```math
q_T\le(\rho+\eta)p_T,\qquad
q_T\ge(\rho-\eta)(1-\Delta)p_T
 -2W\Delta \sum_{|J'|\lt k}p_{T\cup J'} .\qquad (25)
```

For the lower bound start external to $T$. If some active subset $L$ of size at most $k$ is internal, append its indices in increasing order, keeping the already active $T$. By nesting, there is a first transition to internal. The indices previously appended form a set $J'$ of size below $k$. For this set and the next index, (20) charges at most $`2\Delta p_{T\cup J'}`$. There are at most $W$ choices of the next index. This counts sets, even if a transition has many possible witnesses.

Summing (25) gives

```math
\sum_{|T|\le k}|q_T-\rho p_T|\le
O\left(\eta+(W+1)\Delta\right)(3/\theta)^{2k}CM
\le m^{-\varepsilon+o(1)} ,\qquad (26)
```

where we may decrease $`\varepsilon`$ to at most one. To see the count, for given active indices and union $`T\cup J'`$ of size $j$ there are at most $`3^j`$ ways to assign its members to one or both sets. The sum is bounded by $`(3/\theta)^{2k}A_{2k}(S)`$. This is where (24) is used. In addition (25) gives $`\nu[A_k(S);G]\le(\rho+\eta)CM`$.

## From these intersections to the entire output

Let $P$ be $`\rho u`$ restricted to $D$, and let $Q'$ be $`\nu`$ restricted to $G$. Regard both as measures on the subset $X$ of active representatives. Their total $`A_k(S)`$ moments are $`O(M)`$, with $`S=|X|`$. We prove that their integrals of every $`g:2^{[W]}\to[0,1]`$ differ by $`o(1)`$ uniformly. Agreement of a few individual joint moments without a tail estimate would not give this conclusion.

For complex $z$ define the polynomial

```math
g_z(X)=\sum_{Y\subseteq X}g(Y) z^{|Y|}(1-z)^{|X|-|Y|}
=\sum_{T\subseteq X}c_T z^{|T|},
\qquad c_T=\sum_{Y\subseteq T}(-1)^{|T|-|Y|}g(Y).
```

For real $`0\le z\le1`$ this retains each active index independently with probability $z$ before applying $g$. In particular $`g_1=g`$, and $`|c_T|\le2^{|T|}`$. Write

```math
F(z)=\int_{S\le k}g_z(X)\,d(Q'-P)(X).
```

On any disk of radius $`\theta/2`$ centered at a point of $`[0,1]`$, $`|z|+|1-z|\le1+\theta`$. Thus $`|F(z)|\le O(M)=\exp(o(k))`$ by the first formula and $`(1+\theta)^S=A_k(S)`$ for $`S\le k`$.

On $`|z|\le\theta/4`$ we have the stronger bound $`|F(z)|\le\exp(-\Omega_\theta(k))`$. Indeed the integral of the truncation through degree $k$ of the second formula over **all** $X$ is bounded in absolute value by (26), since $`|c_T z^{|T|}|\le1`$. For $`S\gt k`$ its absolute value at $X$ is at most

```math
\sum_{j=0}^k \binom Sj (\theta/2)^j\le\left(\frac{1+\theta/2}{1+\theta}\right)^k A_k(S).
```

For the inequality, the ratio to $`A_k(S)`$ is the weighted mean of $`2^{-j}`$ with weights $`\binom Sj\theta^j`$. Increasing $S$ by one multiplies these weights by $`(S+1)/(S+1-j)`$, increasing in $j$. The mean of a decreasing function cannot increase under this change, by pairing terms in the cross product. At $`S=k`$ the ratio is the displayed power. Integrate and use $`M=\exp(o(k))`$. Also $`m^{-\varepsilon+o(1)}=\exp(-\omega(k))`$ since $`k=o(w)`$.

For clarity, propagate this small bound using only finite polynomials. Put $`R=\theta/8`$. At a center $`x\in[0,1]`$, assume bounds $a$ and $b'$ on disks of radii $R$ and $`4R`$. Each coefficient of $`(z-x)^j`$ has absolute value at most $`\min(a/R^j,b'/(4R)^j)`$. This follows by averaging the polynomial against the inverse power of order $j$ on equally spaced circle points numbering more than its degree, then dividing by the radius to power $j$. The geometric mean of the two bounds is $`\sqrt{a b'}/(2R)^j`$. Summing at radius $`3R/2`$ gives at most $`4\sqrt{a b'}`$. Thus the small bound on a disk of radius $R$ survives a shift of its center by at most $`R/2`$, with a changed constant in the negative exponent. Use the uniform $`b'=\exp(o(k))`$ above and at most $`\lceil16/\theta\rceil`$ such shifts from zero to one.

Finally the discarded $`S\gt k`$ mass at $`z=1`$ is $`O(M)(1+\theta)^{-k}=o(1)`$ since $`A_k(S)\ge(1+\theta)^k`$ there. So the full integral difference is $`o(1)`$ as claimed. Apply it to the decoder with the fixed prefix and center. Its integral under $P$ is $`\rho u(A)`$, bounded below by a positive constant. Under $Q'$ it vanishes because every retained input has a collision. This contradiction proves the result.

## Which models does the moment condition cover?

For the [two-direction control](upper.md), conditional on **each** distinct input, $S$ has binomial law over seeds of mean below one. Its expectation of $`(1+\theta)^S`$ is at most $`e^\theta`$. Averaging over uniform distinct lists and using Markov gives a positive fraction of seeds with bounded moment and success mass bounded below. Thus this criterion captures the free control at its natural width. The support and moment conditions concern different features. A flag can read the whole list while remaining rare.

For [the extra block flags](padding.md), (15) already obstructs prediction, and at the natural center their typical number of hits is of order $`w^2`$. Even on distinct inputs a vanishing lower-tail probability under the full uniform law remains vanishing by conditioning. More generally the ticket gives only a cap on the number of accepted images and the total probability of erroneous inputs. It does not bound their contribution to (24). The polynomial weighting of [the third-moment argument](moments.md) can tolerate larger errors at high weights when its decoder hypothesis holds.
