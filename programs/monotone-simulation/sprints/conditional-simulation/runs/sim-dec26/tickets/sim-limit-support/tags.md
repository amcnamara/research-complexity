# A bounded support test can keep its margin while the common value vanishes

Use [the source experiment and notation](support.md) at `516210bb0f9177159c3cbe3dc752eea2ae42f197`. Write $`h=H_m`$ for the supplied law. At either placement, for $`1\le m\le b^4`$ and all sufficiently large orders there is another law in the **same model**, allowing full disclosure of the draw and all exterior choices, with

```math
H'=0,\qquad H'_m\ge c h/\sqrt m-2^{-\Omega(V)}. \qquad (4)
```

This also works with both support tests replaced by $`U_m`$. In particular for **fixed** $`m`$, at any available growing-band rate $`b^2 h/R\to\infty`$ the new law retains that divergence and has no common signed gap. This is a transformation of a supplied law. Its premise includes the original small-population gain. The existence of that gain at growing rates is a separate issue.

## Decoding the joined core with positive gates

In the padded version first use [the exterior degree decoder](../sim-limit-averages/control.md#the-exterior-does-not-hide-the-data) at `fbff473472e42ba9c6106dd2b5fb60bf338f6354`. It recovers the data graph on ordered slots under any exterior permutation. Conditional on those choices the independent data permutation remains uniform.

Set $`k=\lceil V/2\rceil`$, $`f=k-\lceil b/2\rceil`$, and $`a=f+b`$. Mark a data vertex if some **other** vertex has at least $`0.47V`$ common neighbors with it. Every joined core vertex passes since two such vertices share at least $`f-2`$ neighbors. Choose $`\delta\le1/200`$ and small enough for [the earlier placement (7)](../sim-limit-averages/bands.md#the-inner-random-padding). With probability at least $`1-\varepsilon`$, $`\varepsilon=2^{-\Omega(V)}`$, **only** the $`a`$ core vertices pass, simultaneously through all prefixes. This is uniform for every fixed source, draw and exterior setting.

Indeed complete the entire core for the upper bound and test at the largest prefix. Temporarily ignore safety. With $`J=Q-\binom a2`$ optional positions the largest fraction used is at most $`0.565`$ eventually. For an outside pair or a mixed pair use independent optional bits at the prefix density $`p`$. The common-neighbor tests at different third vertices are independent. Their sum has mean at most

```math
ap+(V-a)p^2\le0.45V.
```

For two outsiders the same upper bound holds by $`p^2\le p`$. Hoeffding gives exponential tails. Conditioning back on the exact count costs at most $`J+1`$ since that count is a binomial mode. Union over pairs and condition on safety, whose probability is at least $`1-2^{-\Omega(V)}`$ by the earlier estimate. This proves the claim. In the comparisons below use the true core as an ideal experiment. Substitution of the implemented marks costs at most $`\varepsilon`$ per mean. No conditioning on correct decoding is used for the old response.

On correct decoding the marks have fixed count $`a`$. Obtain their complements by counting at least $`a`$ other marks. The same slot construction as for the exterior gives all induced edges positively in increasing slot order. An additional event of prescribed approximate probability $`\lambda`$ is available using only the membership wires. Put $`M=\binom Va`$. Use membership of the marked set in the first $`\lfloor\lambda M\rfloor`$ sets in lexicographic order, after a preselected permutation. The rank is computable by adding counts of preceding completions at each prefix, with binomial constants on $`O(V)`$ bits. This ordinary calculation can use both rails of the marks, implementing both polarities at every gate by De Morgan duality, in polynomial positive size.

For every fixed permutation the event on the **true** core has probability $`\lfloor\lambda M\rfloor/M`$ by hidden data relabelling. If the permutation is sampled uniformly as part of the draw, averaging just this permutation gives the same fraction for any fixed true core, including when the old output depends on its labels. These are two distinct uses of uniformity. No independence of the event and old output at a fixed permutation is asserted.

## Many mutually exclusive no markers

Use $`l=36`$, $`u=k-l-1`$, $`d_0=a-u=b-\lceil b/2\rceil+l+1`$. Work on the decoded $`a`$ vertices, testing for a $`k`$-clique. This is the source label since the $`f`$ joined vertices are universal in this core. Choose $`2m`$ distinct sorted partitions of $`d_0`$ into $`l`$ positive parts $`a_i`$ such that

```math
|a_i-d_0/l|\le b^{1/8},\qquad
\min_i a_i\le\lfloor d_0/l\rfloor-2 . \qquad (5)
```

For instance choose the first $`l-1`$ deviations below $`\lfloor d_0/l\rfloor`$ as integers in $`[2,b^{1/8}/(2l)]`$, using the last part to balance the sum. Even dividing by $`l!`$ leaves $`\Omega(b^{35/8})`$ choices.

For each partition make a positive marker $`T_i`$ indexed here by the **partition**. Require a clique of $`l`$ vertices in some order whose respective degrees are at least $`a-a_1,\ldots,a-a_l`$, with at least $`u`$ other universal vertices. Enumerate the $`l`$-tuples and count by thresholds. This costs polynomial binary size since $`l`$ is fixed. Each partition is realized on a source no graph. Join $`u-f`$ universal vertices to a complete $`l`$-partite graph with those sizes. After the inner join it has $`u`$ universal vertices and clique number $`u+l=k-1`$.

On any no graph a successful tuple has the following property. Remove the specified $`u`$ universal vertices. Every remaining vertex misses some tuple member, counting a vertex as missing itself. Otherwise the tuple extends to a forbidden clique. The missing sets have sizes at most $`a_i`$, summing in these bounds to exactly $`d_0`$. They therefore partition the remainder with the specified sizes. Each class is independent since an edge in it together with the other $`l-1`$ tuple members and the universals reaches $`k`$. In particular the $`u`$ universals are all the universals, since all sizes exceed one. The partition is unique up to order. In any proper $`l`$-coloring of the remainder the tuple has distinct colors, and every vertex is adjacent to every tuple member except its own. Thus **at most one** marker can hold on any no graph.

Use also a positive circuit $`C`$. For a prefix clique of $`s\le l`$ vertices require at least $`k-s`$ common neighbors, counting at $`s\lt l`$ only those extensions that satisfy the same recursive test. At $`s=l`$ just count the common neighbors. Start with the empty clique. Every yes passes by following a witnessing clique. Every marked no fails. At each step there must be a successful extension outside the universal set since $`k-s\gt u`$. After $`l`$ such extensions all $`l`$ classes have been used and at most $`u`$ common neighbors remain. The recursion is polynomial since its depth is fixed.

Finally choose a comparison yes $`Y_*`$ on the same universal join and a balanced $`l`$-partition with sizes differing by at most one, adding a single edge inside one part. The edge extends to a $`k`$-clique. It creates no new universal vertex for large lengths. A marker tuple must leave all $`u`$ universal vertices outside, but the degree of each remaining vertex is at most $`a-\lfloor d_0/l\rfloor+1`$. Condition (5) makes every marker false. This comparison will also be used for the sharper rate test.

## Transforming any supplied law

Write $`T`$ for the OR of all markers and $`T_S`$ for the OR over a uniform $`m`$-subset $`S`$ of the $`2m`$ indices. Take $`\eta=V^{-10}`$ and use a rank event $`A`$ of fraction $`\lambda\in[1/2-2\eta,1/2-\eta]`$ as above, with a fresh uniform permutation in the draw. Use two equally weighted branches on top of the original draw $`F`$.

* The first outputs $`T_S\vee(C\wedge A\wedge F)`$.
* The second outputs $`T_S\vee(C\wedge A)`$.

All additional gates are positive, with polynomial total size. No earlier guard, charge or prefix description changes. Reveal the branch, $`S`$, permutation, original draw and exterior choices. Each column on $`Y_*`$ has ideal mean at most $`\lambda`$ by the fixed-permutation bound, even on the first branch. Against it take the uniform mixture on the $`2m`$ realized no graphs. It scores exactly $`1/2`$ in each ideal column since $`C=0`$ and exactly one index fires per graph. Even after decoding losses, every difference is negative for large $`V`$. This proves $`H'=0`$.

Now take any two source populations supported on at most $`m`$ graphs each. Let $`z`$ be the no mass on marked graphs. In the first branch one can average the new choices and condition only on the original information before taking positive parts, by convexity. Each ideal yes score is at least $`\lambda`$ times the old score, by averaging the rank permutation. The unmarked no contributions are at most the corresponding scaled old contributions. The marked no mass contributes at most $`z`$. Thus the first branch gives at least $`h/4-z`$ and at least zero.

In the second branch the yes mean is at least $`\lambda`$ and each unmarked no mean at most $`\lambda`$. If $`z\gt0`$, write $`w_i`$ for the fractions of marked mass by index, normalized to sum one. Then the ideal gain is at least

```math
z\,\mathbb E_S\left(\lambda-\sum_{i\in S}w_i\right)_+
 \ge z\left(\frac1{8\sqrt{3m}}-2\eta\right). \qquad (6)
```

Indeed the $`w_i`$ occupy at most $`m`$ indices. Average over permutations in a containing $`m`$-set and use convexity. The uniform case is [the balanced overlap bound (3)](../sim-limit-averages/flat.md#the-loss-can-be-necessary) at `a013cfdf4e23417c24e6a0e37928b22de515ecbc`, with complement symmetry. The subtracted term is negligible for $`m\le b^4`$. At $`z=0`$ the lower bound is zero.

If $`z\le h/8`$ the first branch gives at least $`h/8`$. Otherwise use (6). Pay the two decoding errors in the mean difference. This proves (4), with every actual support test taken on the full source domain. No favorable restriction to the displayed rows is used in its lower bound.

## Verification

[Tags.lean](Tags.lean) checks the forced size identity, extension count, integer half and two-branch estimate. Lean 4.19.0 in [the pinned environment](support.md#actual-band-scale) reported only propext, Classical.choice and Quot.sound across the declarations. [tags.py](tags.py) tests all 32,768 six-vertex graphs at each of two small thresholds with corresponding part counts. There were 795 and 245 marked no graphs. It also checks 6,000 finite core density endpoints. The general graph, probability, support and circuit arguments are hand proofs.
