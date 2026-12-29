# What a raw answer must reveal

Use the [three laws and promise](result.md#promise). Here we derive statements about transcripts from validity on promised inputs. Later probability estimates use these statements even when the transcript includes setup, arbitrary shared information computed from it and a complete answer check.

## The auxiliary top

Set $`M=4(p+r+1)`$ and $`n=8r+3`$. We have $`L\gt 3M+2`$, $`d\gt n+1`$ and ample room in $Y$ for $`2n-1`$ columns of tiles. Use east-facing assemblies in $X$ at group rows $`2+3i`$ for $`0\le i\lt M`$, numbering northward from zero. Reserve the region of each such group and the same height interval in $Y$. The closed regions are disjoint. All are away from the pin.

On a control or reference sample a switch at $i$ adds two unmatched outputs in east slots zero and one of the reserved assembly, and a single-entrance tile in $Y$ for each. Preserve all earlier matches. The lower charges change from $`(1,0)`$ to $`(-1,2)`$. Only $X$ has a mixed triple. The switch has support inside its reserved region.

Use the [separate supply](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/geometry.md#with-and-without-a-supply). In $A$ put $`0,1`$ at $`(2S-S/2,S+S/2)`$ and the next vertex northeast, surrounded by $2$. These give two opposite full faces on the same diagonal. Supply the lower face. Use $M$ upper slots, pairs of side-$`108`$ seam tiles in tile rows $`2+3i`$ from the bottom of $`A,B`$. Activate one or three slots, all pointing east for red or all west for blue. Their terminals give negative faces on the departing side and positive faces on the receiving side. This keeps the supplied box pure with odd parity. All upper slot supports are disjoint, avoid the supplied pair, and lie away from the lower modifications. All full faces have southwest colour zero.

On each lower layout in this argument the upper direction is chosen to agree with its decision, so the half signs agree and the decision is unchanged. Keeping the supplied pair but using zero slots gives an **auxiliary** input violating the promise. Keep the same public data. The following replay argument adapts [the earlier singleton and triple test](https://github.com/amcnamara/research-complexity/blob/17733124413d2f05e74aa6a707547cc5578e0124/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-logarithmic-raw/result.md#changing-the-decision-away-from-a-transcript).

Extend the deterministic computations to all transcripts within their budgets, choosing fixed defaults on impossible ones and normalizing invalid proposals to self. Use the same extended proposal maps in every check. In particular a complete check reads both incidences of the graph actually defined by the maps. On the auxiliary boards each such sequence of observations up to the budget is realizable on a legal completion by avoiding the observed slots. Setup and source validity on the auxiliary input follow because any failure persists on adding one unused slot in the correct direction. Every query excludes at most one slot. At a raw answer on the auxiliary input the number of accepted words must equal the indicator that its initial vote differs from the lower decision.

* A spurious acceptance or two simultaneous acceptances replay with the raw transcript on a legal unused singleton since $`p+2r\lt M`$.
* Suppose an acceptance is needed and absent. For each singleton outside the raw observations choose an accepting word there. Each verifier must read its own slot to avoid succeeding on empty. Among $`b\ge M-p`$ such slots two verifiers miss one another's slot since $`br\lt\binom b2`$. They replay on the same doubleton. Their words must differ because the two deterministic transcripts read different members of this pair. A third slot missed by both verifiers and the raw transcript then gives two acceptances on a legal triple. No correctness on a doubleton was used.

On either control law every answer on the auxiliary input **votes blue initially**. A red vote would need a successful flip. Choose a lower switch and an upper red singleton missing the at most $`p+r`$ joint observations. The answer would still give blue on that promised red input.

On $Q$ sample a uniform switch and independently a uniform red singleton. Each blue raw answer on the auxiliary input replays with probability at least $`1-2p/M\ge 1/2`$. Every replayed name requires correction on the resulting legal red input. Linearity over distinct names gives (2) of [the main argument](result.md#three-distributions-inside-the-named-box). This argument does not need all transcripts to survive together. For short circuits the same comparison first bounds an expectation on dense red inputs, with [a constant loss in transfer](access.md#transferring-the-inequality).

## Forcing a site

Fix a blue raw answer transcript on either control law. Expand each label using a fixed tile owner and the [at most four candidate terminal records](packing.md#a-rectangular-router), including absent candidates. For a straight extension one presence bit suffices. Resolve each record into presence or absence in the corresponding bank, and for matched records also the mate's presence and the specified pair at the router. Record any unmatched constraint there as well. Merge repetitions. There are at most $`12p`$ individual observations of statuses, pairs and unmatched terminals in total. Include the constant pin and wall data when needed. All these facts are joint requirements. Preserving them is sufficient to reproduce the transcript.

Partition the requirements by the place of the **factor**, independently of which end supplied the information.

* An edge owns its two bank status lists. At each tree vertex include its parent edge, including the neck at the root. Thus a child status implied by a match belongs to the child.
* A router owns the specified pairs and unmatched requirements at that router. Assembly matches and intergroup statuses are global.
* A site owns the entire subtree starting at that site, including its parent edge. A site is **forced** if these requirements cannot be realized with all its leaf values zero, using balanced matches and the prescribed zero-load counts. This depends only on the transcript.

On any control producing the transcript every forced site must be charged. We show there is at least one.

## The detour

Suppose there is none. Realize all site subtrees at zero load simultaneously. These are disjoint, and all statuses required by a higher match have already been included. Give the rest of the tree zero loads. Above the sites, each bank at baseline has at least $`B_0`$ present and $`B_0`$ absent positions. All lists of required statuses fit. At each higher tree router the specified pairs are a consistent partial bijection, with no unmatched requirements since these routers were balanced on the control. Complete the matching arbitrarily on the remaining equal sets. Pair identities at opposite ends of a connecting edge are independent once statuses agree.

Choose a reserved region untouched by the $p$ physical probes. At the global level set the group adjacency loads to zero except for one unit north along the east column from the pin assembly to that row. At the chosen assembly let the unit leave $X$ via east slot zero into $Y$. Every assembly is balanced, including the pin assembly. Complete the statuses and matches as above since the changed counts are within one of baseline and no old unmatched constraint exists at assemblies. The new seam terminal is outside the transcript. All old observed records are preserved. In particular the new matching need not be a modification along any path of the old matching.

In $Y$ use [the permutation band](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/geometry.md#testing-a-return-in-the-band) with **one tile per cell of the band**, bottom row aligned to east slot zero. The next $n$ east slots are consecutive and lie in the reserved region. Take a permutation $F$ of $`0,\ldots,n-1`$ and store the inverse positions $`I(j)`$ for $`1\le j\lt n`$. Allow a deletion of an ordinary symbol $j$ by setting $`F(I(j))=0`$ and then $`I(j)=n`$, or instead a return by changing the original zero to $n$ with all inverses unchanged.

Place $`a_0`$ at column zero on the bottom row receiving the incoming unit. Place $`a_i,b_i`$ at columns $`2i-1,2i`$ for $`1\le i\lt n`$, with a permanent west step from $`b_i`$ to $`a_i`$. If $`F(i)=0`$ stop at $`a_i`$. Otherwise go up from $`a_i`$ to row $`i+1`$ relative to the bottom. For an ordinary symbol go horizontally to column $`2F(i)`$ and down to $`b_{F(i)}`$. For value $n$ instead go west into east slot $`i+1`$ in $X$. Leave that return input unmatched, keeping every other assembly record fixed. In particular the detour before any return, including the output in slot zero, is fixed independently of the table.

Distinct verticals have separate columns and each positive row has at most one horizontal. Crossings contribute no full face. A label in $Y$ needs at most the column's forward or inverse record and the row's forward record. In $X$ only the potential return **records** vary, each determined by one forward entry. The fixed list bound gives at most four table reads per label there. All variations miss the frozen raw transcript.

| Lower layout | Ports of $X$ in, out | Ports of $Y$ in, out | Faces in $X$ | Faces in $Y$ | Decision |
|---|---|---|---|---|---|
| Control or reference | $`1,0`$ | $`0,0`$ | net $`+1`$ | none | Blue |
| Switched | $`1,2`$ | $`2,0`$ | net $`-1`$ | $`+,+`$ | Red |
| Permutation | $`1,1`$ | $`1,0`$ | none | $+$ | Red |
| Deletion | $`1,1`$ | $`1,0`$ | none | $`+,+,-`$ | Red |
| Return | $`2,1`$ | $`1,1`$ | $+$ | none | Blue |

For a deletion the uncovered $`b_j`$ contributes the negative terminal. In every neutral box all terminals are matched, so it is actually empty. In particular all legal completions obey the occupied-box condition even though a zero signed sum alone would not guarantee it.

## Exchange

By auxiliary replay the fixed blue answer needs exactly one accepting word on each permutation and deletion, none on a return. Use the [symbol exchange](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/exchange.md#exchange-among-several-controls). Each successful test on a permutation must read its forward zero position to detect a return. Swap zero and $j$. Deleting $j$ gives the same table from either permutation. If neither test on the two permutations touches its own forward $j$ position or the inverse of $j$, both replay on this deletion. Their words must differ, since among the two exchanged positions each reads only its own zero. That contradicts uniqueness.

A test touches at most $`4r`$ ordinary symbols. For each fixed $j$ the swap is bijective on permutations. Counting the required touches on both sides gives $`(n-1)n!\le 8r n!`$, impossible for $`n=8r+3`$. This proves the forced-site assertion for every raw answer on the controls.
