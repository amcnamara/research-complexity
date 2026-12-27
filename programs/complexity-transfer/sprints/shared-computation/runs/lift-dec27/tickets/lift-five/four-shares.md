# Reducing the maximum degree to 2,048

The [two-cycle construction](cycles.md) works with **four shares per logical bit**. The only change in the proof is how to avoid the five fixed extra tuples. There are $`2^9`$ patterns per old triple. Each group has twelve guards and eleven private states. With $`M=2^9 p_0`$ the new counts are

```math
N=4n+11M,\quad p=12M,\quad L=96M,\qquad
\Delta=4\cdot2^9=2048.
```

Each cycle has at least four edges. Deletion minimality, linearity and source decoding stay the same. The Hall obstruction applies with $b=12$. We still do not have degree four.

## Three ways to handle one exceptional group

Count a **pin** when a share is fixed, with capacity three on the four shares of each logical bit. Call a share tested if it appears as a guard of an extra tuple. A cut fixes a guard true on an edge free of active extras, removing all its constraints. A fresh cut uses an untested share that has not been pinned. Each logical bit in a group has its four shares together on one cycle, called its arm.

Treat all unknown ordinary guards as false when assigning the states of an affected group.

* With only one active extra, a cut on the **other arm** suffices. Choose the root making the targeted path run from zero to one. Its all-zero and all-one interior fillings both avoid every descent and differ on the targeted state pair, even at an endpoint. Choose one avoiding the extra. Descend once on the other arm at the cut.
* If each edge forbids at most one pair in total, a cut on **either** arm suffices. On the intact cycle start with a root value making its first edge unrestricted, possible since that edge forbids at most one pair. Work backwards from the same root through the other edges. The cut arm then extends from this root as a tree.
* As before, a cut on **both** arms suffices when one edge forbids up to three pairs and all others at most one. This follows by extending along a forest.

When some guard values have yet to be assigned, these choices can be made in advance if the stated worst-case edge bounds hold.

## When all four shares of one bit are tested

At most five requests touch at least four different shares, so at most one tested share has two requests. A doubled share on another bit would require six requests. If the double requests opposite values, leave that share free. Otherwise leave any singly tested share of the fully tested bit free. Pin all other tested shares to avoid their requests. For either value of the free share, only that share can activate an extra and it activates at most one.

In each of its at most two possibly affected groups, cut the arm opposite this share. Those cuts use other logical bits. With two possible groups there are no outside tests, and with one there is at most one, so the capacity suffices. Complete the free share by parity on its owner's input. In these groups the same owner can assign all private states as a function of that bit alone. Use the first rule above for an active extra, and a descent at the cut even when no extra is active. This works regardless of the other inputs. These states need not be constants in this case.

## When no logical bit is fully tested

Use the minimizing assignment of [the six-share proof](cycles.md#joint-avoidance-of-any-five-additional-prohibitions), with ties chosen below. Let $t$ be the number of distinct tested shares and $A$ the number of active extras. Then $`A\le2`$ and $`t+A\le5`$. Pin these $t$ shares. With zero active extras we are done.

**Two extras in different groups.** Cut the opposite arm in each. Any logical bit chosen for one cut has at least one tested share outside it. With $t\le3$ this leaves room for one cut. If the same logical bit is needed twice, both active shares lie outside it. For $t=3$ the five requests must have multiplicities $2,2,1$, with both doubled shares balanced. Thus there are two different active shares outside the bit. For $`t\le2`$ one outside already suffices. In both cases at most one of this bit's shares was initially pinned.

**Two extras in one group.** If each logical bit has at most two tested shares, use the balancing switch of the six-share proof when necessary. If the extras separate, apply the preceding paragraph. Otherwise cut both arms, requiring at most one extra pin per bit. The remaining case has all three tested shares on the same logical bit, with two balanced doubles. If tie choices can put the active extras in different groups, do so. Otherwise both requests of each double lie in one common group. Choose both guards true there. Each involved edge now forbids at most one pair. Cut the other arm, which uses different bits.

**One active extra.** Cut the opposite arm if any bit there has fewer than three tested shares. The only possible obstruction has $t=4$ and counts $2,1,1,1$. A balanced double outside a bit $i$ activates the extra. The opposite arm consists solely of the three-times-tested bit $i$. Consider both choices of the balanced share. If either permits an ordinary opposite cut, use it. If both choices are obstructed, the saturated bit is the same for both because there is only one.

* If both requests of the double belong to the same group, they are on the same edge. Choose the guard there true. All edges now forbid at most one pair. Cut the arm containing the double by another fresh share of its bit.
* Otherwise choose the active group so at least one of the three singly tested shares of $i$ has its request **outside** that group. This is possible for two distinct candidate groups. Make that share a true guard on the opposite arm of the chosen group, changing its pin if necessary. It cuts the arm there, and at worst activates one extra in another group. For that extra the opposite arm uses no $i$. There is at most one pin outside $i$, so a fresh cut is available.

This exhausts the placements, including conflicting requests on a repeated share. No cut exceeds the three-pin capacity. All choices depend just on the fixed list except for explicitly one-sided functions in the fully tested case. The same two local input maps therefore work against every output of the augmented graph.
