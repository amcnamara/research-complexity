# Stripping first and then bounding all shared subpatterns

Fix a core and the name relations in one term. The term can be chosen after seeing the entire deterministic list. After specialization, express failure as a union of forbidden patterns of at most $h$ literals. A literal fixes one of the six name slots at a background position to a label. Remove impossibilities, and discard the term if an empty pattern is forbidden. Use the [printer and scales](records.md) and [short enumeration](short.md).

**Claim.** Outside an $`o(1/M)`$ fraction of indices, any listed background $Y$ avoiding these patterns has a family of nonempty prohibitions of size at most $h$ and total weight at most $`z^{H_h}`$, every literal of which disagrees with $Y$. Each prohibition of size $i$ weighs $`m^{-i}`$. Avoiding this family implies avoiding all original patterns. The family may depend on the particular index. The exceptional fraction is uniform in the choice of the term.

## A possible obstruction at a single index

Take an avoider $Y$, including its actual seed data. From every original pattern erase all literals agreeing with $Y$. At each remaining size $r$ separately take a maximal subfamily of distinct remainders with at most $`\Lambda^{r-j}`$ members containing any $j$ given literals, including $j=0$, where $`\Lambda=m z^A`$. This is the [tight-set count](../bit-linear-exponent/tight.md) applied **after** erasure. Each remainder contains a tight set attaining the cap. A selected remainder is itself tight, and the capacities are integral. There are at most $`\binom rj\Lambda^j`$ tight sets of size $j$ by counting incidences with the selected family.

If no empty set is tight at any size, take all these tight sets. Their weight is at most $`\sum_{r=1}^h(1+z^A)^r\le z^{H_h}`$. Each original pattern contains one. Otherwise for some $`1\le r\le h`$ there is a uniform law on $`\Lambda^r`$ remainders, with mass at most $`\Lambda^{-j}`$ on any $j$ specified literals. Fix one witnessing original pattern per remainder. Call the remaining literals blue and the erased ones red, ordering the blue ones by slot. Red values are those of $Y$. A blue request records its role among the $r$, source position and target name. It can forget which of the six slots was used. Fixed requests in $j$ roles have probability at most $`6^j\Lambda^{-j}`$. In particular the underlying literals at those roles are distinct even when source and target repeat.

The remainder law depends on all of $Y$. We will only use it to certify existence of a center inside a **different**, fixed family.

## Removing impossible requests

View a main name as belonging to its block, of size at most $`z^{R_0}`$. Each actual main-to-main arrow in $Y$ descends strictly in block level. It stays in the block of the proposed center. A red literal of that kind specifies an actual arrow. Only a vanishing fraction of the remainder law needs to be dropped for the following problems.

1. A blue source or target is special. There are $`O(m z^{R_0+4})`$ such literals, each costing at most $`\Lambda^{-1}`$.
2. Two required main targets in one record belong to the same block. Red-red is impossible by construction. For blue-red the actual records of $Y$ give $`O(m z^{R_0})`$ possible blue literals, even with arbitrarily chosen witnesses. For blue-blue there are $`O(m^2 z^{R_0})`$ ordered pairs of literals, each costing at most $`\Lambda^{-2}`$.
3. The graph of required main arrows on blocks contains a directed cycle. Take a simple cycle, possibly a loop. It contains $j$ blue arrows for some $`1\le j\le r`$, since the red arrows descend. Specify the $j$ blue target labels in cyclic order in at most $`m^j`$ ways. From each such block follow the intervening red path, possibly empty, then specify the next blue source and slot in the reached block. Each red step has at most $`6z^{R_0}`$ choices from the actual $Y$. The same bound specifies each next blue slot. With lengths summing to at most $h$ including the blue arrows, there are at most $`O_h(m^j(6z^{R_0})^h)`$ possibilities for the $j$ distinct blue literals. Multiply by $`\Lambda^{-j}`$ and sum over $j$. No restriction on how the red paths were selected is needed.

For each surviving witness let $S$ be the set of ordinary color identifiers actually used as codes at red slots, even for proposals that fell back. Then $`s=|S|\le h-r`$. Retain a most massive such $S$ and normalize. The number of choices of $S$ is $`m^{o(1)}`$. In particular the mass on $j$ specified blue literals or numbered requests remains bounded by $`m^{o(1)}\Lambda^{-j}`$ for $`j\ge1`$.

## A fixed family for each exposure

Now define a family using **only** the original prohibitions, $r,S$ and the defining strings of the permutations in $S$. Take all original patterns split into $r$ blue literals and at most $`h-r`$ red ones. A member specifies the $r$ numbered requests and at most $`B_0`$ commands on distinct short addresses. Require the following sufficient assignments.

* Each blue slot has a formal color symbol for its own role, with slope and index zero. Both source and target are main. Assume the role's permutation sends that source to that target.
* Red slots use codes in $S$ or explicit fallback, and prescribe slopes and indices.
* Include the local ownership data for each used record and levels for every main source and every main proposed center needed by the decisions. Include both levels also for ordinary main-to-main proposals that fall back. A special source ignores the proposal. Test the slot decisions with the specified values and keep only assignments giving all the required original labels.

Use just these addresses, at most $h$ slots, $h$ records and $`2h`$ blocks. Thus $`B_0=10h`$ suffices. The owner's decision is local to a slot given its data, regardless of choices later made at unused slots. All such assignments are allowed. Neither the actual short states nor the colors outside $S$ enter the definition. The symbols are distinct from every literal code. Substituting distinct fresh colors outside $S$ is injective on the possible commands, for fixed choice of the ordered colors. If the requests and commands are realized, an original pattern occurs.

## A witness with few possible changes near any address

Each surviving witness from $Y$ has a member in the fixed family with the same requests. We need to control precisely where the commands can differ from the actual short states of $Y$. Count every formal symbol as a difference.

Join main blocks by the blue requests. For each red slot with a main source and a main proposal in $Y$, also join its source block to its proposed block, **even when it fell back**. Use undirected components for these joins. On components meeting no blue endpoint, and at special sources, keep the actual commands. At a red slot with no main proposal only its source can tie it to other decisions.

On components meeting blue, assign levels respecting all blue and actually accepted red arrows. This is possible since the directed graph from the removal step is acyclic with at most $h$ edges. One plus the longest path starting at each block suffices. Set the local owners at each involved record to route those arrows, using the distinct target blocks. For the accepted red slots use their actual color, slope and index. The line through their proposed center depends only on it and the last two fields. For red slots that fell back use an explicit fallback code and their actual slope and index. This gives their same anchor regardless of the new levels or owners. Use formal symbols at blue slots. Keep only commands required by the family definition. In particular a changed decision need never affect a record in a different component.

Associate each command address to the block of its source or to the level's own block. Every changed command is at a main block joined to some blue endpoint by at most $h$ **red** steps. Indeed stop at the first blue endpoint on a connecting path. Every red step belongs to the undirected graph obtained from the $S$ permutations by joining the blocks of $x$ and $`f_c(x)`$ whenever both are main. Its degree is at most $`2s z^{R_0}`$ because each color is bijective. This bound controls the reverse direction even at a point shared by many requests.

Consequently for a specified address the possible nearby blue endpoint labels number at most
$`z^{R_0}(1+2h z^{R_0})^{h+1}`$.
Allowing any other endpoint and any slot, the normalized surviving law gives

```math
\Pr[\text{address occurs as changed}]
 \le m^{o(1)} z^{(h+2)R_0-A}. \qquad (1)
```

This estimate counts the formal symbols too. The actual choice of commands among the permitted witnesses can use fixed tie breaking.

## A second packing, with two different caps

In the fixed family assign nonnegative masses with the following limits for every subset consisting of $j$ numbered requests and $i$ commands, including the empty subset.

```math
\text{mass of members containing the subset}\space\le\space
\kappa^{-j} T^{-i},\qquad \kappa=m z^{A/2},\quad T=z^{1000}.
```

Start at zero. In fixed order give each member the greatest additional mass allowed. The family is finite. Every member contains a tight subset, possibly empty. Call such subsets centers. Summing the tight equalities over centers of one type and counting each member's incidences bounds their number by

```math
2^{h+B_0}\kappa^j T^i .
```

All these masses and centers depend only on the fixed exposure. This is an existence argument for analysis and is never executed by the printer.

Under the surviving witness law, the probability of containing **any** tight center with $`j\ge1`$ is at most

```math
m^{o(1)} O_h(T^{B_0}\kappa/\Lambda)=o(1).
```

For centers with $j=0$ there are $`O_h(T^{B_0})`$ possibilities. By (1) the probability of containing any such center with a command disagreeing with the actual short states is at most

```math
m^{o(1)} O_h(T^{B_0}z^{(h+2)R_0-A})=o(1).
```

Since every member contains a center, some center of **commands alone** agrees with the actual short data. It contains no formal symbol. It can be empty. Restrict the fixed packing to members containing that center and normalize by its tight mass. Remove the center from their commands. By adjoining it to every further specified subset, the residual law satisfies

```math
\Pr[j\text{ specified requests and }i\text{ further commands}]
 \le\kappa^{-j}T^{-i}\le m^{-j}T^{-i}.
```

A further command on an already fixed address is never needed. This law depends on $Y$ only through the choice of $r,S$, the exposed strings and the particular center in the fixed enumeration.

## Summing the possible exceptions

For each $r,S$ order all tight centers of commands alone without symbols, using the fixed exposure. Apply the [permutation claim](palette.md) separately to the rule for the first center, second center, and so on. The rule may be undefined if that rank does not exist. There are at most $`O_h(T^{B_0})`$ ranks per exposure. The union over $r,S$ and ranks costs at most

```math
m^{o(1)} O_h(T^{B_0})m^{-a-3}=o(1/M)
```

of shared seeds since $`1000B_0\lt\tau`$. There is **no union over possible values** of the exposed strings. The claim itself permits a rule selected on that exposure.

At every other shared seed and each such center choose one successful ordered tuple of fresh colors and distribution before drawing the short layers. Every member in that support now has its requests realized. Substitute the chosen codes for the symbols. Injectivity preserves the command bounds $`m^{o(1)}T^{-i}`$. Whenever the center occurs, hitting any of these remaining assignments violates an original restriction. The [short miss estimate](short.md#missing-a-family-of-commands) bounds the joint event of that center and no such hit by $`O(z^{-P})`$. The same number of ranks, subsets and arities gives total $`o(1/M)`$ since $`z^{-P}=O(m^{-2(a+10)})`$.

Thus outside these exceptions an avoider cannot have a tight empty set in the first, stripped packing. This proves the claim. It treats shared restrictions even when the erase decisions depend on the entire printed list and on the actual index.
