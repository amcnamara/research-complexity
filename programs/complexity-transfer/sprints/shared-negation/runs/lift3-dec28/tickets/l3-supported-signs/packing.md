# No growing raw window for these trial decisions

**WINDOW · circuit · candidate.** The [common count](range.md) was just one way to implement a receiver. A stronger obstruction applies even without the loss inequality, including guards specified only on their actual selected words. It rules out both target widths and every unbounded intermediate width at a fixed polynomial degree **within this class**. It allows the trial filters and their physical computation to change between windows.

## Rejection requirement

Keep the [fixed original comparison and actual residual](receiver.md#promise-and-target). In particular $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, with identical ordered split host and singleton charge, deterministic zero error on both closures, nonuniform circuits, binary AND and OR and unary NOT including input complements charged once per physical gate. Wires, constants, depth and fan-out are free.

At a fixed selector configuration allow $T$ tests indexed by trials. Each trial uses a fixed partition into cells of at most $b$ vertices for a constant $b$, and a fixed coherent address shift. In each cell consider any retained sublist of [realizable labels](range.md#extra-inputs-that-the-receiver-can-afford) on the physical crossing slopes and the cell's shifted contribution. On comparable residual negatives with these same flags, the sublist can only shrink as raw ports are added. It can depend on **all** the ports. The circuit need not report the list or a witness.

Each trial has an increasing pass bit on the selected comparable residual negatives. When this bit is low on such a negative, require the trial to retain a global odd witness and have at most $`r=O(\ell)`$ nonproduct cells. These are the only conditions on the trial decisions. No test at unselected weights is needed. For the [partition receiver](receiver.md#check-all-the-exceptional-interactions-together), take the OR of its guard and complemented relaxation as the pass bit. Correctness of the guard for too many exceptions and exactness of the relaxation otherwise give these conditions, even if the guard uses a truncated count. A declaration that some trial is suitable with no order condition on the declaring bit would be weaker and is outside the result.

Every residual negative must have a low pass bit. More generally exempt every negative rejected by a common increasing bit $H$ that accepts all residual positives, with access to the actual pair's individual final answers. For this latter version assume $H$ uses only AND and OR on the ports and granted observations and has $`2^{o(P)}`$ size and use the [three lower premises](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree. $H$ is one common bit across weights. With no exemptions use $`H=1`$ and only the supplied geometry. The condition covers, for example, AND of the pass bits with $H$ on the residual, with arbitrary gate reuse. It does not impose a decomposition on every circuit.

## Bound for two raw weights

There is an interval of $`\Theta(P)`$ consecutive raw weights and an integer $`m=\Omega_b(P/(r+1))`$ such that the following holds. If two weights of this interval with difference $g$ have the same flags on the tested words, put $`h=\min(m,\lfloor g/4\rfloor)`$. Then

```math
 T\ge\sum_{i=0}^{\lfloor h/2\rfloor}\binom mi . \qquad (1)
```

Here flags may be assigned by any function of raw weight, and the trial rules may differ between flag values. In particular:

* If $`T=O(P^a)`$, choose any fixed positive integer $`d\gt a`$. No two such weights at distance $`8d`$ or more can share a configuration, since $`\binom md=\Omega_b((P/\ell)^d)`$. Thus at least $`\Omega_{a,b}(P)`$ configurations are needed, even with noncontiguous weight classes. A selector with at most $`2^k`$ configurations therefore needs $`k\ge\ell-O_{a,b}(1)`$. This includes one observation per input socket in a physical readout at the literal $`P^8`$ cap with $`d=9`$. No lower bounds are summed across windows.
* A common window with gap $`g=\Theta(\sqrt{\ell})`$ in the interval needs $`\log_2 T=\Omega(\ell^{3/2})`$. With $`g=\Theta(\ell)`$ it needs $`\log_2 T=\Omega(\ell^2)`$. Use the term at $`i=\lfloor h/2\rfloor`$ and $`\binom mi\ge(m/i)^i`$. These bounds apply to simultaneous coverage by the regular raw grids, since a linear interval contains full windows. Refining two grids of those scales still leaves only $`o(P)`$ cells.
* These are restrictions at every sufficiently large order. The first conclusion disallows any unbounded saving even on a subsequence in this implementation class, independently of polynomial exponent. An arbitrary configuration depending on which physical sites changed need not be a function of raw weight.

The proof below also works if a trial pass bit is supplied only as a logical condition for a rejection, provided this condition persists downwards on comparable selected negatives. Increasing physical pass bits suffice. One must bound the number of conditions separately if they are not individual wires.

## Repeat one bit at more cells than the exception allowance

Use the [ternary choices](range.md#many-independent-choices-on-the-original-graph) in just the cubic core. Replace its tree order by

```math
 t=b(4b^2(r+1)+3).
```

The same cut argument leaves a connected main component of more than half the core and $`\Theta(P/t)`$ disjoint trees of order $t$, each attached by one private contact. Every vertex has its original four incidences. The main parity has at least one internal edge at every contact, independent of the contact edge. Leave spare incidences free there. At a star the local list has four tuples, with the contact pinned to zero and the main parity fixed. At either bit the list has eight, imposing just the main parity or its sum with the contact bit. Both are supersets of the star. All other lists remain fixed.

For any trial, contract connected fragments of one tree in each cell, using only tree edges. The contracted tree has $`q\ge t/b`$ vertices and maximum degree at most $`4b`$. If $u$ of its vertices have degree at least two, the degree sum gives $`2q-2\le q-u+4bu`$, hence $`u\ge(q-2)/(4b-1)`$. A cell holds at most $b$ such fragments. More than $r$ distinct cells therefore have a connected fragment joining two different outgoing tree coordinates. Every realizable label there has equal bits on the two coordinates. If a list at that cell contains a label of each value, it is nonproduct. The argument allows disconnected cells, parallel edges and arbitrary regrouping from trial to trial.

For all stars fixed to bits, every odd witness uses exactly the indicated contact slopes on these trees. For a star left free, the two outgoing coordinates in each of the indicated fragments still agree in **every** realizable label. This is a physical local equality, independent of whether the cell label extends to a witness outside.

## Place these choices on the residual

With no additional $H$, put one demand on the main component and all other demands zero. Take zero singleton stars off the used vertices. The [original argument](range.md#many-independent-choices-on-the-original-graph) gives a residual negative at every setting, since the parity defect can be placed outside each tested region but all equations cannot be satisfied.

With an additional $H$, use [the whole-block connection](fallback.md#a-single-fixed-physical-map) at the original alphabet. The order $t$ here describes the contact trees, not the permission block. The same small deletion fraction leaves a usable anchor request into the main component. Discard at most one conflicting tree. At all stars, with other unused vertices fixed to zero singleton stars, the extra bit must pass some failed permission input by the full-product hardness argument there. Fix this failed input. All later star choices only add ports. They preserve failure, all the granted individual answers stay constant and $H$ remains high.

In either case reserve $`p=\Theta(P)`$ isolated fillers from before request matching as [in the one-site example](receiver.md#why-one-site-trials-cannot-finish-the-full-decision). None belongs to the cubic core or guest. Start each with just zero enabled. In a fixed order add one other port at each, giving any integer amount of padding from zero through $p$. These changes preserve all the preceding claims.

* All filler lists contain zero. Their new choices cannot change the main equations or the permission block. The core does not use these requests. The contradiction already holds even allowing all filler tuples. An odd witness still needs the one demanded main parity, hence the forced tree slopes.
* Zero on filler requests works in every free test. All vertices except the demand vertex still have their zero response. The demand response fails by negativity. Thus the granted observations stay fixed and all words are still in $`V\cap Z`$. Monotonicity keeps $H$ high.

Let $a$ be the weight after all $m$ retained trees are given bit states, with no padding. This weight is independent of the bits. Use the interval $`[a,a+p]`$. For any two weights $`l\lt u`$ there, use all $`2^m`$ assignments at weight $u$ with $`u-a`$ padding ports. At the lower weight take words with exactly $h$ stars and $`l-a+4h`$ padding ports. This lies between zero and $`u-a`$. Padding is nested, so replacing the appropriate bits by stars and reducing the padding gives a common physical subword **at the lower selected weight**.

## Distance within a trial

Suppose the same trial rejects two distinct upper assignments at Hamming distance at most $h$. Pick $h$ tree positions containing all differences and replace them by stars at the lower weight. This one word lies below both upper words. The pass bit must be low there as well. Its retained lists contain both sets of witness labels by antitonicity. At any one differing tree the two witnesses give opposite slope bits, repeated in more than $r$ distinct cells. Thus the lower word has more than $r$ nonproduct lists in this trial, contradicting the required rejection condition.

The assignments rejected by one trial therefore have minimum distance greater than $h$. In particular every word in one ball of radius $`\lfloor h/2\rfloor`$ needs its own trial, as in the [formal implication](checks.md#packing-and-joint-counts). The balls of radius $`\lfloor h/2\rfloor`$ about them in the binary cube are disjoint by the triangle inequality. Dividing the cube size by a ball's volume bounds each trial, and the trials cover the entire cube since $H$ passes throughout. This proves (1), the elementary Hamming packing bound applied to actual rejection sets. The two upper assignments need not share a witness, only the trial.

### What breaks the implication?

Unlike the [numerical range argument](range.md#the-range-obstruction), the comparison never needs a charge at a hypothetical rank. It uses downward persistence of a trial's rejection between two actual words. A decision that combines trials without such a rejection, or that handles dependent coordinates directly, need not satisfy it. For example the [tree pass](range.md#scope-and-cheapest-escape) summarizes each homogeneous attached tree by its possible contact values in linear total positive size. This removes every redundant tree from these words. With the whole-block connection the remaining permission decision is still necessary. No claim about an unrestricted raw weight circuit follows. The [adaptive supported-entry proof](residual.md) has a different hypothesis and does not require this trial representation.

## Joint affine and raw windows

The same obstruction holds for flags determined jointly by the [coarsened affine rank](support.md#the-exact-premise) $R$ **and** the raw weight. Fix the coarsening with at most $`b_0`$ vertices per group. It need not agree with a single trial partition. Use the same optional $H$ and the same two versions of the premises as above. There are $`p=\Theta(P)`$ and a base word $`x_*`$ with the following linear band of joint values

```math
 (R,|x|)=\big(R(x_*)+m+j,\ |x_*|+4(m+j)\big),
 \quad 0\le j\le p .
```

If levels $`j\lt q`$ have equal flags, (1) holds with $`h=\min(m,q-j)`$. The earlier lower bound for the number of selector NOTs follows, with separation $`2d`$ now sufficient. The raw grid can have different cut points from the affine grid. There is no condition on ranks outside this band.

### Two tree sizes

Use the same long trees for the $m$ data contacts, increasing $t$ if necessary to a sufficiently large constant depending on expansion and $`b_0`$. For padding use additional short trees, each larger than $`b_0`$ but of bounded order. The rest of the physical map is unchanged, with the earlier individual fillers kept at zero. Take $`x_*`$ with all contacts in the star state, fixing a failed permission input passed by $H$ as before when applicable.

To get these trees at once, take the $`m_0=\Theta(P/t)`$ disjoint connected sets of order $t$ in the cubic core as before. Match edges of their boundary into the large remaining component. There are at least $`\eta m_0t`$ matched edges for a fixed $`0\lt\eta\lt1`$, since greedily taking an edge removes at most five boundary edges including itself. Choose $`\lfloor\eta m_0/4\rfloor`$ different sets touched by the matching for the long trees, one matched contact each. The remaining sets still contain at least $`3\eta m_0t/4`$ matched endpoints on their side.

Within each remaining set cut off deepest subtrees of size at least $`b_0+1`$ as in the earlier construction. Each piece has at most $`4(b_0+1)`$ vertices and at most $`b_0`$ vertices per set remain unused. Taking $`t\ge 4(b_0+1)/\eta`$ leaves linearly many matched endpoints in these pieces. Keep one contact per touched piece. Distinct contacts have distinct main endpoints. Discard at most one conflicting tree for the optional anchor. We have $`m=\Theta(P/t)`$ long and $`p=\Theta(P)`$ short trees. These changes retain all the residual and parity properties above. Only long trees need the repeated-slope property.

### Exact rank of a contact

Activating either bit at any one contact adds **one** to $R$ and four to raw weight, independently of every other contact. All the coarsened lists are live. One can put the main defect outside any one group, using zero requests and zero tree addresses. All these lists are affine, by projection of the local affine equations. Only the group containing the contact's main endpoint changes.

Write $z$ for the address on this contact. It is readable as a linear functional on the group's boundary. For an external edge this is immediate. Otherwise sum the homogeneous tree equations on the component of tree vertices inside this group reached along the contact. This expresses $z$ as the sum at its outgoing tree edges. There is an exit since the tree has more than $`b_0`$ vertices. The old boundary list is exactly the fiber $`z=0`$ in either enlarged list, since at zero the remaining local parity condition is unchanged.

For a direction realizing $`z=1`$, flip the contact and, if it is internal, continue in its tree to the first exit from the group, flipping the exit too. At bit zero no further change is needed. At bit one also flip a path in the main component from the contact vertex through the first edge leaving the group. This path exists by connectivity and size. It compensates exactly the main parity change required by the contact. At intermediate vertices two main edges flip, keeping their equations even if they are other contacts. No request changes. This supplies the second fiber, proving the exact dimension increment. It works for any fixed coarsening with the size bound, so even several such rank sums can be tracked together with the same increments.

### Common predecessors at both counts

At level $q$ activate all long contacts in all $`2^m`$ ways, and the first $q$ short contacts to zero. For any two assignments differing on at most $h$ positions reset $h$ long contacts including those differences to stars. Keep only the first $`j+h\le q`$ short activations. The number of activations is exactly $`m+j`$. This is a common subword on the lower **joint** level, in the residual with $H$ still high. Apply the distance argument without change. In particular two selectors that together use $`o(P)`$ configurations on this line cannot cover the residual by these trials.

The packing arguments even permit growing trial cells and more exceptional cells. If $`b^3(r+1)\le P^{1-\epsilon}`$ for fixed $`\epsilon\gt0`$, then $`m=\Omega(P^\epsilon)`$ and any fixed integer $`d\gt a/\epsilon`$ suffices. The coarsening used by the selector stays bounded. This gives the same $`\ell-O_{a,\epsilon}(1)`$ exclusion with no assumption that the enlarged trial tests themselves have efficient implementations. A selector detecting **where** activations occur, or a trial recording an entire correlated tree by a single new variable instead of its physical boundary slopes, is outside these implications.

## Selectors using several sums of local tests

One can go further. Let the selector flags be **any** function of a fixed number of integer sums. Each summand is bounded in absolute value by a constant and reads a fixed set of at most a constant number of raw ports. Each port feeds at most a constant number of summands. No geometric locality, uniformity or monotonicity of these functions is needed. This includes fixed coarsenings, arbitrary differently wired local tests, signed counts, and a bounded number of exception counts of the [bounded-overlap trials](receiver.md#which-extra-negatives-are-decided). Include the two previous counts among the sums. As before the pair's individual answers are constant on the examples.

For this larger class there is a line of $`\Theta(P)`$ joint levels, with steps of **two** in $R$ and **eight** in raw weight. At any two levels $`j\lt q`$ with equal flags the same bound (1) holds with $`h=\min(m,q-j)`$ and $`m=\Theta(P/t)`$. Thus the $`\ell-O(1)`$ selector bound persists even for this kind of off-index redesign and truncation, under the same trial conditions and optional $H$. The preceding larger-cell extension still applies. The line and all the contacts can depend on the fixed summands. In particular a constant number of added local histograms with bounded incidence cannot rescue coverage.

### Choose the extra branch input first

Start with the $`m_0`$ sets and the matching into the main component, before designating any set as long or short. Omit the matched edge at the optional anchor endpoint, if present. Call the remaining $`\Theta(P)`$ matched edges candidates. For the whole-block version fix the failed permission word before computing local increments. For this purpose take **only zero** at every vertex of the selected sets, and impose the star condition at every candidate's main endpoint. Every later choice enlarges these lists, including removing the pin at unused contacts. Keep ordinary main parities at other main vertices and use the same demand throughout.

On this smaller map the anchor argument is unchanged. Zero tree addresses still work in all free tests and in every successful completion. Pinned contacts contribute zero, so failure still forces inconsistency. The demand response still needs nonzero support at every socket. Consequently all the granted observations are constant and hardness again supplies one failure passed by $H$. All following changes keep $H$ high. This preliminary step allows even summands that read bits inside the permission block. With $`H=1`$ omit the block as before.

### Separate the changes a test can see

Use a reference word with ordinary main parities and the homogeneous spanning tree equations separately in each selected set, without contacts. Incidences unused by these equations are free in the sets and on the main component. At candidate $i$ with main endpoint $u$ and tree endpoint $v$, temporarily attach its whole tree by including the contact in the equation at $v$. Compare the star and both activated lists at $u$. Let $`\Delta_{i,0},\Delta_{i,1}`$ be the two vectors of increments of the sums over this star state. Only terms reading a port at $u$ matter. Let $`N_i`$ consist of $u,v$ and **all vertices** read by any such term. This has bounded size and every vertex belongs to boundedly many $`N_i`$, by the incidence bounds and matching. The ordered pair of increment vectors takes only a constant number of values.

A short version can realize exactly these same increments. Root this set's tree at $v$ and keep the ball of tree radius $s$ about $v$. Sever all tree edges to the next layer, removing their terms from the parity equations at both ends. Choose $`s\ge b_0`$ with neither layer $s$ nor layer $`s+1`$ meeting $`N_i`$. Among $`|N_i|+1`$ disjoint consecutive layer pairs starting at depth $`b_0`$ one works. Increase the fixed lower bound on $t$ so all these layers exist from every possible root, by the degree bound on balls. The retained tree has bounded order greater than $`b_0`$. Its cuts change no vertex of $`N_i`$. Equations left over outside this short tree are homogeneous forest equations and need no contact.

For candidate $i$ let $`B_i`$ contain both attachment endpoints and the entire tree ball about its root of the common maximum allowed cut radius plus one. This includes every vertex changed by its optional cut. Its size is bounded. Each vertex is in boundedly many $`B_i`$ by bounded tree radius and distinct roots. Join distinct candidates in a conflict graph if $`B_i`$ meets $`N_j`$ or $`B_j`$, or $`B_j`$ meets $`N_i`$. This graph has bounded degree. First keep a most frequent increment pair and then greedily an independent set. Linearly many candidates remain.

As each selected set has at most $t$ candidates, there are $`\Omega(P/t)`$ touched sets. Use a sufficiently small fixed multiple of $`P/t`$ of them as long sets, one candidate each, leaving linearly many candidates in the other sets. Use the short version at each of the latter candidates. The retained short trees and their cuts are disjoint since the enlarged balls are disjoint. The conflict conditions imply that the two increments at any kept contact are precisely the original two vectors regardless of all other activations. The forest left over has zero demands, and all the repeated-slope and main parity arguments persist.

### Pair the activations

Pair the long contacts arbitrarily and pair the short ones separately, dropping an unmatched contact of either kind if needed. Write $m$ and $p$ for the respective numbers of pairs. To encode a data bit activate its long pair to $`(0,1)`$ or $`(1,0)`$. A short padding pair always activates to $`(0,1)`$. Every pair adds the same vector $`\Delta_0+\Delta_1`$ to the sums. Thus any $`m+j`$ pair activations give exactly the same selector flags. They also give the stated increments in both previous counts by the individual contact calculation.

Unfix $h$ data pairs and adjust the padding as in the common predecessor proof. A difference on just one data pair forces opposite witness slopes throughout a long tree. That is sufficient for the contradiction. This proves the claimed bound. The bounded-incidence hypothesis is used to make the profiles agree **after** choosing cuts. Global functions of unboundedly many raw bits inside each summand can break that step. A nonlocal selector with few settings remains a different question from nonlocal filters under these flags.
