# Separating inconsistent words from polynomial graphs

Use the parameters of [the construction](construction.md#model-and-parameters). We prove the following distributional comparison on raw labels. Let $U$ select one uniformly random label in each group, independently. Let $V$ be a uniform polynomial graph $`Y_p`$ as in the [conditional estimate](moment.md). If a positive binary DAG of size at most $`q^{r/40}`$ rejects every $V$, then

```math
 \Pr[\text{it accepts }U]\le 2q^{-r/40}. \qquad (1)
```

Conditional on all point choices, the first $d$ evaluations in $U$ determine a unique polynomial. The last $d$ independent values agree with it with probability $`q^{-d}`$. Thus any circuit accepting every non-fitting word has acceptance at least $`1-q^{-d}`$, contradicting (1). We use the distributions to count errors in a proof of an exact lower bound.

## Records at a gate

Retain sets of at most $r$ labels, one per group at most. Such a record hits an input if it is contained in that input. A family hits if at least one member hits. Delete any member properly containing another member.

Close a family by the following operation. Whenever a record $C$ has no subset in the family and the family hits $V$ with conditional probability at least $`1-q^{-8r}`$ given that $C$ hits, insert $C$ and delete its strict supersets. This grows the inclusion-upward hull strictly. There are at most $`(1+q^2)^r\le q^{3r}`$ records by padding lists to length $r$. Thus closure terminates, adding a total probability of new hits on $V$ at most $`q^{-5r}`$. It loses no hits on either distribution.

## A weighted bound including intersections

Put $`\lambda=q^{3/2}`$. In any closed minimal family $`\mathcal F`$, for every set $C$ of labels,

```math
 M(C)=\sum_{T\in\mathcal F,\ C\subseteq T}\lambda^{-|T\setminus C|}\le1. \qquad (2)
```

Use the [weighted extension lemma](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/weight.md#weighted-extension-bound). To verify its hypothesis here, choose a maximizer $C$ with positive sum, unless all sums vanish. Sample the members above it proportionally to their summands. For any label set $E$ disjoint from $C$, the chance that $`T\setminus C`$ contains $E$ is

```math
 \lambda^{-|E|}\frac{M(C\cup E)}{M(C)}\le\lambda^{-|E|}.
```

If all extensions are strict, their remainders use only fresh groups. The [conditional estimate](moment.md) now forces insertion of $C$ unless some subset is already present. Either case contradicts the assumed closed minimal family with strict extensions. So $C$ is present, the only member above itself, and $M(C)=1$. The pinned [Lean lemma](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/Weight.lean) checks the deterministic implication from spread forcing closure.

## Costs at AND, including a repeated child

Start an input at its singleton record, zero at the empty family and one at the family containing the empty record. At OR take the union. At AND take all pairwise unions of records from the two child families, discarding those that use two different labels in one group or have size above $r$. Minimize and close at each node.

On $V$ a retained union requires both constituent hits. Thus closure is the only source of a local gain. On $U$, two hitting records use at most one label per group in their union. The only possible local loss is the size cutoff.

For a first child record $T$, group the second child records $W$ by $`C=T\cap W`$. At each fixed intersection their total extra weight $`\sum_W\lambda^{-|W\setminus C|}`$ is at most one by (2) at the second child. There are at most $`2^r`$ intersections. Summing over $T$ using (2) at the empty set in the first child gives

```math
 \sum_{T,W}\lambda^{-|T\cup W|}\le2^r .
```

This bound counts the new labels of the second record even when most labels are shared. For a union of size $a$ the positive hit probability is at most $`(Lq)^{-a}`$. Hence one gate loses probability at most

```math
 2^r\left(\frac{\lambda}{Lq}\right)^r
 \le \left(\frac{8d}{\sqrt q}\right)^r
 \le q^{-r/20}.
```

Indeed $`d\le401q^{2/5}`$, $`L\ge q/(4d)`$ and $`8\cdot401\le q^{1/20}`$.

## Counting a DAG

There are at most $`2q^{r/40}`$ nodes after merging repeated raw leaves and constants. Outside the union of the local gain events on $V$, a hit at any node implies a true gate by induction in topological order. The output hit probability is at most $`2q^{r/40-5r}\lt q^{-r}`$ since the circuit rejects all negative tests. Any single record hits with probability at least $`q^{-r}`$, so the output family is empty.

On $U$ outside the union of the local losses, a true gate implies a hit by the reverse implication in the same induction. Thus with empty final family the true output has probability at most $`2q^{r/40-r/20}`$, proving (1). Each event was charged once per physical node.
