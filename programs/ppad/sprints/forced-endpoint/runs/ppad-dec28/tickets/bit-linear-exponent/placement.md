# Keeping spread after placement

Use [the entry and record estimates](moments.md). The object here is a probability distribution on forbidden patterns. The weights are used only in the proof. Let $`\kappa=m z^A`$, and call the distribution spread if for every set $`B'`$ of $j$ literals its mass on patterns containing $`B'`$ is at most $`c_0\kappa^{-j}`$ for a fixed constant $`c_0`$.

## Starting outside a center

Fix any request $`C'`$ of at most $h$ literals. Assume a spread distribution on nonempty feasible patterns of at most $h$ literals. In the application each pattern completes $`C'`$ to an original prohibition. Before catalog checks, expose up to $2h$ particular evaluation pairs, allowing arbitrary fixed values. These will witness catalog occurrences of vertices of $`C'`$. The distribution may depend on those values but is fixed before observing the remaining random entries.

Discard patterns touching $H$, any vertex of $`C'`$ or any of the at most $2hz$ labels in the exposed usable entries. Touching includes both sources and targets. Each label belongs to at most $12m$ possible literals in those capacities, so the weight lost is $`O(z^{2-A})`$. Discard also any pattern having a directed cycle, including a self arrow. For a simple cycle of length $j$ there are $`O_h(m^j)`$ choices of arrows with maps and slots. Spread bounds this loss by $`O_h(\sum_{j=1}^h z^{-Aj})`$ times $`c_0`$.

Select a most massive type of the survivors, specifying the number $r$ of arrows, their map and slot numbers and all equalities of vertices in some fixed ordering of the arrows. Renormalize. The number of types is bounded, so spread holds with another fixed constant. Write $`\nu`$ for this law and $v$ for its number of distinct targets. Its records are disjoint from all records of $`C'`$.

Two consequences will be used.

* Specifying $q$ vertex roles costs mass $`O(z^{-Aq/2})`$. Choose one incident arrow per role. At least $q/2$ distinct arrows are selected and each has at most $m$ choices of its remaining endpoint. Sum the spread bound.
* Specify a set $`B'`$ of $j$ actual literals at given roles, then prescribe any $q$ **other target roles**, meaning targets distinct from the targets of $`B'`$. The mass costs at most $`O(\kappa^{-j}z^{-Aq})`$. Take one additional incoming arrow for each of these targets. They are distinct, outside $`B'`$, and each has at most $m$ source choices. This holds even when a target role was already specified as a source. Such a configuration may simply have very small mass.

## Lower bound on mass placed

Use the [depth placement](printer.md#choices-at-one-record) with $`r_*=m/z^6,\ u=z/m,\ \lambda=r_*u`$. Only the $h$ upper catalogs receive the $v$ targets. Roots must avoid every usable entry. Count a pattern as placed if every target has exactly its designated occurrence, the designated entries are pairwise disjoint and the root condition holds. Exposed entries can be omitted because their labels were removed.

Use the signed count from [the parent](../bit-fixed-arity-names/avoidance.md#placement-in-the-top-catalogs) at `62cb4d100fced7d15f63f8a51d2d73ed7563e3a0`. Sum over assignments of distinct unused indices at the prescribed levels. Multiply the $v$ membership indicators by one minus the following violation count.

* Count each vertex occurrence in a usable entry other than its designated entry, if any. For roots count all occurrences.
* Count the intersecting pairs among designated entries.

Integrate against $`\nu`$ to give $X$. Good assignments are unique and all other contributions are nonpositive or zero. Thus $X$ is at most the mass placed.

Conditional on the fixed exposures, $`\mathbb E X\ge c_1\lambda^v`$ with a uniform $`c_1\gt0`$. There are at least $`(r_*/2)^v`$ assignments per pattern eventually. Each demanded eligible point has usable membership probability $`(1-o(1))u`$. In fact, given a nonzero multiplier and membership before the usability check, the multiplier remains uniform nonzero. Each other indexed point individually is uniform away from the demanded point. The conditional failure probability is at most $`(z-1)(n+1+p)/(m-1)=o(1)`$. Given the demanded usable memberships, an extra specified point in a designated entry costs $O(u)$ and a pair of designated entries intersects with probability $`O(z^2/m)`$ by checking each point, including whether the first entry contains the second target. Unassigned occurrences cost $`O(\lambda)`$ in expectation, since there are at most $`(h+2)r_*`$ entries. All comparisons use at most $v+1$ further entries at once.

After expansion, there are boundedly many types with $v$ or $v+1$ entry indices, according as the violation uses just designated entries or one extra. Each kernel is bounded by its required memberships, with at most one vertex demanded twice. Apply (2) of [the entry estimate](moments.md#entry-estimate) to each type at a sufficiently small fixed tolerance. Since $`\lambda\le1`$, outside probability $`O(z^{-P})`$ the placed mass is at least $`c_1\lambda^v/2`$.

## Removing large placed links

A lower bound on total placement alone could cost a factor $`\lambda^{-v}`$ even for one prescribed literal. We show we need lose only $`\lambda^{-1}`$ per literal. Write $`\nu_{\rm pl}(B')`$ for the **unnormalized** mass under $`\nu`$ placed and containing a given nonempty set $`B'`$ of $j$ literals. Let $`b'`$ count the distinct targets among those literals. Mark the link if

```math
\nu_{\rm pl}(B')\gt c_2\kappa^{-j}\lambda^{v-b'}. \qquad (1)
```

We will choose a fixed $`c_2`$. For a fixed $`B'`$ the probability of (1) is $`O(z^{-P})`$ even when up to $h$ **additional** entry pairs have been exposed arbitrarily after $`\nu`$ was fixed. Here and throughout this argument an exposure means conditioning only on specified pairs at given indices. No absence tests or catalog checks are imposed.

To prove it, fix the roles for $`B'`$ at bounded cost. Ignore the occurrences needed for its targets. For the $`v-b'`$ remaining targets upper bound placement by the number of distinct index assignments satisfying their membership demands alone. Classify according to the $q$ targets assigned among the at most $3h$ exposed entries, fixing their indices. Each such target has at most $z$ possible labels. On the remaining requirements use the restriction of $`\nu`$ matching $`B'`$ and these exposed memberships, divided by

```math
\kappa^{-j}z^{-(A-1)q}.
```

This measure has bounded mass by the second consequence above. Specifying any $`l'`$ more remaining target labels costs at most $`O(z^{-Al'})`$ in the divided measure by that same consequence applied to all $q+l'$ targets. Thus the entry estimate applies to the remaining $`s=v-b'-q`$ demands. Their expected count in this measure is $`O(\lambda^s)`$ by independence on distinct indices, and the upper deviation beyond another $`\lambda^s`$ has probability $`O(z^{-P})`$. This includes $s=0$ by the deterministic mass bound. Since $`z^{-(A-1)q}\le\lambda^q`$, summing the bounded collection of types proves the conditional assertion for a sufficiently large $`c_2`$.

A union over all possible literal sets would now be too expensive. Instead remove every placed pattern with any marked subset. Bound the expected removed mass by taking one representative pattern $`e'`$ at a time with its original weight. For each possible assignment of its $v$ indices, expose just those pairs. The probability of the required memberships is at most $`u^v`$. For **every** exposed value satisfying them, the preceding assertion bounds the probability that any of the at most $`2^h`$ subsets of $`e'`$ is marked by $`O(z^{-P})`$. We have dropped all other conditions for placing the representative. There are at most $`r_*^v`$ assignments. Integrating over $`e'`$ shows expected removed mass at most $`O(\lambda^v z^{-P})`$.

By Markov and the lower estimate, except with conditional probability $`O(z^{-P})`$ the remaining mass is at least $`c_1\lambda^v/4`$. Normalize what remains. A nonempty surviving link satisfies the reverse of (1), so its normalized mass is bounded by

```math
O(\kappa^{-j}\lambda^{-b'})\le O((m z^{A-5})^{-j}).
```

This is (3) of [the record estimate](moments.md#record-estimate). In particular a long chain, several incoming arrows meeting and a single shared field all fall under the same bound.

## Order of conditioning

We have shown the following for each fixed exposure of the center entries. With probability at least $`1-O(z^{-P})`$ over remaining catalog values, before filtering, there exists the displayed distribution of placed patterns disjoint from the center records. On each of those tuples that passes the checks, (4) of the record estimate bounds simultaneous realization of $`C'`$ and avoidance of all original extensions in the distribution. The exceptional tuples must still be weighted by the chance of realizing $`C'`$. This last charge is made using witnessed memberships of **only the center vertices**.
