# A single hyperbolic filling from an even period

**Geometry lemma.** Let an oriented knot in $`S^3`$ be given as a literal based plat with $`m\ge1`$ pairs and $t$ signed braid letters. For every positive even integer $P$ there is a deterministic construction of a knot diagram $D$ with slope $1/15$. Its filling is a closed hyperbolic integral homology sphere. The output uses no marks, colors or target group. Write $`b=\max(m,4)`$ and $L=t+b-m$. The diagram has $2b$ strands, $4(L+b)-1$ physical rows, at most $24Pb(L+b)$ printed crossings and true bridge number $b$. The displayed bridge sphere has distance

```math
d=\left\lceil\frac{2(L+b)}{b-2}\right\rceil.
```

Relative to a specified stabilization and insertion of empty slots, **every** output exponent agrees with its input modulo $P$. This includes both signs and every idle slot. The size bound is linear in the numerical period. The additional construction here is a way to certify bridge number at that cost. The auxiliary coloring used for the certificate is restored across the *whole* plat. It need not be fixed at individual boxes.

The action conclusion for the `surgery` obligation is conditional on a separate peripheral lemma. Congruence for an arbitrary even $P$ by itself gives no such conclusion.

## The diagram

Use adjacent pairs $`(1,2),(3,4),\ldots`$ at both ends. Number from the left and read from top to bottom. A positive letter at $i$ takes strand $i+1$ over strand $i$, using downward geometric meridians with $`R(x,y)=(y,y^{-1}xy)`$. A negative letter uses the inverse. Use a common exterior point in front of the projection and paths through the empty front half-space to regular ports. Use the given orientation, determined by the direction at one top port. In particular this agrees with the [based source](../based-plat/source.md) at `7f34ea533ebe5c2f61208dcb845e3ed73f8c4042`. It does not assume that the odd ports of an arbitrary input all point down.

**Stabilize at the right.** While the width is $`j\lt4`$, add two straight strands at the right with a new adjacent pair at each end, and append one positive letter at $2j$ below all old letters. Include the crossing before taking the new closure. The old last strand exits at $2j+1$, goes around the new bottom cap, up the outside at $2j+2$, back around the new top cap, then over itself to $2j$ and into the old bottom cap. The empty strip to the right lets one shorten this detour and remove a single curl. Thus it is an oriented knot isotopy, fixing the old top ports, with the new orientation forced. Just adding a capped pair would create a split component. The two-strand empty word becomes $(2,4,6)$ on eight strands. The empty word on more than one pair is outside the knot promise.

The same move is invertible on based meridian data. Just above the last crossing let the last old labels and new pair be $`(u,v,c,c^{-1})`$. Below it they are $`(u,c,c^{-1}vc,c^{-1})`$. Adjacent bottom products equal one exactly when $`c=v=u^{-1}`$. The extra top labels are therefore recovered from the old rightmost bottom label, and restriction gives the inverse. The isotopy carries the zero-linking longitude, even though a diagram curl changes the blackboard framing. The standard basing paths to old ports above the move stay in the front half-space.

**Make the rows.** Let $X$ contain all even indices $`2,4,\ldots,2b-2`$ and $Y$ all odd indices $`1,3,\ldots,2b-1`$. Slots in a row are disjoint. Print in increasing index order. For each of the $L$ letters allocate one pair of rows $XY$, placing just this letter in the slot of its index. All other slots have exponent zero. Call these $2L$ rows the prefix. Append the following initially empty rows.

1. In the center take the layer pattern $`(XY)^b(YX)^b`$, merging the two consecutive middle $Y$ layers into a single $Y$ row. This gives $4b-1$ rows.
2. For the suffix repeat the prefix row types in reverse order, leaving all their slots empty.

This is an alternating sequence of **row types** starting and ending in $X$. No assumption about alternation of overpasses is needed. Deleting empty slots recovers exactly the stabilized word in order.

**Replace the slots.** Put $q=2P+1$. For a prefix exponent $`e\in\{-1,0,1\}`$, let $a$ be its new exponent and $a'$ the exponent in its reflected suffix slot at the same index. Use

```math
a=4P+e,\qquad a'=(2e-4)P,\qquad a+a'=qe .
```

Use $-2P$ in every central slot except the merged row, which uses $-4P$. Thus $`a\equiv e\pmod P`$, and every suffix and central slot is zero modulo $P$. An idle prefix slot gets $4P$ and its reflected partner gets $-4P$. All magnitudes lie in $[4,6P]$ even for $P=2$. Expand each exponent into that many actual signed letters. Keep the adjacent caps at both ends.

At a fixed index the strand permutation depends only on parity. Since $P$ is even, the input and output of **each slot** have the same endpoint pairing as before replacement. Composing over the rows and attaching the same two cap matchings preserves the unique component and the directions at all row boundaries. This proves that $D$ is a knot. Internal crossings may have completely different labels.

## A bridge-number certificate without a prime search

In the dihedral group of the regular $q$-gon on $`\mathbb Z/q`$, write $`s_x(z)=2x-z`$. These are $q$ distinct reflections, all involutions and closed under conjugation. Their Hurwitz move is the Fox update

```math
(x,y)\longmapsto(y,2y-x)=(x,y)+(y-x)(1,1).
```

The difference is unchanged. Thus every integer power $h$ adds $h(y-x)$ to both entries, including negative $h$. Powers are periodic modulo $q$ with no primality hypothesis. In particular a suffix row undoes its reflected prefix row, since $a+a'=qe$ and disjoint slots commute. The center acts like **positive** single crossings in the unmerged layers since $`-2P\equiv1\pmod q`$. It remains to check what happens between a prefix and its inverse.

**Two reversals.** With one positive crossing in each slot, each of $`(XY)^b`$ and $`(YX)^b`$ reverses the order of the $2b$ strands and crosses each pair exactly once. Indeed a strand moves one position per layer in its initial direction until it reaches an end, waits one layer there, then moves the other way. An initial unmatched endpoint starts with this wait. After $2b$ layers position $i$ has gone to $2b+1-i$. There are $`b(2b-1)=\binom{2b}{2}`$ swaps, the minimum possible for this reversal.

For a list $`(g_1,\ldots,g_h)`$ of group elements write $`x^u=u^{-1}xu`$. In any such positive reversal the element originally in position $i$ arrives in position $h+1-i$ as

```math
g_i^{\,g_{i+1}\cdots g_h}.
```

To see this, remove the rightmost original strand. Its label $`g_h`$ is unchanged as it moves left over each other strand. At any time, labels to its left agree with the shortened computation and labels to its right are the shortened labels conjugated by $`g_h`$. Each move preserves this assertion by the formula for $R$ and simultaneous conjugation. Induct on the number of strands. In the reversed list the product of the entries to the right of the image of $`g_i`$ is $`S^{-1}(g_1\cdots g_{i-1})S`$ with $`S=g_i\cdots g_h`$, by telescoping. Applying the formula again gives $`g_i^{\,g_1\cdots g_h}`$ since $`g_i^{\,g_{i+1}\cdots g_h}=g_i^S`$. Thus the entire center acts on reflections by conjugation by the product of its incoming tuple. It would be incorrect to assert that the center fixes arbitrary tuples.

**Count.** Give the two members of each top cap the same reflection. Their total ordered product is one and stays one under $`R^{\pm1}`$. The center therefore fixes the tuple that reaches it and the suffix undoes the prefix. All $`q^b`$ choices close at the bottom. The plat presentation by downward meridians and adjacent cap relations, equivalently Wirtinger propagation in the braid with inverse labels on each cap, gives $`q^b`$ distinct based homomorphisms to this dihedral group sending meridians to reflections.

For *any* $j$-bridge sphere, one trivial tangle has $j$ meridian generators, and its inclusion surjects on the knot group. Indeed each trivial tangle exterior is a handlebody generated by its meridians reached on the punctured sphere, so van Kampen adds only relations to the first side. These meridians, up to inversion and conjugation, still map to reflections. There are at most $`q^j`$ such based maps. Hence $`j\ge b`$. A horizontal level in the plat gives $b$ bridges since an attached braid merely changes the boundary identification of the cap tangle. This proves actual minimality before any distance theorem is invoked.

## From this diagram to this filling

1. **Bridge distance.** [Johnson and Moriah, AGT 16 (2016), Theorem 1.2, Definition 2.2 and §3](https://msp.org/agt/2016/16-6/agt-v16-n6-p08-p.pdf) use a length parameter $n$ with $n-1$ physical rows. For even $n$ the caps are adjacent at both ends. Odd-numbered rows have $b-1$ boxes at the even indices and even-numbered rows have $b$ boxes at the odd indices. Here $n=4(L+b)$, all magnitudes exceed three and the true bridge number is $`b\ge4`$. This meets even the lower bound on *actual* bridge number in the published statement. Their formula $`\lceil n/(2(b-2))\rceil`$ gives the claimed distance, strictly greater than two. No uniqueness threshold is needed.
2. **Knot exterior.** This distance uses essential simple closed curves on the punctured sphere and the two sets bounding ordinary compressing disks in the tangle exteriors. It is $`d_T`$ of [Jang, Pacific J. Math. 267 (2014), §2, pp. 123–124](https://msp.org/pjm/2014/267-1/pjm-v267-n1-p04-s.pdf#page=4). There are $`2b\ge8`$ punctures. Jang's Corollary 1.5 applies to a minimal bridge sphere in $`S^3`$ with $`d_T>2`$ and asserts hyperbolicity of the **link itself** as well as its double branched cover. Use the former conclusion. The compact knot exterior $E$ is orientable with one torus boundary and complete finite-volume hyperbolic interior.
3. **Slope.** Print the primitive slope $(1,15)$ in the basis of positive meridian $`\mu`$ and oriented preferred longitude $`\lambda`$ of $D$. This always means $`\mu+15\lambda`$, never a coefficient relative to the diagram writhe. Meridional filling $(1,0)$ gives $`S^3`$ and is exceptional. The absolute determinant with $(1,15)$ is $15$. [Lackenby and Meyerhoff, Invent. Math. 191 (2013), Theorem 1.2](https://arxiv.org/pdf/0808.1176v1#page=1) bound the intersection number of two exceptional slopes on just such an exterior by eight. The prescribed filling is therefore hyperbolic.
4. **Homology.** The exterior has first homology $`\mathbb Z`$ generated by $`\mu`$, with $`\lambda`$ null-homologous. Filling quotients this group by the class of $`\mu+15\lambda`$, killing the generator. The result is closed, connected and orientable, so duality and universal coefficients give vanishing second homology and the other groups of $`S^3`$. The same geometry and homology argument works for every $1/s$ with $`|s|>8`$. The printer uses only $1/15$.

## Cost and the interface to the peripheral argument

Let $w$ be the exponent sum of the stabilized braid, without oriented crossing corrections. There are $L(2b-1)$ slots in the prefix. Each contributes $8P+(1-2P)e$ crossings together with its reflected partner. Counting the merged row twice at cost $2P$ per constituent slot, the center contributes $4Pb(2b-1)$. Therefore the literal crossing count is

```math
N=4P(2b-1)(2L+b)+(1-2P)w\le 6Pb\bigl(4(L+b)-1\bigr).
```

A list of signed indices with the two adjacent matchings encodes an actual diagram. Explicit row and slot boundaries, orientation, a based port and the slope cost polynomial size as well. A streaming implementation with indices in binary needs $`O((N+b)\log(2+b))`$ bits for the crossing and cap data. Row generation, expansion and bookkeeping take $`O((N+b)\log(2+P+b+L))`$ bit operations using counters. The input is literal, counting the caps and every crossing. There is no polynomial-in-$`\log P`$ claim. No search over diagrams, metrics, slopes or homomorphisms enters this construction.

For a list of targets assume a common even period for which replacing any signed slot by a congruent one matches actions at its ports and preserves the based peripheral pair, including the preferred longitude, with efficient equivariant inverse. Then compose this separate lemma with the stabilization above. The filling relation $`\mu\lambda^{15}=1`$ cuts out matching subsets in both directions. A based word at old regular ports uses the corresponding boundaries on the output. All original letters have their own slots, so none of their boundaries are swallowed by a compressed power. In particular top words at the old ports are copied literally. No part of the diagram depends on the word list. This implication needs the peripheral premise even when the color action alone has period $P$.

For literal unmarked size $`M\ge2`$ and fixed $`c>0`$, one efficiently supplied $`P=M^{O(1)}`$ covering every $`S_j`$ for $`j\le k=\max(5,\lceil c\log_2 M\rceil)`$ gives one polynomial-size diagram for the entire range. For example, a period bounded by a fixed polynomial in $`E_k=\mathrm{lcm}(1,\ldots,k)`$ suffices. Indeed $`E_{2u}/E_u`$ divides $`\binom{2u}{u}`$ since each new prime power in $(u,2u]$ contributes one factor of its prime to the binomial by the factorial valuation formula, and two powers of the same prime cannot both be in that interval. Iterating on powers of two gives $`\log E_k=O(k)`$. The cutoff is also $`\Omega(\log N)`$ in the number of printed crossings. This size implication neither identifies a valid peripheral period nor asserts that the diagram works for degrees chosen after construction.

## Attribution and scope

[Samperton, Commun. Math. Phys. 402 (2023), Propositions 8 and 10](https://arxiv.org/pdf/2201.00857v4#page=8) already inflates a plat by a fixed twist period for a ribbon invariant. The earlier repository construction `branches/high-distance-cover-transfer.md` at `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6`, HD-PLAT, uses an auxiliary prime coprime to the period, making each box separately invisible to Fox colorings. It studies a double branched cover. The proof above combines the exterior conclusion and the exceptional-slope bound suggested in `programs/geometric-complexity/SECOND-LOOK.md` at that same revision with a reflected sequence and a central full twist. This avoids multiplying the printed bound by a separately chosen coprime prime. It does not claim an alternating output, priority, independent verification or a result about a decision algorithm.
