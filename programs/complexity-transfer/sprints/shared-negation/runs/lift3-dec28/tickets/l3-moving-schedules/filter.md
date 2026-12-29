# A smaller residual after testing unknown switch layouts

**Candidate upper implication.** Use the [fixed comparison, reviewed pair and costs](fusion.md) and [all-count scalar](coarse.md) at `58b600fce011cc459422c1232e475225310c23b8`. Keep a prescribed family of monitored physical pieces of the two sweeps. Their total size is $O(P)$ and their number is $O(\log P)$. The circuit does not receive which pieces are active. On active pieces allow every layout of (12), or the catalogue condition (14), including all logical counts. A further extension to variable ranks is below.

There is one raw circuit for $`F_-,F'_+`$ of size $O(P^5)$ with at most

```math
 \ell-L+O(1)\quad\text{NOTs},\qquad
 F'_+|_U=1,\quad F'_+\le F_+,\quad F_-|_V=0. \qquad (17)
```

It rejects by $F'_+$ whenever **any** monitored piece has an inconsistent installation, independently of the other pieces or arbitrary exterior. This includes every moving deletion in these layouts, every internal address translation, and even arbitrary right sides and permission subsets. In particular it covers the [residual pin](fusion.md#a-sweep-wholly-inside-the-remaining-promise) where $F_+$ itself accepts the deletion. The active wiring must be inside the nominated piece with the installation's idle singleton convention. Only that piece has to be installed.

This gives the matching upper scale at the literal eighth power **on the restricted task** of accepting all positives and rejecting negatives caught by (17), including all the stated trials. It is also a reduction of the full task. Put $`Z'=\{(F_-,F'_+)=(0,1)\}\subseteq Z`$. If a raw circuit with $`k\le\lceil\ell\rceil`$ NOTs and $u$ binary gates is correct on the two closures just in $Z'$, one complete decision costs

```math
 h+3\ \text{NOTs},\qquad (2\lceil\log_2(h+1)\rceil+3)u+O(P^5)
 \quad\text{total gates},\qquad h=\max(k,k_1), \qquad (18)
```

where $`k_1=\ell-L+O(1)`$ is the selector price below. This fits $P^8$ if $`u+k=o(P^8/L)`$, and preserves both proposed upper NOT scales up to constants. There is still no such general residual circuit here.

## A safe test even on malformed words

First work with one piece and one bin. Use only input ports in this piece, treating boundary edges as free beyond their inner ends. Open all identified permissions as in [the coarse construction](coarse.md#recovering-actual-fixed-values). Even if identification goes wrong, only **add** ports. Perform the positive local propagation there, now for $`|I|+2`$ rounds, with the same large constant locality factor $K$. Include all vertices of the piece. Write $T_v$ for the resulting lists. Any coherent raw row on the piece survives, by induction. Nonemptiness of every $T_v$ is therefore a necessary positive test.

Propose a list $W_v$ at each vertex, giving two positive signals for every membership, a proposed yes and a proposed no. The proposal below can use computations that only make sense at the specified bin and on installed inputs. To be safe on **every** word, compute the following positive flags before any selector.

* $N$ requires every $T_v$ nonempty.
* $A$ requires at least one sign for each proposed membership. $B$ reports some proposed membership with both signs.
* $D$ reports that some propagated port has its proposed no sign.
* $E$ reports the following test, using only positive operations on the paired signs and raw ports. Form the local affine hulls of the proposed lists and require a nonempty solution space with agreement on internal edges. For each vertex require some **raw** port at that vertex extending to such a solution. Different vertices can use different solutions.

Use finite tables for local affine hulls including an inconsistent equation on an empty list. Binary elimination supplies a point and homogeneous basis if consistent, and projection onto at most four incidences gives membership in each projected list. This can use the same fixed-order polynomial elimination with paired signs as [the projection test](../l3-many-levels/fixed.md), with $O(P^3)$ gates. Use raw ports only in positive polarity in $E$. Require the following pass condition after recovering signs of the five flags.

```math
 N\land(\neg A\lor B\lor D\lor E). \qquad (19)
```

Indeed with $A=1$ and $B=D=0$ the proposal is unambiguous and contains every propagated port. Any raw row then supplies one solution everywhere, proving $E$. Otherwise the proposal need not mean anything. Thus (19) never rejects an input with a coherent local row. Simply trusting the paired signals could reject positives.

## Exactness for the installations

Here is a proposal for which the guards are conclusive on all claimed layouts. If $N=0$ the test already fails. Suppose $N=1$. Use both signs of the final set of surviving coordinates from [the coarse proof](coarse.md#both-signs-of-all-remaining-coordinates). Designate the following vertices.

1. Include the interiors of all copies, transmissions, bridges, local check trees, terminals and relays used by a surviving coordinate. Include the corresponding switch wiring if present. A local check tree is included whenever one surviving contribution uses it.
2. Include the designated equality and permission tuples of these surviving variables and routes. Other coefficient leaves of an included parity tree need not be included.

For these vertices propose their **original opened** lists. The positive pattern tests for a retained name give the exact interior lists and designated tuple pairs in both signs. This includes translations. On an opened permission a nonempty raw list supplies both values by toggling the one varying incidence. Its other incidences agree. With the signed retained marks, take the union of the indicated vertices using Boolean gates on paired data. Different retained names using an interior agree there. For unmarked vertices propose their final $T_v$ lists, taking the opposite of a membership from the OR of the other ports.

We justify those last signs even when **no global opened solution exists**. Under $N=1$ every connected test set used in propagation has at least one assignment from the previous round's lists, at every round. Otherwise some list would have emptied and stayed empty. Thus in the induction for [forced values](coarse.md#recovering-actual-fixed-values), an assignment on one component of a local union can be supplemented by an arbitrary such assignment on every other component. The same homogeneous difference proof goes through. After $`|I|`$ rounds every removed coordinate is fixed on its contribution leaves, including its switch bit when present. In a local assignment on the wiring of such a coordinate the two contribution values, terminal equations and switch fix the entire channel. Copies and bridges are determined throughout their used subtrees. One more round therefore fixes the tuple equalities, permission lists and copying interiors of removed coordinates as well as their transmission and relay values. This uses the bounded size of each full route with its endpoint equations.

Every unmarked parity tree now has its incident leaf values fixed. This includes unused leaf incidences, which were pinned from the start. Peeling the tree towards a root gives at most one internal assignment, fixed within one more round. All other unmarked vertices were singletons. Hence each unmarked $T_v$ is exactly a singleton. These assertions use the specified private trees and dedicated tuple conventions. A permission with an empty raw list stays empty under toggling and is already covered by $N=0$.

Consequently $A=1$, $B=D=0$, and $W_v$ is affine, contained in the opened list and containing $T_v$. Its global solutions on the piece are exactly the opened solutions. Every opened solution survives propagation, and the reverse containment follows from the local inclusions. If these solutions do not exist then $E=0$. Otherwise all of them give the **same** permission vector by independence of the switch units modulo the contribution space, for any right sides with a solution. If the raw piece is inconsistent, some required permission is missing, so $E=0$ again. This proves detection. Existence of local extensions for different vertices alone would be insufficient for general ambiguous projections.

For an active moving piece the selected switch is forced opposite to the remaining port. For a fixed trial it is forced to the remaining port. Nothing in the construction uses which it is, a layout identifier, the permutation, the starting row or the translation. Arbitrary other pieces need no interpretation.

## Charging the selection once

Include the reviewed weight quotient's unary thresholds. For each piece include its bin boundaries on the count $n$ of positive coordinate marks, using a final overflow convention covering even malformed inputs. For every bin compute the five flags above, with no free signs. Recover their signs using one common integer selector. Explicitly, sum the listed bits, including the five flags for **every** bin. The sum has $`Q=O(P/\ell)`$ summands. Produce all its thresholds with quadratic positive counts. At sum $y$ each bit's opposite is threshold $y$ on the other summands. Construct these tables even separately in $O(Q^3)$ positive gates. Exact sum indicators select by AND and OR.

Thus one binary selector using $`k_1=\lceil\log_2(Q+1)\rceil`$ NOTs recovers both signs of every listed bit. The reviewed thresholds give $`Q=\Omega(P/\ell)`$. Recover the original pair, take (19) in the correct bin of each piece, and AND these passes with $F_+$ to obtain $F'_+$. The guard negations in (19) use the supplied signs. Each bin costs $O(P^4)$ by [the coarse price](coarse.md#one-scalar-price-and-exact-loss), including the additional propagation rounds and proposal. This proves (17).

For (18) substitute this sum for the rank integer in the [reviewed merge](../l3-review-residual/review.md) at `370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1`. This extension uses its proof. The added integer enters the truncation bounds identically at all prefix lengths, each lookup uses only its positive thresholds, and the final subtraction recovers its exact indicators with the same bound since $`Q+1\le2^h`$. Leave the residual circuit layers unchanged. This yields the three outputs including the raw residual answer $G$, with readout $`F_-\lor(F'_+\land G)`$. The same substitution with other scores and the omitted-count device occur in [the concurrent refinement](../l3-dependent-switches/refine.md) at `2b21e1ca791181dd16cbb68b5f43519ed548335b`. Its selected data weights and projection ambiguities differ from the present unknown-layout test. Count the selection argument once.

## Unknown rank changes at many possible sockets

There is a version without a prescribed excess at each socket. It charges a single scalar for all decreases along local inclusions. Take the full finite star catalogue with the empty star. For the excess $q_v$ of (14), define $\theta_v(S)$ as the maximum score of an inclusion chain from the empty star to $S$. Score a strict step by one if it decreases the excess, or if it leaves the empty star for a nonpositive excess. Score all other steps by zero. A longer jump is itself an allowed step. This gives two facts for comparable stars.

* $\theta_v$ never decreases. If it is unchanged, the excess cannot decrease. If the lower star is empty and the upper one nonempty at the same level, the new excess is strictly positive.
* Its unary thresholds on valid stars are positive by OR over all contained catalogue stars reaching each level. Use this definition even off the catalogue. Each socket costs a constant.

At a piece write $`D_*=\sum_v\theta_v`$. Allow an arbitrary prescribed list of possible $`D_*`$ values per piece, with $`O(P/\ell)`$ values **in total**. No individual levels or positions are specified. To test such a layout include a second family of guards, used when the actual value is on the list. The rank proof only compares stars whose individual levels are equal, so (15)–(16) still hold. When a socket can no longer be empty at its known level, there is no comparison with the empty star to check. In particular this handles an unknown set of $`O(P/\ell)`$ total unit increases of the levels, or a band of that width around a prescribed large total on one piece. It does not allow all linear totals at that price.

To see the price, form **local to the piece** a positive integer $b$ by summing its bin-boundary flags and, per listed $j$, both $`[D_*\ge j]`$ and $`[D_*\ge j+1]`$. Use these input flags also among the final selector summands. At each possible $b$ use omitted-count tests on those local summands for their opposite signs. This identifies the bin and the applicable listed $j$, if any. Conditional on a match, omitted counts at $j$ on the unary levels supply both signs of all local levels, so the star search can demand the exact levels. This requirement is a table conflict on signed inputs. Use the five positive flags at this proposed $b$, and include them all in the final selector. Read only the matching $b$ and only on a listed total. Its equality is recovered by counting the signed local summands after selection. On any input in that case the guards still prove safety, regardless of the catalogue.

For each $b$ the outside-count tables in the search now select the endpoint $u$ by the recovered bin indicators. Construct all unary thresholds on each outside set in quadratic size and select by an additional linear OR of conjunctions. The level and bin selections, omitted counts and conflict tables fit the same $O(P^4)$ price per $b$. The total number of proposed values of $b$ is at most the number of pieces plus the sum of the lengths of their local lists of flags, still $`O(P/\ell)`$. In particular the two lists of indices do **not** multiply in the selector. This proves the same (17)–(18) for the union of these tests and the original rank catalogue. This version allows ranks after additional pins and dependent draws within its stated total condition.

## A surviving negative

For the geometric pieces choose the occupation constant small enough to localize one further disjoint switch piece of linear scale by the [same averaging](../l3-many-levels/switches.md#tests-in-disjoint-rank-groups). Keep it **outside** the monitors. Take a moving deletion there, use the [residual pin](fusion.md#a-sweep-wholly-inside-the-remaining-promise) outside all pieces, and place coherent singleton rows on all monitored pieces. This is in $`V\cap Z`$ by the same local solvability and pin proof. Every monitor passes by local row safety, including the extra guards. Hence it lies in $Z'$. In the other direction a moving deletion **inside** one monitored layout under (12), with the pin outside, is in $`V\cap Z`$ and excluded from $Z'$. These examples also explain why this extension on installed words makes no claim of downward coverage on all their subwords.

[Filter.lean](Filter.lean) proves the local survival implication, forced-address rejection, sign consistency and a rank comparison step. [filter.py](filter.py) checks 43,264 cases of paired data, including 40,560 malformed proposals, 243 forced projection cases, 41,553 comparable star pairs, 1,404 clipped signals and 2,574 omitted counts. Two overbroad proposals miss a negative even with valid signs and coverage, and 1,152 nonunique projection cases pass without a joint row. The proof uses both the precise proposal and uniqueness on the installations. The physical claims, propagation induction and asymptotic transfer are hand arguments. No independent verdict is asserted.
