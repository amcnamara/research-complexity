# Classification of every feasible pair

Keep the [notation and costs](threshold.md). A port is individually feasible unless the falsifying word is $000$ and the split assigns all zeros to the same party. Use distinct pairs without regard to order. A repeated port is the one-port case.

**Complete list of easy pairs.** Include the simultaneous interchange of the parties in each row. Symbols such as `PAA` assign the zeros of the forbidden word in their displayed order. The named labels in each of the first two rows belong to a **single** enforcer.

| Pair | Forced products | Minimum nodes |
|---|---|---:|
| `PAA` with `QAA`, `QAB` or `QBB` | $b=c=0$ | 5 |
| `PAA` with `UAA` or `UBB`, or `PAB` with `UAA` | $a=b=0$ | 13 |
| Charged original $000$ with only $u$ assigned to one party, and $I$ out of this very copy $u$, assigning $v$ to the other party | $t=0$ | 43 |

The [exact cost proof](sizes.md) is unconditional. Every other feasible pair leaves $`2^{\Omega(N)}`$ cost for sufficiently large $q$, subject to the [component criterion's premises](components.md). With $`h=8q^2`$ raw vertices there are $6h$ links. Thus there are $36h$ pairs of each of the first two kinds and **six** of the last kind, for a total of $72h+6$. These totals are independent of the order of the two uses per edge copy. The single charged star has three choices of singleton copy and either party can own it.

## Private tests

For the first row `PAA` forces Bob's $b$ bit to zero. With `QAA` or `QBB` one party tests just $c=1$, forcing that bit to zero. With `QAB` Bob tests $b=0,c=1$, so he must have $c=0$. For the second row `UAA` or `UBB` makes one party test just $a=1$. In `PAB` with `UAA` Bob must fail $a=0,b=1$ despite having $a=0$, forcing $b=0$. These promises are feasible, for instance with all local bits zero.

Here is the finite completeness check, explicitly including impossible promises. It uses only the $2^{10}$ private pairs on five variables. A satisfying enforcer on products is equivalent to

```math
t=1,\qquad b=1\ \text{or}\ (a=c=1).
```

The last two clauses with $t=0$ would force $a=0$, leading to the contradiction in [the block test](components.md). At $t=1$ the remaining requirements are $`b\lor c`$ and $`a\lor b\lor\neg c`$, giving the formula above.

For each of the $`4+4+4+6+2+4=24`$ feasible private ports, keep a five-bit side string if it misses any tested one or has one on any assigned zero. Intersect the two surviving row sets and likewise the two column sets. If both are nonempty, check all their products against the displayed condition. [The replay](pairs.py) verifies the following counts and identities of every exception.

| Placement | Pairs | Empty | Satisfying completion | Forced contradiction |
|---|---:|---:|---:|---:|
| Two private ports of one enforcer | 276 | 6 | 258 | 12 |
| One private port and its own grouped triple | 144 | 2 | 142 | 0 |

The first six impossible pairs are `PAA` with `SBAA`, `QAA` with `SABA`, `RAA` with `SAAB` and the three party exchanges. In the second test put the two other grouped $c$ variables at one on both sides. This maximizes reversal of the all-positive triple and satisfies the grouped clause without constraining the tested $c$. Impossibility occurs exactly when one party is forced by $Q$ to give its $c$ zero and by the grouping port to give it one.

For private ports in different enforcers use the single settings independently. At most two grouped variables can change, so every group retains a one. Even when both private ports are in the same enforcer, the satisfying completions above leave the other members of its group at one. Two grouping or padding ports both reverse at all ones. A disjoint grouped or padding port combines with the appropriate single setting in every other case. Any required $t$ in a satisfying enforcer has both bits one.

## Two copied originals

In this case and the following one it suffices to pass the copy and parity condition in [the component criterion](components.md). Deleting all incident edges at one or two marked vertices isolates them. Their complement is connected by the [raw connectivity argument](https://github.com/amcnamara/research-complexity/blob/2bcec6518a970bcfea5bb1be709df8788046ab58/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/reverse-ports.md#two-reversals-and-why-three-can-suffice). Indeed in a cubic graph of edge connectivity three, two removed vertices can supply at most six boundary ends. Two remaining components would use three each. Both removed vertices would meet both components by connectivity, and adjoining the vertex contributing two ends to a component would give a two-edge cut. One removed vertex cannot separate the graph even after a further single edge deletion away from it, since the two components would need six ends and have at most five.

* At the same vertex use the [supervisor's two-star test](https://github.com/amcnamara/research-complexity/blob/2bcec6518a970bcfea5bb1be709df8788046ab58/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/reverse-ports.md#two-reversals-and-why-three-can-suffice) for the one-star case, duplicating each private pair to every copy. The two promises allow an assignment of correct parity, even if the occurrences happen to share a copy. The replay checks all $78+66$ same-star pairs.
* At different nonadjacent vertices use the corresponding one-star choices separately. At adjacent ones, first consider a common **physical** copy. By joint feasibility pick a common private pair there. For either single port, every attainable private pair on one position extends to a reversed pair passing that star. To check this, enumerate the 64 pairs of private star words, filter by reversal, then compare the one-position projections with and without correct parity. The replay verifies equality at all three positions for both charges. Extend the two stars independently.
* If adjacent occurrences use **different copies**, it suffices to match the product. Every single star admits product zero at the shared position with correct parity. At charge zero use all zeros. At charge one with a weight-two forbidden word put a common one elsewhere and zero the rest. For $000$ give the singleton owner one on its assigned edge, and both parties one on an edge of the double group other than the shared position. Zero all remaining bits. Keep these two local realizations at the different copies. Complete unused copies to the common product.

The only empty adjacent promises with individually feasible originals share the same physical copy. There the charged port assigns that singleton to a party and the other port, with sole required one on that copy, assigns both zeros away from that party. In particular incompatibility of two private strings under literal duplication does not prove an easy pair.

## Implications and mixed placements

An $I$ reversal with both bits of $t$ one requires the party **not** assigned $v$ to have its $u$ bit zero. The party assigned $v$ needs its $u$ bit zero or its $v$ bit one. Giving every copy of this raw edge two zeros works for any number of such link reversals. In particular any two links, even consecutive ones on the same edge, keep the hard restriction since deleting up to two edges leaves the graph connected. An arbitrary other single private, grouped or padding port can coexist with this setting by the private tests. One copied original with a private, grouped or padding port also has independent choices.

For one $I$ and one original on disjoint raw edges, make the link edge zero and the star pass. The complement remains connected by the five-end count above. Suppose the raw edge is common. Choose a passing star with zero product on it as above. For charge zero or a weight-two violation at charge one we can use two private zeros there. For $000$ we can do the same unless it is the singleton edge. On that singleton its owner must have one, and we choose zero for the opposite party.

* If the original uses a copy other than $u$, set $u$ zero on both sides. Even $v$ itself may be the original's singleton.
* If it uses $u$ and the singleton owner is assigned $v$, set that party's $v$ bit to one and the opposite bit to zero. This is a different copy, with the same product.
* If it uses $u$ and the singleton owner is **not** assigned $v$, the reversal of $I$ forces that party's $t$ bit zero. This is a genuine contradiction with the six enforcer clauses. For joint feasibility set both $t$ bits to zero, give the original's singleton owner one there and put a one in the other party's double group. Then both link tests and both original tests fail.

In all passing cases fill any remaining copies to the common product and use the component criterion. The [local replay](pairs.py) checks all 150 choices with a common raw edge in a specified position, split by which copy is used, and both charge types. The two exceptions correspond to the last bullet. This completes the list.
