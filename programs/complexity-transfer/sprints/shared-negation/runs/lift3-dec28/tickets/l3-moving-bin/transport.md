# Even a completely new destination cannot fit a short wire transport

**Strongest obstruction · circuit.** Use [the original physical comparison and residual](activation.md#physical-comparison) with the one full $`O(P^7)`$ decision (5)–(7), the explicit pair perturbations and [the one fixed additional summand](ranks.md#the-actual-six-additional-comparisons). All its tests precede all restrictions. This result **removes every count and location condition for direct moves**. It also allows some extra processing by the map. It concerns the use of an intact hard source. It imposes no restriction on choosing new subproblems from scratch.

Take any of the [canonical sources](order.md#source-and-transport), with $`F\le a\lt z\le N`$. The source may be just one free large block with the other tasks fixed to select it, or all controls free along with the trials. Take an arbitrary circuit $`\phi`$ on its permissions and exterior prefix, with at most $cP$ paid binary gates for sufficiently small fixed $`c\gt0`$. The intended application uses positive gates, free constants and unrestricted wire repetition. Even arbitrary binary functions for these gates would satisfy the obstruction. Suppose for one interval $(l,h]$ it sends **every** source success and failure of the indicated rank band into

```math
                      X_{p\ge l},\qquad Y_{p\le h}
```

respectively. Requiring both full source tails is stronger. The circuit may be different at every interval. Its images can be anywhere in the residual, including outside all known installations. There is no conservation of raw weight, activation, grouping, tasks, prefix or even the number of distinct used sites. Then, with fixed $`\delta\gt0`$,

```math
                           h-l\ge\delta P .                        \qquad (16)
```

Hence **only $O(1)$ disjoint intervals** can be obtained this way, with all choices of source, shifts, maps, masks and placements pooled. The result holds at every sufficiently large order, at any width from two ranks through the whole margin, even on an arbitrary subsequence. It uses no hard starting assumption and no lower-bound theorem beyond the host construction. In particular, granting any one of these bands hard even far above $`P^8`$ would not give a growing packing through such maps. This obstruction also works with the explicit raw perturbations alone and the same proof. An unrestricted positive slack in (6) would require a new check of the last comparison below.

## Every permission must be read

Choose one free large task $B$ and set all others to select it. At any permission of $B$, take a coherent choice of symbols using that permission. Enable just that row in $B$. Deleting its designated permission leaves an empty socket, so that all coefficients there vanish. This prevents the required unit demand. Thus the two words have different required answers, both with the external controls fixed. The supplied demands on the other tasks still carry either the success or the contradiction required by (1).

At zero prefix, their ranks $`r\le R\le F`$ differ by at most one. In the one group containing the tuple vertex, removing the coefficient adds a single equation to the active affine system. The local list remains nonempty by the omitted stem, and projection cannot lose more than one dimension. No other group changes. The unused padding factor is independent. Use the same length $a-r$ for both. Now **both ranks** lie in $`[a,a+1]\subseteq [a,z]`$. Thus every permission of this block is essential to the vector of physical outputs of $`\phi`$. Otherwise a required success and failure have identical image, impossible since $X,Y$ are disjoint. The contexts proving essentiality can differ across permissions.

At most $2cP$ source permissions directly enter paid gates. Every other essential permission must be exposed on at least one direct output wire of $`\phi`$, and different permissions occupy different output positions. This argument makes no injectivity assumption about the rest of the map.

## One parity cube, two representatives of each point

Take the [linear parity tree](order.md#one-opposite-profile-contains-a-parity-cube) inside $B$ using a small enough fixed fraction. Keep all other sockets at just their zero tuple for now. Use the same selecting controls at both signs. There are linearly many owners untouched by the tree. At the reserved socket of each such owner designate the permission for $(1,1)$ as an additional switch. Both its cycle neighbors have only the zero tuple. The cycle equations force this new coefficient to zero **locally in the owner group**, even when it is enabled. These are independent raw additions that affect neither the required sign nor the actual old boundary spaces. In particular the rank stays constant for all switch settings and every assignment of tree parities, since the earlier label swaps prove the latter invariance. Choose a single common prefix to put that rank at $a$.

Let $u(x)$ and $v(x)$ be the words with these switches respectively off and on, for a given assignment $x$ of tree parities. Turn on **only** the designated switches with no direct input to a paid gate of $`\phi`$. This fixed set has size $`d=\Omega(P)`$ by decreasing $c$. Because each of these same permissions was essential in another context, each still appears directly on an output wire. No paid gate changes, including those with many shared ancestors or later uses. Hence

```math
             \phi(u(x))\le\phi(v(x)),\qquad
             |\phi(v(x))|-|\phi(u(x))|\ge d                       \qquad (17)
```

simultaneously for every $x$. This is the point of the two different restrictions. An extra port which was always forbidden or never essential could simply have been dropped by the map.

The actual integer word is strictly increasing on every raw addition, by (6)–(7) and positivity of the extra summand. Along (17) it rises by at least $d$, including when an early comparison changes and the suffix resets. If $`h\lt l+d`$, then on every even $x$ we have

```math
                p(\phi(v(x)))\ge p(\phi(u(x)))+d\ge l+d\gt h .
```

On every odd $x$ the left side is at most $h$, by the negative tail at the **upper** representative. A single comparison $`[p(\phi(v(x)))\gt h]`$ would therefore give even parity.

## Why this comparison fails

Fix all tree variables entering any of the paid gates through raw permission inputs, leaving $`\Omega(P)`$ independent bits after decreasing $c$ again. Each direct input of a gate fixes at most one tree variable, including a variable appearing as the opposite literal. Now all paid gates of $`\phi`$ are constant and the remaining ports are constants or literals. The parity answer still changes on every remaining cube edge.

One comparison of the true order to a constant is a Boolean combination of a bounded number of thresholds of sums of bounded-support functions, with $O(P)$ summands. To see this, compare the seven leading digits against a fixed guess as in (5). Within that prefix compare the six extra dimension tests to fixed bits or simply consider all 64 possible values. At the selected value the suffix comparison uses the integer score

```math
              R+7\left(|x_{\rm phys}|+
                   e+2\sum_t s_t a_{i(t)} b_{j(t)}\right)
```

against a constant, where $`x_{\rm phys}=\phi(v(x))`$. The shift by $WJ$ and the prefix offset are now known. This is exact since the other summands of $q$ are integers and $`p_0=\lfloor R/7\rfloor`$. Even on arbitrary raw inputs each term of $R$ uses only one bounded group, with the agreed convention on empty lists. Composing with the fixed wires and literals cannot enlarge any individual support. The resulting interaction graph for each threshold has $O(P)$ edges. By [the signed edge calculation (14)](ranks.md#the-edge-calculation-with-overlapping-inputs), a bounded list of such thresholds changes on at most an $`O(P^{-1/2})`$ fraction of cube edges altogether. Any Boolean combination is constant on every edge they all miss. This contradicts parity and proves (16).

In fact the same transport proof works for any actual order of range $O(P)$ with the rise in (17) of order $P$ in label units and the stated sparse comparison property, including a growing list of $`o(\sqrt P)`$ thresholds with $O(P)$ edges each. An arbitrary order can have plateaus or expensive comparisons on literals. Equation (16) has been proved on an explicit full separator even though all the candidate **destination** decisions for a hard interval may use arbitrary shared computation.

## Scope, activation and prices

A direct move by wires and constants preserves the price $`P^8`$ exactly. With $A$ paid positive gates in $`\phi`$, a separator of size $S$ only gives size $S+A$ on the source before accounting for any shared savings. Thus even a successful move would need source hardness at that actual price. This proof rules out short moves before any such hardness assumption. Both the positive row and negative empty socket, and both representatives of every parity assignment, use one common physical decision and the original two full closures. No oracle is used to select a location or announce activation.

Several possible next arguments lie outside the proof. For example, a circuit with a separate positive simplification at every socket could discard a redundant permission only in the context where it is useless. That may spend linear gates and remove the rise (17). Another possibility is to charge **different restricted sources** after observing the circuit. No union of disjoint hard intervals for those sources is bounded by (16). The earlier [profile erasures](reuse.md) concern a different resource, potentially many calls and larger positive processing subject to their stated preservation conditions.

[Lift.lean](Lift.lean) checks the equal-padding step, exposure and injectivity, and the ordered interval implications. The physical realization and gate-accounting arguments are by hand.
