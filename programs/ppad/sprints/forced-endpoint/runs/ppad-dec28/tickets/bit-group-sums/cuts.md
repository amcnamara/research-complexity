# One record for all small cuts

GEOMETRY · 29 December 2026 UTC · [Simultaneous reads](thinning.md) · [Local code checks](guards.md)

Here is a necessary condition on **arbitrary** witnesses, with no group restriction. Every small separator between a row and its high table must almost determine the low name of the row, even in a graph allowing shared gates and other rows on the near side. This conclusion holds simultaneously over all cuts, up to a common record and a common exceptional set. Yet a verifier accepting **all** claims with suitable witnesses achieves the stronger condition of exact recovery on every such cut using fewer than $`p\log p`$ extra bits. A lower bound using the cuts must account for sharing.

## Simultaneous lists

Use $`p=b^2`$, $`w=2k=\log_2 p`$, $`q=O(pw)`$, the [test law and all-name soundness](thinning.md#precise-statement), and the [marked port graph](thinning.md#a-graph-independent-of-the-recipes) on rows, table bits and auxiliary pins. The following assertion holds at **every** fixed balanced $h$. Choose any constant $`0\lt\epsilon\lt1/2`$ and put $`s=\lfloor p^\epsilon\rfloor`$. A cut for row $i$ is a set $B$ of at most $s$ vertices, excluding $i$, such that in the graph with $B$ deleted the component of $i$ contains no table vertex of high name $`h_i`$. Table entries on $B$ are allowed.

One common record $U$ of $`O(p/w^2)`$ bits per accepting assignment suffices. Outside a set of tables of probability at most $`2^{-p/(2w)}`$, **every** accepting assignment on the test has at most $`2p/w`$ exceptional rows. For every other row $i$ and **every** cut $B$ for it, a list obtained from

```math
 (h,U,i,B,\text{values on }B)
```

contains the actual low name $`z_i`$ and has size at most $`\lceil sw^3\rceil`$. The lists are determined by the circuit. They need not be cheap to compute. No cost of a physical computation is waived.

Record every marked gate's controlling port, or that there is none. The threshold exponents in the [graph construction](thinning.md#a-graph-independent-of-the-recipes) give length $`O(p/w^4)`$ or less. Fix the record. For any row, cut and assignment on the cut, look at **all** accepting test samples with these data, allowing arbitrary accepting histories. For every low name attained at that row, all their tables agree with its report there. To prove this, copy the entire component of the row from one assignment into another with the same data. Every exposed cone is from a single assignment because each is a clique and all cut values agree. By [the controlling-port induction](SparseRecord.lean) with every controller retained, the hybrid is accepted. All entries of the row's high table come from the second assignment or are common. All-name soundness proves the assertion, even if other rows also changed.

Thus each nonempty class specifies a partial assignment on the full table. Its positions are all the names attained at that row, with the high part fixed. There are at most $`2^{O(sw)}`$ such patterns per controlling record. One can specify the row, the cut vertices out of $`O(pw)`$ possibilities and the values of at most $`k+1`$ pins per vertex using $`O(sw)`$ bits. The component needs no description.

Given a full table and the record, greedily take agreeing patterns contributing at least $`\lceil sw^3\rceil`$ new entries until none exists, with a fixed tie rule. Add this list to $U$. There are at most $`p/(sw^3)`$ selections. Including the record, it takes $`O(p/w^2)`$ bits. Call the union of their positions $E$. For a fixed list covering more than $`p/w`$ positions, a uniform table agrees with probability at most $`2^{-p/w}`$. A union bound over all records and lists gives the claimed exception probability.

For any remaining table, at most $`2p/w`$ rows refer to positions in $E$. This uses both requests per used address. Outside these rows, every pattern obtained from **any** actual cut agrees with the table and contributes fewer than $`\lceil sw^3\rceil`$ positions outside $E$. Output those low names, using the empty list on inconsistent or oversized data. This proves the simultaneous claim.

## A consequence in bits

Suppose a successful history is selected on each true sample, by any rule. For each row with at least one cut fix a cut depending only on the graph and $h$, and let $`V_i`$ be its values. On the set $J$ of these rows the indicators of row exceptions, including the exceptional tables, have sum of expectations $`O(p/w)`$. The list bound gives

```math
 \sum_{i\in J} H(z_i\mid U,V_i)
 \le |J|\log_2\lceil sw^3\rceil + O(p).
```

Indeed pay one bit for an exception flag per row and at most $k$ bits if exceptional. The entropy of all the low names at this fixed $h$ is $`2b\log_2((b/2)!)=pk-O(p)`$. Removing the rows off $J$ costs at most $`(p-|J|)k`$. Conditioning on $U$ once and using subadditivity therefore gives

```math
 \sum_{i\in J} I(z_i; V_i\mid U)
 \ge |J|\big((1/2-\epsilon)w-O(\log w)\big)-O(p).
```

Here $I$ denotes conditional mutual information. For sufficiently small fixed $`\gamma\gt0`$, each graph ball of radius $`\rho=\lfloor\gamma w/\log w\rfloor`$ has at most $s$ vertices by the degree bound. For a uniform balanced high assignment the expected fraction of rows within this distance of their own table is at most $`s/b=o(1)`$. Thus for typical $h$ and $`p-o(p)`$ centres all spheres of radii one through $`\rho`$ are cuts. Summing the information lower bound over radii gives $`\Omega(pw^2/\log w)`$. Spheres for different centres can overlap, and their information can come from the same pins. The next example rules out converting this sum directly to a length bound.

## Exact recovery across every small cut with fewer fields

Take any fixed integer $`D\ge1`$. With only

```math
 O\left(\frac{pw}{(\log w)^D}\right)
```

auxiliary bits, there is a fixed layout of constant depth with $`p\log^{O(1)}p`$ ports satisfying all the following properties.

* Every public string including every false claim has exactly one accepting extension. At fixed $h$ on true samples it is a group sum. In fact the extension is linear in public pins.
* For **all** accepting assignments and every row and cut as above, agreeing on the cut at fixed $h$ forces the entire row to agree. There is no side record and no exceptional set.
* Changing a single low name bit, table bit or report while holding the auxiliary bits fixed causes rejection. Every single auxiliary flip also causes rejection.

Here the graph is exactly the one used in the necessary condition, formed from the printed verifier. We give a nonuniform existence proof.

**Core.** Set $`L=\lfloor\log_2 w\rfloor^D`$, $`n=p(k+2)`$, $`m=\lceil n/L\rceil`$, $`N=n+m`$. Use the $n$ public low name, report and table pins themselves as systematic coordinates, with only $m$ supplied parity coordinates. Use $m$ checks with four incidences per coordinate and check sizes as equal as possible, at most $`5N/m`$. Choose the allocation by a random bijection as in [the core proof](guards.md#a-systematic-core-with-local-checks). For $`1\le t\le\sqrt N`$ the chance of any nonzero word of weight $t$ satisfying the checks is at most

```math
 \binom{N}{t}\binom{m}{2t}
 \left(\frac{5t}{2m}\right)^{4t}
 \le\left(\frac{C N t}{m^2}\right)^t
```

for an absolute constant $C$. Indeed the $`2t`$ target checks have at most $`10tN/m`$ incidences out of $`4N`$. The sum tends to zero since $`N^{3/2}/m^2=O(L^2/\sqrt N)`$. Choose a realization of distance greater than $`\sqrt N`$. Select an information set, use $n$ of its positions as the public inputs by permuting columns and fix surplus information coordinates to zero. This preserves the distance and the arity bounds.

**Extra parity tests.** On the $N$ core positions choose sixteen permutations such that for every set $S$ of size $`1\le t\le N/2`$, the union of its images has at least $`t/4`$ vertices outside $S$. To see existence, failure for independent uniform permutations has probability bounded by the sum over those $t$ of

```math
 \binom{N}{t}\binom{N}{\lfloor t/4\rfloor}
      \left(\frac{5t}{4N}\right)^{16t}
 \le \left(e^2(5/4)^{16}(t/N)^{14}\right)^t .
```

We padded the possible exterior vertices to $`\lfloor t/4\rfloor`$ and used monotonicity of binomial coefficients through $`N/2`$. The base on the right is strictly below one throughout and tends to zero at every fixed $t$, proving the sum tends to zero.

For each permutation split its directed edges into batches of at most $L$, with only the last possibly shorter. For each batch add a new auxiliary pin for the parity of the **distinct** core endpoints of that batch. Check this equality on the actual pins. This adds only $`16\lceil N/L\rceil`$ bits. The new pins are uniquely determined on every core word.

**Physical graph.** Each check is a parity or fixed-value test on $`O(L)`$ pins. Use a separate tree of constant depth per check with arity at most $`\lfloor\log_2 w\rfloor`$ at each parity node, adding a level if needed and using direct truth tables. Use a single final AND on the test outputs. Check occurrences are bounded per pin before expansion, since a permutation uses a position at most twice as an endpoint. Every port of every table and copy is included. The expanded cost is $`p\log^{O(1)}p`$, and every fan-in and fan-out besides the final AND is polylogarithmic. Choose the clipping thresholds larger, as allowed in [the graph proof](thinning.md#a-graph-independent-of-the-recipes). Each test is now a single exposed cone at a final port, with its support made a clique. In particular the graph contains every permutation edge on the core, subject to identifying the pins of a row. High bits can be left unused. The distances and equality checks also prove the single-change claims.

**Recovery.** Deleting $B$ removes at most $`u=(k+1)s`$ core positions before row identification. A component of the remaining physical graph separates its core positions from the other surviving core positions even for the permutation edges. The smaller of the two core parts has size at most $`4u`$ by expansion. If the component contains row $i$ and avoids the entire table of high name $`h_i`$, the opposite part contains at least $`b-u\gt4u`$ positions. Thus the component has at most $`4u\lt\sqrt N`$ core positions. This holds for every fixed $`\epsilon\lt1/2`$ for all large $p$.

Suppose two accepting assignments agree on the cut. Replace the core pins inside the component by those from the other assignment. Every core check meeting the component uses only pins there or on the cut. All core checks still hold. The new core word differs from the old one in fewer than $`\sqrt N`$ places, so the two are identical by distance. This is the argument in the [Lean lemma](Guard.lean) `rim`, using the component and the deleted core pins as interior and rim. In the Lean formulation the distance premise for words agreeing **outside** the closed ball holds as well since $`5u\lt\sqrt N`$. The row is recovered exactly.

This example distinguishes recovery of the query from verification of its answer. It meets even simultaneous small-cut recovery with much less redundancy than the target width and permits a fresh false report at every row. The true read verifier must additionally exclude every such report after **arbitrary** changes to its auxiliary bits.
