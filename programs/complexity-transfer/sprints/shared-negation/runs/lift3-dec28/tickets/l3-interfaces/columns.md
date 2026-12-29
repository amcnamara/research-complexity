# One mandatory vector, and how to avoid reporting it

Use the [fixed host, promises, costs and lower premises](restriction.md) and the [Lift2 boundary model](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-windows/boundary.md#what-happens-on-the-four-regular-host) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The first test here concerns a partition of **ports**, which can split a vertex between groups. The second construction works on the entire original host.

## The forced vector

Over the binary field the column at tuple $a$ of vertex $w$ is

```math
 A_{w,a}=c_w e_*+\sum_{e\ni w}e_{e,a_e},\qquad \tau=e_* ,
```

with the given singleton charge $c$. For group $i$ let $`V_i`$ span all its columns. The model fixes spaces and tests membership in the following enabled subspaces.

```math
 V_i\cap\left(\langle\tau\rangle+\sum_{j\ne i}V_j\right)
 \ \subseteq\ D_i\ \subseteq\ V_i,\qquad
 U_i=\langle A_{X_i}\rangle\cap D_i .
```

Here $`X_i`$ is the enabled set in group $i$. Write $`B=\sum_i\dim D_i`$ and $`R=\dim\sum_i D_i`$. If $`\min(R,B-R)=o(P)`$, one group $G$ contains all but $`o(P)`$ ports. Indeed [Lift2, (6)](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-windows/boundary.md#what-happens-on-the-four-regular-host) puts the smaller port count at any union cut at most $`16(21+5\alpha)\min(R,B-R)/\alpha`$, using host expansion $`\alpha`$. If no group exceeded half, accumulate to a quarter and apply this to the resulting cut. The conclusion below only needs the giant port count.

At most $`o(P)`$ vertices fail to belong wholly to $G$. After excluding these vertices, take the largest connected component $W$ of whole vertices. It misses $`o(P)`$ host vertices by summing expansion over components of size at most half, whose total original boundary is at most four times the excluded count. Fix any global baseline row. Pin every vertex outside $W$, **including any of its ports in** $G$, to the row singleton. Pin the inner endpoints of edges leaving $W$ to their row singletons too. These are precisely permissible pins for the [restriction](restriction.md#the-test) with giant vertex group $W$ and singleton face. With the enabled columns outside the port group $G$ fixed, put

```math
 r_*=\tau+\sum_{j\ne G}\sum_{i\in X_j} A_i .
```

This vector is in every admissible $`D_G`$ by the baseline row sum. In **every** representation of $`\tau`$ the total coefficient at every vertex is one. The sum over the two address coordinates at each edge equates the endpoint totals. Connectivity propagates the one required at the charged vertex. Consequently every enabled column outside $G$ is forced, even at split vertices, since its entire vertex is pinned to a singleton. Thus on the pinned domain

```math
 f=[\tau\in\langle A_X\rangle]=[r_*\in U_G].\qquad (3)
```

The left test accepts every positive by summing its row. It rejects every negative since the functional with value one on $`e_*`$ and the covering table entries on edge coordinates annihilates all enabled columns. A single monotone output for this membership would therefore be a sufficient observation, constant on each required answer. By [the chain bound (2)](restriction.md#scales-and-premises) that output alone costs $`2^{\Omega(P)}`$ gates under the three lower premises. No kernel enumeration or bound on $`\sum_i 2^{\dim D_i}`$ is used. For whole-vertex groups, changing the baseline on the $b$ edges out of the giant gives $`2^b`$ distinct such required directions by inspecting their cut coordinates. There is no addition of gate costs over directions.

Lift2 charged the joint total local table and residual thresholds through a global simulation using $`2^{\min(R,B-R)}`$ states. Its cited lower input gave an exponent of order $`v^{1/10}`$ for polynomial total table length and subpolynomial interaction parameter. Here one vector suffices at any sublinear interaction parameter on the specified split family, at the price of the stronger host premises. Neither calculation lower-bounds a circuit promised only one Hamming window.

## How much the whole space says

Take the **least** permitted $`D_G`$, or any allowed one zero on all coordinates of edges internal to $W$. The least one has this property since no other group meets these edges. Let $J$ be the span of the pinned enabled columns in $G$ outside $W$. Write $z$ for the baseline crossing string of $W$ and put

```math
 w_*=\left(\sum_{w\in W}c_w\right)e_*+\sum_{e\in\partial W}e_{e,z_e}.
```

Any local representation of a vector in $`U_G`$ has equal vertex totals throughout $W$ by cancellation on its internal edges. Its contribution there is zero for even totals and $`w_*`$ for odd totals, by the pinned inner endpoints. Odd totals with internal cancellation are possible precisely when $`f=1`$. Add every outside singleton to obtain the target in one direction and restrict a target representation in the other. Thus on **all** pinned words,

```math
 U_G=
 \begin{cases}
 J\cap D_G & f=0,\\[0pt]
 (J+\langle w_*\rangle)\cap D_G & f=1.
 \end{cases}
 \qquad (4)
```

The second space has dimension exactly one greater. Indeed $`r_*\in w_*+J`$ and $`r_*\notin J`$, since the latter would give a representation avoiding $W$ altogether. It follows that every monotone observation determined just by $`U_G`$ and sufficient for the decision incurs the exponential bound, even allowing the adaptive sublinear raw probes of the restriction. This covers an arbitrary coding of the space or any coarsening that is still sufficient.

## A cheap count replacing the membership bit

Keep these pins and the least boundary. Put $`d_0=\dim(J\cap D_G)`$ and $`r=|X_G|`$. In Lift2 notation the residual count is exactly

```math
 \delta_G=r-d_0-f.
```

All unary thresholds of $r$ and $`r-f`$ together form a monotone observation. It has only $`2P+2`$ possible pairs of values at most. Its thresholds are cheap even though computing $f$ directly by monotone gates is expensive. For each integer $i$ from zero through $`|G|`$, use

```math
 [r-f\ge i]=[r\ge i+1]\ \lor\ \bigl([r\ge i]\land N_i\bigr).
```

On weight $i$, $`N_i`$ computes $`1-f`$. Implement $f$ by ordinary binary elimination on the columns with disabled columns set to zero. For example maintain one stored vector per leading coordinate, reduce each new column in order by conditional additions and install the first missing pivot, then reduce the target. There are $`O(P)`$ coordinates and columns, each reduction or conditional write takes $`O(P)`$ binary Boolean gates per pivot, hence $`O(P^3)`$ gates including all signs. Supply both signs of every input on this slice by using $`[r-x_j\ge i]`$ for the complement of port $`x_j`$, counting the other ports. Propagate both signs by De Morgan, swapping wires at a NOT. The full count and all omitted-port threshold tables use $`O(P^3)`$ monotone gates by the prefix threshold recurrence. Paying separately for each slice gives $`O(P^4)`$ physical monotone gates including all $`N_i`$. This is the one-layer specialization of the weight method, compare [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). The two guards make all off-slice values harmless.

Select $r$ by binary search on its unary thresholds with $`\lceil\log_2(|G|+1)\rceil`$ NOTs. Pad the leaves to a power of two. At a level OR each active-node flag AND its upper-half threshold over the level. This single bit and its complement route every flag. The leaf flags select $`[r-f\ge r]`$ from the second table. Complement once to output $f$, or select $`[r\ge r-f+1]`$ after searching the second table instead, avoiding the last NOT. The latter choice has the displayed NOT count and $`O(P)`$ additional gates. Thus even a chain of linearly many code values suffices on this pinned domain. The residual thresholds retain variation **within** each answer. They are absent from the hypothesis on observations determined just by the space in (4).

## One redesign valid for every exterior

For the full original promise use one local monotone operation at each vertex independently. Replace the enabled tuple set by its binary affine hull, with empty set kept empty. As in the [checked map](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md#a-local-map-into-the-promise), compute the 30 nonzero-mask parity-value occurrence bits with seven OR gates each, then the 16 conjunctions of the 15 required occurrences with fourteen AND gates each. These identify the hull by affine separation. The cost is $`434v`$ gates, no NOTs. Every positive remains positive. Every covering local equation is affine since a two-entry table is affine in the address, so every negative remains negative with the very same tables.

Send only the hulls for the giant, and apply the same map outside. Feed the resulting word to the [checked width-four decision](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets). It uses constant-size groups of the ordered split construction with at most $`0.0009v`$ crossing incidences eventually. These are its **own** groups. The total cost including preprocessing is $`434v+O(P^6)\le P^8`$ eventually, with at most $`\lceil\log_2 P\rceil-16`$ NOTs. This uses no hardness premise.

The exact giant extension set is lost. Pin all vertices except one interior vertex to a baseline row. At the remaining vertex take a two-dimensional affine plane through its baseline tuple. The three other points have the same hull as all four. Only the latter set admits the baseline, which is forced by its neighbors. The extension sets differ even though all sent bits coincide. The three-point input is a gap input, as it must be for these two words to share a correct answer. The first failed inference is that every sufficient monotone observation should depend only on the extension set, or on the boundary space in (4). This implementation can vary at a remote interior vertex when the extension set is unchanged. It spends a linear number of monotone signals and retains a signed continuation.
