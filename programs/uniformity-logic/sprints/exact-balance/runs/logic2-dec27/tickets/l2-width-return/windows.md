# A window of padded slots with one variable bit

WIDTH · [Pair experiment](return.md) · Hand lemma

There is a second bound when the stream also writes a deterministic symbol alongside each bit. A length-$q$ group may occupy many more than $q$ physical cells. We can test an aggregate over its occurrences using short strips for the $q$ starts and **one** temporary path through a slot at a time. We never use a signed count as a positive observation.

## Claim

Take the same two-pass experiment and live slot assumptions as in [the comparison](return.md#experiment). Require the $N$ slots to be left to the right, with a turn on the following guard and a return through all $N$. At each append and the corresponding withdrawal the label field of the record is a prescribed $`c_i`$. Require this on the laws, including withdrawals. The payload $`A_i`$ or $`B_i`$ is still allowed either value. All labels are ordinary parts of the simulated symbol and are verified by actual reads and writes. There is no extra predicate in the ball experiment.

Let the slots have a common physical spacing $P$ in one tape block with a local test for starts. Assume a path of $P$ steps from a nonfinal start reaches the next start with no other intervening start, and analogously backwards. Check either assertion in its own test. The live symbol at a start used below is readable in $`O_e(1)`$ further steps, as for literal unary codes on a fixed table. Use the short comparisons of [the cost calculation](return.md#price-of-the-comparisons) with a prefix bound $W$ including all starts required by the local test.

Suppose that for every $i$ there is a length-$q$ contiguous label word that occurs at just one start in $`c_0\ldots c_{N-1}`$ and covers $i$. For example, mark the first position of each group of $q$ slots in the ordinary symbol alphabet and put a different $q$-bit group number in each group, **one bit per slot**. Write arbitrary independent data at all positions, including the marked ones.

Then the pair agreement conclusion holds at cost

```math
 O_e\big(F+P+q(1+\log(W+1))\big). \qquad (1)
```

Here $F$ is the [single-pair expense](return.md#price-of-the-comparisons) without the moment counters. The same argument works if the identifying word has any smaller positive length. This is an extra condition on the inner stream. In particular it is not satisfied by a long constant label sequence with short $q$.

## One gap

Within one measured row, identify the starts of the tape block by order against its boundaries. Use the common short strip direction. Its residue difference for increasing starts $x,y$ is the positive arc length $`\Delta(x,y)`$. With full strips use the increasing key difference. For a tested sequence of starts in order, the differences add. For short strips this is the [no-wrap argument](https://github.com/amcnamara/research-complexity/blob/734a30a9675ee8f96cc607f7ca8f0f4215dab33a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-read/local.md#measuring-the-short-residue) on a triple. The sum of two adjacent differences, each less than half the modulus, is less than the modulus and congruent to the difference of the endpoints, so equality holds. The full comparison of any disputed triple costs only a constant number of extra long strips. For consecutive starts

```math
 P\le \Delta(x,y)\le 6P .
```

This follows by following the horizontal path once, using short increments on that path. In detail, all intermediate points are in the same bounded horizontal interval. Compare the actual successor to the first start by the short endpoint readings. The directed sum of increments on the path equals the residue difference modulo the modulus, and is at most $`6P`$. Take $`W\ge P`$ so no wrap is possible. To carry out this calculation one may fix the path and the endpoint strips, then insert each intermediate strip in turn. Each next residue equals the preceding one plus the prescribed length, which can depend on that strip. To avoid storing all these lengths, induct from the first endpoint on the support assertion that the residue difference after $j$ uncut steps is in $`[j,6j]`$. At a disputed step use just two adjacent strips on that fixed path. Each bound is preserved on restriction to the path and the new endpoint reading. Distinct ordered starts have separation at least $P$ by inserting the actual next start and comparing with it.

Define a formal expression for $`x\lt y`$,

```math
 J(x,y)={\bf1}_{\Delta(x,y)\le6P}
 \sum_{a=0}^5(-1)^a
 \sum_{x\lt z_1\lt\cdots\lt z_a\lt y}1 .
```

The inner sum ranges over starts in this block, with value one on the empty list. Terms include the actual named readings of the inserted starts. A positive tuple with six distinct intermediate starts would have separation at least $`7P`$ by the preceding bounds, so five suffice. We also set $`J=0`$ for nonincreasing endpoints.

**Substitution rule.** Against any fixed other term within budget, the sum with this factor equals the sum with the test that the actual next start after $x$ is $y$. Adjoin the actual path of length $P$, allowing an end test, to every summand. If it reaches $y$ no intervening start is possible. If it reaches an earlier start $z$, insert or remove $z$ in the sorted list. Distinctness, total order and the capacity bound make this an involution between opposite signs. The path already contains $z$, so an inserted reading uses its actual name. Include its comparison strips in both terms before restricting, so the cancellation is of equal joint masses. A larger key gap already excludes adjacency. This also explains why a falling factorial of an unconditional gap mass would not justify the formula.

For several factors expand all the others first. The rule is linear, and works even when another term already uses the special start or the same gap. There are two uses of this rule.

* Replacing **one** factor by its copy on an adjacent row is valid under vertical reindexing of the old and new starts. Test the actual successor on the two paths for just this factor. It is preserved by commutation and unchanged framing. Terms in all other factors can be kept in their present row, with the endpoint identifications. Thus even if the key-gap cutoffs change on nonconsecutive pairs the product transfers by replacing one factor at a time.
* On summing an end of a tuple subject to its last factor, one can use the actual predecessor or successor of the other end. The inverse comparison uses the backward path. In particular the sum of the last link into a specified last start sees precisely its immediate predecessor, when present. No path for earlier factors is needed.

These uses do not turn the whole product into one simultaneous event of true paths. That would be too expensive and its positivity is never assumed.

## Boundary and interior of the prefix

Fix one label word of length $u$ at most $q$. Test its matching labels and, optionally, payload one at **one** offset. Form two formal sums over increasing tuples of $u$ starts in the moving prefix of [the pair proof](return.md#a-moving-prefix), weighting each by the product of $J$ on its consecutive pairs.

* In the boundary sum the last start is the last element of the prefix, tested by its adjacency to the live mark. The boundary before the first element gives zero for a nonempty tuple.
* In the total sum there is no last condition. For a single slot the product is one.

Treat an empty boundary test as one. A final-slot adjacency to the mark can also use $J$ with the mark, so it transfers on a step where the mark stays put. The guard lies one slot beyond the data. Use the same $W$ and width there.

Consider an append to a prefix of length $i$. Tuples of old elements transfer in the total sum by successive substitution, including their payloads, since all old data survive. The only new part is the boundary sum ending at the appended start. To see this without identifying a hidden site, separate tuples using the new last element in the joint step. Only the last variable can equal it by order. Membership change is exactly at the old mark. That mark has unit mass, and no earlier element of the prefix can be its immediate successor's predecessor instead. For the boundary condition itself, the one-factor rule forces the true predecessor of the new mark.

For the new boundary sum, test the appended label and any payload required there. What remains is the old boundary sum on the shortened word. Indeed the last $J$ joining the penultimate variable to the appended start is exactly the old requirement to be immediately before the old mark. For $`u=1`$ use the empty boundary convention. Every preceding factor can be moved back to the old row in separate substitutions. The same formulas apply in reverse time to a withdrawal. The newly restored end symbol in this direction is the one read at first return, before any overwrite.

Perform these recurrences first from the empty outward end and separately **backwards from the empty return end**. Idle times or holds carry the unchanged prefix and its boundary. A boundary test longer than the current prefix gives zero by the empty case and the recurrence. A shorter one has the deterministic truth value for its label comparisons, multiplied, if requested and matching, by the conditional probability of the indicated one bit at that position in the respective list of records. For this last assertion there are two cases.

1. If the bit tested is on the newly added end, retain the actual record reading for that bit in this one recurrence. Use the old boundary assertion for **labels alone** after this extra observation. Drop the reading by summing when finished.
2. If the bit is earlier, the new end test is a fixed label comparison. Apply the earlier one-bit assertion under the unchanged external conditioning. No additional timed event is retained.

Thus one extra timed reading above the original conditioning suffices throughout, regardless of $u$. The label-only assertions are proved through this larger conditioning limit. The induction is on transition number, with all lengths up to $q$ available at the preceding time. In particular it never nests $q$ applications of the one-factor path test under one conditioning.

At the turn, the total sum has two evaluations. It is the sum of boundary increments from empty in either direction. For $`0\le h\lt u`$, fixed label pattern $v$ and any permitted external $E$ this gives

```math
 \sum_{i:\,c_i\ldots c_{i+u-1}=v}\Pr(A_{i+h}=1\mid E)
 =
 \sum_{i:\,c_i\ldots c_{i+u-1}=v}\Pr(B_{i+h}=1\mid E).
```

The two evaluations use the **same** observation rules at the same turn, or their transfer through a stationary guard interval. They require no coupling of separate full words. Select the unique covering pattern and retain a putative unequal pair as $E$. One side is one, the other zero, impossible.

## Cost

For a term, at most $`q+1`$ endpoints including a mark, plus five more starts per factor, need short strips and local fields. At a step allow two copies and the two time measurements. Moving one factor also takes two actual paths of length $P$ and a constant number of full strips with any one comparison, local validation or incidence. Probe a single potential error before discarding those long paths. Prefix updates, the two retained indexed values and the extra boundary reading use the cost $F$ a constant number of times. For example $`100(F+P+1)+10^5(q+2)(l_0+K_e+1)`$ suffices if $F$ includes the full single-step, comparison and time reserves, $`l_0`$ is the short strip length and $`K_e`$ bounds a local symbol reading. This proves (1). The number of signed terms and the precision of their evaluation are separate from the simultaneous level.
