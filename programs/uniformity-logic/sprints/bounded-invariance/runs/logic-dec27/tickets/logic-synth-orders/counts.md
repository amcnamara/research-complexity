# Hiding the fixed comparison

Let $`\theta`$ use equality, two reusable names and optionally counting quantifiers with fixed nonnegative integer thresholds. On a positive carrier it sees $`S_1,\lt_2,S_2`$. Both successors are genuine directed spanning paths, and $`S_2`$ is induced by $`\lt_2`$. No comparison for the first path is available. Only the second order and its successor change.

**Answer.** There is one deterministic algorithm polynomial in unary size per fixed sentence for exact disagreement, hence also for disagreement through a bound by trying every positive size through it. In this pure signature it can even count arbitrary ordered pairs. No claim about eventual periodicity or a global decision follows from the time bound.

## Two routes from single evaluations

At size $n$, write $a$ for the number of true second orders for one fixed first successor. All choices of $`S_1`$ are isomorphic, so $a$ is independent of that choice. Each order determines its successor and each spanning directed successor determines its order, including at one point.

* Counting true single evaluations on labelled $`[n]`$ with both paths free gives $`n!\,a`$. Divide exactly by $`n!`$. Equivalently fix **order two** canonically, count first paths, and obtain $a$ by the same relabelling argument.
* For one fixed first path the number of ordered disagreeing pairs is $`2a(n!-a)`$. Choose the true order, choose the false order, then orient the pair. For all labelled first paths multiply this number by $`n!`$. Existence means $`0\lt a\lt n!`$. The number of labelled first paths admitting some disagreement is then $`n!`$, and otherwise zero.

This multiplication requires constancy across common inputs or computation separately on each. For example, with a free shared unary predicate $P$ the sentence $`\exists x\,P(x)`$ has both true and false expansions but no disagreement on a fixed expansion. Aggregating single counts across different tables before multiplication gives a false positive.

**Marked decision.** At fixed common input any two second orders are connected by adjacent exchanges. Along a walk from true to false one exchange leaves truth. In an external counting test mark adjacent points by unary singletons $B,C$ and require $`\forall x\forall y\,((B(x)\land C(y))\to S_2(x,y))`$. Impose each singleton by an exact-one quantifier. Define $`L(x)\leftrightarrow\exists y\,(S_2(x,y)\land B(y))`$ and $`R(x)\leftrightarrow\exists y\,(C(y)\land S_2(y,x))`$. Put $`U=B\cup C`$. In a second copy of the sentence replace the changing atoms by

```math
\begin{aligned}
x\lt'_2 y\ \iff{}&
 (x\lt_2 y\land\neg(B(x)\land C(y)))\lor(C(x)\land B(y)),\\[0pt]
S'_2(x,y)\ \iff{}&
 (S_2(x,y)\land\neg U(x)\land\neg U(y))\\[0pt]
&{}\lor(L(x)\land C(y))\lor(C(x)\land B(y))\lor(B(x)\land R(y)).
\end{aligned}
```

Only the central comparison reverses. The new edges reconnect the outside neighbors in the exchanged order, with missing neighbors giving empty tests. This holds also on diagonal arguments. Use defined unary predicates with their equivalences in the external test. Atom replacement is then quantifier free, so it works under counting and shadowing. Require the old copy and the negation of the new one. Leave $`S_1`$ untouched. This is the [adjacent exchange principle, §4, Observation 4.2](https://arxiv.org/pdf/2610.20937v1#page=9) with the [earlier substitution](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/Swap.lean) for successors.

Positivity suffices. Each marked expansion counts one directed true-to-false **neighbor** step. At $n=3$ on a fixed first path compare the two ordinary two-name sentences asserting identical successors, or identical first points. Each has two marked departures. The first has a unique true order with two departures. The second has two true orders, each losing truth only by moving the first point. The ordered counts over **all** pairs are 10 and 16. Markers do not count arbitrary pairs.

## Which single count is available?

[Kuang et al., v1, Corollary 4.3, p. 18](https://arxiv.org/pdf/2508.11515v1#page=18) and [Tóth et al., v1, Corollary 4, p. 36](https://arxiv.org/pdf/2608.10877v1#page=36) give polynomial domain complexity for weighted first-order model counting with one order, its own successor and the successor of another order. Use both literal weights equal to one. A reflexive order supplies the strict comparison by excluding equality. Take the externally required path to be $`S_1`$. This fits either single evaluation or the marked test. Two arbitrary copies of the changing order would require two visible comparisons, outside that theorem.

There is a notation pitfall. [Kuang et al., Definitions 2.1–2.2](https://arxiv.org/pdf/2508.11515v1#page=4) make $L$ reflexive. With that reading, the displayed no-intermediate test for $R$ always gives the empty relation, since the source itself intervenes on every comparable pair. At two points it misses the one required edge. Separately, [equation (7)](https://arxiv.org/pdf/2508.11515v1#page=10) permits a loop even at one point. At two points the identity relation passes its degree conditions. Use strict comparisons in the no-intermediate test and require every chosen edge to go **strictly** forward in (7). The first nonminimal point must receive from the minimum. Inductively each next point must receive from its predecessor, since all earlier sources are spent. Strictness also excludes edges into the minimum and out of the maximum. This is exactly the version in [Tóth et al., Definition 11](https://arxiv.org/pdf/2608.10877v1#page=32) and [equation (42), Lemma 10](https://arxiv.org/pdf/2608.10877v1#page=48). The intended path semantics and the segment argument are consistent with these corrections.

## Direct check of the required polynomial bound

Here is a positive integer specialization of the [segment argument in section 6](https://arxiv.org/pdf/2608.10877v1#page=32) for this signature. It also handles the unary marks above. No counting-quantifier elimination or weighted oracle is needed. Fix the visible order to be $`1,\ldots,n`$ and count the foreign paths. All dimensions below are computable from the sentence.

**Local truth.** Normalize ordinary quantification and fixed thresholds by Boolean operations and lower thresholds. Use one bit for each quantified subformula occurrence with a free name, evaluated at that point. A quantified occurrence has at most one free name. For closed occurrences guess a single common bit each. A colour consists of the unary input facts and the point's bits. The body of any threshold becomes a Boolean test on an ordered pair after looking up its proper quantified subformulas at their own free arguments, or looking up the closed bits. This also works with unused or rebound names. The outermost Boolean test must give truth.

Enrich a point's colour to a profile. For its predecessor and successor on the visible path specify absence or the neighbor's colour. For each of its two foreign directions specify absence or the neighbor's colour and one of four locations, immediately earlier, immediately later, farther earlier or farther later in the visible order. The two foreign neighbors must be distinct when both are present. Immediate contacts must agree with the designated visible neighbor. Reject contradictory descriptions. These records refer only to colours, never recursively to profiles.

Guess total colour populations summing to $n$. When inserting rank $i$ we know the populations strictly earlier, hence also those strictly later by subtraction of the current point. This is enough to check its bits.

1. Start with bins by colour and earlier or later. Remove each distinct neighbor once. The two paths can share either or both neighbors, possibly reversing direction. The profile specifies exactly these overlaps by immediacy. Reject negative bins.
2. Count the diagonal separately. Evaluate every distinct contact with all its directed roles together. In a residual bin both successor relations in both directions are false. Comparison, colours and equality determine the entire body there. Add the bin size if it passes.
3. Compare each resulting count with its threshold and require the claimed bit. For a closed occurrence the unused anchor may be any point, so check at every insertion with the common bit. Nonemptiness matters here.

For a fixed path and fixed unary input facts these bits are unique by induction on subformula nesting. Conversely the same induction proves their truth once all claimed contacts are realized. The population vector and profiles are then unique as well.


**Realizing the contacts.** Scan in visible order. Require the claimed visible predecessor and successor colours by comparing consecutive profiles in both directions, including absence at the two ends and no other absence. Keep the most recent profile, population counts, and a histogram of maximal directed foreign path segments on the processed points. Each segment key contains its first and last profiles. Flag each endpoint if it is the most recent point, flagging both for a most recent singleton. This one extra distinction detects adjacency in the visible order. Segments start with an unused predecessor slot and end with an unused successor slot, either promised absent or waiting for a future point.

Insert the new point, choosing a profile. If its foreign predecessor is earlier, attach the tail of one old segment. If its foreign successor is earlier, attach the head of one old segment. Make no other attachments. Test both endpoints of each new edge for mutual colour and direction, and the earlier endpoint's flag for immediate versus farther distance at **both** ends. A join must use distinct segments, to exclude a cycle. Unattached promises to a future point remain open, and promised absences can never be attached. It is harmless to let a missed immediate promise persist, since a later attachment fails the flag check and final open promises are forbidden.

Remove the selected segments. Insert their concatenation with the new point between them, omitting missing pieces. Clear all old flags after checking the edges and flag just the new point wherever it is an endpoint. Update counts. Start with the empty histogram. Finish with the prescribed populations and one spanning segment whose two unfilled outer slots are both marked absent. Every promised contact is now checked, since slots cease to be endpoints only by actual attachment.

For a key of multiplicity $m$ there are $m$ choices of a segment. For two different keys multiply the multiplicities. For the same key in both roles use $`m(m-1)`$, since the roles are ordered. When nothing is chosen the factor is one. Choices with the same keys have identical tests and histogram updates. Induction therefore counts concrete partial path systems exactly. In a final path, restriction to each visible prefix uniquely determines the segments and the choices at the next insertion. No permutation of the list of segments is counted. The flag can be dropped on a point which becomes internal, since it can receive no later foreign edge. Together with uniqueness of the truth bits, this counts each satisfying assignment of the original relations once.

There are polynomially many states and transitions for the fixed description. The vectors have fixed dimension and entries between zero and $n$. The common bits, profiles and flags have constant range. Each partial configuration can be encoded by a prefix of profiles, a partial successor function and the initial guesses. Thus the nonnegative counts and the indicated products use $`O_\theta(n\log(n+1))`$ bits, including the final factorial factors. This is an effective bit-time algorithm with no bound on the dependence on the sentence. Summing the time over smaller sizes is polynomial per sentence as well.

## Finite controls

Run `python3 -B programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/counts.py`. The [script](counts.py) enumerates forward tables through five points. It finds 2, 2, 3, 5 and 9 choices under the reflexive reading of (7) and exactly one each under strictness. It compares both rewrites on 1,624,628 argument pairs through size seven, checks the product against direct pair enumeration through size five and verifies 40,319 segment insertion events through size seven. The last test includes repeated keys, both attachments on one insertion and joint neighbor bins. These are local controls. They do not implement the general counting procedure.
