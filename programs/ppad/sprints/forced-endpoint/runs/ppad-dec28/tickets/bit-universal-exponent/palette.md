# A shared seed for many choices of permutations

Let $`m=2^\ell`$. A color indexes a permutation of the $m$ words. The printer will read the permutation at a source position to propose a name. It will pay for just one common seed of $`(h+a+5)\ell`$ bits. All colors and their permutations are computed deterministically from that seed. There are $`m^{o(1)}`$ colors at fixed parameters.

The property we need concerns fixing some of the colors and using others to realize spread prescriptions. A prescription has $r$ numbered requests $`(x_i,y_i)`$, meaning that color $i$ in an ordered choice should send $`x_i`$ to $`y_i`$. It may also have at most $b$ short commands, which are distinct labeled objects. Take $b,h$ fixed, $`r\le h`$. Count a specified request with its role. A probability measure $`\nu`$ on prescriptions satisfies the link bounds with parameter $D$ if

```math
\nu[\text{specified }j\text{ requests and }i\text{ commands}]
 \le m^{-j}D^{-i} . \qquad (1)
```

Use arbitrary fixed $`D\ge1`$, possibly varying with length. Requirements in different roles can have arbitrary dependence.

**Claim.** For a fixed subset $S$ of $`s\le h-r`$ colors, expose their full defining strings. Let $`1\le r\le h`$. For any rule assigning a measure as in (1) to each exposure, except on a fraction at most $`m^{-a-3}`$ of common seeds, there are $r$ different colors outside $S$ and a distribution on prescriptions realizing all their numbered requests at those colors, supported inside the original support. Its mass on any $`i\ge1`$ specified commands is at most $`m^{o(1)}D^{-i}`$. The loss is uniform over the input measures. It also suffices for the rule to be defined on just some exposures, counting failures only there.

## Polynomial condenser used twice

Use the [Guruswami–Umans–Vadhan construction, journal Theorem 3.3](https://salil.seas.harvard.edu/sites/g/files/omnuum4266/files/salil/files/acm2009.pdf#page=10). We give the precise finite argument since the seed lengths and binary linearity matter. Work over a field of $`q=2^u`$ elements. Use $`n'`$ field symbols for the input, zero padding the last if necessary. Interpret it as a polynomial $f$ of degree below $`n'`$. Choose a monic irreducible polynomial $P$ of degree $`n'`$ and take $`B=2^{u-v}`$ with $`0\lt v\lt u`$. At seed $t$ in the field output the evaluations at $t$ of the $p$ polynomials

```math
f,\ f^B\bmod P,\ \ldots,\ f^{B^{p-1}}\bmod P .
```

For the first polynomial take its given representative. Write the output as $`C_t(f)`$. This map is binary linear for fixed $t$ by the powering choice. For any set of $`K\le B^p`$ inputs the sum of their image sizes over $t$ is at least $`(1-\delta)qK`$, where

```math
\delta=(n'-1)(B-1)p/q .
```

Indeed suppose there are fewer image pairs $`(t,C_t(f))`$. Interpolate a nonzero polynomial in the seed variable and $p$ output variables vanishing on all pairs. Use seed powers of degree below $`q-(n'-1)(B-1)p`$ and the monomials with exponents given by the $p$ base-$`B`$ digits of each integer from zero to $K-1$. There are more unknowns than equations. Substituting the $p$ polynomials for one input gives a polynomial of degree below $q$, identically zero by its $q$ evaluations. Divide the interpolant by all common factors $P$ of the coefficients in the seed variable. The substitution identities persist in the polynomial ring. Reduce the coefficients modulo $P$ and replace the $p$ variables by a single indeterminate to the successive powers $`1,B,\ldots,B^{p-1}`$. The distinct base expansions give a nonzero polynomial of degree below $K$ over the extension field. Its roots include all $K$ distinct inputs, a contradiction.

This is a statement about loss of distinct images on **every smaller set** too. For a measure on at most $`B^p`$ points, retain just the heaviest point in each output fibre. Averaged over seeds the lost mass is at most $`\delta`$ times the total mass. Apply the cardinality statement at every weight threshold and integrate, or sum the gaps between distinct weights.

All powers of $`\ell`$ below used for bit lengths are rounded up to integers. Rational powers can be implemented by integer comparisons. Choose fields and irreducibles by trial of monic polynomials and monic divisors through half degree. In this note all field descriptions have $`O_{a,h}(\ell)`$ bits, so even exhaustive trials are polynomial in $m$. Powers modulo an irreducible use iterated squaring.

## One permutation

On the $`2\ell`$ input bits $`(x,y)`$ take

```math
u=\lceil\ell^{3/5}\rceil,\qquad v=\lceil\ell^{2/5}\rceil,\qquad
p=\lceil\ell/(u-v)\rceil,\qquad d'=pu-\ell=O(\ell^{4/5}).
```

In particular $`B^p\ge m`$ and $`\delta=o(1)`$. On each of the two input halves separately, all but a $`2\delta`$ fraction of seeds give an injective linear map. Any rank defect halves the image size or worse. Call the seed good if both maps are injective.

For a good seed choose a binary linear surjection from the $pu$ bits to $`\ell`$ bits that is bijective on both image subspaces. Choose a basis of their intersection, extend it within each subspace, identify the two lists of additional basis vectors in order and use zero on a complement of the sum. Do this by fixed-order elimination. Composing with $`C_t`$ gives a map $`A_t x+B_t y`$ with both matrices invertible. A color string consists of $t$ and an independent $`\ell`$-bit word $`z'`$. Its permutation sends $x$ to the unique $y$ with $`A_t x+B_t y=z'`$. For bad seeds use $`x+y=z'`$ instead. The counts below can ignore all bad seeds when finding success.

For a nonnegative measure $`\mu`$ on pairs of mass at most $W$, each atom at most $`W/m`$, let $`U_{t,z'}`$ be the mass realized by this permutation. Put $`L=2^{d'}`$. For good seeds the following excess estimate holds, where the average includes the good-seed indicator.

```math
\mathbb E_{t,z'} \mathbf 1_{\rm good}
 \big(U_{t,z'}-2LW/m\big)_+\le \delta\|\mu\|_1/m .\qquad (2)
```

Order the atoms by nonincreasing weight and divide into groups of $m$ with a possibly shorter last group. The sum of the largest weights of the groups is at most $`W/m+\|\mu\|_1/m`$, since each later maximum is at most the preceding group average. In each group retain the heaviest atom per full condenser output. Expected lost mass is at most $`\delta\|\mu\|_1`$ by the threshold argument. Each compressed output takes at most $L$ full outputs per group. Thus the retained mass per compressed output is at most $`2LW/m`$. Average the discarded contribution over $`z'`$ to obtain (2). In particular the expected realized mass on good seeds with $`U_{t,z'}\gt4LW/m`$ is at most $`2\delta\|\mu\|_1/m`$.

## Applying one color at a time

Begin with (1) and independently uniform strings for $r$ colors. At an intermediate stage allow a common factor $F$ on the right of (1), starting at one. For the next request, fix any collection of remaining requests and commands and let $`W=Fm^{-j}D^{-i}`$ for that link. Its unnormalized mass distribution on the next pair satisfies the hypotheses of (2) by adjoining the next specified request. Include the empty collection.

Discard bad seeds for this step. For each other string retain matching prescriptions, deleting any that belong to a link with realized mass above $`4LW/m`$. Summing the last bound after (2) costs at most $`2^{h+b+1}\delta/m`$ in expectation, since each prescription appears in at most $`2^{h+b}`$ such links. Before deletion the expected matching mass on good seeds was at least $`(1-4\delta)/m`$. Consequently the retained mass averages at least $`1/(2m)`$ eventually. It is at most $`4LF/m`$ by the empty link. With probability at least $`1/(16LF)`$ it reaches $`1/(4m)`$. Renormalize there. The remaining link bounds hold with factor $`16LF`$. No independent resampling of the prescriptions is involved.

Iterating the $r$ steps gives a successful set of ordered color strings of uniform fraction at least

```math
\sigma=(16L)^{-r(r+1)/2}=2^{-O_h(\ell^{4/5})},
```

with final factor at most $`(16L)^r=m^{o(1)}`$. The small-set guarantee in the condenser was important when a link had mass much smaller than its cap.

## Reading a successful choice from one shared seed

For each $r$ from one through $h$, set $`l=r(\ell+u)`$, the desired output length. We construct a map on the common seed and a short index, whose output on any uniform subset of common seeds of size at least $`2^K`$, $`K=l+\lceil\ell^{49/50}\rceil`$, has total variation distance less than $`\sigma`$ from $l$ independent bits when the index is uniform. We will enumerate **all** indices. Here $K$ is a bit count.

Use the same condenser on the $`(h+a+5)\ell`$-bit common seed with new parameters

```math
u_1=\lceil\ell^{24/25}\rceil,\qquad v_1=\lceil\ell^{9/10}\rceil,\qquad
p_1=\lceil K/(u_1-v_1)\rceil,\qquad D_1=p_1u_1 .
```

Then $`D_1-K=O_{a,h}(\ell^{24/25})`$, and the loss $`\delta_1`$ is at most $`2^{-\ell^{9/10}/2}`$ eventually. For a uniform set of size $`2^K`$, keep one input per output for a fixed condenser seed. The average discarded fraction is at most $`\delta_1`$. The kept subprobability on $`D_1`$ bits has largest atom at most $`2^{-K}`$.

For completeness extract $l$ bits by an elementary family of linear maps. Put $`d_1=D_1-l`$, and use one further index $`t'`$ in the binary field of degree $`d_1`$. Specify the transpose of the map on an $l$-bit mask $`v'`$ by

```math
v'\ \longmapsto\space
\left(v',\sum_{j=1}^{\lceil l/d_1\rceil}v'_j(t')^j\right),
```

using consecutive blocks padded with zeros as field elements. Any nonzero full mask belongs to this image for a fraction at most $`\lceil l/d_1\rceil 2^{-d_1}`$ of the indices by the polynomial root bound. For a kept subprobability $`p'`$ the sum of squared unnormalized Fourier coefficients on all masks is $`2^{D_1}\sum_x p'(x)^2\le2^{D_1-K}`$. This follows by summing the parity signs in pairs. The nonconstant coefficients of the projected measure are precisely the coefficients at the nonzero image masks. By the same identity and Cauchy, the mean total variation from the uniform measure of equal mass is at most

```math
\tfrac12\sqrt{\lceil l/d_1\rceil\,2^{l-K}} .
```

Restoring discarded points costs at most $`\delta_1`$ on average. Together the errors are smaller than $`\sigma`$ eventually. Larger uniform sets are mixtures of uniform subsets of size $`2^K`$. The index length $`u_1+d_1=o(\ell)`$ gives the required subpolynomial number of choices. Split each output into $r$ color strings and give each its own identifier, including the length, index and role. Use every such choice for every $r$. This does not consume additional bits of the common seed.

Finally fix the $s$ exposed identifiers. Disallow choices containing one of them. For a given $r$ this loses at most $s$ indices, of fraction $`o(\sigma)`$. If more than $`m^{-a-3}`$ of the common seeds fail, fix one value of the exposed strings on which at least

```math
2^{(h+2)\ell-s(\ell+u)}\ge 2^K
```

failing seeds remain. This uses $`s+r\le h`$. The rule now specifies a fixed law. The extraction error plus the discarded index fraction is strictly below $`\sigma`$. Thus some allowed index on some failing seed supplies a successful ordered choice, impossible. This proves the claim without independence between exposed and unexposed colors.

## Local checks

[Trim.lean](Trim.lean) proves the whole-link removal charge from a cap on kept mass, the incidence sum and the usable-string bound from the mean and maximum. [palette.py](palette.py) checks the two-symbol example over the field of size 16 with fourth powering. It obtains 256 permutations, tests 1,280 weighted subsets and 256 groupings and checks the root bound at 255 nonzero masks. These test individual steps. The small example does not reach the asymptotic error regime.
