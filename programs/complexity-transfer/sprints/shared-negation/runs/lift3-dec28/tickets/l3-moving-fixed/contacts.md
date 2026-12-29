# Larger parity relations and flags available only after the count

**Candidate extension.** The two-contact limit in [the parity construction](parity.md) can be relaxed. Use its dimension condition on the core and the same peripheral cover. Allow arbitrarily many core components of arbitrary size, with no bound on requests before the elimination below. The new requirement is a **per connected block** bound after elimination. It uses the implications of the peripheral decisions. Thus whether it holds can depend on data that are cheap to get only after learning the weight bin. We give one sufficient ordered observation even in this case.

## What has to be kept

Work on formal absence inputs as in the parity construction. At each surviving root the two reach signs give both signs of component membership, contact membership, constant and the predicate that this is the **least** vertex of its component. Gate by survival and leastness, keeping only that copy. Use paired signs of the count up to three to classify the components. The circuit tries and pays for every root. It receives no component locations.

A component with three or more used requests now supplies one **row**, the parity on just those contacts with its indicated right side. Different rows have disjoint sets of contacts. Components with zero, one or two requests go into the earlier low-order tests, together with the peripheral projections. Include the plain failures, in particular a false empty parity. Use $J$ for the signed graph of all unary and pair constraints including ground, with paths of both parities as in [the paired computation](paired.md#a-positive-computation-without-being-given-the-paths). Reject an odd closed walk. Subject to these tests, each component of $J$ admits both choices of one bit, except the ground component in which the value is fixed. Every variable in such a component is that bit plus a fixed offset over the binary field. This follows by path extension. Thus for prescribed contacts one need only check their relations to ground and to one another along all paths. Any consistent contact values then extend to the whole low-order system.

Delete a row if one of its contacts is ungrounded and shares its $J$-component with **no other remaining contact**, even in the same row. Delete simultaneously to stability. This is exact. For each row deleted in a round choose such a private component. Its bit occurs just once, so setting it meets that row regardless of the other bits. Different rows deleted together use disjoint private components and cannot affect each other by these choices. Reverse the rounds after solving the retained rows. Unmentioned components may be assigned arbitrarily before this process.

Only the **keep** test is needed in the absence circuit. At each live root require for each possible request either its certified omission, a path to ground, or a path to a different live contact. OR over live roots to identify live contacts in each round. Take $P$ rounds. These are positive gates on absence inputs, with the certificates for omitted requests used only under root survival. The low-order graph stays fixed during this computation.

Connect retained roots to their contacts and connect live contacts related by paths of $J$. Consider each connected block separately. Grounded contacts are related via ground. Put $b$ equal to its number of rows. Fix any ordering of request names and count one toward $z$ for each contact that is grounded **or** related to an earlier contact of the block. This $z$ is the rank of the low-order requirements on the block in the consistent case. A class of $s$ ungrounded contacts has $s-1$ independent requirements to match signed offsets to a representative. A grounded class has $s$ prescribed bits. Different classes are disjoint. No path sign has to be guessed to take this count. In particular after deletion at most $2z$ contacts remain in the block.

Use the upward condition $A$ that the core dimension and peripheral cover hold and every block has

```math
 b+z\le\lfloor\ell\rfloor . \qquad (19)
```

To see positivity, compute **failure** of the last part by a union over starting roots. Use ordinary positive reachability from each retained root on the block graph, counting reached roots and the indicated reached contacts by positive tests. Count a contact at most once, by OR over the possible earlier partners or a ground path. A strict excess is a positive test on the formal absence inputs. Dualize this circuit and conjoin the first two tests. This defines a positive flag everywhere. Only under the dimension and cover conditions do we use the interpretation above. No sign of nonreach in the low-order graph is needed.

A row of unbounded length can disappear in the very first round. There can also be unboundedly many independent blocks at the limit of (19). For example, as an interface system use separate even rows on disjoint sets of $s$ contacts, with all contacts in each set copied to one ungrounded variable of its own. Then $b+z=s$ separately, with all the rows retained. These interface examples explain the parameter. The [physical trajectories](parity.md#a-single-common-contradiction-requiring-all-of-these-equations) are included already with no retained rows. We do not count a new physical lower bound from the interface examples.

## Deciding all blocks at once

For a feasible block, a uniformly random mask on **all** request positions satisfies the requirements on that block with probability at least $2^{-b-z}$. Indeed they are affine with rank at most $b+z$. Under (19) this probability is at least $1/P$. There are at most $P2^P$ pairs of physical words and starting roots. A list of $\lceil 3P^2\rceil$ independent masks misses any one admissible feasible block with probability at most $\exp(-3P)$. A union bound fixes one simultaneous list nonuniformly. Different blocks can use different masks. The rank argument here counts **constraints on contact values**, even when the internal system has very large dimension. Compare the [hitting argument for local completions](../l3-product/product.md).

For each retained root test whether **every** mask fails somewhere in its reached block. There are two kinds of failure for a mask.

* A reached row has wrong parity. Use both signs of contact membership and right side, summing contributions selected by the fixed mask with paired parity gates at that row.
* A reached contact has a path to ground with the wrong sign, or a pair of reached contacts has a path with the wrong relative sign.

These failure tests are positive on absence inputs. OR over starts and include the earlier plain and walk failures. Dualize the whole computation to form the bit $B$ on actual presences. Under $A$ this is exact for hull feasibility. Necessity uses the hitting list on the restrictions of a solution. For sufficiency take successful contact values in each block. They agree with all low-order relations since distinct blocks have no path between their contacts. Extend them, reverse the deletion rounds and extend through the core and the disjoint peripheral sets as in [the parity construction](parity.md). Thus the signs are correct on both full closures when active. With only pair projections in place of the high rows even one even triple against three bits fixed to one would evade the test.

All reductions use binary gates. With the reach relations stored, the rounds of deletion, the block closures, counts and parity gates before taking all masks cost at most $O(P^4)$ outer gates. There are $O(P)$ starts, $O(P^2)$ masks and $O(P^2)$ gates per start and mask, including all reached rows, paths and ground. Thus $O(P^5)$ total gates suffice after the local predicates. Applying [the common weight calculation (8)](bridge.md#price-and-scaling) gives a signed decision at $O(P^5)$ gates and $k_{\rm loc}$ NOTs or all positive cuts of $K+A,K+B$ at $O(P^6)$ gates, by repeating the positive outer network at every cut. For fixed logarithmic regions, positive truth tables give a possibly much higher fixed degree for the **unshifted** flag and answer. Thus (18) of [the remaining problem](remaining.md) applies also to removing this case. For growing regions we do not charge an unshifted truth table to the observer.

## The first failed premise of the earlier conversion

The flags in [the first observer](plateau.md#one-shifted-count) were available **unshifted**. Here cheap rank tests can depend on the signed paths from regional projections. Reading $[K+A\ge i+1]$ for $i\lt K$ gives one even when $A$ is zero. A lower guess at the weight can overstate every flag. The resulting count need not be a lower bound.

For **fixed** $q$ flags in that construction suppose now we have only positive cuts of $K+A_i,K+D_i,K+B_i$, with the actual $A_i,D_i$ still increasing. Use its $G,t,N,K,R,h,f,\mathcal H$ and $d=\lceil N/R\rceil$. Again $G$ is needed only on (9) with the enlarged union. Put $c_0=q+2$. As before take value zero at $K\lt c_0$. Otherwise use

```math
 S=2d\left((q+1)(K-c_0+\lfloor t/d\rfloor)+h\right)
  +\begin{cases}
     \bigvee_{i\ {\rm active}} B_i & z\in\mathcal H,\\[0pt]
     2(t\bmod d)+f & z\notin\mathcal H .
   \end{cases} \qquad (20)
```

To produce all cuts in positive gates, try a bin $i\ge c_0$, interval $a\ge0$ and flag count $0\le j\le q$. Gate on $[K\ge i]$, $[t\ge da]$ and at least $j$ flags read at cut $i+1$. Use these flags with the same omission masks at count $j$ to form the active and fallback choices. The proposal uses $(i,a,j)$ in place of the three counts. Each active tail reads its answer also at $i+1$. For the fallback take the cuts of $2(K+t)+f$ at offsets $2(i+da)$ plus indices one through $2d-1$. This clips it to the allowed tail range. Take maximum over permitted tails including zero, then maximum over permitted proposals including a default value zero.

If either $i\lt K$ or $a\lt\lfloor t/d\rfloor$, even $j=q$ loses at least one unit before multiplication by $2d$. When both are right the flag reads are exact. Then $j\lt h$ loses by the same rule and $j\gt h$ cannot pass. Thus the true proposal wins everywhere, and its parity is exactly the promised decision. This also proves positivity even when the bits read in a wrong bin cannot be interpreted as a feasible set of labels.

The height arguments of (10)–(11) apply verbatim to the counts $K,t,h$. In a fixed triple only the answer bit can change. At positives this bit is one. Within the union only $K,\lfloor t/d\rfloor,h$ matter on positives. In particular

```math
 H_+\le N+R-2,\qquad H_{\rm raw}\le 2(N+R-1)-1,\qquad
 H_+ \text{ on covered subsequences}\le 2R .
```

The grid charge is bounded by the number of possible integer halves, at most $d(q+1)(R+\lceil N/d\rceil)=O(R+N)$. This last estimate preserves the **order** of the grid bound. Use (10) for the sharper coefficient when the flags are available early. For $N\le 2P$ the length is $O(P)$, there are $O(P^2)$ proposals and even direct table wiring fits in $O(P^4)$ extra gates. With the above shifted networks the total price (13) is unchanged, including the literal ninth-power comparison. The lower and upper challenges for growing $X$ use $R=O(P(1+\log_2 X)/\ell)$ as in (8).

For the signed conversion use rank $(q+1)K+h$ with $(q+1)R$ possible values. The same proposals $(i,j)$ without the transcript interval give all cuts of this rank and of the rank plus either enlarged answer of (14). Use $i$ starting at zero, read the original pair and branch answers at $i+1$ and use the same masks. A smaller bin loses at least one rank even at maximum count. A lower count in the right bin also loses a rank. Ties after adding a bit do no harm. This gives (14) with $\lceil\log_2((q+1)R)\rceil$ as the selector term and $O(P^6+s_Q)$ additive work. No unshifted flag oracle or knowledge of an order of changes is assumed.

[Contacts.lean](Contacts.lean) verifies private recovery, propagation in one signed class, the two priority inequalities and the class size bound. [contacts.py](contacts.py) checks 5,216 joint sign choices, 3,808 block tests, 214 inconsistent low systems and 5,760 shifted codes. A unit coefficient instead of $q+1$ fails on 3,392 of these codes. The reduction on the fixed family, positivity, probability and physical prices are hand proofs. The estimate gives no guarantee for a single retained block with superlogarithmic rank.
