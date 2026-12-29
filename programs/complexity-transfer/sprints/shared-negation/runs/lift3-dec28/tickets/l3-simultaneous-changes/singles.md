# A single changed digit can be in the recovery suffix

To locate where the two prices coincide just because the matching consumes all the available positions, extend [the single-change construction](../l3-essential-arcs/recovery.md) at `6912fecee8f21e58ad20b01ae53bf831c64a82ce`. The earlier construction puts all targets in the payload and leaves a recovery suffix. We allow targets throughout that suffix. In particular at $`r=\ell/2+O(1)`$ the single-change price is $`\ell+O(1)`$, whereas two simultaneous changes still cost $`\ell+L/2+O(1)`$ under the three lower premises.

## Fill the matching

Use the same four header gates, two special bins, grouping, width and positive span test as in [the joint construction](selector.md). Work with $r=O(\ell)$ and set

```math
   m=\lceil\log_2 D\rceil+1,\qquad h_1=\lceil\log_2(1+r)\rceil+4,
        \qquad K_1=\max\{2r,m+h_1\}.
```

Here $h_1$ is a recovery length, separate from the number of optional identities. Use any matching on the $K_1$ nonheader positions with each source before its target. Keep the special-bin rules unchanged so each constant at each supply has a real effect on both promised signs. On a data block we tolerate a single intervention by decoding a different set of words, with no final clamp test needed.

A payload $a$ of $m$ bits has honest word

```math
                b=a\, a_1\cdots a_{h_1}\, 0^{K_1-m-h_1}.
```

For each target $j\le m$ demand both signs in $`b_{j+1},\ldots,b_{j+h_1-1}`$. These are distinct cyclic payload positions for sufficiently large $P$. At most $`r2^{2-h_1}\le1/4`$ of all payloads fail by a union bound. There are enough for every bin. Within each data block use distinct good payloads in increasing order.

As before, at a change in position $j\le m$ display the honest prefix through $j-1$, the inverted bit, then $h_1$ copies of the intended bit $a_j$, the remaining payload $`a_{j+1}\cdots a_m`$, and the same trailing $`K_1-m-h_1`$ zeros. At a change in position $j\gt m$ display instead

```math
                     b_1\cdots b_{j-1}\ (1-b_j)\ b_j^{K_1-j}.
```

This includes a change at the very last position. For each rank use the honest description and all $r$ changed ones. In each description the intended bits equal the displayed bits except that an inverted bit is restored at its own position.

## Why a truncated run suffices

For ranks $u\le v$ in a block take any two descriptions. If the displayed prefix on the left dominates the right coordinatewise, the next intended bit on the left is at most that on the right. Domination of the complete displayed words implies $u=v$.

Before the first change, a first payload difference would stop domination with the intended inequality satisfied. At a first change in the payload reached with domination, the intended bits are therefore ordered.

* For changes at that same position on both sides, equal intended bits keep the same run and resume the ordered payload comparison. With unequal intended bits the very next copies are zero on the left and one on the right.
* If only the left changes and domination survives, it changed zero to one. Its next $h_1$ positions are zero. The honest right contains a one within the first $h_1-1$ such places. Any right change up to and including that one either displays one itself or displays one immediately afterward. Even a **suffix** change then has a next place, since the first change was at $j\le m$ and $`j+h_1\le K_1`$. The intended inequality holds while domination lasts. The case with the right changing alone uses its run of ones and a zero on the left.

If the first change is **after** the payload and domination has survived, the two ranks are already equal. At this first change the intended bits are equal. If both change, the rest is identical. If only the left changes, domination can survive only with its entire remaining word zero. This guarantees the intended inequality through the end, including at any later right change. For only the right changing, the surviving suffix on the right is all ones. No further difference is needed to separate ranks. This last distinction permits the shortened runs.

## One decoder without advice

Use [positive synthesis and the cumulative decoder](../l3-essential-arcs/recovery.md#a-positive-realization-with-just-one-bit-inverted-per-level) on each data block. For each description at rank $u$ with next intended bit one take the conjunction of $[q\ge u]$ and all previous outputs at displayed zeros. OR all those terms to form the corresponding producer. On any described prefix the current term supplies a desired one. The prefix implication rules out a false one. One substitution therefore either does nothing or switches to the indicated description from the changed digit on. At each rank take the analogous conjunction for every entire display belonging to that rank, using only NOT outputs at its zeros. The cumulative OR through $d$ gives $[q\le d]$ by the full-word implication. It always includes the correct description when $d\ge q$.

Gate each producer by the data-block flags and combine with the special-bin rule before a **single** physical NOT. Use private positive formulas per input so the specified intervention preserves all other uses. Decode exactly the same base padding as in [equation (9)](selector.md#spend-some-of-the-width-on-actual-changes). At the two special bins the changed optional identities satisfy the original width bound. Return $W$ alone. The non-span cost is $`O(P^2+D(r+1)K_1^2+r)`$, including the header and decoder. For $r=O(\ell)$ this is $O(P^2)$. For $`r\gt\lceil\ell\rceil`$ [the larger joint construction](selector.md#more-pairs-than-logarithmically-many) already gives the upper price. Thus throughout the same size range as the joint result the minimum for one change is

```math
               \max\{2r,\ell-L+\log_2(1+r)\}+O(1).              \qquad (14)
```

The lower direction uses [the individual inequality](../l3-essential-arcs/matching.md) with the original three premises and the endpoint count. The upper uses neither. No inference about composition of single trials was used.
