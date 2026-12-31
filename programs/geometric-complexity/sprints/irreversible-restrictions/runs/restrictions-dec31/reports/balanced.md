# Keeping an entire prefix unchanged in a signed combination

**Supervisor working argument · [signed](../../../../../OBLIGATIONS.md) · Open.** Let $G(m)$ count the least number of physical binary maxima in a shared graph for the support $h_m$ of the hull of all binary singles and distinct pair products. Use every real price, arbitrary signed affine maps, depth, raw skips and fan-out. Take the homogeneous limit first, which removes biases and uniformly bounded absolute error by dividing each signal at scaled input by the scale and taking the limit.

At **every** fixed polynomial budget $`M\le m^A`$, $`A\ge 3`$, one of the following holds at large $m$.

1. An ordinary restriction to one register face gives the whole smaller problem for all prices and saves at least $`p^{4/3}`$ maxima.
2. After designating **any** $`\lfloor p^{5/3}/1024\rfloor`$ initial maxima, one fixed affine combination of register restrictions leaves their operations and signals exactly as in the unmodified computation on the embedded child input. It makes $`\Omega_A(m^{4/3})`$ other comparisons linear **before any repairs**. The list and coefficients are chosen after seeing the graph. The nominal deletions can exceed the maximum of the individual strict counts by an unbounded factor when those counts are $`o(m^{4/3})`$.

Here $`k=\lceil 2\log_2(m+1)\rceil`$, $`n=m-k`$, $`p=\lfloor n/2\rfloor`$. The paid criterion below would give $`G(m)=\Omega(m^{7/3}/\log_2(2m))`$ with a constant fraction of this saving intact. I do not have that repair bound. The construction tests whether a short prefix can always defeat a signed combination by changing its own signals. It does not assert any rate for the independent two-lift cost $V$.

## What the strict sets cover

Use the [register argument](../tickets/ir-restrict/weighted.md) at `3016b1d64cdf9fea2d0de844fb994892b43bacc4` and the [signed mixture](../tickets/ir-minority/mixture.md) at `8be8fb880225435466488cd68ab1913381ec0090`. Split the retained labels into $p$ labels $x$, $p$ labels $y$ and possibly one spare. Let $U$ encode the unsigned binary integer on the other $k$ labels. For each $`a\in\{0,\ldots,m\}^p`$, the price scoring
```math
                          -(a\cdot x-U)^2
```
exposes the face of completions $`U=a\cdot x`$. Every retained word occurs since $`pm\lt2^k`$. Choose one generic price exposing this same face per weight, relative to its normal span. Choose all of them before selecting lists. Use $L$ to embed all retained singles and pairs with zeros elsewhere.

Normalize every maximum by subtracting a slot and writing its remaining operation as $`H(g)=[g]_+`$. In topological order the gaps are $`g=Bw+Pz`$ with $P$ strictly lower triangular and $z$ the vector of hinge outputs. Let $`S(a)`$ be the strict gate set at the chosen center. Replacing strict hinges by their winning linear slots and feeding directions $Lu$ gives one graph for $`h_n(u)`$ at all real $u$. Indeed the derivative keeps exactly the maximizing words at the center, and each tied maximum takes the maximum of the two derivatives. The same wiring works for every direction. The zero center gives the ordinary embedded computation, called the base.

The raw gap map $B$ is injective. In any kernel direction the graph is linear on that line, contrary to positive width in every nonzero direction, as witnessed by the zero, singleton and doubleton words. For a set $W$ of gate indices put
```math
             E(W)=\{a:S(a)\subseteq W\}.
```
Then
```math
         |E(W)|\le(m+1)^{2|W|/p},\qquad |S(a)|\ge p/2 .             \qquad (1)
```

To see this, in a neighborhood of the chosen center on the normal span all ties persist and the strict signs are fixed. One can avoid all nontrivial gap hyperplanes on that span for the finitely many resolutions. The price variations $`(a\cdot x-U)(v\cdot y)`$ for arbitrary $v$ vanish on the face, so they lie in that span. Their images under $B$ belong to the span of the coordinate columns $`e_i`$ and $`P_{*,i}`$ with $`i\in S(a)`$, by differencing $`Bw=g-Pz`$ on the neighborhood. They give $p$ independent directions using the low register bit. This proves the second inequality. For a nonempty $E(W)$ of affine dimension $b$, taking differences over $a$ gives $bp$ independent mixed coordinates in the sense of the tensor product of the difference space with all $y$ fields. Thus $`bp\le2|W|`$. Projection to $b$ pivot coordinates is injective on that affine hull, giving the first inequality.

## Two lists agreeing on both strict counts

Put $`s=\max_a|S(a)|`$. Suppose $`s\le p^2/32`$ and define
```math
 r=\lfloor p^2/(32s)\rfloor,\qquad D=\lfloor pr/(16(A+1))\rfloor .
```
We have $`1\le r\le p`$. Protect any set $C$ of at most $`pr/16`$ physical gates. For each ordered $r$-tuple of grid weights, allowing repeats, record at every protected gate the number of positive strict signs and of negative strict signs. There are at most
```math
                (r+1)^{2|C|}\le (m+1)^{pr/8}
```
records. Some record contains at least $`(m+1)^{7pr/8}`$ tuples. Fix one such tuple $X$ and put $`T=\bigcup_{a\in X} S(a)`$.

There is a tuple $Y$ with this record and more than $D$ distinct strict labels **outside** $T$. Otherwise every tuple with this record uses only labels of $T$ plus a list of at most $D$ extras. With a padding symbol there are at most $`(M+1)^D\le(m+1)^{pr/16}`$ choices of extras. For each resulting pool $W$,
```math
         |W|\le rs+D\le 3p^2/32 .
```
By (1), at most $`(m+1)^{3p/16}`$ individual grid weights are possible, hence at most $`(m+1)^{3pr/16}`$ tuples. Including all choices of extras still gives at most $`(m+1)^{pr/4}`$, a contradiction.

Let $d\gt D$ be the number of these outside labels for $Y$. None lies in $C$. Their total multiplicity is at most $rs$. At least half have multiplicity at most $`2rs/d`$. Some positive integer $t$ therefore occurs on at least
```math
             \frac{d^2}{4rs}
        \ \ge\ \frac{p^2r}{1024(A+1)^2s}
        \ \ge\ \frac{p^4}{65536(A+1)^2s^2}                          \qquad (2)
```
of them, using $`r\ge p^2/(64s)`$.

Give every occurrence in $Y$ coefficient $`1/t`$ and in $X$ coefficient $`-1/t`$. Give the base coefficient one. Add coefficients on repetitions. These choices are constant over the child price space. At gate $i$ let $`t_i`$ be the signed sum of coefficients of probes strict there and $`b_i`$ the sum for positive strict signs. Use the operation
```math
          \phi_i(v)=(1-t_i)H(v)+b_i v                                  \qquad (3)
```
on its **current** gap. On $C$ both sums vanish, so each operation agrees with the base on every possible gap. For a prefix, induction gives equality of the actual signals as well. For a non-prefix set only operation equality is guaranteed. On the labels counted by (2) we have $`t_i=1`$, so these gates cost zero, including when some of the strict signs disagree. Every remaining operation costs at most one maximum.

If $`s\ge p^{4/3}`$ take the single derivative. Otherwise $`s\le p^2/32`$ for large $p$, the protection budget is at least $`p^{5/3}/1024`$ and (2) proves the second alternative. The polynomial hypothesis is used only to count extra label sets. For the [record test](../../../SPRINT.md#the-test-at-a-hard-length) at any fixed degree larger than the assumed polynomial exponent the hypothesis holds eventually.

## Repair on one graph

Let $Q$ count all the sites in (3) with $`t_i=1`$. Here is a sufficient internal repair test spelling out the cost of protecting the prefix. For each actual probe execution, including the base, use the same direction map $L$. Write bars for the affine combination of the **actual values** and superscript zero for the base. The combined target is still $`h_n`$ by affinity. In general $`\bar z_i\ne\phi_i(\bar g_i)`$.

Use the protected prefix $C$ as is. Put $`\delta=\bar z_C-z^0_C`$. For a later comparison first add the input correction $`P_{i,C}\delta`$ to the gap computed using the base prefix and previously restored later readings. Then apply (3) and add
```math
                         \bar z_i-\phi_i(\bar g_i).
```
If the scalar output uses coefficients $c$ on $z$, add $`c_C\delta`$ at that output. All corrections must be furnished by one acyclic computation using raw prices and already available readings, paying $R$ for all additional physical maxima. For example these are free if each correction is linear in signals then available. More generally a common auxiliary computed from the raw prices is charged once. The displayed quantities specify functions, and access to the other executions is charged if used.

The corrected gap equals $`\bar g_i`$ by induction, and the restored output of this site equals $`\bar z_i`$. The final scalar is exact for all prices by the output correction. This proves
```math
                      M'\le M-Q+R,\qquad
                      \Delta\ge Q-R-e,                               \qquad (4)
```
where $`e=M-G(m)`$ is the starting excess. A cheaper intervention restoring just the scalar can use the same accounting if independently justified. Neither corrections nor nominal cancellations on different children are added.

At a strict record low with $`G(m)=o(f(m))`$ along the record sequence for $`f(m)=m^{7/3}/\log_2(2m)`$, the required loss is at most $`(7/3)kG(m)/m=o(m^{4/3})`$. Thus case 1 already contradicts such a record at a minimum. In case 2 it suffices to keep any fixed positive fraction of (2) after corrections and excess. At near-cubic records the required loss is $`o(m^2/\log m)`$. For that application (2) would suffice if $`s=O(m\sqrt{\log m})`$ and a constant fraction survived, with no coverage of the intermediate range of $s$ asserted. For each unbounded fixed degree $A$ one needs $`Q-R-e\ge AkG(m)/m`$ as a sufficient test, or a fixed fraction of $`G(m)`$ uniformly without a budget assumption for the stronger goal. The gross guarantee (2) alone falls short of both general targets.

## Adverse tests and verification

The [erased input](../tickets/ir-minority/erase.md) at `8be8fb880225435466488cd68ab1913381ec0090` tests affine weights on a **specified list**. The [small-overhead loss](../tickets/ir-scalar-repair/slice.md) at `831f164f83a694feb040926cabebbc913ad93cbc` can conceal a whole smaller problem from a final repair after an ordinary sublist is selected. My lists can change with the graph, can be dependent and use both signs. They need not be subsets of the lists in either example. When (2) exceeds $s$, no single probe accounts for all the new linear operations. If a protected prefix on the base passes the child prices through intact, that prefix still passes them through in this signed graph. This observation requires the prefix to fit the protection budget. It gives no assurance about later distortions or the functions $`P_{i,C}\delta`$.

The first missing implication is a bound on the shared cost of the two corrections in (4) at an actual minimum. The graph could retain almost all its difficulty after its protected portion. The [stability comparison](2026-12-31-161230-hour-one.md#review-prior-work-and-verification) distinguishes arbitrary real price changes and fan-out from the hypotheses for disjoint Boolean gadgets. The two-list argument uses the raw span from the register calculation and a counting argument on ordered lists. Priority remains open. The earlier pinning review does not cover this claim.

[BalancedProbes.lean](BalancedProbes.lean) checks the local action identities, exponent comparison, multiplicity estimate from the low and high counts, local restoration and record algebra. [Arithmetic replay](balanced_checks.py) covers 342 balanced comparisons, 1,872 linear hits, 48,619 frequency tables and 11,595 exponent budgets. The toy sign lists need not be realized by graphs. The rank argument, selection, circuit induction and asymptotic deductions are hand arguments awaiting review. No improvement in the unrestricted rate is claimed.
