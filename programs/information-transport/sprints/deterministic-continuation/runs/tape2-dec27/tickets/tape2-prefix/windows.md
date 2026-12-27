# Repeated crossings at the full seed length

**PREFIX · stronger candidate for [update](../../../../../../OBLIGATIONS.md).** Use the [model, two continuations and quantities](result.md#scope) at `2314ea47bf190742ada296cf53fb3d2025854276`. I keep the two-level source with its low-to-high coefficient convention. Write $`H=tq=\Theta(S\ell)=\Theta(S\log S)`$ for its seed length. The following statements concern **one machine** on this fixed law and all sufficiently large lengths in the stated range $`256n\ell\le S\le n^2`$. The exceptional probability is $`2^{-\Omega(S)}`$ under the original fair seeds, before testing any prefix event.

1. Fix any $`A\gt0`$. If the prefix through the penultimate advance uses $`P\le AN`$ work moves, there are $`\Omega_{M,A}(N/H)`$ disjoint intervals of length $`\Theta_{M,A}(H)`$ inside the prefix span. Each has $`\Omega_{M,A}(H)`$ unequal adjacent differences at the cut, hence at least half as many sites still different. For **each** indicated continuation, each of those intervals contains $`\Omega_{M,A}(H)`$ distinct sites edited later and every internal edge is crossed $`\Omega_{M,A}(H)`$ times later. Thus a full linear copy still requires $`\Omega_{M,A}(NS\log S)`$ additional moves. Both final bits work without a signal. With a marker-only support bit use the flipped bit alone.
2. With no prefix restriction, let $`T_b`$ be the number of moves after the cut through the verdict on continuation $b$. For each indicated $b$,

```math
N\le O_M\left(\frac Pk+
 \left(1+\frac PN\right)
 \min\left\{E_b(V),\frac1H\sum_{e\text{ internal to }V}
               \min\{H,c_b(e)\}\right\}\right).
\qquad (6)
```

In particular, for $`P\le c_M Nk`$ with sufficiently small $`c_M\gt0`$, $`(N+P)T_b=\Omega_M(N^2 H)`$. The previous [bound (2)](result.md#scope) can be stronger for larger $P$ in that range. The two bounds hold together by a union bound. As before, a machine can pay order $Nk$ in the prefix without violating either inequality. The conclusion for unrestricted total time stays at $`\Omega_M(Nk)`$.

## Why alignment matters

The [source](../../../../../one-tape-time/runs/tape-dec27/reports/2026-12-27-104544-chunks.md) is at `1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58`. The [constant coefficient argument](../../../../../one-tape-time/runs/tape-dec27/tickets/tape-scale-width/polarity.md#the-equality-constraints-of-the-source) at `c7825181d94bad0b3149360a8c7a291029c1aaa1` uses low bits first with high zero padding. I use this convention at both levels, with the outer field coordinates passed directly to the inner coefficient blocks. No reordering by the machine is permitted.

Partition the table into $`R=N/H`$ aligned windows of $q$ consecutive chunks. Ignore the final input position for the prefix. In one whole window, the high word $u$ varies in its bottom $j$ bits while the rest is fixed. Eventually $`f\ge j`$. At fixed $x$ these bits add a vector supported on the bottom $j$ coordinates of the **outer constant coefficient**, hence change exactly that part of the outer value by the same vector. At fixed $y$ this adds an arbitrary **inner constant**. Thus for every $`(x,y)`$ the $q$ labels run bijectively over the inner field. Each window is a permutation of all $H$ seed coordinates. Each prefix subset of one window is injective into the seed. Pairwise overlap alone would have supplied only order $S$ distinct coordinates per group. The [earlier result](result.md) continues to apply if the two constant blocks are not aligned and only its original overlap and repetition properties hold.

The danger in exploiting this extra density is that a work tile may receive small parts of **many** windows. I first bound how much input can be processed on a small region of the tape, then count the windows that the remaining groups can touch. Both tests are about the **old head at each advance**, regardless of where the bit is eventually stored.

## Small regions process few advances

There is a constant $L$ depending only on the machine such that outside seed mass $`2^{-\Omega(S)}`$, if $`P\le N^2`$, then simultaneously for every union $F$ of $r$ integer intervals in $V$, the number $`a(F)`$ of prefix advances on $F$ satisfies

```math
a(F)\le L\left(|F|+ r W+ Z+h+t+\frac{P}{k}\right),
\quad W=\lfloor h/(32g)\rfloor=\Theta_M(S).
\qquad (7)
```

Here and below $`Z=\lceil\log |Y|\rceil`$ is the whole catalogue price. To prove (7), take the fine tiling at width $W$ with at most $`C\le P/W`$ crossings. Select every tile intersecting $F$. Their total length is at most $`|F|+2rW`$. Use just the flipped continuation, available in both models. Apply the [prefix group proof](result.md#one-prefix-and-separate-products) to intact chunks **on these selected tiles only**, grouping every $K$ such chunks in tile then time order. A split chunk can contribute at most $t$ advances on the selected tiles, so for $G$ full groups

```math
a(F)\le t(1+C+K(G+1)).
```

Leave every other tile and every remainder portion fixed. Use raw clipped cut strings for the selected final portions, at most $`g(|F|+2rW)`$ bits. No membership list of $F$ is needed. Each group lists exactly its own visits, tile portions, flags and snapshots. Substitution restores the cut and the flipped bit has constant zero signal even on mixtures. The same prefix code and projection count, now allowing occurrences with **any** selected tiles, give

```math
Gh\le O_M\big(Z+n(C+1)+|F|+rW\big).
```

A record occurrence already determines the consumed coordinates. Allowing all selections enlarges its donor set, on which the separate substitution still works. No union bound over subsets is implicit. Since $`t/W=O_M(1/k)`$, (7) follows.

## Counting windows at a larger width

Assume now $`P\le c_M Nk`$. Let $`D=\lceil D_0(1+P/N)\rceil`$ for a sufficiently large machine constant $`D_0`$. Set

```math
h_* = H/64,\qquad U=\lfloor h_* /(32g)\rfloor .
```

The first is integral eventually. Take **any** coarse width $`1\le w\le U`$ and any translate. Assign all prefix transitions, including stalls, to their current window by the held input cursor. Within a window the old head locations form an interval. Its length is at most one plus the moves during that window. Count a window as touching every coarse tile containing one of these positions. In the spatial order of tiles these are consecutive, and the sum of the lengths of all touched tiles, with window multiplicity, is at most

```math
P+R(1+2w).
```

Exclude tiles touched by more than $D$ windows and the at most three special tiles at the two extremes of $V$ and the head at the cut. Intersect the excluded union with $V$. Its length is at most $`(P+R(1+2w))/D+3w`$, and it consists of at most $`2R+4`$ intervals. Indeed the overlap count changes only at starts and just past ends of the $R$ tile ranges. By (7) it supports at most $`N/4`$ advances, first choosing $`D_0`$ large, then $`c_M`$ small and then $n$ large. To see the uniform slack, $`Rw\le N`$, $`RW=O_M(N/\ell)=o(N)`$, $`P/k\le c_M N`$ and $`Z+h+t+w=o(N)`$. All these choices work simultaneously across the coarse tilings.

For each remaining tile $I$ let $`s(I)`$ count the windows whose first touched tile in **spatial** order is at or to the left of $I$. Count tied starts separately. Batch the remaining tiles by $`\lfloor s(I)/D\rfloor`$. There are at most $`R/D+1`$ batches. Each meets fewer than $`2D`$ windows. At most $D$ meet its leftmost tile, and any other window meeting the batch begins later and by the rightmost tile, so fewer than $D$ more begin. Skipped tiles, skipped batch numbers and repeated visits do not change this argument.

## Count individual advances

In each batch use the minimum price $`p(I)`$ of [equation (3)](result.md#how-much-must-each-part-of-the-tape-explain) with this width, choosing one allowed final bit per tile as there. For each bit separately in this batch sort **individual advances** by tile and then input order. Form full groups of $`2Dh_*`$ advances each, with one possible remainder. All remainders together discard at most

```math
2(R/D+1)\,2Dh_* = (N+DH)/16.
```

Since $`D=O_M(k)`$ here, $`DH=o(N)`$. For large $n$ the $G$ full groups therefore account for at least $`N/2`$ positions and $`Gh_*\ge N/(4D)`$. In a full group each seed coordinate occurs at most once per window, so at least $`h_*`$ distinct seed bits are fixed by the consumed pattern. This is where grouping individual advances works despite arbitrarily split chunks.

Mark a shared tile on the last advance of its earlier group, including a possible remainder in this rule. Every tile belongs to just one batch and one selected bit, so there are still at most $G$ marks. Include all visits, even those with no advance, in the corresponding tile portions. The [record proof](result.md#one-prefix-and-separate-products) works unchanged with $`h_*`$ in place of $h$. In detail, encode a width, shift, the actual group visits and their flags, including the mark snapshots, and the last-portion codes. One may also include $D$ and a batch number in $`O_M(n)`$ bits per group. Independent matching requires agreement only on the group's own record. The particular selection of eligible tiles, chosen bits and batch boundaries does not have to be recovered on the mixture. The group record still fixes its consumed positions. Each allowed bit has its own product bounded by the full catalogue. The Kraft bound gives an additional exceptional mass at most $`2^{-\lfloor h_*/8\rfloor}`$, using all these records at once. As $`2gw\le h_*/16`$ and $`n=o(h_*)`$, for every coarse tiling on the remaining seeds

```math
\frac{N}{D}\le 4Gh_*
 \le O_M\left(Z+n(C+1)+\sum_{I\text{ eligible}}p(I)\right),
\qquad (8)
```

where $C$ now counts **all** prefix crossings of the coarse grid. Ineligible tiles remain unchanged. Equations (7) and (8) use two separate families of records. Each frequency bound uses the original seed denominator, without conditioning the second on the first passing.

## Consequences

Average (8) over translates at width $U$. Since $`U=\Theta_M(H)`$ and $`D=O_M(k)`$,

```math
\frac{DnP}{UN}=O_M(nk^2/H)=o(1),\qquad D(Z+n)=o(N).
```

The average price sum is bounded by $`E_b(V)`$ for every allowed bit. It is also at most $`(2/U)\sum_{e\text{ internal to }V}\min\{U,c_b(e)\}`$ by the two outside edges of each eligible tile and the raw string option. This proves (6) when the prefix is cheap enough for (7) to exclude the high multiplicities. Otherwise $`P/k\gt c_M N`$ suffices.

For $`P\le AN`$, $D$ is bounded by a constant. At each of any fixed number of geometric widths beginning with the largest power of two at most $U$, choose a translate with $`C\le P/w`$. Equation (8) requires $`\Omega_{M,A}(N)`$ total price at each width, since the crossing overhead is still $o(N)$ for every fixed width ratio. The constant in the price lower bound is independent of the number of scales, though the required starting length may grow. Apply the [component argument](result.md#from-descriptions-to-physical-work) with these eligible tiles. Only their disjointness at one width, their prices and $`|V|\le (A+1)N`$ are used. It gives the common intervals of order $H$ claimed above.

**Limit of the credit.** In the documented convention there are exactly $`2^H`$ different source words, since a single aligned window recovers the seed. Any coordinate restriction has at most $H$ bits of min-entropy. Thus one cannot increase the tile width beyond order $H$ by increasing the distinct-coordinate guarantee alone while paying two raw snapshots of width $w$ per group in this estimate. This is a limit on the displayed accounting. It is no upper bound on the machine's possible work. In particular it leaves open a charge on a prefix already spending order $Nk$ moves. The ratio between a full copy and one extra sweep is decisive here only because a full-domain exact decider must also be sound on the independently substituted words.

## Threshold check with the same formulas

The first conclusion above, with $`H=\Theta(S\ell)`$, extends to any integer threshold sequence with $`S\ge256n\ell`$ and $`S\log(n+S)=o(N)`$. This corollary is for $`P\le AN`$ only. Here is the parameter check needed outside the original range.

* Keep the definitions of $`k,a,q,f,j,t`$ exactly. We still have $`f\ge j`$ eventually since $`n/\ell^2`$ diverges. Also $`f\ge\ell/2`$ and $`f\le\ell+j+1`$. Thus $`n/(fa)\le2/k`$ and $`f/(jq)\le2/k`$ eventually. Both $`t=\Theta(nk^2)`$ and $`H=\Theta(nk^3\ell)=\Theta(S\ell)=o(N)`$ persist. In particular $`f+2j=\log H\lt n`$, so the high word still has more than $j$ bits, the aligned windows exist and the kernel proof of the repeated final bit applies.
* For $`S\gt n^2`$, both Horner evaluations together cost at most $`14(nf+fj)`$. This is $o(S)$ uniformly. If $`S\le n^3`$ both field widths are $`O(\ell)`$, and otherwise the cost is $`O(n^2)`$. Decoding now uses $`O(t+q+f+j)`$ gates. The subset ORs still cost $`O(k\sqrt n)`$ since $`q\lt 2k\ell`$, and $`24nk^3`$ still covers the leading masks and combinations with the earlier $`O(t)`$ slack. The lower-order terms and the $`n+3`$ gate flip fit for both constant conventions.
* The log catalogue price $Z$ is $o(N)$. Every header occurrence needs only $`O_M(n)`$ bits since all relevant indices are at most polynomial in $N$, while both projection guarantees dominate $n$. In (7) the regional error terms remain $o(N)$ for $`r=O(R)`$ and $`P\le AN`$. The window bound $D$ is constant up to a machine and cap dependent factor. Thus $`DH=o(N)`$, $`D Z=o(N)`$ and $`DnP/(UN)=o(1)`$. These are the uses that would need fresh bounds if $D$ grew with the length. The scale argument is unchanged.

In particular $`S=\lfloor N^\mu\rfloor`$ for fixed rational $`0\lt\mu\lt1`$ gives $`\Omega_{M,A}(N^{1+\mu}\log n)`$ subsequent moves after a linear prefix. Here the logarithmic gain is in the address width $n$. The expression $`H=\Theta(S\log S)`$ from the original range would be wrong at these exponents. Even under the prefix hypothesis the added power of $N$ is just $`\mu`$, below the [required comparison](../../../../../../STATE.md) for any fixed degree greater than one.

## Checks

* Run `python3 -B formal.py` for the pinned Lean checks. [Windows.lean](Windows.lean) proves `PrefixWindows.batch` for arbitrary integer endpoints using start ranks with multiplicities, and `PrefixWindows.coverage` for a group projected through any per-window injection. The latter injects positions into pairs of a window and a coordinate. Both axiom reports list `propext`, `Classical.choice` and `Quot.sound`. [The scale checks](checks.md#formal-coverage) apply to the last step. These results leave the conversion of machine runs to the priced records and both asymptotic bounds as hand arguments.
* Run `python3 -B windows.py` in this directory. For the two-level example every one of 64 aligned windows was a permutation. Each of 189 unaligned starts lost coordinates, reaching a minimum of 192 out of 256. In 202,500 interval and threshold cases there were 9,912 batches reaching $`2D-1`$ with $`D\gt 1`$, and 25,678 cases skipping ranks. The replay also checked 142,797 fine covers, including coarse intervals overhanging the scanned span. These are finite controls on the new counting rules.
