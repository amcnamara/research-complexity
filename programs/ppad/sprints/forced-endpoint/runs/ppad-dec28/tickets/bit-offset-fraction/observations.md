# How many logical sites can an adaptive test reach?

Fix a deterministic test, including its proposed bit and its **entire** word. It uses at most $`q=2^{-16}nj`$ probes to individual printed bits and vertex labels together, even counting preprocessing. Its next address, choice of data source and acceptance rule may be arbitrary functions of the history. The test can know the family and every fixed wire. We make no uniformity or time assumption here.

Use the [stretched layout](layout.md) and [storage](storage.md). Fix **all** the original current values. Sample the geometry controls independently as specified, the control encoding conditional on the control vector, and the raw table independently. For this one tree the control probes can equivalently use an independent array of fair bits by the projection result, always reusing a previous answer at the same bit. Each table entry has a string of $`3L`$ independent uniform $a$-bit words. A corridor uses $`2L+1`$ of these words in fixed order, each shifted by its edge's displacement. Reversing the order when approaching from the other end does not change their law. The entry index can be shared by many corridors.

**Claim.** There is a simulation with the same replies up to stopping, using the logical state of at most $m$ hubs, that stops early with probability at most

```math
 \epsilon=2^{-3j^2}
```

for sufficiently large $j$. On stopping, return rejection. The bound holds separately for every fixed test and every choice of the original field. In particular the simulation may fail on rare inputs. We will pay for this once for **each word** in the completeness analysis.

## Recording exposures

Identify all repeated copies of a given type. Across both types there are fewer than $`8R^2`$ possible neighboring edges. These edges include every possible corridor, even when the corresponding logical port is absent.

Expose the inlet hub initially. Exposing a hub gives the simulator its coordinates and logical state. Open every still unopened incident edge by obtaining its table index and displacement. These are internal records. The test still sees only the requested bit or ternary label. When an edge has exactly one exposed endpoint, order its internal positions $`1,\ldots,2L+1`$ starting at that endpoint. The known endpoint is position zero.

Use the following rules, including on blank regions with a potential hub or corridor. Equality always means equality of a box coordinate with the corresponding single track coordinate, without first requiring the point to lie within the finite segment. For a vertex use [the fixed incident box rule](layout.md#corridors).

1. In an unexposed central square, test equality with either hub coordinate. In an unopened corridor, test equality with either endpoint's transverse coordinate or any of the $`2L+1`$ internal positions. A match is an **unsolicited discovery**. Expose the hub or both endpoints, respectively. Without a match the label is $2$.
2. In a corridor with just one exposed end, first test equality with the other endpoint's transverse coordinate. A match is also an unsolicited discovery and exposes the other hub. Otherwise record all matching internal positions. A match at position $`2L+1`$ exposes the other hub even if the corridor is unused. This is called a traversal. It may be a lucky shortcut.
3. With the required hubs exposed, use the actual segment rule. If one endpoint remains unknown, its final segment does not match and the adjacent internal position did not match either. No state or coordinate of that endpoint is needed. The known endpoint supplies the orientation and existence of the port. With no exposed endpoint and no match, or outside all possible tracks, only public information is needed. The external inlet uses the initially exposed hub.

Exposures are permanent. Stop at the first query that would bring the number of hubs to at least $m$, counting the initial hub. For probability estimates allow the record of that query to finish, with at most $`m+1`$ hubs. There are then at most $`5m`$ distinct opened edges and at most $`16m`$ hub and edge keys in total. For the stopped simulation there is no need to obtain the logical states that would cause stopping.

## Discoveries away from exposed sites

Merely conditioning on every earlier **failed** equality could destroy limited independence. Instead use a list of probe numbers at which unsolicited discoveries should occur. At these times act as if a discovery occurred and expose the indicated keys. At all other times suppress checks against unopened edges and unexposed hub coordinates. A query at which discovery is prescribed must have one of the three eligible forms, or the run of this list can be discarded. For an edge with one exposed end, keep testing its internal positions normally. Use the fixed default for suppressed matches until activation. If a hidden hub is then activated by the last inner position, the simulator can use the actual coordinates to finish that reply. On a true list this procedure agrees with the original through stopping.

For the first $`s=4j`$ discoveries consider a fixed list of $s$ times. Fix the raw table, simulated control replies and current fields. For this estimate only, check that the scheduled equalities actually occurred when opening the new keys. Ignore all unscheduled failures, including any after the last scheduled time. Each next scheduled test concerns fresh keys. Previously opened keys fix the next address, and the passive suppression queries used no unopened key. Even a traversal exposes its new hub using only information on the already opened side. The $`16m`$-wise law therefore suffices.

For a central square each coordinate is uniform on $A$ possibilities. For an unopened corridor the fresh displacement makes every individual internal word uniform even for the fixed table and even when another edge uses that entry. Endpoint offsets are fresh as well. By a union bound the conditional cost of a scheduled equality is at most $`(2L+3)/A`$. No independence between positions in this same test is required. Consequently

```math
 \Pr[\text{at least }s\text{ discoveries}]
 \le \left(\frac{5qL}{A}\right)^s\le 2^{-48j^2}.
```

For the rest take a fixed list of fewer than $s$ times, **without checking any** of its equalities or failures. We may union over at most $`(q+1)^s\le 2^{8j^2}`$ such lists by padding. This step separates control of the many missed probes from the estimates within opened edges. There is no union over proposed words yet.

## Which traversals can be cheap?

For the run with a fixed list, exposing fresh keys at each step has the same distribution as assigning independent offsets, indices and displacements when first needed. Indeed each fixed history uses at most $`16m`$ evaluations of the geometry polynomial. It may be reproduced by exposing whole keys even when only part is used. The table and simulated control replies are independent of these keys. We bound three exceptional types of traversal.

**Repeated indices.** At each opening the chance of an earlier index is at most $`5m/H`$. This uses only the fresh index, regardless of any value the test learned from the table or whether the edge was chosen adaptively. The probability of at least $`m/16`$ repetitions is bounded by

```math
 \binom{5m}{m/16}\left(\frac{5m}{H}\right)^{m/16}
 \le \left(\frac{400e}{2^{16}}\right)^{m/16}
 \le 2^{-5m/16}.
```

For the first inequality on the right use $`\binom{v}{k}\le(ev/k)^k`$. In the good case discard **all** edges in repeated groups, including their first occurrences. At most twice the number of repetitions are lost, hence fewer than $`m/8`$ edges.

**Directly read entries.** Mark an entry when its $`La`$-th distinct raw coordinate is requested. The number marked is at most $`q/(La)\lt m/16`$. After discarding repeated groups this costs fewer than $`m/16`$ traversals. We can discard them even when the reads occurred after the traversal.

**Guessing an internal position.** Only count edges while they have exactly one exposed end and their entry is unique among opened edges and still below the direct-read threshold. On the query of such a corridor call it a jump if some matching internal position is neither previously matched nor adjacent to any previously matched position. Include position zero among the previous matches. Use the previous set **before** the query even if there are simultaneous matches. Count at most one jump per probe.

For this estimate take internal records that reveal to the analysis the shifted word at position one when the edge opens. On a match reveal the matching positions and their two neighbors when present. The actual labels are functions of these values, the already disclosed data and the equalities. When an endpoint must be opened the previous exposure rules apply. At an earlier nonmatch for one internal position record just the exclusion of the single tested value for that position. The test does not receive these records.

Before a jump a position outside the earlier matches and their neighbors remains uniform on at least $`A-q`$ possibilities. To justify this, defer sampling the table as in [the observation rule](storage.md#exposure-during-a-run-of-the-test). The direct bits before threshold are independent of the logical string. An entry newly used on a unique edge may have already supplied such direct bits. The entry was not used in any earlier open corridor, and tests of unopened corridors were suppressed. Distinct words of that string start independent even given the shift. For a fixed extended history, all prior comparisons involving an unrevealed word were failures of equality at that word. Neither the passed values of other words nor any label condition uses it. Restricting a uniform independent word by these exclusions gives the claim. This argument is forward in time. We do not condition on the entry **remaining** unique or lightly read later. After either condition fails we charge no further jumps there.

Each individual query thus causes a jump with conditional probability at most $`(2L+1)/(A-q)`$. Choosing times for $`m/16`$ such jumps gives the bound

```math
 \left(\frac{q(2L+1)}{A-q}\right)^{m/16}
 \le 2^{-12jm/16}.
```

A surviving traversal without a jump must have matched **every** internal position. Starting at zero, the farthest match can extend by at most one per query, and the set of reached positions stays an initial segment. This remains true when approaching from the right or top.

## Counting complete traversals

If stopping occurs outside the exceptional events, there are at least $`m/2`$ traversals of distinct entries with all internal positions matched. Indeed one initial hub and at most $`2s`$ discoveries of hubs by the list, fewer than $`m/8`$ repeated-group traversals, fewer than $`m/16`$ extensively read entries and fewer than $`m/16`$ jumps account for at most $`m/2`$ hubs for large $j$. Each traversal opens only one new hub. The list can designate an unsolicited pair of endpoints but never more than two hubs per time.

We now count over original transcripts, dropping all restrictions on which entries the test tried to see. Fix the geometry keys, current fields and simulated control replies. The raw table is still independent uniform **before** the transcript. Each test has at most $`3^q`$ reply strings after padding halted transcripts. A fixed reply string specifies all query addresses because the tree and word are fixed. No silent internal record was given to it.

Choose an ordered list of $`m/2`$ edges with distinct indices in at most $`(8R^2)^{m/2}`$ ways. For each edge take its first $L$ internal positions in the **canonical** orientation. For each such position the reply string permits at most $q$ word values that match at a queried location. This holds even when the queried location appears in a translated repetition. Each query gives a single candidate value for that position by subtraction of the band offset and reversal of the fixed XOR. There are $`mL/2=n/2`$ independent uniform words involved. Consequently the probability is at most

```math
 3^q (8R^2)^{m/2}\left(\frac{q}{A}\right)^{n/2}
 \le 2^{-5nj}
```

for large $j$. In fact $`\log q\le2j`$ and $`m\log R=o(nj)`$. We do not assume each successful match immediately discloses a whole word to the actual test. The proof uses only the fact that some addressed coordinate equaled it. This last bound works even on the union of all true lists, since existence of these equalities is a property of the addresses and the table.

Combining the bounds, the probability of stopping is at most

```math
 2^{-48j^2}
 +2^{8j^2}\left(2^{-5m/16}+2^{-12jm/16}\right)
 +2^{-5nj}
 \le 2^{-3j^2}.
```

Here $`m=2^{j/4}`$ eventually exceeds every fixed multiple of $`j^2`$. This proves the claim. The number of true current probes before overflow is at most $`4m`$ by [the four-side rule](layout.md#what-stays-public-and-what-varies). The simulator can fix all noncurrent data in advance for a soundness analysis. The probability calculation was for each individual actual word, with every printed bit probe and all setup included.

## Verification scope

[Progress.lean](Progress.lean) formalizes the initial-segment argument and the accounting that converts exceptional openings into many complete traversals. [exposure.py](exposure.py) checks the suppressed-discovery argument, adaptive jumps and numerical scales on finite controls. The full conditional distributions, the treatment of identical copies and the construction of the current-query tree are hand arguments.
