# A common degree test for different star forests

**SYNTH · extension of (10)–(17).** The [labelled degree condition (11)](degrees.md#claim-and-price) suffices for arbitrary lists of individual star forests at the stated higher densities. For **matchings** it suffices at **every central start**. There is also an obstruction to inferring (11) for the supplied lists from their weak mean guarantee, on [one fixed degree profile](#one-degree-profile-can-defeat-every-candidate).

## Precise scope

Keep native HALF-CLIQUE, the eventual ordinary polynomial size premise and the [two-rail model](demand.md#guarantee). Assume separately one polynomial list at every sufficiently large order $V$ with upper soundness at the single weight $`w+g`$, $`g=\lceil\sqrt{\log_2N}\rceil`$, and one price set $`E_j`$ of $`m_j\ge N^\beta`$ edges per entry. Each set is a star forest. Assume (11), so for each labelled degree vector occurring on the low true layer there is one entry with a proof of price at most $`N^{-\gamma}`$ on **every** low true graph of that vector. The proof can vary. All exponents are fixed. Either of these further regimes suffices.

1. The start satisfies (10). There is no restriction on component sizes.
2. The start is anywhere in $`[N/3,2N/3]`$, and for some fixed $`\xi\gt0`$ every component of every $`E_j`$ has at most $`m_jN^{-\xi}`$ edges. This includes all matching lists.

In either case the conclusion and charges are [the positive bands and exact circuit (9)](stars.md#pay-the-positive-conversion) with one adjustment to (12). In regime 2 only, take $`\sigma=0`$, $`\Delta=1/16`$ as a size parameter unrelated to the start, and further decrease $`\eta`$ to $`\min(\eta,\xi/4)`$. Recall $`V=\lceil r^{4/\eta}\rceil`$, where $`r=\binom v2`$ is the old edge length. The list alone suffices for the implication.

If an entry has a component of at least $`m_j N^{-2\eta}`$ edges, keep one such component for that entry. Call this the single-star case, which occurs only in regime 1. For every other entry keep all components. We must handle **both kinds on one old layer**, without first asking which kind contains a winning proof.

## One layout with variable attachments

Fix an old weight $a$. Use [the core and row allocation (13)–(15)](degrees.md#data-roles-and-spare-vertices) with the following changes. Keep $`r+1`$ groups of $b$ slots, with $b$ from (13). Test the **OR** of each data group, with one live slot per group and all remaining slots low. All reserve positions are low on the reference graph. Thus exactly $a$ live positions are high on the old layer. Use one value-one record per slot as before, and allocate $`B_*=(r+1)b`$ distinguished singleton roles called anchors. There is room since $`B_*\log V=o(V\Delta)`$. Each slot uses exactly one link of its record to an anchor. All other anchor-to-record links are high. Which anchor it uses can be decided later. Given any such attachments the multipartite verifier has the same meaning. The count of core edges at old weight $a$ is unchanged by the attachments.

In regime 1 use exactly the spare groups, private rows, total cross budget and definitions of $`p,z,h,D_0,W`$ in (14)–(15), with the current core. In regime 2 use independent spares that all miss two private padding singletons. Write $`X=w-B`$ for the cross budget, with $B$ the core edge count on the old layer. Use

```math
X/(pz)=2w/N-1/2+o(1),\qquad
h=\lfloor X/(p-2)\rfloor,\qquad D_0=p-1+h .
\qquad (19)
```

The fraction is in $`[1/6-o(1),5/6+o(1)]`$. No interchangeable degrees are needed in this regime. Distribute the nonprivate row counts cyclically over spares as before. Every spare degree is again determined by the total.

Give each value-one record enough cross links to have degree $`D_0`$ if its slot is low. It has degree $`D_1=D_0+1`$ when high. For the anchors the initial cross counts are as follows.

* For an entry using many components, give each anchor $h$ plus the number of its attached slots. All anchors have degree $`D_0`$ before turning on any slots. Use disjoint anchors across groups. Thus exactly $a$ anchors have degree $`D_1`$ on old weight $a$, since each data group uses at most one high slot.
* In the single-star case attach everything to one anchor and give it $`h+B_*-a`$ cross links. It has degree $`D_0`$ on the old layer. Give $a$ unused anchors $`h+1`$ links and the others $h$. Then use the degree swap of (15) on the distinguished anchor and a reserved singleton to assign it any requested degree in the histogram.

The anchor cross counts before the swap have the **same total** $`B_*h+B_*`$. Every adjustment is $`o(V\Delta)`$. Use two extra groups of $`\lfloor p/8\rfloor`$ ordinary rows for degrees $`D_0,D_1`$, respectively, the symmetric offset rows in regime 1 only, and balance the remaining total on ordinary rows as in (15). This is feasible also in (19), since the adjustments average $`o(V)`$ on the remaining linear number of rows. In regime 1 the distinguished row's offset before the swap is zero and its cross count is $`h+B_*-a`$, within $`o(V\Delta)`$ of $h$, so the same capacity margin suffices. Cyclic placement preserves all spare degrees. The degree histogram on old weight $a$ is identical for all entries, choices of attachments and live positions. Let $`\mu`$ be its uniform law on labelled vectors. Let $`n_0,n_1`$ be the histogram counts at $`D_0,D_1`$ with $`p_i=n_i/V`$ for $`i=0,1`$. Both proportions are bounded below by a positive constant.

For entry $j$ put $`M_j`$ equal to its kept edge count. Set $`b_j`$ as in (13) replacing $`m_j`$ there by $`M_j`$. These are the designated counts per group, still growing faster than $r$, since $`M_j\ge N^{\beta-2\eta}`$. The **original** request budget stays $`m_j N^{-\gamma}`$.

## Single-star entries

Use the [symmetric reshuffle](degrees.md#from-a-degree-vector-to-a-fixed-wiring) on the retained star, giving its center the degree drawn under $`\mu`$. Take $`n_+=a`$ and $`n_-=(r+1)b_j-a`$ in place of (16) since all nondesignated slots and all nonlive designated slots are low. Use the blind bijection to the selected leaves and one uniform live position per data group. All remaining roles including the $a$ unused elevated anchors have known degrees. By the same symmetry proof, the final vector has law $`\mu`$ restricted to profiles with sufficient counts in that star, a set of mass $`1-o(N^{-D})`$ for every fixed $D$. An insufficient draw always outputs zero.

## Entries with many components

For a fixed such entry partition its components into $`r+1`$ bundles by repeatedly putting a component on a least loaded bundle. The difference of the extreme loads never exceeds the largest component size $`d_*\le m_j N^{-2\eta}`$. Thus all edge counts $`k_i`$ of the bundles are at least $`m_j/(2(r+1))`$ eventually. Their vertex sets are disjoint.

Draw an **initial** uniform vector with the common histogram modified to have $`n_0+2a`$ labels at $`D_0`$ and $`n_1-2a`$ at $`D_1`$. These are the degrees before raising any live slots. In each bundle independently choose $`b_j`$ uniform distinct edges whose two initial degrees are $`D_0`$, aborting to zero if necessary. Use them as the designated slots of that group, mapping their component centers to anchors and leaves to the value-one records. An isolated edge has any fixed orientation. There are enough anchors, and all specified roles have the required initial degree. Attach nondesignated slots arbitrarily, since they stay low. The anchor counts and cyclic rule realize the initial degrees regardless of how many slots go to any one anchor. Assign all unplaced roles consistently with that initial vector. Choose a uniform designated live position in each data group. A positive old bit raises the degrees at the two ends of its edge by one. A zero changes nothing.

### Counting backwards from a final vector

For a vector $d$, let $`k_{i,ss}(d)`$ count edges of bundle $i$ whose two endpoints have degree $`D_s`$. On a set of final vectors of $`\mu`$-mass $`1-o(N^{-D})`$ for every fixed $D$, simultaneously for all bundles of this entry and $`s=0,1`$,

```math
\left| k_{i,ss}(d)-k_i p_s^2\right|\le k_i p_s^2/(16r).
\qquad (20)
```

Before conditioning on the count, use independent degree-class indicators at rate $`p_s`$. The sum of squared coordinate changes is at most $`2k_i d_*`$. As in [TABLE (25)](https://github.com/amcnamara/research-complexity/blob/e087e4d1883ea50806820580084805e106c6d2d6/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/reach.md#large-sets-even-with-many-alternatives), bounded differences and conditioning on a mode give failure probability at most

```math
2(V+1)\exp\left(-\Omega(k_i/(r^2d_*))\right).
```

The exponent grows at least as $`\Omega(N^{2\eta}/r^3)`$. This also handles arbitrary overlaps across different entries by a polynomial union bound.

Fix a low true old word with high indices $S$, $`|S|=a`$, and a good final vector $d$. Choose one edge of type $`11`$ in each bundle of $S$, changing its degrees back to $`D_0`$. This is an initial vector $`d'`$. Each changed bundle gains at most $`2d_*`$ edges of type $`00`$, and untouched bundles keep their counts. Thus for all bundles

```math
b_j\le k_{i,00}(d')\le(1+1/(8r))k_i p_0^2
\qquad (21)
```

eventually, uniformly over the inverse choices. This uses $`r d_*/k_i=o(1)`$ and $`b_j/k_i=o(1)`$. There is no abort on any of them. Conditional on the initial vector each specified edge for a high index has live probability exactly $`1/k_{i,00}(d')`$ by uniform thinning and then uniform choice. Integrate over the unobserved zero and reserve choices. Distinct reverse choices specify disjoint events of the initial vector and high live edges.

The ratio of the probability of any initial vector to $`\mu(d)`$ is the number of final labellings divided by the number of initial labellings. It is

```math
\frac{(n_0+2a)!\,(n_1-2a)!}{n_0!\,n_1!}
\ge (p_0/p_1)^{2a}.
```

Combining the ratio with (20)–(21) gives the probability lower bound for **this** entry on the specified final profile,

```math
\frac{\Pr[\text{final}=d]}{\mu(d)}
\ge (p_0/p_1)^{2a}
\prod_{i\in S}\frac{(1-1/(16r))k_i p_1^2}{(1+1/(8r))k_i p_0^2}
\ge (1-3/(16r))^a\ge 1/2 .
\qquad (22)
```

The reversal is a counting argument. The wiring never sees which old bits will be high.

## Pay for the winner

Take the intersection of good profiles over all entries, of mass at least half eventually. Every such profile is realized by low true graphs for the fixed old true input. For a given profile choose the winning entry of (11). Conditional on buying this index its probability of producing the profile is at least half the common mass there, even if the rest of the list uses other layouts. Conditional on the whole placement up to the live choices and the resulting graph, every zero live position is uniform on its $`b_j`$ designated edges. All are low, and the placement was fixed before the live choices. In the reserve suppress the negative rails at $`a+g`$ uniform designated positions. A proof selected from the graph conflicts with probability at most

```math
(1+a+g)m_jN^{-\gamma}/b_j
=O\left(r^2N^{\eta+\max(2\eta,\sigma)-\gamma}\right)=o(1).
\qquad (23)
```

The estimate uses $`m_j/M_j\le N^{2\eta}`$ and $`m_j/(V\Delta)=O(N^\sigma)`$. Every draw is sound on old false inputs through weight $`a+g`$ by the same reserve completion as in [the centered case](degrees.md#from-a-degree-vector-to-a-fixed-wiring). The probability of success per old true word with a uniform index is at least $`1/(8L)`$. The $`8L(r+1)`$ paid draws of (9) therefore suffice. The bound needs neither a selector circuit for the degree vectors nor any threshold computation inside a placed copy beyond its own paid circuit. All old weights and the exact partition cost are included there.

## One degree profile can defeat every candidate

**Missing hypothesis on the genuine weak construction.** Assume only eventual ordinary polynomial size. Use the matching list of [(1)–(5)](demand.md), so here all price sets have size $`m=\lceil N^\beta\rceil`$, $`\beta+\gamma\lt1/2`$. Keep its circuit and first guard, adding one more guard as follows. At every central $w$ there is a **single labelled degree vector** such that

```math
\begin{aligned}
&\forall U\text{ of at most }m\text{ labels},\space
 \exists Y\text{ of that vector, low and true},\\[0pt]
&\hspace{25pt}\forall j,\ \forall\text{ accepting proofs there},\quad U\subseteq T .
\end{aligned}
\qquad (24)
```

This is the opposite order to requiring all sets to be expensive on one graph. Every entry is still exact on the full cube. On **each** true graph mean price on the specified matchings is still at most $`N^{-\gamma}`$. Thus (11) can fail even for a single degree vector, even if every index can choose its own new nonempty price set of size at most $m$ in advance. The same graph for that set vetoes all proofs in the paid OR. In particular on the version masking the negatives of each matching, every proposed fixed index fails somewhere on this profile. This is a property of the guarded representation, with no obstruction to removing the guards by redesign.

### The second guard

Encode a list of $m$ edge names with $`\lceil\log_2(N+1)\rceil`$ bits per name including blanks. Repeat each bit $`4m+1`$ times, using different marker positions of the graph. Entry $j$ reads only markers outside $`E_j`$, hence erases at most $m$. Accept a message as valid if it disagrees in at most $m$ visible positions. Otherwise use an empty request list. For each bit the strict majority on its visible positions gives the only possible value when valid. Test the total discrepancy before using the list. Any two valid messages at one word agree across entries, since their repeated strings could differ in at most $`2m+2m`$ positions. Use the resulting no-list indicators in another copy of guard (4), computing both signs by the outside rails. Every genuine input passes. The number of markers $`l=(4m+1)m\lceil\log_2(N+1)\rceil=o(N)`$ permits ordinary comparisons and threshold tables, counters, address comparisons and the guards within $`O(LN^3)`$ additional binary gates. The mean surcharge is at most $`2m/N=o(N^{-\gamma})`$ by the same load estimate (5), leaving slack from the earlier $`\epsilon/2+\epsilon/8`$.

### The common profile

Start with a fixed clique pool of $`K+2m`$ vertices. On another $`4\lceil\sqrt l\rceil=o(V)`$ vertices form two sides each with $`\lceil\sqrt l\rceil`$ disjoint vertex pairs. Each left and right pair together give a square of four possible cross edges. Select $l$ distinct squares and reserve their edges. In each square choose either diagonal matching to encode its bit via one fixed marker edge. These choices preserve every labelled degree, even though squares share vertices. They contribute $`2l`$ ones in total. This uses the same elementary degree-preserving switch as in [GLOBAL's fixed degree classes](https://github.com/amcnamara/research-complexity/blob/7f01d61be8768e1849c3a9ac2d8af9bce11d7778/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-degrees/fibre.md), with different quantifiers.

Fill all remaining free edges to the prescribed weight, leaving the following freedom. Pair the remaining vertices outside the pool and square system, dropping at most one vertex. For **every** edge $`ij`$ in a fixed orientation require more than $`4m`$ such disjoint pairs $`uv`$, avoiding $`i,j`$, with $`uv`$ high and $`iu,jv`$ low. For existence take independent free edges with mean chosen to give the required expected weight. The probability parameter stays bounded away from zero and one since the pool fixes $`(1/4+o(1))N`$ edges, only $`o(N)`$ edges are in squares and $w$ is central. For fixed $`ij`$, the candidate pairs give independent trials with a constant lower bound on success probability. Their three tested edges are all free. A binomial tail, a union bound over $N$ edges and conditioning on the exact total at a mode give the desired fixed filling. This fixes the degree profile before any list of at most $m$ requests.

Given $U$, write its address list in the squares. For each currently present $`ij\in U`$, use a fresh such pair $`uv`$ avoiding all endpoints of $U$. Delete $`ij,uv`$ and add $`iu,jv`$. At most $`2m`$ pairs meet the endpoints and fewer than $m$ were previously used. Even with repeated endpoints among requests the tested links are undisturbed, since auxiliary pairs are fresh and avoid all endpoints. Each switch preserves all degrees. The surviving pool outside request endpoints still contains a $K$-clique, and all of $U$ is now absent. Only the deleted request edges can affect markers, damaging at most $m$ symbols. Every decoder is valid. Every proof must therefore pay for $U$, as claimed in (24).

## Checks

[Spread.lean](Spread.lean) checks the product comparison for the normalized reverse factors, the disjoint endpoint count and message agreement under errors and erasures. The [pinned Mathlib command](demand.md#checks) with `Spread.lean` reported only `propext`, `Classical.choice` and `Quot.sound`. [spread.py](spread.py) enumerates 11,352 reverse probabilities against 9,640 marked placements, 18,592 erasure cases and 406 examples on one degree profile with 244 switches and 48 damaged markers. Run `python3 -B spread.py`. The histogram construction, choice of placements, asymptotic estimates, exact circuit implication and simultaneous guard proof are hand arguments.
