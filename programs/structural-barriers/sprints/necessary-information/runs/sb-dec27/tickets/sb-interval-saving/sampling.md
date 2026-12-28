# The separate prediction error can cost a fourth root

This tests a specific step of the [uniform modulus](https://github.com/amcnamara/research-complexity/blob/ec5eaa6855729f22655344901b31874e8603c7e8/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interval-saving/proof.md#products-at-the-chosen-address). The step bounds the absolute change when replacing an average of products of predictions by a product of averages, before using any cost for the actual letters. We give arbitrary message laws, fixed traces of address labels and fixed-size horizontal lists where that loss alone, plus the proof's allowance for exposing long windows, cannot be bounded by a smaller order via the choice of sample size. The example supplies **no** encoding or success guarantee on words.

## An array of interval contents

Choose an integer $`t\ge2`$, let $`k=t^2`$, $`M=2k^2+2k`$ and $`\epsilon=1/M`$. Take $D$ growing first, $`h=D^3`$, $`\ell=\lfloor h/M\rfloor`$. Use $M$ full cells of $\ell$ bits each in the message, padding the remainder with zeros. Use the first $2k$ cells for independent fair bits

```math
X_{a,j},Y_{b,j},\qquad 0\le a,b\lt k,\qquad 0\le j\lt\ell .
```

Here the bits are internal to the example and independent of any input word. The other cells form $`k^2`$ consecutive pairs, indexed by $`(a,b)`$. The second cell of each pair is empty of information. In the first cell put the Boolean OR of $`X_{a,j}`$ and $`Y_{b,j}`$ at position $j$ if

```math
(b-a-j)\bmod k\lt t,
\qquad (1)
```

and zero otherwise. Call such a pair active at $j$. Each coordinate has exactly $kt$ active pairs and each vertex $a$ or $b$ participates in $t$ of them. Each fixed pair is active on fraction $`t/k+O(k/\ell)`$ of coordinates.

Use the first two offset directions. In each, divide part of the offset set into $k$ disjoint groups of $`\lfloor D/(40k)\rfloor`$ offsets each. Label a vertical long precisely if it meets both grouped directions, with label $`(a,b)`$ from those groups. The long fraction tends to $`1/1600`$ by the two-offset bijection. Its actual third interval can be the first cell of that pair, so the larger covering window adds only zeros. The first two reads can be empty. The trace is fixed. The sampler being tested exposes only **labelled** windows, exactly as in the square-root rule. Exposing the first $2k$ cells separately is outside this test.

Horizontal lists can have size $`n=\lceil0.552h\rceil`$. Take $`h-n`$ disjoint letter pairs, choosing one of each, and include the remaining $`2n-h`$ letters. Use $`\ell\lfloor(h-n)/\ell\rfloor`$ of the pairs to test coordinates $j$ equally often, using the same assignment everywhere. The first letter of such a pair belongs to the first horizontal list in group $a$ precisely when $`X_{a,j}=1`$. Use $`Y_{b,j}`$ in the second direction. Use the first letters always for the third direction. Fill other choices deterministically. Thus a constant fraction of uniform test letters, bounded below independently of $k$, tests these bits. This is possible under full horizontal access.

## What remains after the sample

Expose any $s$ labelled windows. At a coordinate $j$, mark both endpoints of each exposed active pair. If $`c_j`$ of the exposed labels are active, at most $`2tc_j`$ active pairs touch a marked vertex. Averaged over $j$, at most

```math
2ts(t/k+O(k/\ell))
\qquad (2)
```

active pairs are lost. This bound holds for every chosen collection, allowing repetitions. A short-window sample of expected length $o(h)$ can also be included by discarding every coordinate touched anywhere by it. At fixed $k$, this removes an expected $`o(\ell)`$ coordinates. The short observations must be chosen as in the proof, using the fixed trace and independent seeds.

If $`s\le k^2/(4t)`$, at least $`kt/2-o(kt)`$ active pairs per coordinate survive on average. The two endpoint bits of any surviving pair remain independent fair bits given the observations. The seeds and the bits already exposed determine the transcript, and neither endpoint at this coordinate occurs in an observed value. This argument also works for labelled-window choices made adaptively from previously exposed replies and independent coins.

Predict both bits given in addition the pair's window. An OR of zero gives two zero predictions, and an OR of one gives two predictions of $2/3$. Other coordinates give no information on these two bits. Consequently the change in product is

```math
\frac34(2/3)^2-(1/2)^2=\frac1{12}.
\qquad (3)
```

The same change holds for the three predictions on the specified letters. Hence for $`T\le k^2/(4t)`$ the mean absolute error in the product comparison, restricted by the long indicator and averaged over uniform bases and letters, is at least a constant times $`t/k=1/\sqrt k`$ in the limit. All stopping indices are covered. For $`T\gt k^2/(4t)`$ the proof's explicit allowance $`\epsilon T`$ is already at least a constant times $`1/\sqrt k`$. As $k$ grows this scale is $`\epsilon^{1/4}`$ up to constant factors.

The test concerns the sum of a **separately bounded** prediction error and the explicit length allowance. A disclosure chosen outside the long labels, a charge using actual entropy, or a comparison retaining the vertical event could behave differently. For instance the $2k$ source cells themselves determine every label. A converse for protocols can also use the cost of covering the actual input. These possibilities are why (3) does not demonstrate a superlinear rate saving.
