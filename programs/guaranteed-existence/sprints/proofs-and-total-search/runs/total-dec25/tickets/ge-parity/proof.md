# What an endpoint must see beyond its own residual

**Result for the parity obligation.** On the zero-diagonal normal witness family with $t\ge2$ sites, a binary parity certificate needs no matrix rows beyond the residual at each proposed answer. In the model below, a directed endpoint certificate needs at least $`t-1`$ distinct block rows on some **nonzero** transcript. This holds even with arbitrarily many auxiliary vertices and unlimited computation. The bound is attained at two sites. It concerns a restricted way of observing endpoint status.

## Frozen model

All vectors and input operations are over $`\mathbb F_2`$. The input consists of arbitrary $`b_i\in\mathbb F_2^2`$ and arbitrary two-by-three blocks $`B_{ij}`$ for $i\ne j$, with $`B_{ii}=0`$. This takes $`N=2t+6t(t-1)`$ bits. For a tag $`z\in(\mathbb F_2^3)^t`$ define its residual and validity by

```math
r(z)=b+Bz,\qquad V_z=[\forall i,\ (z_i\ne0)\ \Longleftrightarrow\ (r_i(z)=0)].
```

Use a finite directed graph on fixed labels, with in- and out-degree at most one, and one distinguished proper source on **every** input. For each other label $v$ fix a tag $`z(v)`$ independent of the input. The decoder returns that tag, with no further access, at every proper sink and every additional proper source, whether reachable or not. All returned tags must be valid on the same input. Repetitions, arbitrary label data fixed in advance, isolated vertices and cycles are allowed.

Only the signed imbalance $`s_v=\deg^-(v)-\deg^+(v)`$ is restricted. It can read the full $`2t`$-bit residual at its tag and adaptively inspect up to $q$ distinct block rows of $B$, each containing $`6(t-1)`$ bits. No other observations, input-dependent advice, extension values or randomness are supplied. There is no restriction on how edges are selected subject to those imbalances. In particular this bound also applies to a more restrictive implementation if its **actual** imbalance, including any pointer consistency checks, obeys this budget. With $L$ labels a vertex index costs $`\lceil\log_2 L\rceil`$ bits and a tag costs $`3t`$ bits. Computing one residual from the raw input can use $`O(t^2)`$ bit operations. The observation budget charges rows **after** this special access. It does not measure raw bit queries.

## Parity and the first use of direction

With $`\delta(u)=\prod_k(1+u_k)`$ the binary zero indicator, the parity certificate is

```math
\sum_z V_z=\sum_z\prod_{i=1}^t\big(\delta(z_i)+\delta(r_i(z))\big)=1
\quad\text{in }\mathbb F_2.
```

Indeed a term choosing the residual factors on $J$ sets all other normal blocks to zero. For $J\ne\varnothing$ its degree in the remaining $`3|J|`$ bits is at most $`2|J|`$. Each monomial misses a bit and sums to zero. The empty choice contributes one. The formula also works over any field of characteristic two, with the same Boolean inputs.

This is the normal parity argument in [NC-TAIL and NC-PPA](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/branches/normal-channel-search.md). As a list of tagged indicators it has $`8^t`$ unit terms, $`O(t8^t)`$ bits and enumeration time in that format, with degree at most $`2t`$ per tag in residual bits or after affine substitution of the raw bits. No extensions are needed. The factored rule for a given tag takes linear time once the residual is supplied. For an undirected comparison, pair the distinguished vertex and all valid tags in any fixed order, leaving invalid tags isolated. Exactly the valid tags are the other leaves. This uses $`1+8^t`$ labels and no paid rows for leaf status. Producing the pairing globally can cost $`O(t^2 8^t)`$ bit operations by direct enumeration. No local neighbor bound is assumed on either side.

Direction first matters when assigning opposite signs to the two ends of every line. Summing over edges forces the **integer** identity

```math
\sum_{v\ne *}s_v=\#\{\text{sinks}\}-\#\{\text{additional sources}\}=1.
```

Each sink contributes $+1$, each extra source contributes $-1$, and both must be supported on valid tags. Reducing modulo two erases this distinction. With unrestricted edges the identity plus the support and observation conditions also suffice for signed statuses in $`\{-1,0,1\}`$ by matching all sources, including the distinguished one, to sinks. This characterization does not construct a succinct neighbor oracle.

## A signed test for all transcripts

Order two-bit words as $00,01,10,11$. Use the integer rows

```math
h_0=(-3,1,1,1),\qquad h_a=(1,-1,0,0)\quad(a\ne0).
```

Both have sum zero and equal one at every locally permitted residual. Set

```math
H_z=\prod_i h_{z_i}(r_i(z)),\qquad D=1-\sum_z H_z.
```

Sum over all $`2^N`$ inputs with unit weight. For fixed $B$, varying $b$ makes $r(z)$ uniform. Thus each $`H_z`$ sums to zero and $D$ sums to $`2^N`$.

Take any nonzero leaf of an imbalance tree tagged $w$. Refine to the exact residual $r(w)$ and exact observed rows, including their values. At fixed residual the free variable is $B$, since $`b=r(w)+Bw`$. A consistent adaptive transcript fixes just the rows it read. Every completion is in the leaf and has $`V_w=1`$, so $`H_w=1`$ there.

For $z\ne w$ choose $j$ with $`z_j\ne w_j`$. If the leaf misses at least two rows, it misses some $i\ne j$. Fix everything in $B$ except block $`B_{ij}`$. In

```math
r_i(z)=r_i(w)+\sum_{k\ne i} B_{ik}(z_k+w_k)
```

the free block multiplies a nonzero vector, so each two-bit value occurs 16 times among its 64 settings. All other factors of $`H_z`$ stay fixed. The sum over that block vanishes. The free block may depend on the competing tag and the leaf. Linearity therefore gives **zero total of $D$ on this entire leaf**. This reasoning also covers any further refinements still missing two rows.

If every nonzero leaf missed two rows, multiplying the signed identity by $D$ and summing would give $`0=2^N`$ over the integers. The same contradiction holds in every field of characteristic other than two. Arbitrary scalar coefficients, signed multiplicities and cancellations cannot fix it. Explicitly, expansion into exact transcripts gives at most $`(L-1)2^{2t+6q(t-1)}`$ signed unit occurrences, by padding shorter transcripts to the same number of distinct rows for $q\le t$. Collection cannot increase the total absolute mass or maximum magnitude beyond that count. Below the threshold the obstruction holds for every finite support size.

## Boundary checks

For $t=1$ the residual is $b$ and one may choose the zero tag at nonzero residual, or a fixed nonzero tag at zero residual. For $t=2$ one row suffices. Inspect row two and fix the first nonzero $n$ in the kernel of $`B_{21}`$ in numeric order. This exists by the block dimensions. Mark a tag as a sink precisely when

```math
z_1\in\{0,n\},\qquad z_2\in\{0,001\},\qquad V_z=1.
```

The second residual is $`b_2`$ for both choices of $`z_1`$, so it determines $`z_2`$ uniquely within its pair. The first residual now determines $`z_1`$ uniquely. One edge from the distinguished source to this tag suffices. To exercise extra sources use three copies of each tag with signs $`+1,-1,+1`$ when marked and zero otherwise. Join the distinguished source to the first marked copy and the second marked copy to the third. Every legal output decodes to the same valid tag. The proof of cancellation can fail here because two competing tags differing only at the unread site see the same residual there.

For general $t$, reading all $t$ rows recovers $b$ from the tag and its residual. One can define a single sink by the first valid tag in a fixed order, at exponential enumeration cost. This leaves at most one row of uncertainty. No conclusion follows for unrestricted reductions, other encodings, query complexity on the raw input, unary Nullstellensatz simulation on CNFs or ordinary PPAD.
