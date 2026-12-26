# Two profiles with the same masses and different list orders

Use [the four-block model and weighted bound (1)](bound.md). A real parameter $`\lambda`$ controls the contrast with uniform. Assume

```math
 1/15\lt\lambda\le1/13,\qquad 0\lt23\epsilon\lt15\lambda-1 .
 \qquad (6)
```

Define $`p=(1+\lambda g)/16`$ and $`q=(1+\lambda h)/16`$ on the four-bit labels, with the following entries for $g,h$.

| Value | Locations for $g$ | Locations for $h$ |
|---|---|---|
| 11 | 0 | 0 |
| 3 | 3, 7, 11, 15 | 3, 5, 6, 7 |
| $`-5`$ | 4, 8, 12 | 1, 2, 4 |
| $`-1`$ | Remaining eight | Remaining eight |

These are probability profiles with identical mass multisets. Throughout (6), their minimum list lengths at whole-word TV $`\epsilon`$ satisfy

```math
 K_p=\Theta_{\lambda,\epsilon}(n),\qquad K_q=\Theta_{\lambda,\epsilon}(\sqrt n).
```

Both profiles pass every event inequality for three-flats, and every proper quotient individually has an exact three-flat lift. The distinction requires a weighted score. At the assigned endpoint $`\lambda=1/13`$, take $`\epsilon=1/156`$. The list cost differs by order $`\sqrt n`$, or half a logarithm of $n$ up to bounded terms in fixed-length address bits. The representation measure is list size, without any claim about sampling time.

## Fourier calculation

Write $`\chi_a(x)=(-1)^{a\cdot x}`$ and let $`\widehat p(a)`$ denote its expectation under $p$. For dimension four the three-flats are exactly the sign hyperplanes. Their convex hull is characterized by $`\sum_{a\ne0}|\widehat p(a)|\le1`$. Necessity holds on each generator, and sufficiency follows by putting each magnitude on the corresponding sign hyperplane and the remaining mass on uniform. This matches all the character expectations.

The expectations for $p$ at nonzero frequencies are $`\lambda\sigma_a`$, with $`\sigma_1=\sigma_2=-1`$ and every other sign one. This follows from the expansion of $g$ in [the earlier profile](../cr-flat-hierarchy/weighted.md) at `f0ce0099565280a6b4a324c84df3924dd70f8dda`. For $q$ they are $`\lambda`$ times the entries in order from frequency 1 to 15 of

```math
 (0,0,1,0,1,1,2,1,0,0,1,0,1,1,2).
```

For example $h$ is $`-1`$ plus 12 times the singleton at zero, plus four times the indicator of $`\{3,5,6,7\}`$ minus four times the indicator of $`\{1,2,4\}`$. Summing those signs and dividing by 16 gives the displayed list. Thus $`D_3(q)=0`$ because $`11\lambda\le1`$. Here $`D_3`$ is TV distance to the three-flat hull.

For the score $`U=(5+g)/2`$ of (1) we have $`U\cdot p=(5+15\lambda)/2`$, and

```math
 D_3(p)=\Delta=\frac{15\lambda-1}{16}.
```

Indeed $`U/8`$ takes values between zero and one and has maximum hyperplane average $`3/8`$, giving the lower bound. Moving $`\Delta`$ from 0 to 4 is feasible. It lowers eight positive character expectations by $`2\Delta`$ each, leaves the others unchanged and preserves the signs because $`2\Delta\le\lambda`$. The sum of absolute values becomes one. Thus the [verified construction at equality](../cr-equality/review.md) at `5194c2325487c7e91bbd3a5c85b8e251bddfebc4` gives $`O(\sqrt{n\log(2n)})`$ finite labels when $`\epsilon=\Delta`$. For $`\epsilon\gt\Delta`$ a fixed slack suffices for $`O(\sqrt n)`$. The sufficient lower test (6) alone leaves $`(15\lambda-1)/23\le\epsilon\lt\Delta`$ undecided.

## What separate tests see

At $`\lambda=1/13`$ the [event and restriction proof](../cr-flat-hierarchy/weighted.md#every-event-passes) applies. For each event $C$, the observed mass is at most the largest fraction of any hyperplane in $C$. In fact the smallest slack on a nontrivial event is $`1/104`$. Each proper quotient is the projection of some three-flat mixture, and each conditional distribution on an affine hyperplane is a plane mixture. These assertions extend to smaller $`\lambda`$ by mixing with uniform. For a restriction take the conditional weights of the two summands. For $q$ they follow directly from the hyperplane mixture, since intersections of distinct nonparallel hyperplanes are planes. The projected or event witnesses may vary with the test.

## Charging one list

Condition (6) is exactly $`U\cdot p\gt3+(23/2)\epsilon`$, so (1) gives $`\Omega(n)`$ for $p$. Taking both sides of any one hyperplane and their actual probabilities shows $p$ is a plane mixture. This and the three-flat decomposition of $q$ give the upper bounds by [the affine count construction](../cr-dyadic/hierarchy.md#affine-controls-and-sharpness) at `aaabbdc977f00eb62b9914c37165222975d143b7`. For a flat of codimension $r$, count negative signs in the blocks participating in each of its $r$ independent equations. Under uniform signs each count has variance at most $n$, and conditioning on the flat multiplies the density by at most $`2^r`$. Thus a fixed sufficiently large multiple of $`\sqrt n`$ around each mean leaves total discarded probability at most $`\epsilon/2`$ by a union bound and Chebyshev. Keep the $`O(n^{r/2})`$ resulting tuples with their renormalized target probabilities. Penalize the sum of squared integer deviations from each tuple with strength $`4n\ln 2+\ln(2/\epsilon)`$ in the negative exponent. This is a visible quadratic, and every off-tuple word loses at least one unit of squared deviation, so the normalized law has TV at most $`\epsilon/2`$ to uniform on the tuple. Include the flat and tuple jointly in the paid label. All choices and probabilities are fixed in advance.

Finally for $q$ the character at frequency 8 has expectation $`\lambda`$. In every weighted component fix the other three blocks. Apply the [one-block half test](../cr-dyadic/hierarchy.md#capped-tests) at cap $`16\cdot2^{-4n}`$ to the positive parity of the remaining block. Sum over all $`2^{3n}`$ settings per label. The clipped positive mass covers the corresponding target overlap, and the negative comparison charges full sampler mass. Whole-word TV therefore gives

```math
 \lambda-2\epsilon\le16K_q\, 2^{-n}\binom n{\lfloor n/2\rfloor}.
```

The left side is positive by (6). This yields the lower order for $q$ even with unrestricted cross interactions. The fixed signs here are an accounting device. The sampler has no free observation.

## Replay

Run `python3 -B -W error check.py` here. The [integer and rational checks](check.py) cover all 15 nonzero directions, 210 quotient planes, both endpoint profiles, 131,072 event tests, 30 single-direction projections and 60 restrictions. The script checks the pair expansion on 2,000 deterministic random arrays and 11,440 nine-cell arrays. In 612 of these tests the eighth inequalities and strict scalar trigger both hold. The inequalities in those cases concern the clipping calculation alone. These arrays need not arise from quadratics.
