# Three adverse implementations at physical price

These controls explain why the [relative bound](margin.md) needs both a different sign test from equality and an explicit information condition. All implementations below use ordinary positive gates on raw inputs. Each is a response in an experiment on distributions. The only full separator invoked here is the reviewed decision.

## Equality fails even on positive hits

First keep a **fixed** layout of the [old equality experiment](../l3-boundary-queries/game.md#the-three-connected-pieces), with its failed and successful controls. On the physical words for this layout each label bit is available on two distinct ports, one high and the other low. Put the two ends on different sides, assigning unused ports for balance. A balanced choice exists for a linear list of disjoint pairs by assigning complete terminals, splitting spare ports if necessary.

Against any two laws on matches and mismatches in this layout, choose two independent uniform subsets of the bit positions. Test equality of the two subset parities at each check. For a mismatch, toggling membership of one differing coordinate reverses the comparison. Thus the chance that both checks pass is $1/4$. All matches pass. Some fixed choice has negative acceptance at most $1/4$, hence relative payoff at least $1/2$ with $B=0$. There is no random tape in the chosen circuit.

Compute both rails of a parity by folding pairs with the two disjunctions of two conjunctions expressing equal and different, at six binary gates per step. Start with constants. For $d$ positions the two checks at both ends use at most $24d+7$ gates, including the final two comparisons and AND, and no NOT. Only four bits need cross. Under matches the receiver can predict all four from its own raw values, at zero conditional entropy. This is the public-coin [equality calculation, Theorem 3.1](https://arxiv.org/pdf/1509.06257#page=44) followed by fixing the coins and costing the complementary input rails. It refutes a fixed equality square for the weak game. It does not assume a cheap way to locate the matching in a hidden layout.

The new law uses a parity of **products**. Flipping an isolated endpoint now changes the sign only if its partner is one. The sign matrix has orthogonal rows, giving the small area estimate for biased rectangles even at a fixed exposure. The four-bit device would violate [the range bound](margin.md#consequences-by-information-measure).

## A positive circuit wins outright without the cut condition

There is one physical weight $w$ on the support of both [new laws](host.md#a-single-choice-of-two-laws). At this weight, for every raw bit $a_i$ its opposite is $[\sum_{j\ne i} a_j\ge w]$. Positive prefix counts cost $O(P^2)$ per excluded index, hence $O(P^3)$ for all. Use the [cubic signed circuit estimate](../l3-projected-budget/budget.md#physical-circuit-cost) for simultaneous feasibility in the affine hulls on the entire graph. It uses a bounded list of possible equations per physical vertex and a binary linear system of linear size. On our inputs the hulls are the lists themselves. Thus its answer agrees exactly with our signs. More generally a coherent row witnesses feasibility and common covering tables refute it by summing their affine equations.

Compute both rails through this circuit by De Morgan, exchanging rails at a NOT. At most two binary gates per original binary gate suffice. Feeding the positive count tests for opposite raw rails gives a globally increasing function $C$ of size $O(P^3)$, correct at the sampled weight. Hence $A=C,B=0$ earns **one** on these laws at size below $P^6$. The omission allowance cannot apply to arbitrary intermediate values. This is a response to the displayed pair of laws. The minimum over all laws in the unrestricted game could be much smaller.

For the full promise consider the [reviewed decision](../l3-review-windows/review.md) first. At $O(P^6)$ gates it uses at most $\lceil\ell\rceil-17$ NOTs at every sufficiently large order. At $O(P^7)$ it uses at most $\lceil\ell\rceil-18$ on the stated subsequence. The [signed comparison consequence](margin.md#which-conversions-this-excludes) forces large information even averaged on the actual accepting indices of these cheap decisions. There is no permission to assume the contrary for all polynomial-size implementations. The missing structural bound would have to distinguish a **growing** saving or exploit something besides the information cost.

## Rare transmission attains the unconditional scale

Use the reserved auxiliary bits of the law, with both rails raw and available. Put all of them on the left. Take $1\le j\le\lceil\ell\rceil$. Let $D$ be the AND of the first $j$ zero rails and $F$ the first one rail. These are disjoint on the sampled words. There $D$ has probability $p=2^{-j}$ and $F$ probability $1/2$ under either sign.

Choose a balanced partition. Send $D$ to the right. Gate each right raw input by $D$ there before sending it left. On the left compute the previous positive circuit on the resulting inputs, obtaining $\widetilde C$. Set

```math
                 A=F\lor(D\land\widetilde C),\qquad B=F .
```

Both are positive and $B\le A$ globally, even if both auxiliary rails are high. On hits the simulation uses every genuine value. Extra cost is at most $P+j+2$ binary gates. The other test can be local with a balanced placement of its raw inputs. For the hit event, $u=p,v=0$. The sum of unconditional incoming entropies, even before giving the receivers their local data, is at most $2H_2(p)+pP$ by first revealing $D$ with binary entropy $H_2(p)$. In contrast, conditional on positive hits the sum **after** local data is at least $\beta P-O(\ell)$ by (1) of the margin proof. In particular the log range and worst-case lossless message length are linear. Conditioning on the separate accepting event of $A$ or $B$ leaves the entropy bounded by twice the unconditional estimate, since each accepts with probability at least half. This dilution fails on the joint hit event.

For any $1\le h(P)=o(P)$ take $j=\lceil\log_2(P/h(P))\rceil$. The payoff is $\Theta(h(P)/P)$ at unconditional information $O(h(P))$, all at a single fixed degree. In particular constant unconditional entropy cannot force $o(1/P)$ on these laws. The choice $h=\sqrt\ell$ attains the midpoint payoff scale. No such example establishes a guarantee **against every law pair**. It shows where the proof using these laws must stop.
