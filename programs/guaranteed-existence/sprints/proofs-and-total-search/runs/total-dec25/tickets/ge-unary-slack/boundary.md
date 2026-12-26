# How many exposed indices need the full extra degree?

Use the [same CNF and costs](slack.md). At degree $5b$, a cheap integer proof needs refinements fixing **two entire additional nonpad blocks**. This requirement is spread across the formula. For $`b=\lceil\log_2 t\rceil`$, the minimum number of exposed indices requiring such refinements for every value of their own pad, among polynomial-mass proof families, is of order $`t/\log t`$. The lower constant may depend on the polynomial bound. The conclusion also holds with local reference signs, giving a bounded-occurrence example at $b=1$.

## Counting indices

Take an arbitrary integer identity of mass $L$ at degree $3b+s$. Keep just its violation terms, reduce repetitions, discard contradictions, merge identical columns and assign each surviving term any one eligible source. A pair $(j,u)$ counts if some nonzero term with an exposed source for $j$ has raw pad word $u$ on that source and fixes at least two entire extra nonpad blocks. Let $J$ be the set of indices $j$ for which **all** $B$ pairs count, and put $`h=\lvert J\rvert`$. Define

```math
D=2^{2b-1+s},\qquad C=D+3\cdot 2^s L.
```

Then the following holds for every source choice, even with extra degree beyond $5b$.

```math
2^t\le (2C)^h C,\qquad
h\ge \frac{t+1}{1+\log_2 C}-1.
```

Choose the raw word in each exposed pad **separately**, constant across rows. For every index outside $J$ choose a word whose pair does not count. For each member of $J$ choose any word. The root pad is arbitrary. Use the row distributions of [the main proof](slack.md) with these pads.

For an active $j$ on row $i$, let $`N_{j,i}`$ be $D$ times the expected signed contribution from terms charged to $j$. These numbers have three properties.

1. Each has absolute value at most $`2^s L`$, by the source probability bound $`2/B^2`$. Each row sums to $D$, since all other clauses vanish.
2. Each is an integer. In a term matching the pads, condition on the two exposed words. Suppose $`r\le s`$ further nonpad bits are specified with $f$ full blocks among them. Their full signs constrain independent uniform orientations or the common sign, each up to negation. The sign constraints are inconsistent or fix $`e\le f`$ such random signs. In the consistent case the conditional probability is
```math
2^{-e}\cdot 2^{-(b-1)f}\cdot 2^{-(r-bf)}=2^{-r+f-e}.
```
Multiplying by $`2/B^2`$ and then $D$ gives an integer.

3. For each $j$ outside $J$, this integer contribution is identical on all its active rows. Indeed every surviving term there has $`f\le 1`$, so $e=f$ and the conditional probability is $`2^{-r}`$. This holds even for terms specifying parts of many pads because the chosen pad vector is fixed.

Mark stage $k$ if one of $`a_k,b_k,c_k`$ belongs to $J$. There are at most $h$ marked stages. Define $`A_k`$ for $`1\le k\le t`$ by using $`N_{a_k,i}`$ on the third row of stage $k-1$. Take $`A_0`$ from the first row of stage zero. At **each unmarked stage** the row equations give

```math
A_{k+1}=D-2A_k.
```

In particular, the next index can have row-dependent contributions. Its value on exactly the row needed was used to define $`A_{k+1}`$. This is why one marked stage per index suffices.

Write $`V_k=\lvert 3A_k-D\rvert`$. The odd-denominator argument gives $`1\le V_k\le C`$ everywhere. At an unmarked stage $`V_{k+1}=2V_k`$. At a marked stage we still have $`2V_k\le 2C V_{k+1}`$. Multiplication gives the claimed bound. Thus any proof of polynomial mass and logarithmic degree must use $`\Omega(t/\log t)`$ such indices, hence at least $`\Omega(Bt/\log t)`$ distinct charged terms. At degree $5b$ each of these terms uses exactly the full budget. This counts the distribution of necessary refinements across indices, without claiming an optimal number of raw terms.

## Matching the index bound

For $`0\le h\lt t`$ partition the stages into $h+1$ consecutive nonempty intervals of lengths at most $`q=\lceil t/(h+1)\rceil`$. Use seed zero in each interval. Within it put $`w_{b_k}=w_{a_k}`$, $`w_{c_k}=1-w_{a_k}`$ and normally $`w_{a_{k+1}}=1-2w_{a_k}`$. At every boundary before a new interval reset $`w_{a_{k+1}}`$ to zero. Do not reset the last output $`w_{a_t}`$.

In the base proof each reset leaves a deficit $`\delta_k Y_i`$ on the third row $i$ of the preceding stage $k$, with $`\delta_k=1-2w_{a_k}`$. This follows by expanding the weighted sum into its leaf coefficients even with incorrect row sums. Add $`\delta_k`$ times the leaf identity of degree $5b$ from the main proof using $`j=b_k`$, which occurs exactly twice. The deficit is repaired pointwise. Each $`\delta_k`$ is odd, so all pad words on the chosen index have nonzero refined exposed terms. No other index needs a refined exposed source. In particular these terms cannot cancel against corrections at other boundaries, which use different private pads.

The integer weights and deficits are at most $`2^q`$ in absolute value by the explicit recurrence. There are $`O(tB^3+hB^5)`$ terms before merging, each using $O(q+1)$ coefficient bits and $`O(b\log(2+tb))`$ bits for literals and source. Mass is at most

```math
O\!\left((t B^3+h B^5)2^q\right).
```

One can also fix a spacing $q$ and take the last interval shorter, giving $`\lfloor(t-1)/q\rfloor`$ resets. At $`q=\lceil\log_2 t\rceil`$ this gives the asserted matching order for $h$ and polynomial generation time including signed unit expansion. For general $q$ the binary description takes polynomial time in the listed bit bounds. The lower bound forces $`C\ge 2^{(t-h)/(h+1)}`$, compared with the exponent $q$ in the upper bound. This does not improve the general endpoint mass upper bound from the main proof.

## Local references

The shared reference in the main construction appears in many clauses. Here is a variant preserving all degree thresholds and asymptotic costs while limiting occurrences. For each of the $10t-2$ leaves and internal nodes $v$ use a private reference sign $`M_v`$ and node sign $`p_v`$. Its value is $`[p_v\ne M_v]`$. For each addition at parent $w$ use $`M_w`$ as reference for all three signs. For each child $v$ include the four violation patterns on $`(p_v,M_v,M_w)`$ with unequal references. Assign them signs giving

```math
[p_v\ne M_v]-[p_v\ne M_w].
```

Adding these two edge corrections to the local addition error gives the true sum of the two child values minus the parent value. Telescoping, the two base identities and their weight bounds therefore persist. Use the output node's own reference for each copy and the global root's own reference for the root test. For projection simply choose every $`M_v=M`$, sampling raw words independently given their signs. All edge violations vanish, and the individual uniformity and sign counting arguments above still apply.

To express a leaf in the escape or reset construction, take the parent $w$ in the chosen two-leaf tree and use $`[p_v\ne M_w]`$ in the leaf identity with reference $`M_w`$. Add the correction on this edge to recover $`[p_v\ne M_v]`$. The extra correction uses only base clauses.

There are now $29tb$ variables. The $2(7t-2)$ edges each add $`B^3/2`$ clauses, giving $`(148t-16)B^3/8`$ listed clauses in total. Every leaf is a child at most four times, once globally and at most three times in the index trees. Each internal node is a child at most once. A node sign occurs in its own addition, at most four parent additions and four associated edge corrections, at most one copy and at most one root test. A reference occurs in its own addition and at most two child corrections, at most four corrections as a child, at most one copy and at most one root test. Exposed signs and pads have only their own tests or copy. Thus every bit occurs in at most $`12 B^3`$ clauses.

The primal graph also has pathwidth $O(b)$. Put leaves at their row stage, internal nodes at the last stage of their subtree in the left-associated trees, and each exposed pair and pad at the last stage of its index. Put the root pad at the final stage. All references stay with their nodes. An index spans at most two consecutive stages and the global partial sums advance by at most one stage at a time. Every clause therefore lies in one or two consecutive stages. Each stage has three leaves, at most three new global sums, and at most four ending indices with at most two new sums each. Together with their references, exposed signs and pads this is at most 41 blocks. Taking bags of two consecutive stages, with a single bag when $t=1$, covers all edges and keeps every bit in consecutive bags. At $b=1$ this gives bounded pathwidth and bounded occurrence on a 3-CNF whose degree-four integer mass is exponential and whose degree-five integer mass is linear.

## Verification

[Slack.lean](Slack.lean) adds `localAddition` and `localEscape` without axioms. `UnarySlack.sparse` proves the product bound with the given cap, unmarked recurrence and dyadic right hand side, using `propext`, `Classical.choice` and `Quot.sound`. Projection, counting, graph bounds and the assembly remain hand proofs. Use the pinned commands in [the main proof](slack.md) and run `python3 -B boundary.py` in this directory.

[boundary.py](boundary.py) checks both variants with exact multilinear coefficients for all reset spacings $1$ through $t$ at $`1\le t\le 12`$, and with spacings $1,6,64$ at $t=64$. It also checks the two base identities, direct escapes, sign-level source containment, counts and stage spans, and samples row supports for $`t\le 5`$. Complete sign patterns represent all raw parity words as in [check.py](check.py). At $t=64,b=q=6$ both variants use ten indices for refined exposed terms. Their reset proofs have masses 86,408,822,784 and 86,683,156,480 respectively. The maximum listed occurrence count for the local version at $t=64,b=1$ is 40. These computations check examples of the upper bounds. They do not certify general optimality or settle priority.
