# Two samples on the same timeline

Use the [tables, lengths and weights](weights.md#two-local-tables). This is a weighted version of the [two sampling arguments](../logic-proof-accumulator/mixing.md) at `c6199e54a1d92f896cb050d51f967f54c1562ad3`. Here the two programs can be synchronized to **identical layers**. Neither consuming joins nor permutations within a lane are needed. To cover very different weights we also bound the number of bits required to keep opposite oracle answers consistent.

## The estimate needed by the oracle

Fix a finite set of $Q$ descriptions and a constant $D$. Allow all their custom proofs of full length at most $`2^{Da}`$, possibly restricted by eligibility depending on the description and length alone. All probes other than individual bits of the two tables have answers independent of the tables. Suppose every eligible filtered output is true on **every safe pair**. For a key vector $x$ and an eligible test (a description and a particular proof), run production, including the full host, with $`G_x`$ and empty $R$. Let $p$ be the probability over independent uniform vertex values $y$ that

1. this production trace makes no probe hitting $`R_{x,y}`$, and
2. the filtered output is false on $`G_x,R_{x,y}`$.

Evaluation of the atoms for truth is separate from production. The first condition ensures that production remains identical. Call $x$ bad if **some** eligible test has $`p\ge 2^{-u}`$. The test can depend arbitrarily on $x$. For sufficiently large scales with $`u/a`$ and $`S/a^2`$ sufficiently large we claim

```math
 \Pr_x[x\text{ is bad}]\lt 2^{-u}, \qquad (1)
```

where every key is independent and uniform. In particular the claim holds eventually along any sequence from [the unbounded case](weights.md#parameters-for-the-hard-case).

## One clock

Use one common length $`T=2^d`$ with $d=O(a)$ for layered programs, allowing arbitrary finite nonuniform transition relations. Use layers $`0,\ldots,T-1`$ with common source and accepting sink. An elementary transition uses no varying bit or tests one particular table bit with one required answer. A positive probe means answer one, regardless of the sign of the literal. Split all compound operations and pad silently. The following are bounds on **state bits**.

**Full test.** Guess the eligible description and length and simulate $Q$ with its actual charges, including the final move. Guess the immutable custom bits at first reach by either head. Keep the inclusive interval between the two positions, using the old symbol at a stay, one guess on a new simultaneous arrival and the same symbol for either head at each shared position. Both positions are nondecreasing with unit movements. Thus a discarded position cannot be needed again and the unseen suffix can be extended arbitrarily. Include marker and length checks, gap checks even at halt, extents, query tape with actual replies, clock and all syntax and filter checks. Only a legal successful computation can have false output, since discard is true. The gap costs $`O(a^3)`$ bits. All other producer data fit $`O(a^2)`$.

Interleave evaluation of the printed bits for falsity. Use the overlapping window, assigning newly entered names nondeterministically and keeping all overlaps. A lost name cannot recur. Keep the two truth flags and every argument bit of a pending atom, checking every literal including the terminal flush. A separate simulated query for evaluation does not change the producer's work or replies. Use fixed sublayers per producer event independent of assigned values and evaluation responses. This is possible by treating each state update as one finite relation and reserving enough sublayers for all possible calls at that event. Make no short-circuit skips. The total full state size satisfies $`w_2=O(a^3)`$. Acceptance means one actual eligible proof and a refutation of its actual text.

**Fixed production.** Hardwire $`G_x`$ and the entire production trace on the particular proof with empty $R$. Use the very same layers, retaining only the evaluation state and testing only the evaluation probes. This needs $`w_1=O(a^2)`$ bits. For every $y$ counted by $p$, the fixed program has an accepting path. This first program may omit the production probes because we will only retain triples avoided by this same trace.

## Sampling across cuts

A record specifies its own tables, a complete successful trajectory and a set of supported labels. A label always includes kind, coordinate and value. At each internal cut partition the original finite law on records anew, refining the state there. Allow exceptional blocks of total mass at most $`2^{-u}`$ per cut. In an ordinary block some labels are fixed, hence in the support of every record there. Every other label belongs to the support with conditional probability at most $`2^{-u}`$.

Draw a record for layer zero from the original law. At a cut draw the next record from that law conditioned on the block containing the current record. Use just the indicated transition of each sampled record. States match. The one-layer marginal law stays unchanged. For a block of mass $q$ the joint probability of consecutive records there is the product of their original masses divided by $q$. This expression is symmetric. Thus one can sample backwards too, with the same conditional law across the cut given the entire already drawn side.

Discard samples meeting an exceptional block. For each ordered pair of distinct layers $i,j$ also discard if a label mentioned by the probe at $j$ belongs to the support at $i$ but is not fixed at the adjacent cut from $i$ towards $j$. For the latter estimate require this block ordinary and condition on the side containing $j$, **before** imposing any survival requirements. A probe mentions at most three labels. The total discarded probability is at most

```math
 ((T+1)+3T(T-1))2^{-u}\lt 1/2,
```

since $`u/a\to\infty`$. A survivor has **propagation**. If support at $i$ contains a label mentioned at $j$, every intervening cut fixes that label. Indeed it is fixed at the first cut and hence supported at the next layer. Repeat towards $j$, in either direction. A negative probe is a mention too.

For both uses construct blocks within each state of a $w$-bit program. Start an extraction with the entire remaining mass at that state when at least $`2^{-w-u}`$. Apply restrictions until the desired conditional bounds hold. Remove just the final saved block and repeat from scratch. Smaller remainders give exceptional mass at most $`2^{-u}`$ in total. All laws and restrictions are finite. The two different extractions follow.

## First sample, conditional on one bad key vector

Fix a test attaining the bad threshold. Condition uniform $y$ on its event of probability $p$ and choose a refutation for each such $y$. Use the fixed production program. Support consists of all its planted vertex labels. For a set $A$ of labels let $`W(A)`$ denote total weight, charging a vertex $`s_j`$ in its lane and a key $v$. Any fixed set of vertices is supported with probability at most $`2^{u-8W(A)}`$.

In each extraction repeatedly restrict to joint support of a nonempty set $A$ of vertices outside the fixed set when its conditional probability exceeds $`2^{-4W(A)}`$. Fix all those vertices. Stop when no such set exists. For final fixed set $F$ and saved mass $q$,

```math
 2^{-w_1-u-4W(F)}\le q\le 2^{u-8W(F)},\qquad
 W(F)\le C=(w_1+2u)/4 .
```

This yields the needed individual bounds and more. Apply the sampling rule. In a survivor keep $`G_x`$ and **exactly the positively probed triples** as $R$. A negative on the same triple would see both endpoint labels in its own planting by propagation, with the key already fixed by $x$. This is impossible. Every retained triple also belongs to at least one planting avoided by the common original production trace. Consequently we can restore that trace and its probes on their reserved layers. We have a full successful test on the resulting pair.

Let $Y$ be the vertices in the retained triples. For each give the interval from its first to its last positive probe, using the common layer numbers. At each cut the total weight of intervals crossing it is at most $C$ by propagation. At each layer the weight bound for cuts also controls the **number** of intervals covering that layer. At most $`C/u`$ were already open and at most two start there, since there is at most one positive triple probe.

A joint bound survives this sampling. For any set $A$ of $r$ vertices,

```math
 \Pr[A\subseteq Y\mid x,\text{survival}]\le 2T^r 2^{-4W(A)}
 \le 2^{1-3W(A)}. \qquad (2)
```

For each specified label take the **first layer whose record supports it**, even if that record does not probe it there. There are at most $`T^r`$ choices of first layers. Follow any such choice forwards under the sampling law. Require ordinary blocks as encountered. Given earlier records, labels newly required now cannot already be fixed at the incoming cut, since that would put them in the preceding support. Their joint probability is at most two to the power minus four times their weight by the extraction rule. The initial law meets that bound for every nonempty set too. Multiply the conditional bounds and sum over first times without conditioning on future survival. Finally conditioning on survival costs at most two, and $`dr\le W(A)`$ at large scales. This argument cannot replace the joint extraction by marginal bounds.

## Second sample, with all producer choices

Assume contrariwise a bad fraction at least $`2^{-u}`$. Take uniform bad $x$, select one offending test for each and take its first sample conditioned on survival. Use the **full** program and support all key labels in $x$ together with $Y$. By (2), for every fixed set $F$ of labels,

```math
 \Pr[F\text{ supported}]\le 2^{u+1-3W(F)}. \qquad (3)
```

The key cost before conditioning on badness is eight times its weight. The vertex bound holds for each bad $x$ separately. The $R$ table of a record need not contain all triples consistent with its support.

At each state and extraction fix **one** further label of conditional probability greater than $`2^{-u}`$ until there is none. Every time, restrict further to the most probable joint values of these newly determined fields, keeping all previously determined fields.

- Give the two interval endpoints for each newly fixed vertex.
- Give the actual $R$ bit on every triple whose three labels are now fixed. A pair of vertices with disjoint intervals has forced bit zero, since a retained triple has a common positive probe time. For the other pairs first fix the intervals, then choose the most probable vector of bits. Use a canonical order on the newly eligible triples.

**Cost of these restrictions.** If $f$ vertices have been fixed the timestamps cost at most $2df$ bits. The total number of potentially necessary truth bits over this extraction is at most $`(C/u+2)f`$. To see this, order the $f$ closed intervals by left endpoint with fixed tie breaking. At its left endpoint each interval meets at most $`C/u+2`$ earlier intervals by the first sample. Count an intersecting pair at the later start. Each pair of adjacent-coordinate labels specifies just one possible key coordinate and a supported vector has only one key label there. An entry becomes newly determined only once. Every nonempty restricted block still has a record realizing all fixed timestamps. Thus the same count bounds the **accumulated** loss, even when keys are fixed long after the vertices.

This linear count is useful for small lanes. Counting an arbitrary quadratic table on all fixed vertices would not give the required estimate at all divergent ratios. Here

```math
 2d+C/u+2\le u
```

eventually, since $`C=O(a^2)`$ and $`u/a\to\infty`$. The auxiliary fields cost at most $`W(F)`$ bits. The single-label restrictions cost at most another $`W(F)`$. Hence by (3)

```math
 2^{-w_2-u-2W(F)}\le q\le 2^{u+1-3W(F)},\qquad
 W(F)\le w_2+2u+1 .
```

In particular at most $`B=(w_2+2u+1)/v=O(a)`$ keys are fixed at any cut. We record no extra bits for $G$, which is fully planted on the supported keys.

### What survives

Take a surviving second sample, making both tables consist of exactly its positive probes. Positive $R$ probes occur only during evaluation. If a positive and negative probe had the same address, all its labels would propagate from the positive to the negative. For $G$ the support in the negative record alone contradicts that answer. For $R$ every intervening block fixes **all three labels**, so the stored or forced bit agrees in consecutive records all the way to the negative, again impossible. Non-table answers are fixed. States join, hence this is an actual refutation of one eligible filtered output with a legitimate supplied proof.

For any vertex used in positive triples on opposite sides of a cut, both timestamps agree along the entire segment by propagation of that vertex alone. In particular the record immediately before the cut has this interval spanning the cut. This is true there **simultaneously** for all such vertices. The sum of their weights is at most $C$. There is no need for the full test to verify guessed interval annotations or to remember old ones. Alignment of the two clocks is what allows this step. For keys with positive mentions on both sides, propagation gives the bound $B$ on their number.

## The contradiction on a single cut

By the safety hypothesis the two resulting tables contain a joint witness. Select one positive probe for every required edge and triple of that witness. For each bank mark the time of the lower median of its $a$ selected triple probes. All these times are distinct. Stop immediately after $`\lfloor tg/2\rfloor`$ median times. Call a bank early when its median has passed, late otherwise.

If neighboring banks differ, at least $a/2$ keys in the early bank have selected triples before the cut, and at least $a/2$ in the late bank have them after. Every cross edge between these two sets was positively probed. If each set contained a key not fixed across this cut, the edge between those two keys could be on neither side. Thus one entire set is fixed. Each bank has at most two neighbors, and different banks use distinct key coordinates. There are at most $`4B/a=O(1)`$ changes along the bank order.

Each round with both kinds of banks costs an internal change. Since $t=a$ grows, there is a wholly early round and a wholly late round by the half count. In each lane some selected triple lies on each side. In lane order some two **consecutive** triples have their selected probes on opposite sides. Their shared vertex contributes $`s_j`$ across the cut. Different lanes contribute distinct labels. We conclude

```math
 S\le C=O(a^2),
```

contrary to the choice of lengths. This proves (1). The witness was obtained after both samples, using the assumption on **all** safe tables and all proofs of eligible lengths. Merely checking the originally selected proofs on empty $R$ would not justify the contradiction.

## Checked portions

- [Pairs.lean](Pairs.lean) proves the linear count for interval intersections from point depth and sorted start times, including ties. It deduces the second weight bound from the two mass inequalities in bit units and the indicated price. One can take the integer part of $`C/u+2`$ for depth and the ceiling of minus the logarithm of the mass for loss. The integer upper bound on loss is preserved by rounding up.
- [Banks.lean](Banks.lean) proves the complete cross-edge alternative, the factor-four charging argument given adjacent median charges, and the existence of a whole round given the count compared with changes. The hand argument uses at least half of each relevant bank and $`g\cdot(4B/a)\lt\lfloor tg/2\rfloor`$ eventually.
- [Timeline.lean](Timeline.lean) proves that an interval spanning two positive probes persists in one common record at the indicated cut under forward propagation. It proves $`S\le C`$ from the early and late probes per lane, the lane tags and the first-sample cut budget there. Use the finite type of heavy lanes.
- [checks.py](checks.py) checks 15,660 validation edges, 1,114,112 table/vector comparisons at reduced widths, 7,099 possible median cuts on small grids and 2,002 five-interval families. It includes an adverse example with identical support and timestamps but opposite middle-triple bits. The two inconsistent probes could be spliced without the answer field. The profile examples use unequal harmonic sizes for arithmetic only.

The `addPlans` lemma of the [earlier product calculation](../logic-proof-accumulator/Selection.lean) applies to (2) with base $`2^4`$ and the price of each group equal to its total weight. Apply the separate bound $`T^r`$ on the number of lists using **cardinality**, since here the total price and cardinality differ. The [previous dichotomy](../logic-proof-accumulator/Length.lean) applies to the exhaustive proof-choice step given transcript preservation. These checks do not implement the oracle, verify the program simulation, construct the sampling law or prove the conditional mass estimates.
