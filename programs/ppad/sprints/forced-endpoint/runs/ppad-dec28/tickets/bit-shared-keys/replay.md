# One exact endpoint for each certificate with shared bottom replies

**Candidate for [promise](../../../../../../OBLIGATIONS.md).** Yes, even bijectively. Use the [three-tier conventions and count](parity.md#what-counts-as-one-answer). One deterministic polynomial-time printer produces an ordinary exact graph with a strict zero source and at most two inputs per proposal bit. Its nonzero endpoints are in bijection with **all** consistent outer certificates. Fixed coordinates give the full padded certificate, and the first bit is its supplied label $C$. The other direction is computable in polynomial time. The bijection holds on mixed inputs as well. The colour promise only restricts the image to one side.

There are two levels of search gates. Bottom graphs are ordinary. Each child replies with the entire exact certificate including the bottom replies. One table for each tier, indexed by the whole typed query string, serves the entire outer verification. Evaluations use the joint circuit in full in a fixed gate order. At each tier the verifier checks $`x,S(x),P(x)`$ including repeated visits and unused gates. We require $`P(0)=0`$, $`S(0)\ne0`$, $`P(S(0))=0`$ for every consistent choice at each tier. There is no promise on child colours, no randomness and no requirement to share choices between two different outer certificates.

The [signed count](parity.md#marginalizing-unused-choices) gives mass one already for the actual certificates. Its sign for a shared bottom key occurs only once. To realize this cancellation by local pairings, give each fresh key a signed trial in one interleaved list. The difficulty is that a match can change which child makes the first request for a key. Keeping that child's private list of replies intact would give the wrong replay.

## Testing a trial

Use the exact port test of [the preceding result](https://github.com/amcnamara/research-complexity/blob/24cf9a1ede039aa24c772ec8edbef9878ee994f7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-consistent-histories/histories.md). First fix complete choices for all lower gates. There is a trial $`+x`$ at every name and a trial $`-x`$ at every nonzero name.

1. Compute the joint row at $x$. For $`+x`$ compute the row at $`S(x)`$ and test $`P(S(x))=x`$. On success match to $`-S(x)`$. For $`-x`$ compute the row at $`P(x)`$ and test $`S(P(x))=x`$. On success match to $`+P(x)`$.
2. Only on failure evaluate the other neighbour as the third row and test the other equation. If both fail, match to the opposite sign at $x$. If just the first test fails, leave this trial unmatched.

A successful forward check cannot arrive at zero, by the source equations. The trial $`+0`$ always matches on its first test. Matched trials have opposite signs and are mates in both directions. A mutual edge reads the two rows in opposite orders. An isolate reads the centre followed by both neighbours with their order exchanged. These rules cover loops and coincident positions too. In particular a match uses exactly the same **set of rows** from either end. Each nonzero endpoint has just its failing sign unmatched, positive at a sink and negative at a source. Its three evaluations are the prescribed three positions up to order. Recover the record by ordering the two neighbour visits as successor then predecessor. No extra check of a fourth row, even at a failed port, is involved.

The [fixed-choice Lean check](https://github.com/amcnamara/research-complexity/blob/24cf9a1ede039aa24c772ec8edbef9878ee994f7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-consistent-histories/Ports.lean) applies at each tier. We must still show that the same lower choices are available at both ends of a match.

## What a history records

Start with empty child and bottom tables. Request the signed outer trial, then simulate its test. Whenever evaluation needs a search reply, proceed as follows.

* On a hit use the complete stored reply. On a miss request one signed trial of that key. Consume it **before** running its test. A child test uses the very same bottom table as every earlier sibling.
* A match at **any** tier stops the entire process immediately. This can leave an unfinished child or outer evaluation. An unmatched bottom trial supplies its name. An unmatched child supplies its name and the full three-row record, with every repeated bottom position restored. Cache each such completed reply with its signed trial. An unmatched outer trial ends with an answer and its full record.
* If the next required field is missing, stop at a request. The empty history requests the outer trial. Reject any illegal field, unread field at a stop or noncanonical encoding. In particular, only the demanded signed trials in their order of first use are stored. No extra copy of a table or a guessed execution trace is part of a history.

Replaying determines the type, key, width and location of each field from its strict prefix. Every strict prefix of a valid list stops at a request. Conversely **every** legal trial at a request extends the list to a valid list, because on reading this field the simulation can run to a stop or the next request with nothing unread. A request inside a row needs no guess about how the row ends.

For the proofs, extend all completed bottom replies to a choice $f$. Each completed child test stays unchanged under every such extension by induction over its row evaluations and gates. Its endpoint therefore stays valid with the same sign. Choose child names $g$ extending the completed ones for this $f$. The [extension argument](parity.md#marginalizing-unused-choices) works even with a partially tested child. It assigns no obligation to use that pending trial as a reply. The caller has not received its result. The signed trial being tested need not be an endpoint.

## Reversing a match

Save the keys and signed trials reconstructed by replay. Only keys reached in this history are available to the circuit. The following arguments use complete choices solely to prove that this finite information suffices.

**Bottom.** Replace the last trial by its mate. The strict prefix requests the same key and both tests stop the process there.

**Child.** Keep the prefix strictly before this child's trial. It fixes the request and a set $`D_0`$ of bottom keys with replies already cached from earlier children. The remaining fields are this signed child trial and its fresh bottom trials, all of the latter unmatched. Replace the child trial by its mate. Begin its test with exactly the prefix table. At each new bottom request append the signed trial found by key in the saved suffix. Do not mark that key as seen until requested.

Under $f$ the two tests at this match evaluate the same rows. In each such row, the first gate inputs agree on the two runs and each subsequent input agrees once the earlier replies do. Thus the union $B$ of bottom keys across these rows is the same. Both suffixes need exactly $`B\setminus D_0`$. In particular a previous sibling's key gets no second trial. Induction through the new test now justifies every lookup in the saved data. The new test stops at the reverse match before returning anything to the outer caller.

**Outer.** Every requested child completed. Replace the outer trial by its mate and replay with both working tables empty. Supply each newly requested trial by its typed key in the saved data. To see why the union is preserved, fix $`f,g`$ as above. The mate evaluates the same full outer rows in a possibly different order. The gates of any one row therefore request exactly its old sequence of child keys. At these choices expand **each occurrence** of child key $q$ into a block consisting of its typed child key followed by the bottom keys in the signed test of its chosen name. This block is fixed by $`q,f,g`$, independently of where or when the child was first encountered.

Concatenate these blocks in row order and retain just the first occurrence of each typed key. This gives precisely the sequence of fields after the outer trial. Indeed, a repeated child contributes nothing because every bottom key in its block was already encountered in its first test. A fresh child contributes its own trial followed by just those bottom trials absent so far. The union of the blocks is unchanged by reversing the outer match. Consequently even a bottom trial that moves to an earlier sibling is available. By induction the saved trials give the very same completed child replies as under $`f,g`$, including the verifier order inside each one. The simulation reaches the reverse outer match with every saved key used.

In all three cases only the matched trial changes sign. All other signed fields are retained, possibly permuted. First-use order is deterministic given the starting trial and the saved choices. Reversing twice restores the full list. The argument requires equality of the key sets on matched histories, including those off the source path. Equal sets just on answers would be insufficient.

[Replay.lean](Replay.lean) formalizes the replay step for a finite adaptive tree of reads. Under fixed choices `same_union` gives the expansion property. In `replay` the old prefix and the fresh keys from the first test suffice to run the second test with equal key support. The lists of fresh signed values are permutations and their sign products agree. The tree is a mathematical description of bounded evaluation. The printer does not expand the tree. Establishing the row and block hypotheses for these nested tests is the argument above.

## Turning the lists into ordinary vertices

Let $`\chi`$ be the product of all field signs, including the matched trial if present, with empty product one. The two incidences follow [Hajiaghayi v1, Algorithm 2](https://hexagonmath.org/pdf/2612.06984v1#page=7), with the match operation above.

| Incidence | Partner | Direction at the current list |
|---|---|---|
| First, nonempty | Delete a last $`+0`$, otherwise flip the last sign | Incoming for $`\chi=1`$, outgoing for $`\chi=-1`$ |
| Second, request | Append the requested $`+0`$ | Outgoing for $`\chi=1`$, incoming for $`\chi=-1`$ |
| Second, match | Reverse the match | Same as at a request |
| Second, answer | Absent | None |

The empty list lacks its first incidence. The prefix property proves that a final sign flip is legal regardless of what the changed test would do next. It pairs first incidences and negates $`\chi`$. Deletion and appending pair a first with a second incidence and preserve $`\chi`$. Reversing a match pairs second incidences and negates $`\chi`$. Each rule is reciprocal with the required directions. If the same two vertices meet twice they form a directed two-cycle.

Encode the empty list as zero. Use the outgoing neighbour as successor and the incoming neighbour as predecessor. Use self on a missing side and two self proposals at every invalid word. Zero has predecessor zero and a mutual edge to the singleton $`+0`$. At every answer exactly one side is missing and the other leads to a distinct vertex, so the self proposal fails precisely its inverse check. All other nonzero words are balanced. This argument applies component by component, with no restriction to reachable histories.

**Bijection.** An answer list yields a consistent certificate by construction. Given any such certificate, recover its keys and signs by its prescribed evaluations. Start with the unique failing sign at the outer name. Supply the unique failing sign and name at each first visit to a child or bottom key. At an unmatched trial the port test visits the same three rows as the verifier. Induction from the bottom tier recovers all replies, with no extra keys. This gives an answer list and is forced field by field in any preimage. The resulting endpoint has sign $`\chi`$, the product in [the count](parity.md), which can differ from the original outer sign. In the fifteen-record example every outer answer is a sink but seven history answers are sources.

**Readout.** For a literal projection, embed each history word $v$ as $`(h(v),p(v),v)`$, where $p$ is its canonically padded certificate on answers and zero elsewhere, and $h$ equals $`C(p(v))`$ on answers and zero elsewhere. Use the embedded proposals on the image and loops off it. The source stays zero and every edge in the image is preserved. One may omit $p$ if a polynomial-time decoder suffices.

## Uniform cost

Let $`n,a,b`$ bound outer, child and bottom name widths respectively, using $n$ for the actual outer width. Let $g$ bound the number of child gates per joint outer row and $h$ the number of bottom gates per joint child row. Use fixed public slot widths and prescribed zero padding. The full certificate takes at most

```math
L=n+3g(a+3hb)
```

bits in this format. Any type-specific layout is recovered from its queries. Take $`D=3g`$ and $`E=3hD`$. There are at most $D$ fresh child and $E$ fresh bottom trials, including any matched last trial. These bounds also allow the next field at any request. Each tier visits at most three rows per trial. Smaller supplied bounds on distinct keys suffice if they hold on **all** such prefixes and stops.

Keep the outer field, a nonempty flag, and separate counted arrays of child and bottom signed names in their respective orders, zeroing unused bits. Demand determines the interleaving during validation. Require all fields consumed at the stop. The last field for the first incidence is the last one consumed in this simulation. Including the length counters, the width before embedding is

```math
O\bigl(n+1+D(a+1)+E(b+1)\bigr).
```

The embedding adds $`L+1`$ bits. Repeated positions can cost space in the readout even when they take no new trial.

For an explicit loose circuit bound let $`N\ge2`$ bound the outer description including all pins and widths, the label circuit, and the sizes of any single explicit child or bottom description and its key. Names, keys and local gate counts are each at most $N$. An explicitly wired query carries its description on its pins. If using another polynomial encoding, include the polynomial time and space for decoding a single key and its layout in $N$. Use fan-in two with unrestricted reuse. Then $`L=O(N^3)`$.

A replay has $`O(N^2)`$ possible row visits across all tiers, including bottom tests. Reserve $`O(N^2)`$ records of $`O(N^2)`$ bits each for keys, trials, completed child replies, row data, output positions and scratch. One child reply fits in a record. A lookup, selection, copy, conditional update or comparison of a constant number of records takes $`O(N^4)`$ gates by a full scan with binary gates. With the same bound one can compare a key with every saved key and select its record. Allow $`O(N^2)`$ such operations per row, enough to scan its description, evaluate each explicitly wired gate by indexed reads, handle each request and copy replies including repeated positions. A stack of fixed depth resumes suspended rows, with counters and stop flags. Bound every loop by its public cap even on malformed words. This gives $`O(N^4)`$ operations. Validation, finding a mate, reordering, and computing the embedded names of both neighbours take a constant number of replays. The resulting joint ordinary circuits have input width plus gate count $`r=O(N^8)`$ and description length $`O(N^8\log N)`$ with fixed-width indices. All arrays and scans can be printed deterministically in polynomial time without recognizing the semantic promises or enumerating complete choices.

For fixed locality apply the [two-input construction](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md) with the first bit as label. Its [independent review](https://github.com/amcnamara/research-complexity/blob/aa590aa95730184a9e502180db0488ef9d6131aa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-two/review.md#source-projection-and-printed-cost) covers this last transformation. It preserves every ordinary answer bijectively with orientation and label, provides a coordinate block recovering the embedded input, and preserves the strict source. The final width is $`O(r)`$ with $`K=2`$ and $`O(r\log(r+1))`$ printed bits. Each proposal bit reads at most two inputs. The number of outputs reading a given input is unrestricted.

**Cost of covering the records.** For each width $`w\ge3`$ pair each even blue name to the next odd name by one directed edge, loop every red name and use self on missing sides. There are $`2^{w-1}-1`$ nonzero endpoints, all blue. Use this graph at each tier. Each outer row asks the same $`d\ge1`$ distinct tagged children and each child row asks the same $`e\ge1`$ distinct tagged bottom keys. Their answers are unused by the pointers. The tags distinguish inputs even when the graphs coincide. There are exactly

```math
(2^{n-1}-1)(2^{a-1}-1)^d(2^{b-1}-1)^e
```

consistent certificates because every choice is observed and each bottom key is shared by all children. Even surjectivity requires $`\Omega(n+da+eb)`$ bits of vertex state by counting, including room for a separate source. The compact history width attains this order with the safe caps $`D=d,E=e`$ before the optional payload and locality conversion. The bound concerns state width, with no claim about the time of a colour separator.

## Reversal tests

Run `python3 -B audit.py` here. It enumerates completions of two fixed finite examples and constructs the expected records by the literal three-row schedule. Independently it registers all signed trial histories, checking that a common prefix always gets the same event, every request has all legal extensions, every last field was demanded, all mates are reciprocal with the right signs, and the answer lists give exactly the expected certificates without duplication. It also forms both proposals on every valid list and tests the two inverse equations directly.

| Case | Valid lists including root | Requests | Bottom matches | Child matches | Outer matches | Answers |
|---|---:|---:|---:|---:|---:|---:|
| [Opposite orders](parity.md#opposite-orders-with-a-conditional-overlap) | 5,643 | 414 | 4,116 | 1,008 | 90 | 15 |
| With isolates and detached paths | 67,021 | 4,468 | 50,652 | 11,258 | 586 | 57 |

Match counts are numbers of lists, counting both ends. In the first case the outer trial $`+0`$ first sees $A$ at $`+1`$, then $`\alpha`$ at $`+4`$ and $`\beta`$ at $`-5`$, then $B$ at $`+1`$. Its mate starts with $`-1`$ and sees $B$ first, then $`\beta`$ at $`-5`$ and $`\alpha`$ at $`+4`$, then $A$. Keeping the old bottom order would give $`\alpha`$ the value $5$, causing $A$ to request $`\gamma`$. The supposed mate would be a request. In $30$ outer match histories at least one key changes the child that first reads it.

The second case in [the code](audit.py) adds a fourth bottom key, dependent child endpoint sets, repeated calls, a cycle, isolates with different neighbours, and optional detached edges. At outer $`+4`$, child $B$ at $`+4`$ can first consume $`\beta,\alpha`$ at $`+4,+4`$. Child $A$ at the isolated trial $`+1`$ then sees $`\alpha`$ again and needs fresh $`\delta,\gamma`$ at $`+4,-5`$. Its mate $`-1`$ needs $`\gamma,\delta`$ at $`-5,+4`$, keeping the entire $B$ prefix intact. There are $6318$ child matches reordering bottom keys, including $4860$ after a sibling, and $270$ outer matches changing a key's first child. The $495$ complete choices with marked endpoint give $57$ distinct records, with $29$ positive and $28$ negative signs. Outer names $`4,5,6`$ occur $`45,6,6`$ times respectively. The first bit is constant red and the low bit gives a mixed control.

Run Lean 4.19.0 from the repository's `lean/` directory on [Replay.lean](Replay.lean) and [Mass.lean](Mass.lean) by relative path. The replay declarations use `propext` and `Quot.sound`, with `Classical.choice` also used by `replay`. The formal lemmas and finite checks leave the nested graph argument, uniform compilation and composition for independent review. [Source comparison](sources.md) separates the claim from earlier elimination and projection results. No claim is made for growing depth, arbitrary proof padding or an unrestricted time lower bound.
