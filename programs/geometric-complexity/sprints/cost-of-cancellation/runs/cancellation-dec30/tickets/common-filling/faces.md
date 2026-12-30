# What the two price maps return

Use [the one boundary](common.md) throughout. The transport ends at all optimizing readings and all optimizing triangle sets. This includes the full ordinary matching and correlation faces, as well as the port deletions if those are the two observations supplied. No scalar value computation is assumed to return these witnesses.

## Keep the same cells

For each vertex $v$ and edge $uv$ of the measurement graph, use the singleton and pair coordinates of $z$ on the specified sides. Put

```math
X_v=z_v,\qquad X_{uv}=(z_u+z_v-z_{uv})/2,\qquad
z_{uv}=X_u+X_v-2X_{uv}.
```

These are inverse linear changes, and $`X_{uv}=X_uX_v`$ only needs to hold on assignments. On a mixture keep the separate product coordinate. A signed direction $`(\alpha,\beta)`$ on singles and products can be doubled by taking singleton coefficients $`2\alpha_v+\sum_{e\ni v}\beta_e`$ and pair coefficients $`-\beta_e`$ on $z$. This score gives identical results on each normalized cover reading and its filling. For raw moved-letter counts multiply that score and threshold by four relative to normalized readings.

In row $i$ use $p=a-1$ positions in increasing neighbor order. Suppress $i$ in the directed bits $`a_t`$ and prefixes $`s_0,\ldots,s_p`$. Use these two nonnegative penalties.

```math
\begin{aligned}
P_C(i)&=\sum_{t=0}^p s_t +\sum_{t=2}^p(a_t-a_{t-1})^2,\\[0pt]
P_M(i)&=s_0+1-s_p+\sum_{t=1}^p(s_t-s_{t-1}-a_t)^2.
\end{aligned}
```

On matching rows also add $`(a_{ij}-a_{ji})^2`$ once per pair of matching rows. All these squares expand to affine forms on the displayed coordinates by reducing a bit square to its singleton. Every product needed has distance at most two in the interleaved row or is reciprocal. Zero sets of the summed penalties are faces, since each value on an assignment is a nonnegative integer and we exhibit zeros. Every filling on the corresponding face is obtained by applying the inverse of [the sheet map](common.md#full-affine-inverse) to its reading.

* **Correlation.** Take $`P_C`$ in every row. Its zeros have prefixes zero and a common directed bit $`y_i`$ in row $i$. All $`2^a`$ words occur. Every intra-row product is zero or $`y_i`$, and the reciprocal products are exactly $`y_i y_j`$. Selecting a directed singleton per row and all reciprocal products gives $`C_a`$. These coordinates recover every entry by copying or setting to zero, then using the linear XOR map and the affine triangle formula. This is the full filling face, including fractional points.
* **Matching.** Take $`P_M`$ in every row. At zero, increments are the directed bits and telescope to one in each row. Reciprocity gives a perfect matching and conversely. Each directed singleton is an edge indicator. Each prefix sums the indicators for the initial set of options in its row. A product in a row is the sum over the intersection of the two option sets, by one-hotness. The reciprocal product equals the common edge indicator. Thus here too the inverse reaches every triangle coordinate by an affine rule. Every edge indicator occurs, so the full filling face is isomorphic to the perfect matching polytope.
* **Adverse objective.** At order four take $`-s_{1,1}s_{1,2}`$ using the product coordinate. It is $`-e_{12}`$ on the matching face. Exactly $`\{13,24\}`$ and $`\{14,23\}`$ win, with value zero. The third matching scores $-1$. Discarding that auxiliary product without transferring its score ties all three. On the *same* order-four cells the correlation penalty has sixteen winning assignments. These are different price tests, not a single common extremizer.

At arbitrary order these identifications commute with applying the two rules to complementary row sets. A matching row not paired to another matching row chooses one bit row as an exit. An exit can be chosen repeatedly. The only additional products not already determined by a linear expansion of the basic indicators are between distinct bit rows and between a bit and an exit to that bit. Deleting the first type and retaining two or three designated products of the second type is exactly zero extension of the corresponding prices in the **same** filling model. All assignments in a winning fiber survive. Deleting one product can destroy the affine inverse on mixtures. Vary the bit and its exit flag independently, changing the exit to an alternate bit row when the flag is zero, and keep all other bits zero and other exit choices fixed. The two equal diagonal mixtures of that square (opposite corners versus the other opposite corners) agree after deletion but differ in the omitted product. The singletons still separate the four assignments.

## The price of passing to a face

Take a secondary direction $v$ on the full zero-one product list. On a prescribed face simply restrict this direction. To use one score on the entire dictionary, subtract $`(1+\lVert v\rVert_1)P`$, where $P$ is the complete primary penalty with its constant. Its unit gap strictly beats the entire secondary range on assignments. On the zeros it changes no score. A fixed multiplier fails for unbounded prices. Starting at all zeros on the correlation face, changing one initial prefix to one adds one penalty unit, so pricing this prefix at the multiplier ties a false winner. The variable multiplier is an extra price operation. In particular it cannot be silently called a fixed affine map in a lower bound.

Use shared cumulative prefix sums in the forward expansion and reverse accumulation in the transpose. Within-row products are zero, a singleton, or a prefix since the sets are nested prefixes or singletons. All maps and transposes therefore use $`O(a^2)`$ copies and additions, with constant-depth local XOR conversions and at most linear row depth. The norm and positive repricing in [the disk argument](common.md#full-affine-inverse) use $`O(a^2)`$ further binary maxima and additions. Bounded incidence in the graph, a polynomial number of terms and the bounded coefficients in the primary penalty give $`O(q+\log a)`$ bits per intermediate on $q$-bit signed integer scores (allow the stated doubling). These are transport costs only.

## Coverage and multiplicity

[The earlier endpoint maps](https://github.com/amcnamara/research-complexity/blob/8e1ef549228e75845525898c0b52a5d73d57f770/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/faces.md) already give the row arguments, including the negative prefix test and its two winners. [Aboulker et al., v2, Observation 5](https://arxiv.org/pdf/1806.00541v2#page=3) is the earlier minor comparison for correlation. Here the extra requirement is recovery of *all the triangle values*, on one fixed boundary. The historical [host verdict](https://github.com/amcnamara/research-complexity/blob/bd8ae21306fee3b65393bfeaf35a3c0badacad3c/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md) covers the joint readings. The present work is an author derivation, with no fresh independent review.

A whole fiber of covers maps to one filling. In fact the cap choice on the reviewed product host illustrates the difference. Fix the common meridian as $(12)(34)$ and choose two active measured caps, with the parity cap active as well. Using the reviewed cap formulas choose the same active images on all three, then conjugate only the second active cap by that meridian. Its 5-cycle changes since it cannot commute with a double transposition. The peripheral conditions are unchanged. Simultaneous conjugation preserves equality of the two based active cap tuples, so these two actions are inequivalent. Both are transitive and give identical marks. This uses the common product frame, the simply connected exchange and the representation correspondence under the replacement, all described in the host review and its inputs. A unique filling per reading does not make the comparison invertible on cover classes. The [separate class theorem](https://github.com/amcnamara/research-complexity/blob/d4db31edbfa303d83a1a78e3e0998a5a488641fb/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-unique/review.md) concerns another construction. Using it here would require changing the host or proving a new correspondence.

Run the [finite checks](checks.py) from the checkout root.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/common-filling
python3 -B "$d/checks.py"
```

The script uses the reviewed graph input. At orders four, six and eight it tests all endpoint configurations, recovering $2,12,90$ matching winners and $16,64,256$ correlation words respectively. It tests product recovery and positive weights using one complementary triangle pair per sheet. A separate order-four abstract surface model has $4900$ coarse triangles and $300$ three-sheet edges. It checks both connectivity statements, all seam types and the coface bound. It does not build the PL embedding, the balanced subdivision or the covers.
