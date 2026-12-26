# A quadratic cost for imposing the specializations together

Fix the [graph and certificate table](construction.md). It has $`d=\Theta(v)`$ owners, each of which has an independent matching test of monotone cost $`2^{\Omega(v)}`$ under the audited sparse host premise. An **owner** is an index of the original graph. Output groups below may repartition the remaining labels arbitrarily.

Fix any individual variable edges to constants, leaving the other edges on their original positive labels and leaving the original constants in place. Copies of a label may be fixed differently. Write $`P_b`$ for the number of fixed physical edges in the two banks at $`S_b,T_b`$ and $`Y_b`$ for the number of dispersed pairs of owner $b$ still carrying variables. Then the following is necessary for the resulting graph to compute an exact OR of at least $`\alpha d`$ outputs of monotone cost at least $`2^{\beta d}`$ on pairwise disjoint alphabets, for any fixed $`\alpha,\beta\gt0`$:

```math
\sum_b(P_b+Y_b)=\Omega_{\alpha,\beta}(d^2).
\qquad (1)
```

The statement assumes the OR rejects zero. This is automatic for nonconstant monotone outputs. More generally require every output to reject zero. Each then equals the graph on its own slice with the other inputs zero, so is monotone. Unused labels can stay outside the groups. Monotone cost counts binary AND/OR gates, with constants, wires and sharing free, and unrestricted redesign.

For designated sets as in the [earlier obstruction](https://github.com/amcnamara/research-complexity/blob/4843c98aff0e557a4c2ce10afea5cb360da6ee4e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/obstruction.md), keeping only occurrences meeting the sets gives $`\sum_b Y_b=o(d^2)`$ by the dispersed matching. Those sets contain both bank selectors except for a possible $`o(d)`$ owners. Thus (1) forces $`\Omega(v^2)`$ **additional** fixes at bank edges if all but sublinearly many owners are retained. We give the local bound below to handle arbitrary discards, even a constant fraction. It excludes joint use of (4), where the incident wires are retained. It also excludes a repair by clamping the incident copies of a sparse set of guards.

## Two different output groups cannot share a critical read

Identify an input with the set of its true surviving labels. A minterm is an inclusion-minimal accepting input. Every minterm of an exact OR on disjoint groups lies inside one group. Indeed a passing group still passes after deleting every label outside it. Conversely a minterm on a group slice is a global minterm, since its subsets are on that slice too.

For each hard group choose an owner $b$ and a minterm $`D_b`$ within the group with a successful certificate owned by $b$. We may insist that at least $`\beta d/2`$ original labels of $b$ belong to this group, for large $d$. To see this, retain on the group slice just the owners witnessing at least one of its minterms. Their OR is still the group function by monotonicity. An owner's terms use its own labels and at most one other label $`w_{a,b}`$. Separate by helper index, allowing also the ordinary case. For each index the function is monotone on at most one more bit than the number of that owner's labels in the group. If all these numbers of owner labels were below $`\beta d/2`$, the OR of at most $`d(d+1)`$ monotone DNFs would cost $`O(d^3 2^{\beta d/2})`$, a contradiction. This argument constructs a circuit and uses no lower bound on the cost of an OR in terms of its parts.

An owner has at most $`18d`$ labels. Disjointness therefore gives $`\Omega_{\alpha,\beta}(d)`$ distinct chosen owners. Keep one group per such owner, with its witnessing minterm. Call the resulting index set $I$. All constants on every owner outside $I$ remain exactly as chosen.

Put $`\delta=1/64`$ and take
```math
J=\{b\in I:P_b\le\delta d,\ Y_b\le\delta d\}.
```

Every $`b\in J`$ has a nonempty set $`W_b`$ of still-variable mandatory flags at $`S_b`$. All are required by its certificate and hence belong to $`D_b`$. In fact $`|W_b|\ge d-P_b`$. The containment is proper since many of the selected cycle flags are unpinned. Thus $`W_b`$ alone loses, irrespective of the new ones anywhere in the graph.

We prove the following local necessity for every ordered pair of distinct members $`b,a\in J`$:

```math
\text{At least one of the two bank reads of }w_{a,b}\text{ is fixed.}
\qquad (2)
```

Suppose both reads are live. The single bit $`w_{a,b}`$ lies in $`W_a`$ and hence in the other group. Its singleton loses. We will construct a losing input $X$ of owner $b$ whose union with this singleton wins. Moreover every accepting subset of the union will need **both** that bit and all of $`W_b`$. This contradicts the minterm property across the two groups.

## Constructing the conflicting input

Keep exactly the mandatory vector $`W_b`$ for $b$, and initially set all other owners' variables to zero. No owner other than $b$ can now win, even when we add core and cycle flags of $b$. Such an owner sees the labels of $b$ only through a single mandatory helper read, so a win would already occur on $`W_b`$. The same holds for all subsets by monotonicity. This deals in particular with discarded owners whose wires have been set to one.

We can force any pair of addresses $`j,a`$ in **every** feasible cycle word of $b$. In each cycle with no fixed edge, turn on just the prescribed matching of the repeated codeword. Each touched cycle has a feasible matching from $`D_b`$. Enable such a choice there, respecting constants. At most $`P_b\le d/64`$ cycle positions can differ, so decoding always returns the intended addresses. There is at least one feasible word. For these addresses the mixed option is blocked until the $`T_a`$ read of $`w_{a,b}`$ is supplied.

It remains to pick $j$ and the core input. There are two cases.

**A full core matching is feasible at the first bank.** Pick an inclusion-minimal set of true free core flags sufficient for a full matching there, and let $M$ be such a matching. Every free flag in this set belongs to $M$ and deleting any one destroys all full matchings there. There are at least $`h-P_b`$ such flags, since at most $`P_b`$ requested edges could be fixed ones. As $`h-P_b\gt Y_b`$ for large $d$, choose one of these indices $j$ with $`y_{b,j}`$ fixed.

* If this second read is zero, keep all the selected core flags. Every full matching at the first bank uses $j$, so the ordinary certificate fails on the second read. The first mixed choice succeeds upon adding the helper.
* If the second read is one, delete the critical free flag at the first bank. No full matching remains there. The second mixed choice succeeds upon adding the helper by using $M$ and the fixed second read.

**No full core matching is feasible at the first bank.** The chosen certificate on $`D_b`$ must already use the second mixed choice, with some matching $M$ and position $`j\in M`$. Keep its core assignment and this $j$. The successful second read need not be constant in this case. Force the new helper address $a$ by the independent cycle choices. The ordinary case is impossible on every input, and the second mixed choice succeeds when supplied with the new helper.

In both cases the resulting $X$ loses and $`X\cup\{w_{a,b}\}`$ wins. Adding the bit can affect the certificates of owners $a$ and $b$ only. A certificate of $a$ still cannot pass, since $`W_a`$ contains more than that one bit. All winning subsets therefore require a certificate of $b$, hence all of $`W_b`$. They require the added bit too, since $X$ loses. A minimal winning subset contradicts disjoint groups as claimed. This proves (2).

## Accounting and scope

Each ordered pair in (2) charges a different bank label. Consequently

```math
\sum_{b\in I}(P_b+Y_b)
\ \ge\ \delta d\,|I\setminus J|+|J|(|J|-1).
\qquad (3)
```

At least half of $I$ lies on one side of this partition, so the right side is at least quadratic in $d$. This proves (1), with charges only to owners actually witnessing the retained hard groups. Discarding arbitrarily many other blocks and setting their wires to arbitrary constants cannot pay this bill. In particular there is no linear family of hard groups on owners with $`P_b,Y_b=o(d)`$ uniformly. The same holds when those conditions have just $`o(d)`$ exceptions. For the designated two-vertex sets, fixing only wires avoiding those vertices gives $`P_b=Y_b=0`$ on retained owners. Even making consistent guard commitments for $`o(d)`$ labels per owner changes only $`o(d)`$ bank wires because multiplicity is two.

**A matching repair cost.** There is a way to keep a linear number of exponentially hard outputs if arbitrary further restrictions are allowed in this example. Since $`d=4^p`$ is one modulo three, $`e\le 3\lfloor d/3\rfloor\lt d`$. Fix the cycle edges to a single word with first address outside $E$ in every block, using its prescribed matching and deleting the alternatives. Set all dispersed wires to zero. Only ordinary certificates remain and no dispersed request is needed. Keep all core and mandatory flags, with equal reads of the mandatory labels. This is now the exact OR of hard matching tests conjoined with their mandatory flags. It costs $`16d^2`$ bank fixes in the same graph. It even comes from a literal restriction on cycles followed by removal of unused occurrences.

Thus the quadratic cost is sharp here. The example answers the question about imposing the individual physical specializations, and rules out any universal subquadratic repair of them. It leaves open a universal theorem allowing a linear number of further incident fixes per owner. It does not cover changing the original constant edges, relabeling wires with fresh variables, or redesigning the projection. The monotone cost in the argument does allow arbitrary circuit redesign.

## Covers designated after regrouping

There is a stronger reading of (3). For each chosen owner count in $Y_b$ only the live dispersed pairs whose labels belong to its selected hard group. In the first-bank feasibility test keep the owner's core labels **outside that group** at zero throughout. Then every essential free edge in a minimal completion is in the group, so the reduced count suffices to choose $j$. If no full matching is feasible in this slice, the chosen certificate on $D_b$ still supplies the bypass.

For clarity, in this strengthening the slice restriction applies **only to the core matching flags**. The cycle flags are chosen across the original owner's alphabet, as in the proof. They have no dispersed reads or helper uses, so changing them has no effect on the safety argument. A chosen label of $W_b$ and the added helper in $W_a$ still force incompatible groups in every accepting subset. Thus (3) with the reduced count applies even if the designated sublinear vertex sets are chosen for the new hard groups after repartitioning. Each such set meets only sublinearly many pairs of its representative owner's dispersed matching.
