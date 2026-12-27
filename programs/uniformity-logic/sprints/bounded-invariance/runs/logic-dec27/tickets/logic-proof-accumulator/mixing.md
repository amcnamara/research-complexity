# Mixing in the two orders of one refutation

**Candidate lemma.** There are two sources of nondeterminism, choosing a proof and choosing a falsifying assignment. With a writer, the first choice can depend on hidden producer data, but need not see the hidden data used to falsify the formula. The lemma uses exactly this asymmetry. The conclusion holds even for a nonuniform choice of the first proof.

The starting point is [mixing one step at a time](../logic-proof-logcross/mixing.md) at `8627d01fc3c12ba8393d468b09c9858f52a77487`. We use it twice, in **different orders**. The second mixing could otherwise destroy the conclusion of the first, including consistency of answers of opposite signs. The new ingredients are a joint probability bound on the support of the first mixture, and keeping both intervals and a small truth table in the second partition.

## Two tables

Write $`s=a^2`$, $h=8s$, and let a label be an $h$-bit word tagged with its coordinate and kind. There are $`N\le 2^{O(a)}`$ key coordinates. In one order they form consecutive banks of size $a$. In a second order, the **path order**, denote them by $`e_1,\ldots,e_N`$. There are $N+1$ further coordinates for path vertices numbered from zero. An arbitrary oracle table consists of two parts.

- $G$ has an undirected edge bit for a pair of key labels on distinct coordinates in the same or neighboring banks.
- $R$ has an entry for each triple consisting of a key at $`e_j`$ and path vertices at $j-1$ and $j$. There is just one bit per triple.

A **joint witness** is a full choice of key labels $x$ and vertex labels $y$ with every required edge and triple present. Write $`G_x,R_{x,y}`$ for exactly those planted entries, zero elsewhere. On a random planting the two vectors are uniform and independent. We allow other probes with fixed answers. No step can see more than one table bit.

A test is one of a fixed finite set of [checked-path producers](direct.md#definitions-and-result) with the common oracle in every role, a supplied custom proof of full length at most $`2^{Da}`$, and the test that its actual filtered output is false. Use fixed $D$. The path may spend cubic space including its query tape, the decoder squared space, and each oracle atom has squared arity and counts its variable arguments individually in the name rule. It is enough to allow just squared query space even on the path. The model and padding of the oracle application are specified in [the diagonal](diagonal.md). Here we only require that all calls except the displayed individual probes have replies independent of the two tables. We may even test among arbitrary consuming producers.

For each $x$ consider **any one** choice of test, including proof, made with $`G_x`$ and empty $R$. Its production trace includes the path and the decoder, excluding evaluation of the printed atoms. Let $p(x)$ be the probability over $y$ that

1. the production trace still sees no positive $R$ entry on $`G_x,R_{x,y}`$, and
2. its output is false there.

The first requirement is equivalent to avoidance of these planted triples by the old production trace. Ignore any $x$ without a chosen test.

## Conclusion

Assume no test in the allowed family succeeds on **any** table without a joint witness. Here the family includes all supplied custom proofs up to the length bound for each allowed producer, or all for which a fixed length and producer eligibility rule holds. Eligibility must be enforced in the simulation below. Suppose a fraction at least $`2^{-s}`$ of $x$ have $`p(x)\ge 2^{-s}`$. Then for sufficiently large $a$ there is **one** successful computation on some table containing a joint witness. Choose a witness in that table. One can point to one positive probe of each of its triples, all made in evaluating the printed formula. The selected probes have the following two properties at once.

1. In **formula order** at every prefix at most $c$ pairs of consecutive triples in path order have exactly one selected probe in the prefix.
2. In **generation order**, take for each bank the lower median of its $a$ selected probes in this order. At every prefix the indicator that the median lies in the prefix changes at most $b$ times along the bank list.

Here $b,c$ are constants independent of $a$ and $N$. Formula order is textual order of evaluation. Generation order simulates an inserted raw cell with its decoder, parser and refutation steps right at its insertion. Process this local list backwards for prepends and forwards for appends. Simulate the markers as separate whole lists at the beginning and end. There is a cut after **each elementary probe**, including inside the output of just one cell.

The computation obtained by the lemma need not be one of the initially chosen proofs. The universal rejection hypothesis matters for precisely this reason.

## The two program bounds

Use layered programs with common source and sink, allowing arbitrary finite transition relations. A full trajectory uses $`T=2^d`$ transitions after padding, $d=O(a)$, with uniform constants for this finite set and $D$. Each transition needs no varying information or probes one specified entry with one required answer. A positive probe below means an answer one, independently of any logical negation around the atom. All applications involve only sufficiently large $a$.

**First order.** Hardwire the printed text and $`G_x`$. Evaluate for falsity by nondeterministically assigning the slots of the overlapping name window, preserving overlap, using the partial clause and conjunction flags. Forgetting a name is irreversible under the retreat rule. Keep the argument of a pending atom, including assigned values for variable arguments. Even if a variable recurs during that atom, the same rule applies. One can process one printed bit per layer with fixed substeps including the terminal flush, testing every atom even if the clause is already true. Pad with silent events. This uses at most $`w_1=O(s)`$ state bits including clocks. The layer of a probe is given by the textual position with this fixed convention. Number the steps from zero through $T-1$. A successful refutation has legal syntax since fallback is true.

**Second order.** Guess a producer, the eligible typed length and checked path, respecting its choices, padding and clocks. A path accessing its nondeterministic choices in order can simply guess them with a counter and enforce any unused zero suffix. In particular no external choice data are available for later inspection. Use the [rank and state verification](transfer.md#implementation-on-one-authentic-path) including initial and final checks. At each raw insertion simulate the consecutive decoder steps assigned to its cell, now **also** checking the adjacent refutation configurations in formula order. Include all host tests and the terminal flush exactly once. Use actual oracle calls, checking the charges and reset at every production reply. A step combining several calls is split into elementary events. To reverse a prepend list start at its guessed final configuration and guess one predecessor at a time, verifying the very same transition, including any signed probe. Check the initial configuration of this list too. Keep step counters even across silent or halted cells. There is no need to compute the inverse of a deterministic machine.

Each register stores the two endpoint records for its interval. Require adjacency of ranks and equality of states whenever intervals are joined or extended, and test the terminal tiling with markers. This verifies a single production and a single assignment on it. No unsynchronized history is accepted. A state contains the original cubic path data and at most $O(a)$ records of $O(s)$ bits each, including the record for the current simulation. The same bound allows a constant number of extra labels with two $d$-bit timestamps each in **each** record. Thus $`w_2=O(as)`$ bits suffice. All orders, counters and simulation bounds use one common enlarged $T$ as above, without requiring the second computation to simulate silent padding after a completed refutation. A description with a smaller bound has to obey it. In the application eligibility depends on the code and full length only. A hardwired table on these indices suffices.

## A sampling rule

For either program start with a finite distribution on records, each specifying a complete successful trajectory on its own table and a support of labels. At each cut partition the records anew by program state and then into finer blocks. We specify how below. Every ordinary block has some fixed labels belonging to the support of **every** record in it. Every other individual label has conditional probability at most $`2^{-s}`$ of belonging to the support. Exceptional blocks together have probability at most $`2^{-s}`$ at each cut.

Take the first record from the original law. To pass a cut, resample from the original law conditioned on the current block. Use one transition per record. States match. The original law is stationary at every step. Moreover for any two records in the same block of mass $q$, the forward one-step joint mass is the product of their masses divided by $q$, symmetric. Thus we may also generate backwards using the partitions in reverse order. Given all records on either side of a cut the adjacent record on the other side has the conditional law within the known block. This applies to weighted laws too.

Reject trajectories with any exceptional block. For ordered steps $i,j$ with $`i\ne j`$ also reject if a label mentioned by the probe at $j$ is in the support at $i$ yet is not fixed at the cut immediately after $i$ toward $j$. For this estimate require the latter block ordinary. Condition on the side containing $j$, before imposing any other success tests. There are at most three mentioned labels. Hence total rejected probability is at most

```math
 (T+1)2^{-s}+3T(T-1)2^{-s}\lt 1/2.
```

A surviving run has **propagation**. If a label belongs to the support at $i$ and is mentioned at $j$, then every intervening cut fixes it and the support at $j$ contains it. Iterate the adjacent rule toward the same destination. This works even if the mention is a negative query before any positive one.

## First mixing and a joint bound

Fix a good $x$, meaning $`p(x)\ge2^{-s}`$. Take the uniform law on its successful $y$ and fix one refutation for each. The support here is the set of all its selected path vertices. Only the $R$ bits vary. For any specified set of $r$ vertices the initial probability of containing all is at most $`2^{s-8sr}`$.

At each internal cut group by first program state. In each state repeatedly extract blocks from the remainder while its mass under the original law is at least $`2^{-w_1-s}`$. Begin each extraction with this entire remainder and no fixed vertices. While a nonempty set of $r$ vertices outside the fixed set is present jointly with conditional probability greater than $`2^{-4sr}`$, restrict to that event and fix these vertices. Stop when no such set exists. Save this block, remove just its records and repeat. All leftover records are exceptional. The total exceptional mass is at most $`2^{-s}`$ at this cut. The exterior cuts may each use the whole law with no fixed vertices. For a saved block of mass $q$ and $f$ fixed vertices,

```math
 2^{-w_1-s-4sf}\le q\le 2^{s-8sf},\qquad
 f\le c=\left\lceil(w_1+2s)/(4s)\right\rceil .
```

Use a common constant upper bound on $c$. Apply the sampling rule. In a surviving trajectory keep exactly the positively queried triples in $R$, retaining $`G_x`$. No negative probe can conflict. Both path endpoints of any positive probe propagate to a purported negative occurrence of that same triple. Its key is the planted one, so the answer in the original planted record there would be one. The producer and decoder also see unchanged answers since **every** retained triple belongs to a planting avoided by the same original production trace. There is a genuine refutation on these tables.

Write $Y$ for the set of vertices in retained triples. Give each member the interval from its first to its last positive occurrence, with the layer numbers of the textual evaluation. At every cut at most $c$ such intervals cross the cut by propagation. The following additional bound holds under the law conditioned on survival. For a fixed set $A$ of $r$ vertices,

```math
 \Pr[A\subseteq Y\mid x,\text{survival}]
 \le 2 T^r 2^{-4sr}\le 2^{1-3sr}. \qquad (1)
```

To see this, use the **first selection in any step record**, even an unqueried selection, for each vertex in $A$. There are at most $`T^r`$ assignments of first times. Follow one assignment forwards, before conditioning on survival. Require all visited blocks ordinary. Given the preceding records, the next prescribed new vertices must be outside the common fixed set, since fixed vertices would already have been selected. The conditional probability for $j$ new ones is at most $`2^{-4sj}`$ by the joint restriction rule. The initial law meets the same bound. Multiply over steps, then sum over the first times. No future avoidance event was used in any conditional bound. Finally survival costs a factor at most two. Marginal bounds on individual vertices would not justify this multiplication within a step.

## Connecting the two orders

Augment the chronological refutation configurations with lists of at most $c$ vertices with their two timestamps. At an actual step $i$ a vertex with interval $[l,r]$ is present just before the step if $`l\lt i\le r`$ and just afterwards if $`l\le i\lt r`$. Implement this by local rules. Entries continue unchanged until the prescribed end, new entries begin at their recorded start, and every positive $R$ probe must give both endpoint intervals containing this step, with the required list entries on either side. Start and end lists are empty. A point interval needs no list entry. Step numbers here are the global chronological numbers verified by the parser. These checks are made even in backward simulations.

Every first mixture above admits these annotations. Local checks alone might permit a vertex's interval to finish and another for the **same** vertex to start later. We next rule that out for the positive occurrences we use, without storing their entire past.

## Second mixing

Take the uniform law on good $x$. Given $x$, take the first mixture conditioned on survival. This gives records for the second program with the annotations just described. Use the support consisting of **all** selected keys of $x$ and the set $Y$. For any specified set of $f$ labels, by (1) and the good fraction, the probability of containing all of them is at most

```math
 2^{s+1-3sf}. \qquad (2)
```

Indeed each specified key costs eight times $s$ bits before conditioning on goodness, and (1) is uniform over good choices. A record's $R$ table now need not contain all consistent triples of labels in its support.

Group by second program state at each internal cut and use the same remainder rule with threshold $`2^{-w_2-s}`$. For an extraction repeatedly fix an individual label if its conditional probability exceeds $`2^{-s}`$. **After each fixation**, restrict further to the most probable joint values of the following newly determined fields.

1. For each fixed path vertex record its two interval endpoints.
2. Record the actual $R$ answers on **all** triples whose three labels are already fixed, keeping old answers when adding a label.

For $f$ fixed labels there are at most $`f^2`$ such addresses. A pair of consecutive path vertices determines the key coordinate and the support has just one key there. No extra fields for $G$ are needed since every record has the full planting on its selected keys. Fixed sets grow within the extraction. Thus the cumulative additional loss is at most $`2df+f^2`$ bits by successive most-probable choices.

The extraction cannot reach $`B=\lceil(w_2+2s+2)/s\rceil=O(a)`$ labels. Indeed at the first such time its mass would obey

```math
 2^{-w_2-s-sB-2dB-B^2}\le q\le 2^{s+1-3sB},
 \qquad (2s-2d-B)B\le w_2+2s+1 .
```

For large $a$, $`2d+B\le s`$, a contradiction. Removing a saved block and starting another resets the restriction costs. At termination of each extraction the ordinary blocks have the required single-label bound and all disagreements in the two fields have been excluded inside each one. Apply the sampling rule in generation order, with the trivial exterior partitions. For example (2) with $f=1$ suffices there.

In a surviving second mixture let both tables consist of exactly the positive probes. To check consistency take a positive probe and a purported negative one of the same address. All of its labels belong to the first record's support and are mentioned in the second. They propagate across every intervening cut. For $G$ this already implies a positive answer there. For $R$, **at each cut the whole triple is fixed**, so that its answer is equal in the two adjacent records. This propagates the bit all the way to the other probe, a contradiction. The same argument in either direction propagates the two timestamps for any vertex mentioned in two positive triples. It uses only one fixed vertex for that conclusion.

The resulting trajectory has matching states in generation order. The rank checks reconstruct the whole chronological computation, including the verified interval lists. A positive triple occurs only in the refutation, since none of the second input records uses a positive $R$ probe anywhere else. The eligible test succeeds. By hypothesis its two tables contain a joint witness. Choose one positive probe of each required edge and triple of that witness.

## Reading off the two bounds

Two successive path triples whose chosen probes lie on opposite sides of a formula cut share a vertex. The positive probes bear **the same interval** for it by the second mixing. Local continuation in reconstructed formula order forces it into the list across the cut. Distinct successive pairs use distinct tagged vertices. This gives the first bound. Only positive occurrences of that vertex need agree, independently of any unused entries in the lists.

At a generation cut, every key with a positive mention on each side is fixed by propagation, giving fewer than $B$ such keys. Call a bank early if its lower median is in the prefix. For an early bank and a late neighbor, at least $a/2$ keys of the first have selected triple probes in the prefix and at least $a/2$ keys of the second have selected probes outside. All cross edges between these two sets are positively queried somewhere. If one key from each set were not fixed, their common edge could lie on neither side. Thus a whole one of the two sets is fixed. Each bank can be charged by at most two neighbors. The number of changes is at most $`4B/a`$, bounded by a constant $b$.

In either bound, retaining an arbitrary subsequence in the corresponding original order cannot increase the number of adjacent changes. Thus we may use just one bank from a long string of banks, choosing its median representative **after** seeing the computation. The chosen probes retain both properties together.

## Formal coverage of the probability step

[Selection.lean](Selection.lean) checks the product and union bound in (1) in the following finite form. Expand rational masses to histories with multiplicity using one common denominator. For each map from the $r$ specified vertices to first times use one list of chronological filters. A filter requires the current block ordinary and the exact first selections for that step. Set $`q=2^{4s}`$. Its price $j$ is the number of required new vertices, totaling $r$ per list. The adjacent conditional estimate above on every earlier history, summed over the prefixes passing the previous filters, gives `Local`. A hit means survival together with membership of all these vertices in $Y$, so some list covers it. There are at most $`T^r`$ lists. If $n$ histories survive, the starting count is at most $2n$. The theorem `joint` bounds the hit count times $`q^r`$ by $`2nT^r`$. Dividing by $`nq^r`$ gives precisely the first bound in (1). The conditional estimates and coverage by lists remain hand arguments.
