# A superpolylogarithmic gap within a full profile

**No.** In the [exact signed model](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile), put
```math
 m=2^a,\qquad w=a^2,\qquad
 k=\lfloor a/2-\sqrt{a\log_2 a}\rfloor,\qquad
 F=\lfloor a^{1/20000}\rfloor .
```
There are sequences $A,B$ with identical full profiles and paid gate costs $`\Theta(m)`$ for both, such that a fixed exact reader for $A$ uses $`O(m)`$ moves while **every** fixed exact reader for $B$ eventually uses more than $mF$ moves in the worst case. This includes arbitrary permutations and common preparation separately on both sides. All bounds count work moves through halt, requiring a decision on every finite input. The exponent leaves substantial slack.

The [earlier upper bound](https://github.com/amcnamara/research-complexity/blob/fdfcca6e4b3243a5dc3a085b3365d7266c27a737/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-profile/kernel.md) remains applicable. Its movement cost comes from placing many copies near possible replay locations and transporting a long position over a short replay. A lower bound for that placement would leave other readers free to avoid replay. We instead use the information recoverable in [individual work intervals](local.md) for **any** reader. The [XOR example](composition.md) shows a limitation of counting whole words available from one interval. Here two kinds of column tests need to refer to the same row. We recover **physical positions** and compare them even between two different preparations.

## Model and idea

There are $m$ rows named by $a$ digits. The $`c=a+1+w`$ base columns are their digits, zero and the data, distinct up to complementation. In logical order the signed one-hot row and column selectors have lengths $2m$ and $2c$, followed by $m$ payload bits, then exact reversed copies of the two selectors in reverse field order. With hits $`(x,\alpha)`$ and $`(z,\beta)`$, the payload parity must be the entry at $`(x,z)`$ plus both signs modulo two. Reject all other words, including wrong lengths. A physical permutation may mix all $`N=5m+4c`$ slots. Use a pausable one-way input with a permanent end marker, fixed deterministic control and a single local read-write work head moving at unit cost with no clock, position test or jump. One initial state, tape and origin serve all inputs at each size for each decision.

All logs below are binary. Only a fraction of order $`1/(\log a)^2`$ of the names are active. Think of their indices in one source layout as **positions** $j$. These indices are distinct from both logical row names $x$ and physical input slots of a prospective target. A common bit array $P$ supplies many digits of the name of $j$, one digit for each of $t$ different permutations of this array. After the column is selected, the source reader needs just one permutation or a separate record kept in position order.

Exactly half the active positions will be red. A column giving a digit masked by a parity changes on red. On blue positions another group of columns gives a code for $j$. For any target layout, either many blue slots already reveal many array bits in one window each, or sampling a small fraction of windows reveals enough paired tests to identify the blue slots. In the latter case two different red sets have the same short sample. A slot that stays blue while its position $j$ changes forces many equalities in $P$. Both cases give compression of a random $P$.

## Permutations compatible with the source scan

Use
```math
 h=\lceil2\log\log a\rceil,\quad n=2^{a-h},\quad
 l=\lfloor(\log a)/32\rfloor,\quad
 D=16^l,\quad t=D^2,\quad d=\lceil32\log a\rceil,\quad
 b=a-h-t-d .
```
Take $a$ sufficiently large throughout. Index the $n$ positions by strings $`j=(y,u)`$ with $b$ and $`t+d`$ bits respectively. Let $`M=2^r`$ with $`r=\lceil 8\log a\rceil`$ or one more, making $`a-h-r`$ even. View the first $r$ bits of $y$ as a cyclic block number modulo $M$, and the remaining bits of $j$ as two equal halves, a site on a square torus of $`q=n/M`$ sites.

There are $t$ permutations $`f_i`$ of these $n$ positions whose actions on the blocks are **distinct cyclic shifts**. On the sites each acts by a list of $l$ elementary permutations, computable with polynomial work in $a$. For any two sets of respective densities $`\alpha,\beta`$ in the position space, the fraction of the $nt$ directed edges $`j\mapsto f_i(j)`$ going from the first to the second satisfies
```math
 e(\alpha,\beta)\le\alpha\beta+F^{-40}\sqrt{\alpha\beta}. \qquad (1)
```
The notation suppresses dependence on the sets.

For the sites take the eight permutations given by the two shears $`(x,y)\mapsto(x+2y,y),(x,y+2x)`$, the same shears with one added to the modified coordinate, and all four inverses, modulo the side length. The second eigenvalue of their adjacency sum is at most $`5\sqrt2`$ by [Hoory, Linial and Wigderson, Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69). Add eight copies of the identity and normalize. The operator is positive semidefinite by the norm bound eight on the original sum. Its $l$-th power averages $D$ words and has mean-zero norm at most $`((1+5\sqrt2/8)/2)^l\le F^{-40}`$ eventually, as $`-\log((1+5\sqrt2/8)/2)/32\gt40/20000`$.

For each of the $D$ words take $D$ independent uniform cyclic shifts of the blocks. The probability of any repetition is at most $`t^2/(2M)=o(1)`$. For each word and nonconstant block character, the average of its values on those shifts has magnitude at most $`D^{-1/4}`$ simultaneously with probability tending to one. Indeed the real and imaginary parts are centered in $`[-1,1]`$. Each has exponential moment at parameter $z$ at most $`\cosh z\le\exp(z^2/2)`$ by convexity. Union bound $`4DM\exp(-\sqrt D/4)`$. Fix good shifts. On each nonconstant block frequency the site operator is an average of isometries times coefficients of modulus at most $`D^{-1/4}\le F^{-40}`$. On the constant frequency use the power above. Apply Cauchy–Schwarz to centered indicators to get (1).

Here is the only expansion consequence used below. If at least $`\lfloor n/F^{26}\rfloor`$ distinct positions each supply at least $`t/F^9`$ distinct indices $i$, their images together contain at least $`n/(2F^9)`$ positions. Indeed with source density $`\alpha\ge1/(2F^{26})`$ and image density $`\beta`$, (1) gives
```math
 F^{-9}\le\beta+F^{-40}/\sqrt\alpha\le\beta+\sqrt2 F^{-27}. \qquad (2)
```

## Names and masks

Draw $n$ independent fair bits $P$. Give position $j$ the preliminary vector
```math
 v_i(j)=P(f_i(j)),\qquad 1\le i\le t .
```
For fixed $y$, the vectors across the $`2^{t+d}`$ choices of $u$ are independent uniform strings. Distinct indices use distinct destination blocks, and within an index the map is injective. Thus for every $y$ and every vector the count has mean $`2^d`$ and, simultaneously with probability tending to one, differs from it by at most $`2^d/a^6`$. The multiplicative binomial bound gives failure at most $`2^{1+b+t}\exp(-2^d/(3a^{12}))=o(1)`$. No independence between different $y$ is needed.

Within each $y$ reassign surplus positions to deficits, getting corrected vectors $`V(j)`$ with exactly $`2^d`$ occurrences each. Fix a deterministic choice. The exceptions where $`V\ne v`$ number at most a fraction $`a^{-6}`$ **within each** $y$ and hence within each block. Call the other positions clean.

Choose any red set $R$ with exactly half the positions red in every bucket $`(y,V)`$. The rest are blue. Name the active positions by
```math
 x(j)=(0^h,y,V(j),r_j)
```
where $`r_j`$ is a $d$-bit rank with first bit the red indicator, and remaining bits the rank in increasing $u$ within the bucket and color, starting at zero. These names biject to all addresses with prefix $`0^h`$. Other addresses are inactive. There are at least
```math
 {2^d\choose 2^{d-1}}^{n/2^d}
 \ge 2^{n-(n/2^d)\log(2^d+1)}
```
choices of $R$. For every good $P$ fix a collection of at least $`2^{n/3}`$ such masks of pairwise Hamming distance at least $`n/8`$. Greedy packing suffices since a ball of radius $`n/8`$ has at most $`2^{nH_2(1/8)}`$ strings and $`H_2(1/8)\lt2/3`$, with $`H_2`$ binary entropy. All choices have the same number of red positions. We select $P$ and one mask by counting below.

## Columns and the full comparison

Write $`X_i`$ for the digit column giving bit $i$ in the $V$ field, including on inactive names. On active names use the following data columns in both tables, with the indicated change. Addition of bits is modulo two.

| Test type | Data column at index $i$ in $A$ | In $B$ |
|---|---|---|
| Activity | $`X_i+1`$ | Same |
| Coordinate $`1\le j'\le b`$ | $`X_i+y_{j'}`$ | Same |
| Parity | $`X_i+\sum_{j'=1}^b y_{j'}`$ | Add the first bit of $`r_j`$ |

For each $i$ call the digit $`X_i`$ itself the reference test. A **type** below can also denote the reference test. On inactive names set the activity column equal to $`X_i`$.

Use $`\lfloor w/2\rfloor`$ further data columns for a binary linear code of the $`a-h`$ bits of $j$ on blue positions. They are all zero on red. Require that on any $`8a`$ coordinates of this code, each fiber has at most $`2^p`$ possibilities for $j$, where $`p=\lceil5\log a\rceil`$. Independent uniform linear forms suffice. Union over $p$ independent kernel vectors and coordinate sets bounds failure by
```math
 2^{ap}{w\choose 8a}2^{-8ap}
 \le 2^{-7ap}(\mathrm e a/8)^{8a}=o(1).
```
Fix the code independently of $P,R$. The first group uses $`t(b+2)=o(w)`$ columns. Set all remaining data columns zero on active names. On inactive names set **each** data column except the activity columns to a different singleton indicator, using consecutive inactive names. These choices cost polynomial description length in $a$.

All data are distinct up to complementation, including comparisons to digits and zero. On the inactive part the singletons are distinct and every digit and its complement have many ones. The activity tests agree there with their respective digits and differ from them on the active part. The digit and zero comparisons hold already on the full address cube.

The named pattern counts through $k$ agree. On inactive and blue names the tables agree pointwise. On red names fix $V$ and rank and vary $y$ over its **whole cube**. Every selected coordinate other than parity tests is constant or depends on just one $y$ digit. This includes the code columns, which are zero on red. If there is a selected parity test, at most $`k-1\lt b`$ digits are used otherwise. Flip one unused digit to toggle all selected parity tests and preserve every other selected coordinate. This bijection proves equality for every pattern. It also works with complemented columns and after adding flipped copies of rows.

For the other full observations apply the [fixed observations argument](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#exact-comparison) as in the [pinned model](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile). The address-dependent pivot toggle aligns the payload tables, the coherent logical cuts and the residual graph without that label. Invalid mirrors never accept. Free payload or a whole free signed address with its copy balances the labelled counts. Rows agree at zero and differ on digits, and column distinctness up to complementation gives both agreements and disagreements for each distinct pair, as needed for the recovery bits. The comparison is logical and does not constrain physical order.

## Gates and a linear exact source

**Both circuits.** Use the logical selectors, with the usual linear checks for exactly one hit in each, reversals, sign and payload parity. Compute digits in linear cost by propagating presence at the nodes of a complete binary tree and OR-ing right children at each level. A critical simplification is that the code message has at most $n$ possible indices. Wire each blue logical row indicator directly to its group $j$, with zeros in the other groups. Thus the $n$ group indicators are one-hot or all zero. Another complete tree gives the bits of $j$, or zero for no selected blue row. The code is linear, so this suffices for all code columns on active names. Arbitrary wiring is free. All remaining selections use polynomially many gates in $a$ given the digits, signs and message, including the inactive convention. Connectivity to the essential payload bits gives the matching lower bound for bounded fan-in.

**Layout of the source.** Put columns first in named order, then active rows in position order $j$, then inactive rows in increasing address order, then payload. In each selector put signs consecutively with each signed name immediately followed by its mirror copy. This is one permutation for the entire source. Validate the columns with polynomial work in $a$. The selected reference or masked test, if any, determines the **one** index $i$ needed on active rows. The active code columns, ranks, other digits, zero and padding can all use a scan in position order with no shift.

Use $M$ equal work blocks in cyclic order, with two successive copies to permit wraparound. Each has the following common information on tracks with fixed spacing.

* The $q$ bits of $P$ for that block in torus order, and a strip with a marked site for each of the $q$ positions.
* In unshifted order, a record of $d$ rank bits per position, including its color.
* For each incoming index $i$, a list of exceptions in its source block, recording the local position and the corrected bit. The incoming block number is determined by subtracting the shift. There are at most $`tq/a^6`$ entries per work block, even if all lists are present. Each entry costs $`O(a)`$ bits.
* Headers, boundaries, scratch and the polynomial-size directories for all permutations, the code, columns and counts.

The resulting length per block is $`O(q\log a)`$. At a strip site one can read the four slots of a position without leaving the site. Sequential traversal over intervening records and boundary information uses at most the block length times a constant before charging mobile registers. No long register has to move with the head on this traversal.

Select the starting block by the shift of $i$, or start at zero for unshifted access. Walk forward one block per source block, reading the active rows until the first one. Carry a register for the column name, sign, block number and other polynomial-range indices, of $`O(\log a)`$ bits. Shift this register one cell by a sweep and return on scratch tracks. At block headers charge polynomial work in $a$ for routing. The initial travel and the whole active scan cost
```math
 O\big(n(\log a)^2+\mathrm{poly}(a)\big)=O(m).
```

At a hit check first copy and mate. Recover the local position by counting strip sites from its header to the marked site and recover the source block number. The original position $j$ gives $y$. For a requested $`X_i`$ use the incoming exception list or the $P$ bit at the transformed torus site, in this very block. For ranks and code queries use the unshifted block, which gives color, rank and the code directory. The code input on blue is $j$ itself. The parity test in $A$ uses $y$ without a color correction. No requested column requires both the rank record and a shifted array access.

For precision, tape motion at the hit needs a constant number of block sweeps with $`O(a)`$ mobile bits. Count sites and copy the offset at the strip, compare exception entries to that offset in one scan with a moving register, compute the torus site at the header by polynomial work and count down to it on the $P$ track. A comparison of two $`O(a)`$-bit fields even by repeated sweeps costs $`O(a^2)`$ per list entry beyond ordinary register transport. In the unshifted case count down to one rank record and do the code arithmetic at the header. With polynomial header operations separate, even $`O(a^3q\log a)`$ moves for all these scans are $`o(m)`$ by $`M\ge a^8`$. Directory and register widths are supplied in the preparation. A single finite control can use these fields at every size.

After a valid row hit, $j$, sign and within-pair position determine the exact number of remaining selector slots, which must all be zero. If the active scan has no hit, use the inactive convention by a stationary countdown in logical address order. The only possible one there must also be at a first copy with its mate adjacent. Evaluate the selected inactive bit at the local header. Reject if there is no row pair. Check the payload parity against the selected bit and signs, and the marker immediately after the prescribed slots. All countdowns over the remaining rows or payload keep the low end fixed. With a marked highest one, the total number of trailing zeros while decrementing from $z$ to zero is $`\sum_{i\ge1}\lfloor z/2^i\rfloor\le z`$. Hence all such moves with returns cost $`O(m)`$. A premature marker, bad pair or unexpected bit can reject immediately, as can any extra symbol in place of the marker. The cost includes the decision through halt on arbitrarily long malformed inputs.

For a fixed control even one accepted length-$`N`$ input requires $`\Omega(m)`$ moves. It must reach the marker to exclude extensions. Among successive fresh bit arrivals without a work move the state and current work symbol cannot repeat, since the intervening input could then be inserted again, preserving acceptance. This gives a constant bound on such a stretch.

## What an arbitrary fast target would disclose

Call a mask fast for its given $P$ if $B$ has an exact reader with at most $a$ states, at most $a$ work symbols, arbitrary common preparation and layout, and worst-case movement at most $`T=mF`$. This growing bound includes every fixed control eventually. Use only the positives with payload zero, each signed row and each base column, with column sign forced by acceptance. For each signed row let $z$ denote the earlier of its two physical slots. The same $z$ serves every test of that signed row, even if a column was selected first.

Use [the first-hit window lemma](local.md#simultaneous-consequence) with crossing budget and width
```math
 s=\lfloor\sqrt a\rfloor,\qquad L=\lceil T/a^{1/8}\rceil .
```
A uniformly shifted partition loses any fixed test with probability at most $`T/(L(s+1))\le a^{-3/8}`$. Take $`\lceil16\log a\rceil`$ independent shifts and keep all windows meeting the radius-$`T`$ region. Call a slot complete if **every test** there is reported among these windows and **every reference test** there is reported in the first partition alone. The expected number of incomplete slots is at most $`2mc\,a^{-16}+2mt\,a^{-3/8}=o(n/F)`$, using $`t\le a^{1/4}`$ and, for the first term, loss at most one half per shift. Fix partitions with at most $`n/F`$ incomplete slots. Every report identifies $z$, the base column and the column sign, which equals the entry plus the row sign. These features are decoded without knowing the row or payload permutation. Each window holds a set of reports, with no false positives even when it omits many rows.

Pad to a common number $`K=O(a^{1/8}\log a)`$ of window descriptions in fixed-length fields. The information per window, including the control and named column slots, is
```math
 O(L\log a)+2^{O(\sqrt a\log a)}=O(mF\log a/a^{1/8})
```
bits by (1) of the lemma. A sample selecting each field independently with probability $`\gamma`$ can be specified, whenever its size is at most $`2\gamma K`$, with
```math
 O(\gamma m F(\log a)^2+\mathrm{poly}(a)) \qquad (3)
```
bits including indices and framing. We use $`\gamma=F^{-3}`$ or $`F^{-12}`$. Pad $K$ to at least $`a^{1/8}`$ and give the first partition its own fixed range of indices. The probability of exceeding this cap is at most $`\exp(-\gamma K/3)`$ by the binomial tail bound. In particular this is smaller than any inverse polynomial in $a$. No movement algorithm for decoding a sample is required.

At a complete blue slot one window reports at least $8a$ code coordinates by pigeonhole, since $`\lfloor w/2\rfloor/K\gt 8a`$. Fix one such window. Given it, $z$, one row sign and $p$ additional bits, the decoder recovers the position $j$. Remove the sign and take the first $8a$ reported code coordinates in index order. The bits select $j$ in the fiber. We call this the identity window of the slot. Selection of a particular window within a sample costs $`O(\log a)`$ bits per slot. For every complete slot also assign each tested column to one reporting window, arbitrarily but once for that layout, using the first partition for references.

**A small additional record.** For each reference index $i$ and each of the two possible column signs run the length-$N$ dummy word having only the indicated column pair set. Give the first-partition window index of the work site on first arrival at each input slot $z$, or an absent symbol if there is no such arrival. There is no need for a list of length $N$. Use a first shift for which the total number of dummy boundary crossings over all $2t$ such words is at most $`8tT/L`$, increasing the incomplete-slot allowance from its expectation to $`n/F`$ as above. This is possible simultaneously by Markov's inequality, since the crossing expectation is at most $`2tT/L`$ and the other failure probability is $`o(1)`$. Store the constant runs of indices with their physical endpoints, also marking early halts. The number of changes is bounded by the total crossings plus $2t$, so this record has polynomial length in $a$. It supplies **both possible routes** and no verdicts. By the dummy-prefix argument in [the lemma](local.md#order-along-the-input), for a true earlier signed row slot the actual sign of the reference report follows its indicated route to $z$.

## A counting bound for two kinds of reports

Use these integer parameters
```math
 H=\lfloor n/F^{26}\rfloor,\qquad J=\lceil t/F^9\rceil .
```
Here and below a slot list always consists of **distinct physical slots** in increasing order. A list of size $H$ costs
```math
 \left\lceil\log{N\choose H}\right\rceil
 =O(H\log a)
```
bits by its index among subsets, since $`N/H=O(F^{26}(\log a)^2)`$. Charging $a$ bits separately per slot would spoil the bound.

For a random $P$, with probability tending to one, neither of the following descriptions can exist. The directories, graph, code and $a$ are fixed before choosing $P$. Neither the masks nor the layouts will be free parameters of the decoder.

1. At $H$ slots a sample of at most $`2F^{-12}K`$ windows gives identities $j$ at distinct clean blue positions and at least $J$ probes per position of one type, possibly different types for different slots. Supply the slot list and $`O(\log a)`$ bits per slot for the identity window, sign, fiber index and type. From the recovered $j$ compute $y$, the activity bit and the unchanged parity on blue. Thus for **every** report of that type at the slot, subtracting its mask and row sign gives $`P(f_i(j))`$. Use the first $J$ indices. The reference type has zero mask.
2. At $H$ slots two samples, each of at most $`2F^{-12}K`$ windows from possibly different layouts, give the two clean blue identities $`j,j'`$ and signs at each common slot. The first positions are distinct and $`j\ne j'`$ at each slot. A polynomial-size record specifies two possible routes per reference as above, and a subset of the first partition by its index mask. At each slot take the first $J$ distinct indices $i$ for which **at least one** route at that slot belongs to the subset. Require at least $J$ and require that the actual signed reference answers for all these chosen indices agree between the two preparations. If the two signs are $`\sigma,\sigma'`$, this gives
```math
 P(f_i(j))+P(f_i(j'))=\sigma+\sigma' \pmod 2 . \qquad (4)
```

The second description carries only route changes and selected indices for the references. The common reports used below to **prove** the equalities could cost more than the saving and are omitted from this description.

By (2) the first description reveals at least $`n/(2F^9)`$ bits outright. In the second, (4) gives a graph of equations on bit locations with at least that many incident vertices by (2) applied to the first positions. There are no loops because the maps are permutations. Give one bit per connected component and propagate along a spanning tree, plus literal bits at isolated locations. This saves at least $`n/(4F^9)`$ bits. For either description the two small samples and the slot and hint data cost
```math
 O(m(\log a)^2/F^{11}+H\log a+\mathrm{poly}(a))=o(n/F^9).
```
In particular a distinguishing bit for the case and the remaining literal bits give a description of length at most $`n-n/(8F^9)`$ eventually. All fields can be padded to fixed bounds, with left-over bits read in index order. Counting even all shorter descriptions makes the probability negligible. This argument is uniform over readers, layouts and mask choices. It uses no enumeration of the possible permutations.

Fix one $P$ meeting the balance condition and avoiding both descriptions. Such a choice exists at every sufficiently large size by the three probability bounds.

## Concentration in one layout

Fix any fast mask and one witnessing preparation. Call a complete, clean blue slot concentrated if some window was assigned at least $J$ of its $t$ indices for **some one type**, including possibly the reference type. Fewer than $`n/F`$ slots are concentrated.

Otherwise choose one witness type and window for every such slot, retaining only one sign per position if necessary. This leaves at least $`n/(2F)`$ distinct positions. In a sample at rate $`F^{-12}`$, the chance to include both the witness and identity windows of a given slot is at least $`F^{-24}`$, even if the windows coincide. The expected number retained is at least $`n/(2F^{25})`$. Over-cap samples contribute at most $`2m\exp(-K F^{-12}/3)=o(H)`$ to that expectation. Thus a sample within the cap retains at least $H$ slots. These give the forbidden first description. This proof permits the witness type and window to depend arbitrarily on the slot.

## What the larger sample reveals

Take a sample at rate $`F^{-3}`$. For any nonconcentrated complete clean blue slot, with probability $`1-o(1/F)`$ it contains at least $J$ **paired** reports for every nonreference type. A pair uses the same index $i$ for that type and for the reference, at the same physical slot. For references count only reports from the first partition.

To prove the probability statement, fix a slot and a nonreference type. For each $i$ join the two windows assigned to the pair. The $t$ edges, with multiplicities and possible loops, meet any one window in fewer than $`2J`$ incidences, counting a loop twice. Greedily partition into at most $`4J`$ classes with disjoint endpoints within each class. An edge conflicts with fewer than $`4J`$ earlier edges. Classes with fewer than $`F^8`$ edges account for at most $`4JF^8=o(t)`$. In each other class the retention events are independent, of probability at least $`F^{-6}`$. The chance to retain less than half this fraction is at most $`\exp(-F^2/8)`$ by the binomial lower tail. Union over the polynomially many classes and types for this slot. The retained count per type is at least $`(t-o(t))F^{-6}/2\ge J`$ outside that failure event. The probability estimate concerns one slot and requires no independence between slots.

Choose a sample within the cap losing at most $`n/F`$ such slots, by expectation and the cap bound. At any of the resulting slots, subtract the two reported signs of a pair. The common row sign cancels and so does the reference digit. The activity test certifies an active address, the coordinate tests give **all** of $y$, and the parity test gives its parity plus the red indicator for $B$. Thus the slot certifies blue status. Also at least $J$ distinct references were reported in the selected first-partition windows. This conclusion needs neither identification of the row sign nor any assumed target order.

The sample **including** the selected window descriptions, their indices and the extra record of both possible routes has length
```math
 O(m(\log a)^2/F^2+\mathrm{poly}(a))=o(n)
```
by (3). Use one such string per fast mask. This is where the larger sample is counted.

## Comparing two preparations

Suppose all $`2^{n/3}`$ or more masks in the separated collection were fast. Two distinct masks $`R_1,R_2`$ have identical strings, so in particular the selected reports agree as sets of **physical** tests and the two possible reference routes agree. At least $`n/16`$ positions are blue under $`R_1`$ and red under $`R_2`$, since
```math
 |\{j:j\notin R_1,\ j\in R_2\}|
 =|R_1\mathbin{\triangle} R_2|/2\ge n/16 .
```
Take the earlier sign-zero slot in the **first** layout for each of these positions. Discard incomplete, exceptional, concentrated and sample-failure slots. This loses at most $`3n/F+n/a^6`$. At every retained slot the common reports certify a blue position also in the **second** layout. Indeed removing the printed column pair from a reported positive leaves exactly a matched row pair in that layout, with the given earlier slot. Every pair of tests there uses the same signed row. Activity, all $y$ digits and color are therefore the same. Its position $`j'`$ differs from $j$, which is red in the second mask. The second sign is unrestricted. Also discard slots incomplete or exceptional in the second layout, costing at most $`n/F+2n/a^6`$. At least $`n/32`$ slots remain eventually.

Here the possible routes replace an expensive transcript. At each remaining slot look at **all** reference indices for which at least one of the two routes is in the selected first-partition subset. There are at least $J$ from the actual reference reports. For **every** index satisfying this route condition the two actual column signs are equal. If different, one of those signs would follow a selected route. Its positive would be reported there by first-partition completeness. The same report in the other layout would contradict uniqueness of the column sign at that earlier signed row slot. This argument also allows one candidate route to be absent. Consequently the cheaply specified first $J$ indices satisfy (4). In particular we need no per-slot list of successful indices.

Independently sample the two preparations at rate $`F^{-12}`$ each. The expected number of remaining slots at which both identity windows are selected is at least $`n/(32F^{24})`$. As before the contribution from either sample exceeding its cap is $`o(H)`$. Fix two bounded samples with at least $H$ such slots. Their identities, the common route record, the first-partition index mask and the short hints give the forbidden second description. First positions are distinct by the sign-zero choice. This contradiction proves that some mask has no fast preparation.

## Quantifiers

For every sufficiently large size fix one good array and one such mask, and take the source and target for **that very mask**. The upper construction was uniform over these choices. Smaller admissible sizes can be handled by equal legal tables with a finite enlargement of the control. The lower proof excluded all preparations and permutations with at most $a$ states and work symbols, hence eventually excludes every fixed control at movement $mF$. Since $`F/(\log a)^C\to\infty`$ for every fixed $C$, the requested polylogarithmic transfer fails.

The obstruction uses many changed columns and a common assignment of physical slots across tests. It allows unrelated assignments between readers and between sizes. Neither a prescribed physical permutation nor a cost for constructing advice is part of the result. No conclusion about the original class question follows.
