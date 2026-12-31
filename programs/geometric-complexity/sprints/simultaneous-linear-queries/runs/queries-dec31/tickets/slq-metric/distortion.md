# Arbitrary common changes of metric after list reselection

**RIGIDITY · strongest block obstruction.** Even if a common linear map can be chosen freely with arbitrarily bad condition number, a short reselected list need not admit a stable decomposition of the projected demands. The assertion is about **relative** energy. An absolute bound would allow scaling the whole target down. The main distinction in this proof is between divergent directions of **individual terms** and those still divergent **after summation**.

## Statement

Write $`D=u^2`$ and $`q=\lfloor u/16\rfloor`$. For large enough $u$ take integers

```math
     1\le k\le q/65536,\qquad h=2^{24}k,\qquad d=2^{14}k .
```

Start with any fixed finite store, in blocks of $d$ signals at side $u$. Fix any finite bound $M$. Replace every block by $`h+d`$ readings that recover those signals exactly. In the new store allow all the following choices after seeing its entries.

* Choose **any common real linear map** $T$ on the matrix space to a Euclidean space with kernel of dimension $`r\le D/1024`$.
* On each full grid query $a$, select **any** set of at most $`D/8`$ physical labels, shared across its outputs. Select a test space $`V_a\subseteq\mathbb R^u`$ of mean dimension at least $`u/2`$.
* For each support $S$ of at most $k$ selected labels take a linear map $`Y_{S,a}`$ on $`V_a`$ with image in the span of the $T$-images of those readings. Allow overlap, reuse and arbitrary cancellation. Use one term per support.

It is impossible to have both relations

```math
        \sum_S Y_{S,a} z=T(az^\top),\qquad
        \sum_S\|Y_{S,a}z\|^2\le M\|T(az^\top)\|^2                    \qquad (41)
```

for every query and every $`z\in V_a`$. There is no charge or constraint on the frequency of any block, label or pair.

This includes a dense variant. Fix a finite rational menu before masking as in [the shared mask theorem](global.md#shared-mask-statement), with at most $k$ local parameters per vector and $`g\le kD`$ shared across the grid. Require the vectors to have coefficients zero off the selected list. For any one test one may use a fresh choice of vectors including arbitrary final scalar multipliers. Replace the sums by sums over those terms, with any finite cap fixed before masking. Even existence separately for every vector in the retained spaces is impossible. This per-vector variant also works with sparse supports, by choosing just one representation per vector. We may instead allow uncapped finite sums with the sum of norms bounded by $`M\|T(az^\top)\|`$, by convex reduction as in the shared mask proof.

The masks build on SPAN's [obstruction](../slq-redesign/obstruction.md) at `b46df4ee0da53fe7b8cdae180bb7cb3a48c289c5` and [shared parameters](../slq-redesign/shared.md) at `8448ee1f58e2d79ba2397d4eb6916f9184900eea`. Those arguments permit adding free query-dependent spaces to individual terms and use a physical block frequency bound. We do **not** include that free addition here. The change is to use blocks with many more auxiliary labels than signals and two successive rank estimates across the entire grid. This handles arbitrary physical reselection together with arbitrary common distortion.

## Normalize on a small singular space

As in [the block proof](block.md), store $`F_\epsilon=AW+\epsilon H`$, with $H$ the old signals padded by $h$ zero columns per block. The nonzero blocks of $W$ have shape $`h\times(h+d)`$ and the $D$-row matrix $A$ has $h$ columns per block. Choose these entries jointly algebraically independent over the field generated over the rationals by all signals and fixed menu constants. The $h$ auxiliary readings allow exact unmasking by an invertible square array for every positive $`\epsilon`$. All readings are dense for sufficiently small $`\epsilon`$.

Suppose (41) holds along $`\epsilon\downarrow0`$ at fixed side. Divide $T$ by its $q$-th singular value. Scale the summands by the same factor. All conditions are unchanged. Write $Q$ for the orthogonal projector onto its top $q$ right singular vectors. Require $`Q(az^\top)=0`$, imposing at most $q$ constraints on $`V_a`$. On these remaining tests $`\|T(az^\top)\|\le\|az^\top\|`$. Take orthonormal bases of the remaining spaces. Pass to subsequences fixing all dimensions and discrete choices, with convergence of these bases and of $Q$. At least a constant fraction of the grid keeps $`\lfloor u/4\rfloor`$ tests since the remaining mean is at least $`7u/16`$. As in [the global proof](global.md#the-global-count), their limiting untransformed demands contain at least $`D/5`$ independent vectors.

For each chosen basis test take coefficient columns of its terms in the label space, **before** applying $`T F_\epsilon`$. Concatenate all of them in one matrix $C$. Then $`T F_\epsilon C`$ is bounded by (41) at this fixed size. Consequently $`Q F_\epsilon C`$ is bounded, since the top $q$ singular values are at least one. We need no limit of the whole map $T$.

Let $b$ count the divergent singular values of $C$ after extracting a subsequence as in (33). The limiting top left space has a basis $X$ of transcendence degree at most $`kb+g`$ over the initial field. Set $`g=0`$ in the sparse case. Choose $b$ actual pivot columns $`C_*`$ by the same right singular minor. Their spans converge to $`\mathrm{im}(X)`$ and the orthogonal residual of $C$ off these columns stays bounded by the subtraction argument of [the block proof](block.md#subtract-the-same-pivots-before-taking-limits). The limit of $Q$ annihilates $`A W X`$. Write

```math
           p=\mathrm{rank}(WX),\qquad j=\mathrm{rank}(AWX)\le D-q .
```

## The first space loses little rank

Counting $A$ on the span of $`WX`$ as in (38) gives

```math
               q(p-j)\le (D-j)(p-j)\le kb+g .                      \qquad (42)
```

For the block count use $P$ the row space of $`WX`$, $`l_i`$ selected independent rows from block $i$ in a basis of $P$, and $`t_i`$ the dimension of the rows of $X$ in block $i$ modulo $P$. As before $`\sum_i l_i=p`$, $`\sum_i t_i\ge b-p`$, and $`\sum_i(h-l_i)t_i\le kb+g`$. Also $`t_i\le h+d-l_i`$, since the $`l_i`$ corresponding independent rows in the block of $W$ give relations in this quotient.

Set $`c=1/1024=d/h`$. On blocks with $`l_i\le(1-c)h`$ the sum of $`t_i`$ is at most $`(kb+g)/(ch)`$. The other blocks number at most $`p/((1-c)h)`$, each with $`t_i\le ch+d`$. Hence

```math
 \begin{aligned}
   b-p&\le (kb+g)/(ch)+2cp/(1-c)\le(b+D)/16384+p/500 ,\\[0pt]
   p-j&\le (b+D)/65536 .                                             \qquad (43)
 \end{aligned}
```

Since $`p\le b`$ and $`j\le D`$, these imply $`b\le 2D`$ and $`b-j\le D/200`$. The last inequality uses $`3/16384+3/65536+2/500\lt1/200`$. This permits $b$ comparable to $D$. Charging all $b$ directions as lost in the target would fail.

## Sum first, then take the second space

Let $B$ be the matrix with one column per chosen basis test, summing its columns of $C$. Write $Y$ for the corresponding untransformed demands. By exact recovery,

```math
                F_\epsilon B-Y\quad\text{has image in}\quad\ker T .
```

Pass to a limit of the projectors onto these kernels. Split $`B=B_0+B_1`$ by projecting onto $`\mathrm{im}(C_*)`$ and its orthogonal complement. Then $`B_1`$ stays bounded by the first residual estimate and finiteness at this size. The divergent left singular space of $`B_0`$ has limiting dimension $e$ on a subsequence. Its limit lies inside $`\mathrm{im}(X)`$. And $`A W`$ sends it into the limiting kernel of $T$, because $`F_\epsilon B_0`$ modulo that varying kernel is bounded by the displayed equation and boundedness of $`F_\epsilon B_1`$. Apply the reciprocal singular value argument of (33) to this projection. Thus

```math
                    e\le b-j+r\le D/150 .                            \qquad (44)
```

Take $e$ pivot columns $U$ of $`B_0`$ by the same minor argument. They are linear combinations of the $b$ columns of $`C_*`$. For some matrix $L$, $`B_0-UL`$ stays bounded, so $`B-UL`$ does too. Empty pivots require no subtraction. Pass to limits of $`B-UL`$ and of the projectors onto $`\ker T+\mathrm{im}(F_\epsilon U)`$ after fixing ranks. Denote the former limit by $V$. In the limit the targets satisfy

```math
                  Y_{\rm lim}=A W V+Z,\qquad
                  \mathrm{rank}(Z)\le r+e\le D/120 .
```

This uses bounded residuals and convergence of projectors, without requiring convergence of the subtracted columns.

Select $`t=\mathrm{rank}(WV)\ge D/6`$ independent columns of $`WV`$. The corresponding columns of $V$ have transcendence degree at most $`Dt/8+kb+g+be+et`$. Indeed the original summed columns of $B$ each cost at most $`D/8`$ arbitrary entries. In the subtracted term the directions of $`C_*`$ cost at most $`kb+g`$, their combinations into $U$ take $`be`$ parameters including all free pivot scalars, and $L$ on these tests takes $`et`$. Only the differences must converge, so the rational limit proof in (33) applies directly. No estimate on the cost of describing $T$ or its singular spaces is needed.

Counting $A$ over the field including $W$ as in (40) would give

```math
        Dt\le ut+Dt/8+kb+g+be+et+(r+e)(D+t).                         \qquad (45)
```

But $`D\le6t`$, $`u\le D/1024`$, $`kb+g\le 3uD`$, $`be\le 2D^2/150`$ and (44) make the right side less than $`Dt/2`$. This contradiction proves (41) impossible for all sufficiently small positive $`\epsilon`$.

## Ordered overlap, costs and limits

For any lists in the statement, choose lines from the permitted terms after applying $T$. Suppose they span transformed answers on mean test dimension at least $`3u/4`$. Then their expected ordered sum of squared pairwise inner products of distinct unit representatives exceeds $`u/16`$ for sufficiently small $`\epsilon`$. As in [the overlap argument](global.md#a-consequence-for-ordered-overlap), otherwise keep independent lines and remove the left singular directions with positive squared singular value below $`1/2`$. This leaves mean dimension at least $`u/2`$ and gives (41) with $`M=2D`$ even after merging repeated supports. In the dense case use cap $D$ per test. A projector on a sparse span can be split into orthonormal lines on that support, adding zero internal overlap.

Use (26) with $d$ in place of its tile count and $`u=dv`$. There are $d$ copies per row tile of each original signal, so each needed block can be read whole. With $`l=\lceil\log u/\log v\rceil`$ query digits, storage and worst common access are at most

```math
                1025 d^2 v^3\le u^3,\qquad 1025 l d^2 t(v) .          \qquad (46)
```

Here $`d\ge 16384`$ and $`k\le q/65536`$ holds eventually. In particular the whole list uses fewer than $`D/8`$ labels eventually under the same asymptotic conditions as [the original tiling](instability.md#preserving-hypothetical-savings). Any hypothetical $`o(v^{3/2})`$ scheme survives with fixed or sufficiently slowly growing $k$. Any hypothetical $`o(v^2/\log v)`$, or the [reviewed](../slq-check-address/review.md) $`O(v^2/\log v)`$, survives every polynomial growth of $k$ in $v$. For instance $`k=\Theta(u^{1-\delta})`$ is possible for any fixed $`0\lt\delta\lt1`$ in this last regime.

Allowing $`h+1`$ labels in a term restores each old signal. Giving up any uniform control on relative energy also permits exact decoding. The calculation gives no access lower bound for optimal stores and does not charge implementation cost or precision in the original problem.
