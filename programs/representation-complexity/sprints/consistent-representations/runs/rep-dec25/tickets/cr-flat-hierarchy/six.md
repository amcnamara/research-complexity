# Exact error for a six-cell event on four bits

DEPEND · `cr-flat-hierarchy` · [reuse](../../../../../../OBLIGATIONS.md) · candidate hand proof.

Use the [same list, target and whole-word error](diffuse.md) in four blocks. In $`G=\mathbb F_2^4`$ let $S$ have six points, no four distinct summing to zero. For instance take the nonzero points of two complementary linear planes. Write $`R=G\setminus S`$. Then

```math
 p(S)\gt1/2+\epsilon \quad\Longrightarrow\quad K=\Omega(n).
 \qquad (5)
```

The proof allows arbitrary redesign per label, arbitrary fixed weights, limits, all fields and all cross interactions. There are no extra sites, observations or unpriced choices. There is no restriction on concentrated mass. This result uses the [dyadic cutoffs and product rule](../cr-dyadic/hierarchy.md#capped-tests) at `aaabbdc977f00eb62b9914c37165222975d143b7` with [independent proof](../cr-thresholds/proof.md) at `da940943257207aec5d2839e593d6920dd0b27ca`. It does not require the plane converse.

## Two symmetric profiles and the sharp threshold

The fifteen pair differences in $S$ are all distinct and exhaust the nonzero elements. Every affine hyperplane meets $S$ in two or four points. Indeed if one side has $r$ points, then $`r(6-r)=8`$ counts the eight transverse directions. Thus the indicator of $S$ has maximum average $`1/2`$ on a three-dimensional affine space.

Give $S$ total mass $a$ uniformly and $R$ mass $`1-a`$ uniformly. Exactly one side of every hyperplane direction has four points of $S$. Mixing those fifteen sides equally gives the profile at $`a=1/2`$. Each point of $S$ is on ten selected sides and each point of $R$ on six. To check the counts, every point lies on fifteen sides in all and each distinct pair lies on seven common sides. The sum of intersection sizes over sides through the point is $`15+5\cdot7`$ inside $S$ and $`6\cdot7`$ outside. Subtract 30 and divide by two. Mixing the opposite sides gives the profile at $`a=1/4`$. Consequently the exact distance for $`1/4\le a\le1`$ is

```math
 D_3(p)=(a-1/2)_+ .
```

Use convexity between the two mixtures, and for larger $a$ use the event bound and the mixture at one half. Here (5) and [the verified equality construction](../cr-equality/review.md) at `5194c2325487c7e91bbd3a5c85b8e251bddfebc4` decide the transition to $`o(n)`$ labels throughout that interval. This includes gaps above $`\epsilon`$ arbitrarily close to zero. For instance $`a=3/5`$, $`\epsilon=9/100`$ passes the peak test and each proper projection separately admits an exact three-flat lift. Indeed projection along any nonzero direction gives one cell of mass $`1/5`$, four of mass $`7/50`$ and three of mass $`2/25`$. The four middle cells form one plane and the other four another, as shown below. These projected masses are a plane mixture. Give mass $`3/25`$ to the middle plane and to each of the six planes through the heaviest cell transverse to it, and put the remaining $`4/25`$ on uniform. Each other point lies on three planes through the heaviest point, of which all three are transverse for a middle point and two are transverse for a light point. This gives the stated profile. Lift uniformly along the direction and factor any larger quotient through this one.

## A scale closed under products and cuts

Use an auxiliary class for the proof. For any fixed $`k\ge1`$, take a product of $k$ normalized visible quadratic laws on disjoint sites, each with four blocks of arbitrary nonnegative lengths. Add the four-bit labels across the factors. On a factor with $N$ sites and shortest block length $b$ put $`M=2^N/(1+b)`$. Let $D$ be the product of these scales. For the entire product $f$, write $F$ for the probability profile and $A$ for the profile clipped wordwise at $`t\gt0`$. Put

```math
 P_*=\sum_{i\in S} A_i,\qquad Q_*=\sum_{i\in R} F_i .
```

Two estimates hold with constants allowed to depend on $k$.

**Eighth cutoff.** For every $`i\in S`$,

```math
 A_i\le Q_*/2+C_kDt. \qquad (6)
```

In each factor fix all but $b$ signs per block and translate the labels accordingly. At equal lengths the eighth cost is $`B_b^4\max(1,4b-1)`$ where $`B_b=\binom b{\lfloor b/2\rfloor}`$. This is at most $`C2^{4b}/(1+b)`$ by the central binomial estimate. Summing over fixed signs gives cost $`CM`$ for each factor, uniformly in the ignored points and the tested cell. Multiply using the dyadic product rule with factor four per multiplication and ignore the other five points of $S$. This gives (6), including $`b=0`$.

**Half cutoff inside a prescribed plane.** For every affine plane $H$ in the four-bit space and $`i\in H`$,

```math
 A_i\le \sum_{j\in H\setminus\{i\}} F_j+C_kDt. \qquad (7)
```

To see this even for planes oblique to the coordinate blocks, choose a basis $`u,v`$ of its direction space. In each factor form $`l=\lfloor b/2\rfloor`$ disjoint groups of type $u$ and $l$ of type $v$. A group of type $u$ uses one sign from every block on which $u$ is one, and no other signs. Use the analogous rule for $v$. The total demand per block is at most $`2l`$. Fix unused signs, and within each group fix all signs relative to one representative by specifying their products with it. This partitions the words into $`2^{N-2l}`$ restrictions with $`2l`$ free signs. In a restriction every original sign is fixed or a fixed sign times one free sign, so the restricted weight is still an exponential quadratic. Its label is a fixed translate of $u$ and $v$ times the two free block parities, added in $G$.

For this restriction apply the two-block half cutoff at cost $`B_l^2`$ in the free coordinates. In the product of restrictions the labels of the free signs still add in the same basis. Their total label lies on one translate of the plane, so retain just restrictions landing in $H$. The half product rule has multiplier one and $`2^{N-2l}B_l^2\le CM`$ in every factor. Summing proves (7). These restrictions serve only to estimate masses of the original product.

**Cut stability.** For any subset $E$ of all sites, split each factor on the two sides. Denote the product of the $`2k`$ new scales by $`D_E`$. Then

```math
 \sum_E D_E\le C_k D^2 . \qquad (8)
```

For a uniform random cut within one factor, except with probability at most $`8e^{-b/8}`$ both parts have shortest length at least $`b/4`$ by the fair binomial tail bound on each block. For length $`r\ge b`$ the chance either side has size below $`r/4`$ is at most $`2e^{-r/8}`$, by the exponential moment of a sum of fair signs. The expected product of the two reciprocal denominators is thus at most $`16/(1+b)^2+8e^{-b/8}\le C/(1+b)^2`$. The two numerators multiply to $`2^N`$ and there are $`2^N`$ cuts. Multiply the estimates across the factors.

## Make the comparison repeatable

For each fixed $k$ take all limit points $`(P_*,Q_*)`$ along sequences with $`Dt\to0`$. Let $L$ be the larger of one and the supremum of $`P_*/Q_*`$ over all these limit points with $`Q_*\gt0`$, taking the union over fixed finite $k$. By (6), $`L\le3`$, and $`Q_*=0`$ forces $`P_*=0`$ at every limit point. Thus for **each fixed** $k$,

```math
 P_*\le L Q_*+o(1)\qquad(Dt\to0). \qquad (9)
```

This is uniform at that $k$ by compactness of the two coordinates in the unit square. No uniform rate in $k$ is required.

Pair every word $x$ with its flip $`x^E`$ under every mask $E$. The weight $`W_E(x)=f(x)f(x^E)`$ is a product of $`2k`$ quadratic weights by cancellation across each cut, as in [Chayes, Machta and Redner, (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7). Its sum is $`Z_E`$ and $`\sum_E Z_E=1`$. Use positive masses only. Clipping both endpoints at $t$ and multiplying gives at most $`\min(W_E,t^2)`$. The difference of the two labels is $d$, the vector of block parities of the mask summed across factors. Flipping the mask preserves $`W_E`$ and translates its labels by $d$.

For $`d\ne0`$ there is one pair of that difference in $S$, four pairs meeting both $S$ and $R$, and three pairs in $R$. In the quotient by $d$, the four mixed pairs form a plane. Indeed the sum of the six points of $S$ is zero, since summing their fifteen pair differences counts each point five times and sums all nonzero vectors once. Removing the chosen pair still gives sum zero in the quotient. The four remaining cosets thus form the parallel plane containing the chosen pair and the three pairs in $R$.

For each such mask apply (7) in a plane in $G$ that selects one representative per coset of this last plane. Such a section exists by lifting a basis of the plane directions and a base point. Choose the representative of the positive pair to be its designated first endpoint. Use cap $`t^2`$ on $`W_E`$, by scaling the normalized inequality. The test costs $`C_{2k}D_Et^2`$. The two full masses in any coset are equal. Summing over masks of this difference therefore gives one product $`F_u F_v`$ per unordered pair in $R$, regardless of orientation. On the left the clipped mass covers $`A_i A_j`$ for the positive pair, since every ordered word pair in the chosen orientation occurs exactly once. Sum over differences and apply (8) to get

```math
 \sum_{\{i,j\}\subset S,\ i\ne j} A_i A_j
 \le \sum_{\{u,v\}\subset R,\ u\ne v} F_u F_v + O_k((Dt)^2). \qquad (10)
```

For $`d=0`$ use (9) at $`2k`$ on $`W_E/Z_E`$ with cap $`t^2/Z_E`$. The total weight of masks with $`D_Et^2/Z_E\gt Dt`$ is $`O_k(Dt)`$ by (8), so they cost $`o(1)`$ even at the trivial bound one. The others average a uniform $`o(1)`$ remainder. Counting the pairs with the same label gives

```math
 \sum_{i\in S}A_i^2 \le L\sum_{j\in R}F_j^2 + o(1). \qquad (11)
```

Adding (11) to twice (10) gives $`P_*^2\le L Q_*^2+o(1)`$ since $`L\ge1`$. First pass to limits at fixed $k$, then take the supremum over all finite $k$. Thus $`L^2\le L`$ and $`L=1`$. The argument avoids paying an extra factor for the growing number of pieces at each iteration.

## Use the actual word overlap

Use $`k=1`$ and cap $`16\cdot2^{-4n}`$ on each weighted summand of the list. On dividing by its mixing probability to normalize, divide the cap by that probability too. The weighted mean of the parameters $`Dt`$ is at most $`16K/(1+n)`$. On a subsequence with $`K=o(n)`$, discard the vanishing weight whose parameter exceeds the square root of this mean. Summing (9) with $`L=1`$ shows that the sum of clipped masses on $S$ is at most the full mass of the sampler on $R$ plus $`o(1)`$.

Write $u$ for the label profile of the word overlap $`\min(P,Q)`$ of target and sampler. It is dominated by the sum of clipped profiles since the cap bounds every target atom. Thus $`u(S)\le Q(R)+o(1)`$ where events denote their full word preimages. Also $`u(S)\le Q(S)`$. Adding yields $`2u(S)\le1+o(1)`$. Whole-word TV gives $`p(S)\le u(S)+\epsilon`$, proving (5). The order lower bound follows by the subsequence criterion. All comparisons extend to limits on each finite word space by continuity, using finite approximants before the asymptotic limits if needed.

The geometric step in (10) uses one positive pair and exactly three negative pairs in a common quotient plane. General scores on eight-point flats can have several positive pairs and varying magnitudes. This proof alone gives no such comparison for those scores.

## Replay

Run `python3 -B -W error six.py` in this directory. The [exact checks](six.py) enumerate all 448 six-point sets of the required type, their 6,720 nonzero directions and the projected mixtures above. The checks also reconstruct all 6,720 restrictions with two signs per block and one group per basis direction, and compare the oriented capped and full products in 18 finite word-pair expansions. These are incidence and counting checks. The scale estimates, supremum and TV argument are hand proofs.
