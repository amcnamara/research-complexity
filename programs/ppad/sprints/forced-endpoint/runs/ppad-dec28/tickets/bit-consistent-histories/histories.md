# Encoding every consistent verification as an exact endpoint

**Result for [promise](../../../../../../OBLIGATIONS.md).** A change of graph permits a uniform polynomial-size reduction from consistent to independent replies. The new graph needs no search gates. Its nonzero endpoints project **onto** all legal consistent certificates, including disconnected components and both colours on mixed inputs. For the exact verifier below and exact inner endpoint gates with their natural encodings, the projection is bijective. No inner colour promise is needed.

This adapts [Hajiaghayi v1, §4, Algorithm 1 and Lemmas 4–5](https://hexagonmath.org/pdf/2612.06984v1#page=6). That source already gives the polynomial many-one reduction for the permissive problem. We pair the two failed ports of an isolate during the outer test itself. This avoids auxiliary keys on exact answers. We also account for valid replies missed by a general decoder. The [common-state bound](rows.md) concerns implementations retaining the old rows.

## Interface and conclusion

Let $J$ be a joint Boolean circuit on $`n\ge1`$ bits returning $`S,P`$. A gate asks a string $q$ and receives a full reply of fixed width for that length, valid in a fixed total relation $B$ in PPAD. Use explicit gates and wires and a fixed topological order. Each verification starts with an empty table. Same key means same full reply throughout it. Write $`J_f`$ for evaluation with a single choice function $f$ on keys. Every consistent finite record extends to some $f$ by totality. This fact involves no complexity bound on $f$.

For every $f$ require $`P(0)=0`$, $`S(0)\ne0`$, $`P(S(0))=0`$ for the resulting functions. The exact verifier at $`x\ne0`$ runs $J$ at $`x,S(x),P(x)`$ in that order, in full even on repeated names. It accepts precisely when one of $`P(S(x))=x`$ and $`S(P(x))=x`$ holds. A certificate $c$ records $x$ and the gate replies in that schedule, including repetitions. Keys are recovered by replay. There are no free padding bits. A supplied circuit $C$ reads this certificate. The sole colour hypothesis is that all accepted consistent certificates have $`C(c)=b`$. Taking the first bit of $x$ recovers the original readout.

We construct ordinary circuits with a strict zero source and decoder $`\pi`$ such that, writing $E$ for the nonzero exact endpoints,

```math
\{\pi(v):v\in E\}=\{c:c\text{ is an accepted consistent certificate}\}.
```

Both inclusions hold before the colour hypothesis. The first coordinate of $v$ will be $`C(\pi(v))`$. A caller with zero search gates is a legal special case under independent replies. If a gate is required syntactically, append an unused gate on a fixed unique-reply instance when available. For the reverse **promise** reduction, keep an independently promised instance unchanged. Consistent certificates are an allowed nonempty subset, so agreement survives. This reverse direction need not preserve mixed instances.

## Signed trials for one key

Use a positive copy of every name and a negative copy of every name except zero. Write $`+0`$ for the sole unpaired copy under the operation of changing just the sign. A second, partial pairing matches opposite signs by graph incidences.

* For a strict exact instance match $`+x`$ with $`-y`$ for every mutual edge $`x\to y`$. No such edge enters zero. At each isolated $x$ additionally match $`+x`$ with $`-x`$. Thus unmatched trials are in bijection with valid endpoints. Their signs are positive for sinks and negative for sources. Each test uses a constant number of ordinary circuit evaluations.
* In general fix polynomial maps reducing $B$ to permissive End-of-Line, including the decoder for **every** valid answer. The external premise here is just this fixed PPAD presentation. Use the reduced instance with $`P(0)=0\ne S(0)`$, matching mutual edges only. A forward failure leaves $`+x`$ unmatched, including a possible failure at zero. A reverse failure away from zero leaves $`-x`$ unmatched. Both failures at one name may supply two trials. Decode the unsigned name to a valid full reply. One can replace a syntactically invalid ordinary instance with a prescribed defect by a single-edge graph decoding to that defect.
* A many-one decoder need not be onto. For coverage add a disjoint pair of opposite trials for **every** bit string $w$ of the gate's output width. Match the pair when $w$ is invalid for $q$. Leave both unmatched and decoding to $w$ when valid. Sign change exchanges the two copies, including at the all-zero reply. Neither is the distinguished $`+0`$. A tag and the bits of $w$ suffice. This adds zero net signed weight and makes every legal reply available. Verification is polynomial by the relation hypothesis. It also works for the convention that a legal suffix suffices. Retain the entire output string as the reply.

Use the first option alone for the bijection. With canonical answers, a malformed inner key assigned a single dummy answer may use a single-edge graph. The last option permits coverage even when only soundness is known for the original decoder. It generally introduces multiplicities. These lists are spaces of possible fields in a vertex, never printed in full.

## Why isolated vertices must be paired with care

Choose an outer trial. Evaluate $`J(x)`$ once. For $`+x`$ first check the outgoing edge by evaluating $`J(S(x))`$. For $`-x`$ first check the incoming edge by evaluating $`J(P(x))`$.

1. On success, match the opposite trial across the edge. Starting there evaluates exactly the same two rows with the same replies in reverse order.
2. On failure, evaluate the other neighbour as well. If both checks fail, match the opposite trial at $x$. This is legal because zero cannot fail its forward test. The partner visits the centre and the same two neighbours with their order exchanged.
3. Otherwise return an answer. Exactly one sign at the endpoint reaches this event. Reorder the visits to the prescribed verifier schedule by replay, using the saved table. The set of keys remains exactly the same.

Fixing any extension $f$ justifies these assertions even if the gate inputs depend adaptively on previous replies. [Ports.lean](Ports.lean) proves legality, sign reversal, involution, equality of the queried key sets at a match, and uniqueness and full row coverage at a solution for fixed $f$. In particular one need not first compute new pointers that test isolation at **both** ends of a candidate edge. Doing that could read an extra neighbour of the other end, with new keys absent from the certificate.

## The ordinary graph

A vertex is the empty list or a canonical prefix of signed trials, starting with the outer trial. Simulate its test from the start, reading an inner trial exactly at the first occurrence of each distinct query. A repeated occurrence uses the decoded reply already stored under the **original key**, even if several keys have identical reduced graphs.

* If a needed trial is absent, stop at a request. A supplied inner trial that is matched stops the simulation immediately at an inner match. Otherwise store the signed trial and its decoded reply and continue.
* If the outer test completes, stop at its match or answer. At every stop reject unread fields, invalid trials and noncanonical padding. The empty list requests the outer trial. Every ill-formed name has two self proposals.

Write $`\epsilon`$ for the product of all trial signs in the list, including a last matched trial. The empty list has product one. Use these two incidences.

| Incidence | Partner | Direction at this list |
|---|---|---|
| First, nonempty list | Delete a final $`+0`$, otherwise flip just the last sign | Incoming for positive product, outgoing for negative |
| Second, request | Append $`+0`$ of the requested instance | Outgoing for positive product, incoming for negative |
| Second, inner match | Replace the last trial by its mate | Same rule as request |
| Second, outer match | Replace the outer trial by its mate and reorder the inner trials by replay | Same rule as request |
| Second, answer | Absent | Self proposal on the missing side |

The empty list lacks the first incidence. Use a self predecessor there. Its successor is the singleton $`+0`$ and the latter points back. Any final field was required by its strict prefix. Changing its sign preserves that request and leaves no unread fields. The new simulation ends at a request, match or answer. This sign change is an involution with opposite product. Deleting $`+0`$ is inverse to appending at a request and preserves the product. At an inner match the prefix is unchanged and replacing the last trial is involutive with opposite product.

At an outer match make a fresh working table. On first discovery of a key in the mate's test, append its **same signed trial** from the old table. Under an extension $f$ each full circuit evaluation makes exactly its previous queries, by induction on gate order. The row argument above gives the same union of keys. Thus there is no missing trial or leftover, and applying the procedure twice recovers the original order. The inner factors are unchanged, one per key, and the outer sign reverses. These statements use only polynomially many stored entries even if exponentially many other keys are reachable elsewhere.

Consequently all proposed incidences agree at both ends. Two incidences between the same two vertices form a directed two-cycle. Every balanced list, invalid name and disconnected matched component contributes no endpoint. Each answer has its first incidence and lacks its second, giving an exact endpoint of sign $`\epsilon`$. There are no other nonzero endpoints.

## All outputs, multiplicities and the bit

Every answer list replays to a consistent certificate by construction. Conversely take **any** accepted certificate, extend its key table and start at the unique unmatched outer sign under this extension. Supply, in discovery order, an unmatched trial decoding to each reply when requested. The three row visits use just the certificate's keys, so no other choices enter the list. Replaying recovers that certificate, including all repeated positions. For each distinct key let $`a(q,w)`$ count its unmatched trials decoding to the specified reply $w$. The fibre size is exactly

```math
\prod_{q\ \mathrm{used\ in}\ c} a(q,w_q).
```

Each factor is positive with the extra pairs. With the natural exact inner presentation every factor is one. The same proof inducts through any fixed stack of these exact verifiers, using each child graph with the full child certificate as decoder output. Assume well-formed child instances with the strict source property at every reachable query under consistent earlier answers, or a specified total presentation with those guarantees. Different child verifications have separate tables. At each parent the full child reply is reused. The result makes no assertion for growing depth or one shared table across the entire ancestry.

The empty list is encoded by zero. To expose the bit, embed each word $v$ as $`(h(v),v)`$, with $`h(v)=C(\pi(v))`$ on answer lists and zero elsewhere. The two proposals on the image are the embedded old proposals. Other words loop. These disjoint parts preserve every incidence in the image and create no further answers. This already proves the assertion for ordinary explicit circuits. For fixed locality two, compose with [the projection comparison at 4e43a8b64](https://github.com/amcnamara/research-complexity/blob/4e43a8b64079c63063d0843627fd38cfbc469b86/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/comparison.md#the-projection-in-lees-release), conditional on Lee's Theorem 4.1(1b) and the stated wiring. This last step preserves the answer bijection when present.

## Size and a necessary cost

Let $N$ count the entire explicit caller, gate pin lists, widths, input names and label circuit. Let $g$ count search gates per joint evaluation. In a full exact test there are $3g$ positions. If $d$ keys are observed, $`3g-d`$ positions reuse earlier full replies. At a partial stop include a pending or last matched key in the distinct count. The partial test could be continued with a valid choice at that key, so it suffices to reserve $`D=3g`$ fields or any given safe bound on distinct keys. No recognition of a smaller bound is required.

Let $H$ bound the width of one signed inner trial with tags. Use a nonempty tag for every list other than the root, a length, a signed outer field and zero-padded inner fields. The vertex width before any locality conversion is $`O(n+1+\log(D+1)+DH)`$ including the readout. Reusing this bound on distinct keys does not discard repeated **positions** needed by $C$. The decoder expands at most $3g$ replies of width at most $N$. The circuit describing the graph can be wider than a vertex. Extra name padding to dominate circuit size, if required by a presentation, is separately polynomial with invalid padding looped.

For explicit accounting take $`L\ge N+H+2`$ polynomial in $N$ bounding the running times and workspace per single inner construction, match, validity test or decoder on all applicable key lengths. Measure these times on fixed multitape machines and unroll each such bounded computation by a time-by-tape array of $`O(L^2)`$ gates. A full replay processes $`O(N)`$ caller gates, each lookup comparing and selecting among at most $`O(N)`$ records of $`O(L)`$ bits. A scan costs $`O(NL)`$ gates with binary fan-in and free fan-out. Stops, signs, reordered fields and validity flags can use a full scan per visit. A constant number of replays gives both proposals, including the readout on their destinations, in $`O(L^4)`$ gates as a loose bound. Fixed-width indices cost $`O(L^4\log L)`$ printed bits. These arrays and scans have polynomial-time uniform printers. If the optional locality step is used with $s$ equal to circuit width plus gate count, it gives $`O(s^2)`$ state bits and $`O(s^2\log(s+2))`$ printed bits. No enumeration of full choice functions or traversal of an inner path enters the transformation.

**Sharpness before padding.** Let $`n\ge2`$ and keep the first bit as label. On the blue half pair even names with the next odd name by directed edges. Give the red names loops and all missing proposals self. All $`2^{n-1}-1`$ nonzero blue names are exact answers. Query $d$ distinct tagged instances from [the block example](rows.md) with $`m=2^r`$, repeating each $p$ times per evaluation in unused gates. Among $`3pd`$ positions just $d$ first replies are free. All their combinations are legal. Any surjective realization with a separate source requires at least

```math
\left\lceil\log_2\left(1+(2^{n-1}-1)(2^r+1)^d\right)\right\rceil
```

bits per name. This is $`\Omega(n+dr)`$ for $`d,r,p\ge1`$. The trial construction attains $`O(n+dr)`$ since the tags are implicit in the order of discovery, $`H=O(r)`$ and $`D=d`$ here. This bound prices state width only. The caller still lists $pd$ gates and their wires. No lower bound on a separator follows.

**Orientation.** Take a fixed blue edge $`0\to1`$, all other names looped, and $d$ different tagged copies of the three-reply instance above. Query all of them as unused gates in each evaluation. All $`3^d`$ distinct consistent certificates project to the same outer sink. Surjectivity alone requires at least $`\lceil\log_2(1+3^d)\rceil`$ state bits including space for a separate source. With bijection, **exactly** $`(3^d-1)/2`$ of the new answers must be sources, since sinks exceed nonzero sources by one. Thus even a bijection preserving every reply and colour cannot in general preserve the original endpoint sign. Repeating unused gates changes the number of positions without increasing this certificate count.

## Finite control

Run `python3 -B replay.py` here. This checks the incidences on a fixed three-bit caller. The second key depends on the first reply. There is an isolated name, a disjoint cycle, a loop and a detached path. With bijective inner trials there are $2056$ valid lists including the root, $142$ outer match histories reordering the keys, and $55$ endpoints for $55$ certificates. With the original decoder forced to one reply and then augmented by the extra pairs there are $`26\,831`$ lists and $1099$ endpoints, still covering precisely the $55$ certificates. The test enumerates supplied finite tables and both incidences. It does not implement a general reduction or certify size bounds.

From the repository's `lean/` directory run Lean 4.19.0 on `Ports.lean` by relative path. The printed declarations use only `propext` and `Quot.sound`. The formal checks stop at a fixed choice function. The adaptive replay, list graph, surjectivity and uniform costs are mathematical arguments awaiting review.
