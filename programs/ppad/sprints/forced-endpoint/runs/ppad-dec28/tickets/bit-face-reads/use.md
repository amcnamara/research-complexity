# The cost of using the rim selector

Consider the [unmodified rim addresses](rim.md) on the same family. Let $G$ be the inverse of the whole-cube change of names $H$. Use essential supports in both maps. A coordinate is essential if changing it alone can change that output. Denote by $U,V$ the maximum numbers of output rows using any single input in $H,G$ respectively. Row sizes are bounded by $a,b$.

**Claim.** At polynomial width, sublinear distinct repeats require $`a,b\ge3`$, $`U=\Omega_{a,b}(n)`$ and

```math
V=\Omega_{a,b}\big(n^{1/(a-2)}\big).
\qquad (4)
```

Each fixed $`a\ge3`$ attains these orders with $`b=3`$, linear padding at most, constant width and no repeats. In particular bounded use in either direction restores the distinct reread obstruction.

## Move the address by fixed masks

Work on a common padded cube of dimension $d$ for both placements. In the original address before $H$, let $K$ consist of the 15 slots outside the two payloads of length $M$ and padding, together with both copies of every edge incident to one of the first three vertices on either shore. Hence $`|K|\le 15+36`$. Let $T$ count **nonaffine** rows of $H$ using at least one input in $K$. All affine functions here are over the two-element field. With $`B_0,c_{a,b}`$ from [the centre bound](center.md#the-address-bound), we have

```math
c_{a,b} n\le D+abT+15b+17+
\frac{bM}{B_0}(16\log_2 w+1).
\qquad (5)
```

To see this, test a putative encoded **centre** word $y$. Require the 15 fields of $G(y)$ to be exactly the prescribed centre fields. Consider sixteen fixed masks $`\delta`$ supported on $K$.

* Eight shift the prescribed fields to the right-exit template. Additionally flip both copies of the raw edge bits at any subset of left vertices one through three.
* Eight shift to the bottom-entry template and flip both copies at any subset of right vertices one through three.

For each mask evaluate the rim scan on

```math
y^\delta=H(G(y)\oplus\delta).
```

On the first eight, the OR of answers tests exactly the complete left layer with equal payload copies and zero padding. Indeed only a left endpoint with that right-exit template can be accepted. The row flips preserve all required row equalities, duplicate consistency and padding in both directions. Conversely, on any left word some subset yields the prefix 101, which guarantees a right exit, even if the starting word was common or zero. On the other eight the same argument works in columns with prefix 001. The bottom template also has no carry. XOR the two ORs and exclude the known image of the centre code of zero. Together with the initial field test this is exact centre recognition on the whole cube.

We need a cover, so there is no need to implement sixteen nonlinear lookups during a scan. In the given rim schedule append one ignored read of every omitted name. Use exactly the [centre partition](center.md#the-address-bound) by first occurrences of the decoder marks, giving each name to its first block. There are at most $`bM/B_0`$ internal boundaries. Group the accepted centre words by the following record.

1. Record the bits of $y$ at repeated names, at the inverse supports for the 15 fields, and at the inverse supports for every argument of the $T$ rows. This costs at most $`D+15b+abT`$ bits.
2. Record boundary states and final decision bits for the sixteen rim runs and the two-state comparison of $y$ to the known source image.

A mixture of blocks within one group agrees on every recorded bit. Each row outside the $T$ either avoids the masks or changes by a fixed bit depending only on the mask. Thus on every queried position each simulated bit agrees with the block supplier, even across repeated reads. For the $T$ rows this follows instead from the recorded arguments through $G$. Each block therefore reproduces the indicated transitions, including the final decisions in the last block. The initial field test is preserved. So the entire product is accepted by the centre test. The [marked product lower bound](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md#partition-by-decoder-reads) gives (5).

In particular polynomial width and $`D=o(n)`$ force $`T=\Omega_{a,b}(n)`$, so some input in the fixed set $K$ has linear use in nonlinear rows alone. If either row cap is at most two, every row in that direction is balanced by bijectivity, hence affine. On two bits every two-point set is an affine line. The inverse of an affine bijection is affine, forcing $`T=0`$. This proves the lower side of the locality-three threshold.

## A dependency bound in the opposite direction

For any nonlinear row $H_j$ with essential inputs $I$, join two indices of $I$ if the supports of their inverse rows $G_i$ intersect. Mark as roots those whose support contains $`y_j`$. All roots are adjacent. In fact each component has a root. Otherwise the inverse rows of that component depend on variables disjoint from $`y_j`$ and from those of all other components. Since $G$ is onto, any pattern on the component can be realized. Paste it into any assignment outside the component. This preserves $`y_j=H_j(G(y))`$, contradicting essentiality. Thus the graph is connected.

Every vertex has distance at most $`a-1`$ from the roots. Suppose this is attained. A shortest path $`p_1,\ldots,p_a`$ from a root uses all vertices, with no chords and no other root. Put

```math
f_t(y)=y_j\oplus\bigoplus_{s\lt t}G_{p_s}(y).
```

For $`1\le t\le a`$ this bit is nonconstant. Take two original words witnessing essentiality of $`p_a`$, differing only there, and apply $H$. The resulting $y$ words agree on all earlier inverse rows but differ at $j$. Moreover $`f_t`$ uses variables disjoint from all rows strictly after $t$, by the induced path and unique root. Thus either value of $`f_t`$ can be realized for any fixed realizable later-row values.

Initially $`f_1`$ is determined by the whole list of rows. Suppose $`f_t`$ is determined by the rows starting at $t$. For fixed later rows the single current Boolean value must distinguish both possibilities for $`f_t`$, hence gives it or its complement. Therefore $`f_{t+1}`$ is determined by the later rows alone. In the end $`f_{a+1}`$ is constant. Surjectivity of $G$ now makes $H_j$ parity plus a constant on its entire domain, a contradiction.

[Relay.lean](Relay.lean) proves this last elimination from the pasting property, determination at the first row and an early-agreement pair. The graph and the construction of these hypotheses are by hand. On Lean 4.19.0 `one_step` uses `propext` and `linear` also uses `Quot.sound`.

Consequently every essential input of a nonlinear row has distance at most $`a-2`$ to some root. In the intersection graph on **all** inverse rows the degree is at most $`b(V-1)`$. For each input in $K$, possible output indices $j$ lie in supports of roots within that radius. Counting walks gives

```math
T\le |K|\,b\sum_{s=0}^{a-2}\big(b(V-1)\big)^s .
```

With (5) this gives (4). The one-step improvement in radius is needed even for $`a=3`$.

## Spreading the control with zero helpers

Fix $`a\ge3`$, let $`\ell=a-3`$ and $`p=\lceil (2M)^{1/(\ell+1)}\rceil`$. Use a complete $p$-ary tree of depth $`\ell`$ rooted at the selector $`\tau`$. Every nonroot node is a separate padding coordinate. Writing $t^-$ for the parent of $t$, transform these helper coordinates by

```math
z'_t=z_t\oplus z'_{t^-},\qquad z'_{\mathrm{root}}=\tau .
```

The forward helper output is a parity along its path. Inversion needs just two coordinates. Assign each of the $`2(M-n)`$ off-diagonal updates of (3) to a leaf, at most $p$ per leaf. Use that leaf's **output** as its control. A forward data row has at most $`\ell+3=a`$ arguments. An inverse data row needs the supplied bit, the unchanged pivot and the leaf output, so has at most three. These formulas give inverse maps for arbitrary helpers. The zero word and literal half stay fixed.

Every inverse column has at most $`p+O(1)`$ uses, since each diagonal pivot serves a bounded-degree column, while $`\tau`$ has linear forward use. There are $`O_a(M)`$ helpers, none at depth zero beyond the root itself. On the legal subcube all helper outputs equal $`\tau`$. Check that equality once per helper after reading $`\tau`$. Conversely this forces every helper input to be zero. The [rim scan](rim.md#a-single-change-of-names-with-no-repeats) now applies unaltered to the payloads. Construction, tables and reads have the same asymptotic printing bounds as there, for fixed $a$.
