# Larger widths by translating twice per block

**PRODUCT · circuit · supplementary candidate.** [The later WINDOW result](../l3-shared-amplification/labels.md) at `29430da2b56417c05437786e7d5366bf33cabd8d` gives a linear cost in the label count when changing projections in the one-position scan. Its use of the two endpoint bases and the voted activation guard overlaps [the block proof](blocks.md). Here is the composition with the common producer at larger widths. The two-group decoder serves up to $s$ consecutive permissions. This changes the balancing parameter even when **all names** go through the projection change.

For every fixed $`O(n)`$-row matrix, prescribed width $`16\le g\le\log_2 n`$ and fixed lower weight, the [advantage, post hoc mark and one exact circuit](laws.md) all hold also at

```math
 B_{\rm common}\le n^{11/3}2^{g+O(u/\log_2 u)},\qquad
 b_{\rm private}\le n2^{g+O(\sqrt u)} .                               \qquad (22)
```

This argument additionally uses the [projection path](../l3-shared-amplification/change.md) and its linear price. The earlier bound (11) stands separately without either premise.

## The two substitutions

Use $s$ the largest power of $b$ at most $`n^{1/3}`$. Keep [the block parameters](blocks.md#parameters-and-random-choices) except use $`d=2f+6`$, $`q_0=g+d+2f+6`$ at every endpoint and path stage as in the later WINDOW version. The rank, list and label tails there apply because every block entrance has $`l=0`$ and the same mathematical fibers and slots as at a single position. Guard activation by voting for each name as before. Replace (5)–(6) at a refresh by two applications of the following path on the old prefix, one for each of the two groups selected by the rank flags.

For each ordered version pair, take the sender tables retaining the label, boundary, auxiliary bits and **one** encoded position of the selected group. This restriction is after completeness testing. Change systems at the common index $r$ according to [the intermediate equations](../l3-shared-amplification/change.md#intermediate-equations). Keep the first $`\max(0,r-\Lambda)`$ coordinate equations, replace the remaining at most $`\Lambda`$ boundary equations one at a time by fresh common boundary rows, then by those of the receiver. The mathematical pair does not change spaces in a step. To replace equation $a$ by $`b'`$ under fixed common rows $D$, take $U$ supported on the boundary with $`DU=0`$, $`aU=1`$. For new list $`E'`$, choice $c$ and bit $`\lambda`$, add the correction $`E'c+\lambda U`$ at the old names. Keep pairs with old auxiliary zero satisfying the new equation after installing $c$. For a new solution the choice $`\lambda=a(C_0Y+E'c+R)`$ makes it available in the old sum at an onto list. Under good old and new maps, surviving differences at fixed $`\lambda,c`$ have zero auxiliary difference and satisfy both equation systems. The [protected routing](../l3-shared-amplification/labels.md#protect-the-route-between-two-labels) therefore applies exactly as to the original rank step. It preserves the sender bit, a linear function of $Y$. Padding steps use all rows in common and zero correction vector $U$, with the same list adjustment.

Conditional on good common forms, the estimates of [the incoming paths](../l3-shared-amplification/change.md#why-most-incoming-paths-work) and [the basis votes](../l3-shared-amplification/labels.md) use $`N=O(n)`$, $`p\le n`$ and $`\Lambda=8s`$, and union over all prefixes and indices. They apply at the new $s$. The extra groups require no extra random path. The same events concern equations and keys, independently of the encoded position carried as payload. In detail, at most $`n^{-10}`$ failure per version and per path between good endpoints suffices. The latter choices are independent conditional on all endpoints. Allow fewer than $`\lceil s/2\rceil`$ bad versions and fewer than $`\lceil s/2\rceil`$ failed incoming paths at each good receiver among good senders. The total exception per trial is bounded by

```math
      5(n+1)2^{-s}+(p+1)(p n^{-10})^{\lceil s/2\rceil}
                              \le 2^{-s/2}
```

eventually. Require matching actual count and rank at both ends. For a complete receiving row at a good receiving map a reliable path returns only the coded position of that same pair because its final name, list, label and equations are the receiver's. At true indices it supplies the exact flags. Fewer than $s$ replies per good receiver can violate the guarantee. Thus both decoded groups have the required subrecord and exactness properties. The in-block update consumes them unchanged, and requires no path until the next block.

## Price

The long price (8) still applies. Each short change costs $`2^{g+O(\sqrt u)}ns`$ per ordered pair, including the rank-selected row, the boundary vector $U$, the shared dense correction for all names and their label moves. In particular selecting the absolute coordinates of $U$ uses only the $`O(s)`$ candidate nonzero ranks per coordinate and shared ORs of the two outside ranges. The rank-independent dense lists incur no additional rank enumeration. There are $`O(s)`$ changes per pair and two groups. This replaces the second summand of (9) by $`p^2 n s^2 2^{g+O(\sqrt u)}`$. Both group selectors, decoder and alignment fit those charges. Terminal coding and the common fixing are unchanged. Thus the total price even with the $`O(n)`$ private samples and the threshold is bounded by

```math
          2^{g+O(u/\log_2 u)}
                    \left(n^4/s+n^3s^2\right).                         \qquad (23)
```

The second term includes $`O(n/s)`$ refreshes per trial and $`O(n/s)`$ outer trials. The chosen $s$ gives (22). In particular the same private mark menu is available, and [the late extension](extension.md) also works with this $s$, the new first cost times $`A+2`$ and the old expression for the second cost.

At $`g/\ell\to c`$ the smaller direct exponent in [the full comparison](host.md) is now

```math
                  \min(7/2+3c/2,\ 11/3+c)+o(1).
```

The two leading prices coincide at $`c=1/3`$. Take either complete wiring in advance by the public scale. Through the prescribed two grids add two to the leading exponent. Full $`g=\lfloor\ell\rfloor`$ thus fits every fixed degree above $`14/3`$ directly and above $`20/3`$ via the grids, with $`\ell-L+O(1)`$ NOTs on both closures. At equality take $`g=\lfloor\ell-\ell/\sqrt L\rfloor`$. These statements keep (14) and its full transfer as valid weaker estimates. The infimum of degrees supplied here for the endpoint remains $`7/2`$ directly.

## A shortcut without a proof

I also tested translating just the $`O(s)`$ boundary names of (5) and a few list columns. This would matter if one could then answer **all** old names in $`O(ns)`$ operations per pair times just one label count and subpower factors. At $s$ of order $`\sqrt n`$ even the $`s^3`$ short translation would fit and the leading exponent in (22) would drop to $`7/2`$ before the width term.

The first missing implication is a cheap application of an unknown correction after obtaining the boundary right sides. A row at an early name $R$ in a sending version generally has nonzero auxiliary $z$ and can match the receiving equations only after adding $`Ez`$ and the boundary adjustment in (5). Those coefficients can depend on the **particular label at** $R$. Having a table for each unit does not select one solution of each unit with jointly consistent data under addition. Even the one-bit sum at (6) can have both possible values if the label is ignored, as [the finite control](reads.py) illustrates. Charging each receiving label its own full chain again gives (9). The all-name translation just proved avoids that factor by paying $`O(s)`$ full changes instead. This is a failure of the cheaper inference. It excludes no faster implementation in general.
