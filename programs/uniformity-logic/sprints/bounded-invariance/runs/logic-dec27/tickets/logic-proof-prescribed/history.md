# Charging a binary choice and checking it on intact copies

This completes [the size reduction](price.md). Use $`a\ge1`$, $`r=2c+1`$, $m=ra$, $k=d+m$ and prescribed size $`N+\mathrm{val}(x)`$ there. We describe the extra selector tests before using the conclusion that every selector passes. They only restrict the set of passing selectors.

## A fixed machine and a fixed cycle of tags

Choose one nondeterministic one-sided tape machine for the following input format. It starts at zero on a run of $u$ unary strokes, then one delimiter and a blank suffix. It recovers the binary writing of $u$, drops the leading one and recognizes the remaining string using the given $`\mathrm{NE}`$ machine. Make acceptance stationary forever, including the outgoing instruction to stay. Complete missing transitions by persistent rejection. Prevent movement left of zero by the one-sided convention. There is a fixed effective $`c\ge3`$ such that on

```math
 2^a\le u\lt 2^{a+1},\qquad T=2^{ca}
```

the preparation and simulation to the original halt take fewer than $T-1$ steps. Indeed counting unary strokes by binary increments and clearing the input take polynomial time in $u+1$ even with complete scans. The original exponential clock on $a$ bits has a fixed exponent. A fixed number of tapes and a two-sided address convention can be simulated by tracks and sweeps over the used interval at polynomial cost. Choose $c$ large enough also at $a=1$. The occupied input fits and unit movement keeps every computation through step $T-1$ in the first $T$ positions if acceptance is reached and padded by then. The machine gets no advice about $x$ or $a$.

Use the following fixed cycle at the selectors in forward order.

```math
 X_0,\ldots,X_{c-1},\quad Y_0,\ldots,Y_{c-1},\quad Z .
```

Require the first selector to be $`X_0`$, the last $Z$ and the least later neighbor in the order, whenever present, to have the next tag cyclically. Use the [unary next test](price.md#checks-at-one-selector). Give each $`X_0`$ selector one further bit. All $m$ selectors passing entails exactly $a$ repetitions. Read their chosen bits $`b_0,\ldots,b_{a-1}`$ in increasing cycle order and put

```math
 v=\sum_{j=0}^{a-1}b_j2^j,\qquad
 y=\text{the width-}a\text{ binary writing of }v .
```

## What the charge buys

At each $`X_0`$ selector with chosen bit one require **every forward** $A$ at its own marker having bit zero there and no neighbors among non-$`X_0`$ selectors to have a $P$ neighbor at that marker. This uses the unary current bit and a unary neighbor test against the union of all the other tags. No test counting earlier bits occurs in the sentence.

At occurrence $j$ of this tag, starting at zero, exactly $`2^j`$ different prefixes qualify in the required population. They vary freely on the earlier $`X_0`$ bits. Other bits up to this level and the current bit are zero. A later one cannot be used to disqualify a word since **every** later selector tests zero on words below it. Equal-bit checks on $A$ to $P$ prevent reuse between distinct prefixes. Markers prevent reuse between levels. Thus $v$ further points are mandatory, and in a minimal construction this number suffices. In particular

```math
 N+v\le n(x),\quad\text{so}\quad v\le\mathrm{val}(x).
```

The construction has no way to force arbitrary *equality* with $x$ here. The direction of the inequality is exactly the one needed for a final interval.

## A grid in each replica

Use the **last forward level**. On $A,S,H,V$ it contains at least one representative of every $m$-bit word in each role. Regard its address as $(p,t,z)$ for position, time and replica, respectively. Read the $ca$ bits of position **first by tag subscript and then by cycle**, least significant first. Thus the lowest $a$ are all $`X_0`$ bits. Use the analogous order on $Y$ for time, and cycle order on the $a$ bits of $Z$ for the replica. This is a bijection to

```math
 \{0,\ldots,T-1\}^2\times\{0,\ldots,2^a-1\}.
```

No new variable for an address is used. The following tests are added at each selector $i$. One may impose the bit tests on all $S$ to $H,V$ edges. Only the last selector needs to demand edges at the top.

- On an edge $S$ to $H$, require the $i$-bits to agree except when $i$ is an $X$ coordinate with every less significant $X$ bit of the source equal to one. In that case require opposite bits. For $S$ to $V$, use $Y$ in place of $X$. For fixed $i$ of tag $`X_j`$ the less significant selectors have a smaller $X$ subscript, or that same subscript and are earlier relative to $i$. This is a unary formula by finite case division. Checking adjacency to all of them is unary at the source. All $Z$ bits agree on every such edge.
- At a selector with no later one, require at every top $S$ point a top $H$ neighbor if its position is not last and a top $V$ neighbor if its time is not last. Forbid those top edges out of the corresponding last coordinates. Test the horizontal and vertical tile relations on all such top pairs. Impose the unary boundary and row conditions on all top $S$ points. Being top here means at the marker of the current selector. Being first or last on an axis means adjacency to none or all selectors of its kind.
- At each $X$ selector test the delimiter bit on every initial-row $S$ point whose center symbol is a delimiter. Require its $i$-bit to equal the chosen bit if the selector is $`X_0`$, one if this is the first $`X_1`$ selector, and zero otherwise. The first occurrence of a tag is detected by absence of an earlier selector with that tag. The test can be applied to all levels since we will use no delimiter tags at lower levels.

The bit updates implement ordinary successor. Every trailing one flips, the first zero flips and no higher bit flips. Boundary conditions remove wraparound. Thus every required edge within the top stays in one replica and goes to the intended address. The delimiter position is forced to be $`u=2^a+v`$ as soon as the initial row is intact.

**Why some entire replica is intact.** The lower bound in [the population argument](price.md#population-before-trusting-any-selector) already pays for one point per address per top role. Mark a replica spoiled if any of $A,S,H,V$ there has two points at the same address in that role. It costs at least one extra point per spoiled replica, all distinct. Fewer than $`2^a`$ extra points are available, including charges and padding. There is an intact replica. Within it all four roles agree on the tile by the required $A$ edges and the bit equalities. It is immaterial whether a different replica is inconsistent. In particular the proof does not select a different replica for each address or each edge.

## Tile checks

Use the [outgoing choice construction](../logic-synth-minority/grid.md#a-finite-tile-alphabet-for-blank-acceptance) at `f38bdbf0abce50027f38075eff4eb6259878de41`, with a different initial row. Cell symbols give a letter and optionally a head with its state and an enabled outgoing instruction. A tile gives left, center and right cell symbols with a special boundary symbol at exactly the missing sides. Impose horizontal overlap on both shared symbols. At time zero place the initial head exactly at position zero. Require the first letter to be a stroke, the last blank, and the initial adjacent letters to follow

```math
 (\text{stroke},\text{stroke}),\space
 (\text{stroke},\text{delimiter}),\space
 (\text{delimiter},\text{blank}),\space
 (\text{blank},\text{blank}).
```

Thus exactly one delimiter occurs. The bit test forces its position as above. At every time forbid instructions leaving the segment. A vertical pair fixes the new center letter by the old head's write or, without that head there, by copying. An incoming head comes from a neighbor moving in or a center staying. Forbid two arrivals, require the prescribed new state on a single arrival and permit any enabled outgoing instruction for that state and new letter. Require no head when none arrives. At final time require any head to be accepting. All these are finite unary or pair constraints on tags.

In the intact replica the horizontal overlaps give one row of symbols at each time, including the branch choices. From the unique initial head, the vertical requirements give exactly one head with the legal next state and tape on every row. The last row therefore certifies acceptance of $y$. This gives the forward direction of (1) with the price inequality.

## Building a witness and checking all sizes claimed

Conversely let $`y\in L`$ of length $a$ have $`v=\mathrm{val}(y)\le\mathrm{val}(x)`$. Use the intended layout, exactly $m$ selectors, their first-through-current column sets and private markers. Give selectors the tags and bits above. In **each** family build all prefixes in its own order with remaining bits zero, exactly once per required role. Attach vertices to their level marker and to selectors of their one-bits. For each $B$ connect the same-level $A$ of its word and the $A$ of every shorter nonempty prefix. This includes the extra next-marker edge. Give each full and required nonzero copy its own $A$ edge. Build exactly the prescribed $v$ charge points at the indicated levels with the same bits and matching $A$ edges.

Below the top, use matching nondelimiter tags and no grid edges. At the top use the accepting tableau, padded by stationary acceptance, in every replica. Add only the indicated horizontal and vertical edges in their respective role pairs. No data pair receives incompatible prescriptions. Each selector passes. The graph now has $N+v$ points. Add exactly $`\mathrm{val}(x)-v`$ padding points of the reserved code with only the required attachments. Relabel bijectively onto the specified carrier. The true count is $d+m=k$, and $`n(x)\ge2k`$ by the choice of constants, so there are at least $k$ false starts as well. This proves (1) at **every** queried size. No claim about unqueried windows is needed.

## Controls on the reduction

- [Price.lean](Price.lean) formalizes the arithmetic budget, injectivity from preservation of bits, the exclusion of every failed gap given its neighboring demands, the intact replica lemma given aggregate excess and the binary charge bounds. The two orders use the same prefix induction as [Prefixes.lean](../logic-synth-minority/Prefixes.lean) at the revision above. In its `population` identity combine equal **ranks**, with only the forward family omitting three zeros. Linking the graph tests to the premises of the lemmas is by hand.
- [grids.py](grids.py) constructs and relabels simple graphs with $`d=9,c=3,a=1`$, both orders, $`T=8`$ and two replicas. The test machine just reads for a third stroke, keeping the letters unchanged. This exercises the delimiter and transition rules without implementing a universal simulation. At size 49,151 the two-stroke choice failed, as did an unpaid three-stroke choice and a three-stroke row encoded against the zero choice. At 49,152 with the charge all seven selectors passed, 16 sampled starts recovered the same layout and all eleven individual edge alterations broke qualification. A separate middle-level test detached all but eight or seven of the branch vertices at one marker. With eight distinct surviving prefixes only the middle selector failed. With seven the immediate predecessor in that order also failed, in both the forward and reverse tests. One extra padding point on the original intact example preserved qualification. Adding duplicate top addresses in one then both replicas showed why we use the surplus bound. Both of those last sizes are outside the reduction window. Counts use the common parsing proof and direct predicate tests on decoded edges. The script does not enumerate all starts or generate a syntactic sentence.
- [cycles.py](cycles.py) separately tested $`c=3,4`$ and $`1\le a\le4`$, with 60 choices, 149,152 individual axis increments and 168 possible gap positions. It checks charge prefixes by projection, also exhaustively filtering full prefixes through length 17, and compares two population sums with the size formula. These finite tests do not exclude arbitrary malformed layouts. That is the role of the proof in [the first part](price.md).
