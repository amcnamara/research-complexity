# Five points per three-dimensional flat suffice

DEPEND · `cr-flat-hierarchy` · [reuse](../../../../../../OBLIGATIONS.md) · candidate hand proof.

In the [original whole-word model](diffuse.md), fix $`m\ge4`$ and $`S\subseteq\mathbb F_2^m`$. Suppose every affine three-dimensional flat contains at most five points of $S$. Then

```math
 p(S)\gt5/8+\epsilon\qquad\Longrightarrow\qquad
 K=\Omega(n^{(m-2)/2}). \qquad (19)
```

This removes the joint affine independence and the separating hyperplane conditions in [the two-pair comparison](pairs.md) at `987bc65fdcc588764af2653d5b1776be43f88d6b`. In particular the core law on **any** collection of at least two disjoint planes with no other four-point relations, as in [the projection example](controls.md#plane-families) at `a03a005457b06b5ea3b14f776de793dd781fb06c`, has the exact threshold $`3/8`$. The upper and lower orders on the two sides follow there and in [the independent-plane example](pairs.md#sharpness-beyond-separate-projections). The separate auxiliary points added in the projection example need not obey this five-point condition.

## What remains after grouping by difference

For each nonzero difference, call its cosets positive, mixed or empty when they contain respectively two, one or zero points of $S$. There are at most two positive cosets, since any three cosets lie in an affine plane in the quotient, lifting to a three-flat. With two positive cosets, say $p_0,p_1$, group all other cosets into pairs of difference $`p_0+p_1`$. At most one coset in each such pair can be mixed. Otherwise the four cosets would give at least six points in a three-flat.

For clarity, in the rest of the proof work **one dimension down** in $`V=\mathbb F_2^{m-1}`$. Use the [finite product class](linear.md#allow-every-fixed-finite-number-of-factors) at `7a033418bea28cc4a434c747ff2d822e7412fe94` with dimension parameter two. A product of $k$ normalized quadratic exponentials has its parities added across factors. Its scale $D$ has exponent $`(m-2)/2`$. Full and clipped profiles are $F,A$ at cap $t$. We prove the following uniform estimate at each fixed $k$ as $`Dt\to0`$.

Let $`x=A_{p_0}`$, $`y=A_{p_1}`$. In each remaining pair denote the larger and smaller **full** masses by $`m_i,b_i`$. Then

```math
 3(x+y)\le\sum_i(m_i+5b_i)+o(1). \qquad (20)
```

This suffices for (18) of [the earlier argument](pairs.md#a-conditional-comparison-for-a-fixed-nonzero-difference). Assigning coefficient one to the larger mass and five to the smaller gives the cheapest permissible assignment on each pair. The case of one positive coset uses the quarter cutoff directly.

When applying (20) after a mask, projection along its difference involves restrictions to pivot settings. Apply (20) in each normalized restriction with the **fixed** mixed and empty classifications, using its bound by that possibly larger linear right side. Average those linear right sides. The weighted mean cap parameter is bounded by the original one as in [the dimension step](linear.md#raise-the-dimension). Thus (15) there gives a vanishing aggregate error. This explains why an asymptotic estimate at fixed $k$ suffices. The [multiplication and clipping calculation](pairs.md#multiplication-clipping-and-the-exact-error) then applies unchanged, proving (19) once (20) is established.

## The comparisons available at a limit

Take limit points of $`F,A`$ for each fixed finite factor count at vanishing cap parameter. Write $`T=\sum_i(m_i+b_i)`$. The quarter tests ignoring the other positive point give $`2x,2y\le T`$. This settles $`T=0`$. Define $L$ as the larger of one and the supremum of $`3(x+y)/\sum_i(m_i+5b_i)`$ over all these limit points with $`T\gt0`$, the two positive points and all fixed finite counts. Thus $`1\le L\le3`$. The version of (20) with multiplier $L$ and additive $`o(1)`$ is uniform at each fixed count by compactness, including near zero denominator.

For the comparisons below we use the [half restriction in every hyperplane](pairs.md#a-conditional-comparison-for-a-fixed-nonzero-difference) of $V$, [the cut estimate](linear.md#allow-every-fixed-finite-number-of-factors) and the [reviewed half and quarter bounds](../cr-thresholds/proof.md) at `da940943257207aec5d2839e593d6920dd0b27ca`. The restriction proof works in $V$ directly by grouping signs, without a pivot when already in $V$.

* For any affine hyperplane $J$ through $`p_0`$ avoiding $`p_1`$, we have $`x\le F(J\setminus\{p_0\})`$. The same bound holds for $`x^2`$ with the full masses squared. For the latter apply the half restriction to the conditional products for masks of **zero** difference and sum. The two clipped weights multiply to at most the product clipped at $`t^2`$. Every full comparison label contributes the square of its full mass. Similarly exchange the two points.
* For masks of difference $`p_0+p_1`$, apply the quarter test on the original quotient space $V$ to one positive point ignoring the other. Each pair of full comparison masses is equal by invariance of the doubled product. Counting the oriented products gives $`xy\le\sum_i m_i b_i`$.
* For masks of zero difference use the recursive version of (20) at twice the factor count. **Keep the assignment of the smaller coefficient to the larger limiting mass fixed in each pair**. This is valid even if the masses swap in an individual mask because the minimizing assignment can only be cheaper. Ties can be decided either way. Summing gives $`3(x^2+y^2)\le L\sum_i(m_i^2+5b_i^2)`$.

In the last two estimates and the squared restriction the scale errors vanish by (15). First take limits at the given finite count, then divide all masses, including $x,y$, by the positive limiting $T$. The comparisons are homogeneous. Henceforth $`T=1`$, and we may order the points so $`x\ge y`$. Write

```math
 s=x+y,\quad z=\sum_i b_i,\quad h=\max_i m_i,\quad R=\sum_i m_i b_i,
 \qquad s_*=(1+4z)/3 .
```

Suppose $`s\gt s_*`$. Then $`0\le z\lt1/2`$ since $`s\le1`$.

## Averaging through the two points

Choose coordinates with $`p_0=(0,0)`$ and $`p_1=(0,1)`$ on $`\mathbb F_2^{m-2}\times\mathbb F_2`$. The other pairs are indexed by the nonzero first coordinates $i$. For a uniform linear functional $`\ell`$ of the first coordinates, take the graph and its complement as hyperplanes. Let $U$ be the selected mass on the graph outside $`p_0`$. We have $`x\le U\le1-y`$. Each pair supplies a fair choice between $`m_i,b_i`$, with pairwise independence because distinct nonzero binary vectors are independent. Hence $`\mathbb E U=1/2`$ and

```math
 \sum_i(m_i-b_i)^2=4\,\mathrm{Var}(U)\le(1-2x)(1-2y).
 \qquad (21)
```

The inequality follows by averaging $`(U-x)(1-y-U)\ge0`$.

If $`h\le(4+z)/9`$, combine (21) with the paired comparisons and $`R\le hz`$ to obtain

```math
 \begin{aligned}
 3s^2
 &\le L\left(\sum_i(m_i-b_i)^2+2R+4\sum_i b_i^2+6xy\right)\\[0pt]
 &\le L(1-2s+12hz+4z^2)
 \le 3L s_*^2 .
 \end{aligned}
```

The first line uses $`L\ge1`$, and the last inequality substitutes $`s\ge s_*`$ and the indicated bound on $h$. Thus the original ratio is at most $`\sqrt L`$ in this case.

## An unusually heavy pair cannot violate the threshold

Suppose $`h\gt (4+z)/9`$. Choose an index $i$ with $`m_i=h`$. Condition the graph to omit this heavier entry. Every other pair is still fair. Averaging both linear and squared half restrictions gives

```math
 2x\le1-h+b_i\le1-h+z,\qquad
 2x^2\le2b_i^2+\sum_{j\ne i}(m_j^2+b_j^2).
```

For each other $j$, require the graph to omit the heavier entries of both $i$ and $j$. Separately require a complement of a graph through $`p_1`$ to omit the same two entries. The choices are possible since $i,j$ are linearly independent. On $`i+j`$ the selected bits in the two experiments are opposite. Indeed a linear functional takes the sum of its two fixed values there, and the affine functional with constant one takes that sum plus one. All remaining nonzero indices outside their span are fair in each experiment. Adding the averaged bounds gives

```math
 s\le1-m_i-m_j+b_i+b_j,\qquad m_j\le1-s-h+z .
```

Consequently

```math
 s^2/2\le2x^2\le(1-h-z)(1-s-h+z)+2z^2. \qquad (22)
```

If $`9/100\le z\lt1/2`$, insert $`h\ge(4+z)/9`$ and $`s\ge s_*`$ on the right. Both product factors were nonnegative. Subtract $`s_*^2/2`$ to obtain at most $`(1-2z)(11-130z)/162\lt0`$, impossible.

If $`0\le z\lt9/100`$, (22) first implies $`h\lt11/20`$. Otherwise substituting $`11/20`$ for $h$ and $`s_*`$ for $s$ in the same way bounds the difference above by

```math
 (9/20-z)(7/60-z/3)+2z^2-(1+4z)^2/18 ,
```

a convex quadratic strictly negative at both endpoints. Now put $`t_0=(1-h+z)/2`$. We have $`s/2\le x\le t_0`$, so $`hz\ge xy=x(s-x)\ge t_0(s_*-t_0)`$ by monotonicity beyond the midpoint. Rearranging,

```math
 3h^2+(14z-4)h+1-4z-5z^2\ge0 .
```

Throughout $`4/9\le h\le11/20`$ the left side increases strictly with $z$ up to $`9/100`$. There it is convex in $h$, strictly negative at $`4/9`$ and zero at $`11/20`$. This contradicts $`z\lt9/100`$. Both heavy cases are excluded.

We have proved that every limiting ratio exceeding one is at most $`\sqrt L`$. Taking the supremum gives $`L\le\sqrt L`$, hence $`L=1`$. This proves (20) and (19).

## Five overlapping planes on five bits

Here is an example that actually needs a comparison beyond the two individual separating hyperplanes. Take the ten cells

```math
 S=\{0,1,2,3,4,8,12,20,25,30\}
```

in binary on five bits. They form the union of the following planes.

```math
 \{0,1,2,3\},\quad\{0,4,8,12\},\quad\{1,12,20,25\},
 \quad\{2,8,20,30\},\quad\{3,4,25,30\}.
```

Each point occurs twice. Counting pair differences gives at most two pairs per nonzero difference. Indeed there are fifteen directions with two pairs, fifteen with one and one unused. This implies the five-point condition since any six points of an eight-point flat contain three pairs of the difference of the two omitted points. Uniform on $S$ is the equal plane mixture. Also $`D_3=3/8`$. As before take a uniform listed plane and a uniformly chosen point of $S$ outside it. The span has exactly five points in $S$ and the constant incidence count makes their coverage uniform.

For each kernel direction at most one listed plane collapses, since otherwise either there are at least three pairs or both planes coincide. Extending the resulting line to a plane costs at most $`1/10`$ TV on the projected profile. The lift then works on every further quotient. Yet (19) forces $`\Theta(n^{3/2})`$ labels even at TV $`1/3`$, where neither these proper projections nor the general bound (12) suffices. Use [the count construction](../cr-dyadic/hierarchy.md#affine-controls-and-sharpness) for the upper estimate. At $`3/8`$ the [verified equality construction](../cr-equality/review.md) gives $`o(n^{3/2})`$.

Project along direction one by dropping the lowest bit. The two positive points are 0 and 1, with mixed points $`2,4,6,10,12,15`$. Neither positive point can be isolated from the other positive point and all mixed ones by a hyperplane. More strongly, assign two units of full mass at each of $`0,1,6,15`$ and one at each of $`2,4,10,12`$. Assign clipped masses two at 0 and 1 and zero elsewhere. These units may all be divided by 12. All ordinary quarter cutoffs hold since the largest full mass is two. All hyperplane half restrictions hold as checked by enumerating the 30 hyperplanes. Yet the desired inequality (20) would require $`12\le8`$. This artificial table fails the product comparison $`xy\le R`$, since both positive cells have clipped mass while no outside pair has two occupied ends. It illustrates the need to bring in the word pairs.

## Reproduction and scope

Run `python3 -B -W error five.py` here. The [exact enumeration](five.py) checks this example, including all direction counts, the projected covers, and the failed separation. It also checks the variance and the averaging identities on 25 deterministic test arrays, including 12,735 simultaneous exclusions. [Five.lean](Five.lean) proves the scalar dispersed bound, second moment step and exclusion of both heavy regimes, conditional on the input inequalities. Product and projection arguments, the probability identities giving those inputs, the supremum and TV transfer remain hand proofs. The [previous clipping calculation](TwoPairs.lean) applies unchanged.

This establishes (19) for events. It does not establish the analogue for arbitrary nonnegative scores, or classify all profiles with distance above tolerance.
