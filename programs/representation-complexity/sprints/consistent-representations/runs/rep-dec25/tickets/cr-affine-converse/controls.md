# What the smaller projections can miss

Use the model of [the converse](planes.md#statement) at `1462f6e2146ad1230b9eaa1e7ff5383674aeb706`. In this note $`m\ge4`$, $`g=2^m`$ and an affine plane always has four points. The TV distance $D$ is measured on cell profiles. All list costs are for normalized quadratics on the same $`mn`$ signs, allowing arbitrary real interactions, label probabilities and limits. There are no auxiliary signs or extra observations. All groups, orientations and tuples in an upper construction are paid entries of the same list.

## Identical proper block marginals and peak

Let $E$ and $O$ be the even and odd total parity halves of the binary cube. Choose $`z\in O`$ and $`a=1/(g-1)`$. Compare

```math
 p=(1-a)U_E+a\delta_z
```

with the following $q$. For each nonzero binary linear functional take the uniform law on its hyperplane through $z$, except for the total parity functional, for which we take $E$. Mix these $`g-1`$ hyperplanes equally. Here $`U_S`$ always means the uniform law on $S$.

For every $`i\ne z`$ exactly $`g/2-1`$ nonzero functionals agree at $i$ and $z$ before the reversal. The reversal adds one match on $E$ and removes one on $`O\setminus\{z\}`$. This gives the table, with entries multiplied by $`g(g-1)`$.

| Location | $p$ scaled | $q$ scaled |
|---|---|---|
| $E$ | $`2(g-2)`$ | $g$ |
| $z$ | $g$ | $`2(g-2)`$ |
| Other odd cells | 0 | $`g-4`$ |

The peak agrees. The difference is a multiple of the full parity character, so summing over **any** missing block gives identical marginals, even on the visible words after the uniform lift. In particular every coordinate triple has the same profile on both sides. It is a mixture of uniform planes in three bits. It equals $`(1-a)U+a\delta_{z'}`$, where $U$ is uniform on eight points and $`z'`$ is the projected cell. Give weight $a$ to each of the seven planes through $`z'`$ and the remaining $`1-7a`$ to $U$.

For $q$ the distance is zero. For $p$,

```math
 D(p)=a/2 . \qquad (9)
```

Indeed any plane meets $O$ in zero, two or four cells. The score equal to $`1/2`$ at $z$, $`-1/2`$ on the other odd cells and zero on $E$ has nonpositive plane averages. Its range is one and its expectation under $p$ is $`a/2`$. For equality choose a fixed $`z'\in O\setminus\{z\}`$ and a uniform $`y\in E`$. Give total weight $`2a`$ to the planes $`\{z,z',y,y+z+z'\}`$ with this choice of $y$, and the rest to $`U_E`$, itself a plane mixture. The only change from $p$ moves $`a/2`$ from $z$ to $`z'`$.

Hence at any fixed $`0\lt\epsilon\lt a/2`$,

```math
 K(p)=\Theta(n^{(m-1)/2}),\qquad K(q)=\Theta(\sqrt n). \qquad (10)
```

The lower bound for $p$ is [the distance converse](planes.md#statement). For $q$ use just one block's parity agreeing with the corresponding bit of $z$. Both targets give it mass $`(1+a)/2`$. In each weighted component fix all other signs, apply the [single-block half comparison](../cr-pairing/review.md) at `25c4fde753344fcd173c3b4d536c6317efa3e761` and sum. With cap $`g\rho\,2^{-mn}`$ this gives $`a-2\epsilon\le K g\rho b_n`$ from overlap on the event minus full mass outside. The same list and whole error are used throughout.

For the upper bounds, $q$ mixes hyperplanes. Every mass of $p$ is below half so the circle construction in [the product argument](planes.md#products-require-only-one-recursive-bound) writes it as a mixture of pairs. These are affine subspaces of dimensions $`m-1`$ and one respectively. Apply the [count construction](../cr-dyadic/hierarchy.md#affine-controls-and-sharpness) at `aaabbdc977f00eb62b9914c37165222975d143b7`. For codimension $r$ take $r$ independent equations, and on each union of participating blocks count the negative signs. Each count has fair variance at most $`mn/4`$. Under the generator's density bound $`2^r`$, a window of radius $`C\sqrt n`$ on each count loses at most $`2^r rm/(4C^2)`$. Spend at most half the tolerance here. A label names the generator and one retained tuple with renormalized conditional weight. Penalize the sum of squared count deviations from that tuple with strength $`mn\ln 2+\ln(2/\epsilon)`$ in the negative exponent. Each other word pays at least that strength, so the total finite-penalty error is at most $`\epsilon/2`$. This costs $`O_{m,\epsilon}(n^{r/2})`$ labels. No integer counts are assumed in a lower bound.

**Four-block test.** At $`m=4`$ the two peaks are $`7/60`$, and every triple has mass $`11/60`$ at its distinguished point and $`7/60`$ elsewhere. The distances are $`1/30`$ and zero. At whole-word TV $`1/100`$ the label orders are $`n^{3/2}`$ and $`\sqrt n`$. Any rule depending only on the peak and the collection of coordinate triple laws receives exactly the same data. This comparison is stronger than giving separate inexpensive lists for the marginals.

**Other linear maps.** The two profiles need not agree under a quotient mixing all blocks. Even so, each proper linear quotient of $p$ separately has an exact lift to a plane mixture. When the kernel has dimension at least two, lift uniformly on each fiber. When the kernel has dimension one, each projected mass is at most twice the peak, hence below half. Mix pairs on the quotient and lift uniformly to their four-point preimages. Each single quotient is thus compatible with an inexpensive profile. The choices need not agree across quotients.

## Redundant and independent equations on the same sites

At TV $`1/100`$ compare uniform solutions to $`m-1`$ homogeneous parity equations. Take the first $`m-2`$ rows to be the first $`m-2`$ coordinate functions. The final row is either their sum or the sum of all $m$ coordinates. For the first system there are two free bits. For the second there is one. The [reviewed dyadic bound](../cr-thresholds/review.md#verdict) at `da940943257207aec5d2839e593d6920dd0b27ca` with thresholds $`1/8`$ and $`1/4`$ respectively applies to the cell masses $`1/4`$ and $`1/2`$. Along with the independent count construction this gives orders $`n^{(m-2)/2}`$ and $`n^{(m-1)/2}`$. The redundant row needs no additional count. The same number of written equations can impose different list costs.

## Even the plane tests on every rank-three image can pass

Here is a different stress test. It asks that **each** rank-three image be a mixture of planes in its own three-dimensional space. That is stronger than admitting a lift for that map separately. For every $`m\ge64`$ there are two sets $S,T$ of size $`s=512m`$ with these properties.

* All nonconstant binary characters have absolute average at most $`1/7`$ on each set. Every rank-three affine image of either uniform law is a mixture of uniform planes.
* The uniform laws have the same multiset of masses. Both pass the peak bound and $`2p_i\le p(H)`$ for all $i$ in any affine hyperplane $H$.
* $T$ is a union of disjoint parallel planes. $S$ contains no plane. Their distances from the plane hull are zero and $`1/4`$ respectively.

For existence, take $s$ independent uniform points for $S$. Fix a two-dimensional linear space $L$ and choose $`t=s/4`$ independent uniform cosets of $L$ for $T$. The probability of a collision in either sample or four distinct sampled positions with sum zero in the first is at most

```math
 \frac{\binom s2+4\binom t2+\binom s4}{g}.
```

Four distinct points form a plane exactly when their sum is zero. A nonconstant character on $G$ is a fair sign on each uniform point. Its average on a uniform coset is either identically zero or a fair sign, according as the character is nontrivial or trivial on $L$. For $k$ independent fair signs the probability of absolute average above $`1/7`$ is at most $`2\exp(-k/98)`$ by the exponential moment $`\cosh(x)\le e^{x^2/2}`$. Taking a union bound over the characters and both samples costs at most $`4g\exp(-t/98)`$. The collision and quadruple bound is at most $`(s^2+s^4/24)/g`$, less than $`1/8`$ at 64 and decreasing thereafter. The character bound is also below $`1/8`$ since $`\ln2\lt1`$ and $`128/98\gt 5/4`$. Some samples therefore meet all conditions.

For any rank-three affine map the seven nonconstant output characters pull back to signed nonconstant characters. The sum of absolute expectations is at most one. This suffices by [the three-bit Fourier calculation](../../reports/2026-12-26-070558-planes.md#all-the-signs-of-the-fourier-transform) at `a054637fda21dee90c37630e3d1e8b8c4787d0d3`. Assign the magnitude of each coefficient to its corresponding signed plane and fill unused mass with uniform. In the original cube each hyperplane has mass at least $`3/7`$, more than twice a point mass.

Every plane places at most three quarters of its mass in $S$. Conversely choose a uniform triple of distinct points of $S$ and mix the laws of the planes they complete. The fourth point is outside $S$, so this law has exactly three quarters of the target at each supported point. This proves distance $`1/4`$. Thus at fixed TV $`1/100`$ the two costs are $`\Theta(n^{(m-1)/2})`$ for $S$ and $`O(n^{(m-2)/2})`$ for $T$. This is an existence proof. It distinguishes passing every separate image test from the exact equality of all **coordinate** marginals proved in (9)–(10).
