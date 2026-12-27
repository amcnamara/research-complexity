# Removing all equal-function wires still permits the full obstruction

**Stronger control.** The [two-copy construction](pinning.md) deliberately permits equal tests on physically different vertices. Even if **no two distinct vertices compute the same Boolean function of the original raw table**, the answer stays yes. In the same model the cost is at most

```math
S+8N+|H|+2t(q^2-4q),\qquad |H|\le N/2. \qquad (4)
```

This gives at most $`S+17N/2-8`$ for $`t=1,q=2`$. The construction also works with the larger $t$ and $`q=\lfloor\sqrt{N/t}\rfloor`$ for the adaptive path example. The result is a hand proof. It distinguishes merging equal signals from transformations that can exploit complementation.

## Opposite polarities

Use the same buckets, the same group and aggregation trees, and the same partition, swapping side names so that $H$ is the smaller side. Let $G$ be the nonmembership test of $A$ consisting of the monotone gates of the first copy, omitting its last NOT. Construct its dual by negating each raw input once and interchanging AND and OR at each gate. Call the dual output $P$. Every dual vertex computes the complement of its corresponding positive vertex, so $`P=\neg G`$. No final NOT gate connects the two tests.

As before let $`y_i=x_i\lor P`$ on normal operation. Supply only the following signed data signals to the downstream computation.

```math
u_i=
\begin{cases}
x_i\lor P & i\in L,\\[0pt]
(\neg x_i)\land G & i\in H .
\end{cases}
```

On $H$ use the **same** negated leaf already used in the dual tree. On correct inputs $u$ equals $y$ on $L$ and its complement on $H$. Omit the mask for every inessential raw coordinate of the decision. Its value never matters to the original predicate, even if several such coordinates are set to zero in succession. All raw bits, including inessential ones, still enter both tests.

Initially implement the old decider on the essential coordinates of $y$ by negating the corresponding signed inputs on $H$, using zero elsewhere. Allow two shared paid constants. The old gates and conversions together cost at most $`S+|H|`$. Take a downstream circuit with the fewest additional gates subject to producing the correct decision on the **normal image of the signed signals**, with only those signals and the two constants as sources. The initial circuit witnesses the budget. This is minimization only of the downstream circuit with specified inputs and required values on their image. It makes no minimum-size assertion about the whole implementation.

Each test uses $`3N+t(q^2-4q)-1`$ binary gates, with another $N$ gates for the input negations once, at most $N$ signed masks and the downstream allowance above. Charging the two constants gives (4). Remove any unused constants.

## Why no pin works

In any calculation below, if a faulty signed vector agrees on all essential entries with the normal encoding of some rejected input $z$, the tail must reject. In particular this applies to every hybrid in (1) of [the first proof](pinning.md), since rejected words are outside $A$.

* **Positive or dual binary gate.** The detection table in the first proof applies to the positive monotone gates. For a dual pin, complement its stuck value to get the matching positive test fault. Induction in topological order shows every corresponding value in that faulty copy is complemented, also at fan-out. Either fault makes the control bits equal on a weight-at-most-two input. If both equal one, $L$ is filled with ones in the decoded data while $H$ passes its raw data. If both equal zero, the roles reverse. Either way this is a rejected hybrid.
* **Shared input negation at $i$.** Choose $j$ in a different group of the same bucket. With a pin to zero, use the unit input at $j$. The dual tree sees a second 1 at $i$ in its underlying word. Now $`P=G=0`$, the decoded $H$ is all ones regardless of the pinned literal, and $L$ passes the unit's data there. With a pin to one, use the two ones at $i,j$. The dual tree sees just the one at $j$. Now $`P=G=1`$, so $L$ is filled with ones. When $`i\in H`$ the very same fault also erases $i$ in the decoded $H$ data. The unfilled side still has at most two ones. Both inputs were accepted. Both faults force rejection.
* **Signed mask.** Each such coordinate is essential. On a sensitive edge both endpoints lie outside $A$ by $`B_{t+1}\subseteq Y`$. Pinning the mask identifies the two signed vectors and must change an answer.
* **Downstream gate.** A harmless global pin would let us delete this gate and replace all its uses by the corresponding already budgeted constant, contradicting downstream minimality. This includes a gate used as the output.

## Why no duplicate survives

All positive vertices, counting the raw leaves, take value zero at the zero input and one at the all-ones input. All dual vertices do the reverse. Within the positive part, raw leaves and OR activities have distinct nonempty change sets on unit inputs. These are the distinct subtree sets of the forest. Collision ANDs and ORs of collisions stay zero on all units. Each individual collision has a two-leaf witness on which **only that collision** holds. Therefore distinct sets of collision terms have different disjunctions. Singletons and internal nodes of the collision aggregation tree are distinct such sets. This proves distinctness within the positive part, hence within its dual as well.

Every signed mask and every downstream signal agrees at zero and all ones because the normal unsigned data vector is all ones in both cases. This separates both parts above from the whole downstream computation. The signed masks themselves are distinct and nonconstant. At all ones and the inputs having just one zero, the unsigned data are the original inputs for sufficiently large $n$. Varying the corresponding coordinate alone separates each signed mask from every other one. Finally an equal pair involving a downstream gate, or a downstream gate equal to a constant, would let us replace the later gate by the earlier source and save a gate. Equality on the normal image suffices for that replacement.

The labels on units are still laminar. Dual gates have the very same change sets as the corresponding positive gates. Downstream signals and masks are constant there. Thus $`D\ge N`$ and $`R+D\ge N`$ persist, as does the zero-path bound $`tq`$.

**Rewiring still wins.** Retain the positive tree, and use a single NOT of its result in place of the dual computation. Retain the leaf negations needed by the signed masks on $H$. An existing negation of a raw bit on $L$ can be rewired as that one NOT. All other dual gates can be deleted. This preserves the decision and strictly reduces size. It also shows exactly why even equality merging and single-pin irredundancy together are weaker than more general circuit simplification.
