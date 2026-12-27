# Mean list length and different matched labels

Assume the block moment and pattern conditions (5) of the [signed estimate](transfer.md). Alice sees a full sign word $x$ in the support of $`\nu`$. Bob sees a word $y$ with $`h=\lfloor\eta N\rfloor`$ stars. Use the independent laws $`\nu`$ and $`\pi`$ conditioned on $`y\in B`$, for a public column set $B$. A label $`(i,b)`$ is legal if $`x_i=b`$ and $`y_i=-b`$. In the two-rail encoding this is precisely the rail enabled on the row and disabled on the column. A star enables both rails.

It suffices that $`\pi(B)\ge 1-\xi`$ for $`\xi=1/(1024C)`$. This includes the requested exponentially small exceptional probability for all large $N$. All lower bounds below allow constants depending on $`\delta,\eta,C`$. Exact correctness is required everywhere on the product. Costs are measured on the specified laws.

## Two private lists

Let $`P(x),Q(y)`$ be sets of positions, each chosen from only the indicated input, such that $`P(x)\cup Q(y)`$ contains a known disagreement on every pair. Then

```math
w=\mathbb E_\nu |P(x)|+\mathbb E_{\pi\mid B}|Q(y)|=\Omega(N).
\qquad (11)
```

In fact a constant tail is forced. There is a fixed $`\gamma\gt0`$ such that either more than $`1/4`$ of rows or more than $`\xi`$ of conditional columns have respective list length greater than $`\gamma N`$.

Suppose both tail probabilities are at most the stated values. Keep $A$ and $F$ where the respective lists are at most $`\gamma N`$, with $`F\subseteq B`$. Then $`\alpha=\nu(A)\ge3/4`$ and $`1-\pi(F)\le2\xi`$. By (6),

```math
T(1_A,1_F)\ge 3/4-(4C\xi)^{1/4}-e^{-\Omega(N)}
=1/2-e^{-\Omega(N)}.
```

Every directional rectangle $`U'\times V'`$ has absolute signed mass at most $`e^{-\kappa N}\sqrt{\nu(U')\pi(V')}`$ for some fixed $`\kappa\gt0`$ and large $N$, by (7). Thus a partition of $`A\times F`$ into $M$ such rectangles must have $`M\ge e^{2\kappa N}/9`$ for large $N$, by Cauchy–Schwarz. This step requires disjointness only of the transcripts we now construct.

Send both lists as subsets, using a fixed enumeration of subsets of size at most $`\lfloor\gamma N\rfloor`$. Exchange all symbols on their union in position order, allowing two bits for a partial symbol. Return the first disagreement there. At $`\gamma\lt1/2`$ this uses at most

```math
2NH_2(\gamma)+6\gamma N+2
```

bits by the binomial entropy bound, where $`H_2`$ is binary entropy. Each transcript restricts the two inputs separately, and fixes the directional answer. Taking $`\gamma`$ sufficiently small contradicts the partition estimate. This proves the tail claim and (11). Either side alone could use the empty list if the other lists every position. The statement is about their sum.

For the analogy with fractional assignments, the [supervisor's rank argument](https://github.com/amcnamara/research-complexity/blob/bfd478c8547ada5013b0dc63926db799d98268de/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-072445-hour-four.md#addendum-on-the-cost-of-overlap) also applies on this retained product. A family of real matrices supported on individual legal labels and summing to one there has rank sum times mean sum of squares at least $`e^{2\kappa N}/9`$, using zero extension outside $`A\times F`$ and the unconditioned product for the mean. Indeed (7) controls each weighted singular term, and Cauchy–Schwarz sums them. Positive marginal weights on the support preserve rank. For nonnegative assignments the mean sum of squares is at most one.

## Charging the union once per label

Cover the product by any $L$ directional rectangles. Write $`L_i`$ for the number carrying label $i$ (a position and sign together), $`p_i`$ for the probability of matching at least one of them under the specified conditional product, and $`\mu_*=\sum_i p_i`$ for the mean number of **different** matched labels. Then

```math
\Omega(N)\le\sum_i\min(1,\sqrt{L_i p_i})
\le\sqrt{L\mu_*},\qquad L\mu_*=\Omega(N^2).
\qquad (12)
```

The conversion is [the earlier cheaper-side construction](https://github.com/amcnamara/research-complexity/blob/3f43759cd3e9d1570f22db493886a18b62ac1db9/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-completion/labels.md#selecting-the-cheaper-side-locally). Process the copies separately for each label. From each rectangle delete rows and columns previously marked for that label. If the remaining side masses are $`a,b`$, mark the entire cheaper side at cost at most $`\sqrt{ab}`$. The remaining products in this accounting are pairwise disjoint **within that label**, since in each product an entire side is marked. Their total probability is at most $`p_i`$. Thus the cost for this label is at most $`\sqrt{L_i p_i}`$ by Cauchy–Schwarz. Marking all incident rows instead costs at most one.

At each input list the positions of its marks. Every matching pair has the corresponding position marked on at least one side, even if its rectangle lost that pair before its turn. The union of the private lists therefore contains a disagreement. Apply (11) and Cauchy–Schwarz across labels. The conversion uses the union probability, without charging a separate probability for each overlapping copy. A failure of (11) would only defeat this sufficient argument. Arbitrary lists do not automatically realize a small rectangle cover with low mean. Here both statements hold.

## Actual input wires

Suppose a monotone binary circuit with $g$ gates accepts singleton encodings of the row support and rejects every column in $B$. Choose **any** accepting proof for each row, using both wires at AND and one true wire at OR. Independently choose any rejecting proof for each column, using one false wire at AND and both wires at OR. Use consistent choices at a reached gate. No probability distribution on choices is needed.

For each individual wire from an input rail into a gate, take the rows whose proof uses it times the columns whose proof uses it. This rectangle lies inside the legal rectangle of that rail. The rectangles cover, since a common wire can always be followed from a discrepant gate until reaching a rail. A constant cannot be discrepant. Any other wires used by both proofs count as matches even with different histories. There are at most $2g$ input wires. A circuit consisting just of a source cannot meet these premises for large $N$, by (11). Thus

```math
g\mu_{\rm wire}=\Omega(N^2)
```

where $`\mu_{\rm wire}`$ counts distinct rail labels **after intersecting the sets of physical input wires**, averaged over the original product conditioned on $B$. In particular bounded mean requires quadratically many gates. If instead the proofs identify a common rail vertex even when the wires differ, there are at most $2N$ rectangles and the resulting mean is linear. This is a different measurement. Neither one counts common proof histories.

The bound does not exclude a polynomial circuit with enough sharing and overlap. A cover by itself gives no upper bound on the size of a circuit realizing those proofs.
