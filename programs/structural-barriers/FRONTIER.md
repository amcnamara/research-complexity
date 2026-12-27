# What could change the research decision?

[Opening sprint](sprints/necessary-information/SPRINT.md) · [Comparison set](STATE.md) · [Published controls](LITERATURE.md)

**Primary bet.** Quantify how much freedom an equivalent implementation needs to defeat a lower bound. The [chain](BASELINE.md) makes this measurable. The hard and easy tasks use exactly the same alphabet, domain and two optimal cut costs. Two disjoint products per last question already break the proposed scale. Simple variants of these examples should cost very little research time.

## Three competing explanations

1. **Legality is decisive.** Replace the integer cover count of the supplier–question relation by its fractional cover number $w$. Give every complete rectangle a nonnegative weight, cover each legal pair to weight at least one and minimize total weight. Does the upper bound survive with $w$ in place of $r$, independently of alphabet size? Sampling followed by a union bound gives a logarithmic overhead in the number of legal pairs. For $m\gt 0$ pairs, draw $\lceil w\ln(2m)\rceil$ times proportionally to weight. The probability of any miss is at most $1/2$. This control is already available. Look for a cost that rules out removing the logarithm, or a way to control each supplier class without covering every pair by the same sample.
2. **One decoder is decisive.** For the hard example, compare the largest individual answer list with the size of a common list over all first messages. [Covering arrays](TRANSFER.md#one-codebook-for-all-first-messages) price the latter for a fixed partition. Optimize the partition too. An obstruction for a badly chosen partition is insufficient. Measure the best cost when the reader learns a bounded hint about the partition cell, and charge for the hint.
3. **Timing is decisive.** Let the observer learn a fixed $s$-bit function of the actual index $i$ before it sees $V$. In the bit example, an equal partition into $2^s$ bins leaves at most $h/2^s$ entries to store, plus address and control. The [tabulation control](TRANSFER.md#two-controls-before-investing-in-an-extension) prices interaction here. Look for a different task where an initial request changes what a short hint can do. A reader that can reveal the full index cheaply has already defeated the example.

## Highest-value transfer

Use the [independent renaming barrier](BARRIER.md) as a fully specified control. Pick one published proof about a **fixed implementation** and one about **every implementation** from the [peer comparison](STATE.md). Write the transformations that preserve correctness and the information they erase. Find two cases that a proposed lower-bound statistic cannot distinguish after these transformations. Require a quantitative gap for the optimum or prove the statistic sufficient in that model. Repeat the exact criterion on the second source. A proposed common theorem must say what extra information breaks the equivalence and what obtaining it costs.

Start with a circuit allowed to discard intermediate values and a machine allowed to read a different region first. Both may legally skip the work being counted. Test whether a common bound on retained answers controls both, including displacement on the machine. If it fails, explain the distinct hypotheses. This is retrospective. Only an unexamined receiving family with a prediction recorded in advance can supply a prospective test.

## Routes to park

* A generic gap between separate messages and a chain, including two-string Chained Index.
* A universal circuit inference based on the fixed-order multiplexer example.
* A direct sum for identical row requests that follows by concatenating table entries.
* A formal certificate bound on a task with a constant legal decision, unless a new reduction forces an equally costly observable answer.
* A priority claim based solely on a keyword miss. Check the [search limitations](SEARCH.md) and compare the nearest actual statements.

A successful sprint can close a proposed route. If the only surviving law depends entirely on an imposed read order, retain the restricted theorem and narrow the investment. A new unrestricted consequence requires a separate argument at the size and uniformity in [the project goal](../../GOAL.md).
