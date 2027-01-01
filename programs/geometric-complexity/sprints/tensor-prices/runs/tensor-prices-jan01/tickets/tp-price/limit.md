# Taking the power limit before approaching ties

**PRICE · author candidate.** For every fixed format, the regularized numerical price is lower semicontinuous, even when some entries vanish. Consequently full-support probes of any fixed real added body retain its entire regularized price. This also holds if one excludes avoidable optimizer ties among those probes. With all singleton frequencies frozen and probes confined to an arbitrarily small ball we obtain a comparison with the complete problem at a smaller size. All claims concern the [direct objectives](../../../../../objective-mixtures/MODEL.md) and the [numerical price](../../../../TRANSFER.md) at `4529bbda0f9b89ce95cd552baaf13095d3828b3b`.

## Restricting a large atom to an old support

Let $X$ be a nonzero nonnegative tensor on a fixed finite set of sites and finite index sets, with $d$ entries and minimum positive entry $m$. Let $Y$ be close to $X$. Fix constants $`0\lt a\le1\le b`$ with $`aX\le Y\le bX`$ on the old support and $`Y\le\epsilon`$ outside it. Bound $Y$ by $M$ everywhere with $`M\gt \epsilon\gt 0`$. As $`Y\to X`$ we may take $`a,b\to1`$, $M$ fixed and $`\epsilon\to0`$.

Fix a cut and one dominated atom $D$ of $`Y^{\otimes p}`$. Set $`\tau=1/(2d)`$. Call a word of old positive entries high when its share in $D$ is at least $`\tau^p`$. For any two high words interchange their column words across this cut. The product of the two crossed entries of $D$ equals the original product. If $r$ coordinates in the **first** cross leave the old support, then

```math
 (\tau a m)^{2p}\le M^{2p}(\epsilon/M)^r,\qquad
 r\le\eta p,\qquad \eta=\frac{2\log(M/(\tau a m))}{\log(M/\epsilon)} .
```

**Fractional restriction.** High words admit a fractional cover by product rectangles contained in the old powered support, of cost at most

```math
 2H^p,\qquad H=(1+d\gamma)\gamma^{-\gamma},\qquad
 \gamma=2\sqrt{d\eta}\lt 1
```

for sufficiently small $`\epsilon`$. If there are no high words take the empty cover. Otherwise give them **any** probability law. Independently draw two words and cross the first row word with the second column word. Writing $`u_j,v_j`$ for the law's row and column marginals at coordinate $j$ gives

```math
 \sum_j\sum_{(i,l):X_{il}=0} u_j(i)v_j(l)\le\eta p .
```

At each coordinate, for each forbidden cell delete the endpoint of smaller marginal probability. The remaining rectangle is legal. The expected number of coordinates of one draw outside their chosen rectangles is at most the sum of the deleted probabilities with repetitions. Each is at most the square root of the product. Cauchy–Schwarz with at most $`pd`$ terms bounds the expectation by $`p\sqrt{d\eta}`$.

At least half the law therefore misses at most $`\gamma p`$ rectangles. Replace the missed rectangles by single positive cells. Allow every choice of positions and patches, keeping the other coordinate rectangles fixed. There are at most

```math
 \sum_{i\le\gamma p}\binom pi d^i\le \gamma^{-\gamma p}(1+d\gamma)^p
```

possibilities, by the binomial expansion. Some legal product rectangle captures at least $`1/(2H^p)`$ of the law. The set of all legal product rectangles is fixed independently of the law. Finite minimax now gives a distribution on them covering every high word with that probability, proving the fractional claim.

**Recover the actual shares.** Restrict $D$ to each such product rectangle and multiply by $`b^{-p}`$. These are dominated rank-at-most-one atoms for $`X^{\otimes p}`$. With the fractional weights, their aggregate share on high words is at least $`(a/b)^p`$ times the original share. For the other old words add one singleton atom per word at full old value with weight $`\tau^p`$. Total added cost is at most one, and even the low shares are now paid. Divide by $`2H^p+1`$, padding with zero if necessary. This sends each atom, hence each convex mixture for $Y$ at this power, to a convex mixture for $X$ with share at least

```math
 \frac{(a/b)^p}{2H^p+1}\ \text{ times the original share}
```

everywhere on the old support. No new atom has to be independent across copies.

Use any one law on the old positive words in all cuts. Transferring a minimizing mixture separately on each cut adds at most the negative log of this factor to its loss. The law is also available on the new table. Thus for the normalized weighted price of the brief,

```math
 F(X^{\otimes p})\le (b/a)^p(2H^p+1) F(Y^{\otimes p}),\qquad
 F_\infty(X)\le (b/a)H F_\infty(Y).
```

Here $`F_\infty`$ is the limit of the roots by submultiplicativity. As $`Y\to X`$ the multiplier tends to one. At the zero tensor lower semicontinuity is immediate. This proof holds at fixed format and uses no uniform bound across dimensions. It gives no upper semicontinuity at a support change. For instance $`\mathrm{diag}(1,\epsilon)`$ has regularized price two for every positive $`\epsilon`$ and one at zero.

## Full-support observations of one fixed body

Use $`c_\infty`$ for one cut. For a table with infinitely many rows take the supremum over finite subtables. For $`S_Q=M+T`$ this value equals the price of the finite list of all optimizer-cell vertices and all paired columns. Every finite restriction is a nonnegative row interpolation and column selection of that finite table, which cannot increase the price by [monotonicity](power.md). This uses linearity on each closed cell, including ties.

For any dense set of mixture laws, approximate the whole finite list by laws in that set. Support heights are continuous and the columns stay fixed. Lower semicontinuity gives

```math
 c_\infty(S_Q)=\sup_{J} c_\infty(S_Q[J,:]),
```

where $J$ ranges over finite lists from the dense set. In particular use only laws giving every mask positive mass and avoid every equality of distinct vertex score functions that does not hold identically. These laws are dense by avoiding finitely many proper hyperplanes in the relative interior. Vertex scores identical on the family may stay tied. This argument takes the power limit at each **fixed** perturbed list. Applying closedness at each power separately as in Section 7 would allow the perturbation to depend on the power. An added body depending on the perturbation is also outside this argument.

## Localizing all smaller objectives while freezing the singletons

Define

```math
 C(n)=\inf_Q\{\mathrm{xc}(Q)+c_\infty(S_Q)\}\le B(n).
```

Let $`C_\rho(n)`$ use only full-support laws with exactly the specified singleton frequencies and pair vector at distance strictly less than $`\rho`$ from the center below. The infimum allows redesign for each radius. For every $`\rho\gt 0`$ and sufficiently large $`r=\lfloor n/12\rfloor`$ we get

```math
 C(12u)\le C_\rho(n)\le C(n) .                                       \qquad (1)
```

There are two choices. With $`u=\lfloor(2r-3)/3\rfloor`$ the center may have missing pairs. With $`u=\lfloor(2r-5)/6\rfloor`$ the center has every pair positive. The size ratios tend to $`2/3`$ and $`1/3`$ respectively. The same comparisons hold for the one-copy cover and for the exact width objective $B$, using their own restricted versions.

**Construction.** Take two pins and $`3u+2`$ data positions including two reserved positions. Use one label per position in the first variant and a pair of labels per position in the second. Call the resulting set of labels $J$ and distinguish the first label in each position. The remaining $`f=3r-2-|J|\ge r-1`$ labels are fillers. Always fill uniformly to size $r$ from these. Whenever one pin is requested, choose it uniformly. Take $`\gamma=1/3`$ or $`1/4`$ in the two variants respectively. At the center give mass $`\gamma`$ to each of the following recipes.

1. One pin.
2. Both pins.
3. One pin and one uniform label of $J$.
4. In the second variant only, a uniform whole data pair and one uniform label of $J$ outside it.

Each singleton has frequency strictly between zero and one. For fillers this follows because no recipe requires more than $`r-1`$ fillers and some require fewer. In the second version all pairs occur, since the fourth recipe covers every two data labels, and the other recipes cover all remaining pair types.

For a smaller mask $A$ of size $u$ on the $`3u`$ ordinary positions let $S$ consist of its distinguished labels plus both reserved distinguished labels, $`q=|S|=u+2`$. Add a recipe taking exactly $S$ before filling, with mass $`\theta\gt 0`$. Increase the mass on the first recipe by $`(q-2)\theta`$ and on the second by $`\theta`$. In the third reduce the total mass assigned to each $`j\in S`$ by $`\theta`$, split evenly between pin choices. All weights remain nonnegative for $`\theta\lt \gamma/|J|`$. The changes sum to zero and preserve every data frequency. The pin-count change is $`(q-2+2-q)\theta=0`$ and the filler frequencies agree by symmetry and total size. Choose $`\theta`$ once small enough to stay strictly inside the radius for all masks and their averages.

For each smaller word use a large mode $01$ word taking both pins and the distinguished labels on the selected smaller positions, plus the first $`s+1-t`$ reserved distinguished labels for its mode bits $`s,t`$. In the second variant complete this to exactly one endpoint per position using the other member at every unselected position. Use no fillers. Every center recipe hits once or twice. On the added recipe the hit count is $`|A\cap V|+s+1-t`$ for the smaller selected set $V$. The large loss is therefore **exactly** $`\theta`$ times the smaller loss. This holds for all modes, including the zero word, and commutes with averaging masks.

**Same body on every smaller mixture.** Each large objective coordinate is a polynomial of degree at most two in the smaller mask bits. In the added recipe the filler count is fixed and singleton and pair probabilities on $J$ are linear and quadratic. The other changes are linear combinations of membership indicators. Since the smaller objective contains the constant, bits and all pair products up to sign, a fixed linear map $L$ sends each smaller objective to its large one. For the given large $Q$ take the smaller body $`Q'=L^\top Q/\theta`$. This affine image costs at most $`\mathrm{xc}(Q)`$. Choose a vertex preimage in $Q$ for every vertex of $`Q'`$. With these fixed choices every support deficit at the mapped row equals $`\theta`$ times its smaller counterpart. The same is true of the complete paired slack, including losing columns. No optimizer-dependent column choice is made.

**Full support.** The singleton vector lies in the relative interior of the hypersimplex $`0\le p_i\le1,\ \sum_i p_i=r`$. Its vertices are mask vectors since two fractional entries allow a two-way perturbation. Subtract a small fraction of the uniform barycenter and renormalize while staying in the hypersimplex. This gives a full-support law with exactly the original singletons by restoring the uniform component. Mix it into each constructed law with a common fraction tending to zero. The strict radius survives eventually. On every finite list the regularized price at the limit is bounded by the supremum on those approximations. Restriction, scaling and then the infimum prove the first inequality in (1). The other is restriction alone.

For the one-copy statement use ordinary compactness at one power as in Section 7 (bounded atoms and at most one more atom than the number of cells by Carathéodory). For exact width use closure at each fixed integer cap by taking convergent subsequences of the bounded nonnegative summands and retaining vanishing two-by-two minors. For the smaller complete table a finite optimizer list suffices in each case.

**Comparison and checks.** [OUTER's fixed-frequency transfer, Sections 1–3](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/interior.md) at `898420e99cad7b61405d4584c52a3f4ce7df9ab3` already gives a constant-fraction exact-width transfer with a well-conditioned center, positive pair frequencies and additional localization of changed coordinates. Here the pin mass balance gives different size ratios and we allow changes in all pair coordinates. No conditioning conclusion or improvement in unrestricted order is asserted. The distinction for this ticket is passage through the infimum over powers. [Rational tests](local.py) check the two designs at $`r=6,12`$ respectively, including all masks and effective words at $`u=3`$, the fixed frequencies and the positive-center pair condition. Run `python3 -B local.py`. The general limit and localization proofs are by hand. No independent verdict or priority assertion.
