# A matching obstruction to exact positive pooling

**Claim.** For every integer width $`w=w(P)`$ tending to infinity with $`w\le\ell`$, at every sufficiently large order of the given host, even one specified cut of

```math
 A_*=\sum_C\min(\lfloor s_C/w\rfloor,c_C),\qquad
 B_*=\sum_C\min(\lfloor s_C/w\rfloor,c_C+b_C)
```

requires $`2^{\Omega((\log_2 P)^2)}`$ positive binary gates in the absence convention. This holds separately for either sum. The witness words are **all feasible, all in the actual disagreement**. The result also excludes positive raw cuts for the reflected scores by duality. The same obstruction applies to the baseline alone even if the premium rule is changed. It concerns producing these arithmetic quantities. On these very masks the final decision can be the constant one.

Here $C$ ranges over the actual surviving components of [the scalar presentation](pool.md#interface-on-the-fixed-family) from the hour-five calculation. Use direct physical local affine hulls, the preliminary tests and the specified pruning, before any optional stronger propagation or replacement of the lists. We do not assume a freely supplied graph or negative rails. We give a monotone projection in absences from a hard promise on $`n\times n`$ contact matrices. See [the elementary promise estimate](sunflower.md) for the lower argument and original source. There is no additional hypothesis about the three inputs to the full lower comparison.

## The two kinds of tree

Put $`n=\lfloor P^{1/14}\rfloor`$, $`m=n^4`$. Take $n$ left centers and $n$ right centers. At each make a private tree of two-bit and three-bit equality vertices, plus a zero unary anchor. One more end is a long path ending with a zero unary. The remaining branches go to one optional contact per opposite center. At the common vertex for contact $`ij`$ use equality on the two tips if $`x_{ij}=1`$, otherwise leave them free. All unmentioned incidences are free. Thus every physical **absence** bit is either constant or one contact bit. This construction needs no input complement, including at unused vertices. A physical realization with at most $`O(n^2\log P)`$ nonpadding positions is given below.

The two types have the following padding on their long paths. Count physical vertices after leaving the central wiring, including the terminal unary. Leave the first two and last two positions untapped. Use $`w\ge4`$, as holds eventually.

* On the left take $`(2w-6)m`$ positions, pure transmission and the terminal. These contribute the same number of equation nodes.
* On the right take $`4m`$ positions, and at $m$ mutually separated interior positions impose the additional request pin zero and a matching opposite unary, exactly as in [the demand wire](installation.md#concentrate-the-only-unsatisfied-demand). One can use positions $`3,6,\ldots,3m`$ for large $m$. At such a site the equality and the equality plus pin both survive, and the lone pin there is removed because its only opposite is unary. The opposite unary survives. This adds exactly two nodes per tap, making $`6m`$ nodes. The two adjacent wire labels now have multiplicity three and the pin label has multiplicity two. Thus the taps give exactly $`2m`$ excess, internal to this padding.

All bits zero solve these constraints regardless of the contact matrix. At a spare core edge impose the common bit one by a unary at both ends, keeping their other incidences free. The two equal unaries are pruned and there is no preliminary conflict. Feasibility gives $`U`$ and $`F_+=1`$. The [other reviewed response](../l3-review-projections/review.md#what-the-raw-ports-certify) at that endpoint cannot set the bit to one, since it is forced zero on a boundary and cannot vary in the homogeneous list at the other end even in a region containing both. Thus $`F_-=0`$. The singleton charge and all graph data are unchanged.

## What survives and how much it costs

At a copy vertex any pair of used incident edges gives a legal nonunary equation. Follow the path from the anchor to the far unary using these pairs, the regular equalities and the two unaries. These equations support each other throughout the matching rounds. Every path has interior nodes. The extra alternatives and opposite unaries at taps support each other and those matches. Thus **all** the padding is present in one component per center before taking account of contacts. For an enabled contact do the same on the path from one anchor to the other through its equality. These paths are in the same scalar component as the corresponding pads since they share the anchor and the shared part of the path. No disabled contact has an equation. There is no connection between different contact components because a nonwire incidence ignored at one endpoint cannot carry a surviving slope there. The spare guard is gone.

It follows that the pads are grouped exactly according to the connected components of the bipartite contact graph, including isolated vertices. All other nodes, possible detached fragments and excesses away from the internal taps have **total** size plus excess at most

```math
                      E=O(n^2\log P)=o(m).
```

Indeed these are confined to the bounded-degree central wiring and its interfaces with the paths. There is a fixed number of possible equations and incidences per physical vertex. Contacts do not use any additional equations on the interior of a pad. All scalar systems are consistent, so $`A_*=B_*`$.

On a perfect matching every pair has at least $`2wm`$ nodes and $`2m`$ excess, giving $`A_*\ge 2mn`$. Conversely consider a contact component with $a$ left and $b$ right centers. Apart from an additive share of $E$, its score is at most

```math
 \min\left(2m a+\frac{6m}{w}(b-a),\ 2m b\right)
 =2m b-\left(2-\frac6w\right)m(b-a)_+ .
```

This uses the upper bound without floors. The disjoint error charges also cover any components with no pad. If **any** contact component is unbalanced, $`\sum (b-a)_+\ge1`$ since the two global sides have equal size. In particular this holds on the two monochromatic bicliques of an odd coloring, even when one has no edges and splits into isolated vertices. Hence $`A_*\le 2mn-m/2+E`$. At all large orders the output cut $`[A_*\ge2mn]`$ therefore separates the two distributions. Even a uniform additive error at most $`m/8`$ on these masks with positive cuts would allow a separating cut at $`2mn-m/4`$ (rounded up).

## Fitting all contacts on the fixed host

Use the [degree-three socket graph with its given expansion](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once). Its order $N_0$ is $`\Theta(P)`$. We detail the routing, since assigning a new graph to each contact input would not prove this obstruction.

Choose the $`2n`$ centers independently uniformly among sockets. For each possible contact independently conditional on these centers choose a length-$`2h`$ walk from its left to its right center by conditioning a lazy random walk on that endpoint. Use probability $`1/6`$ per neighbor and otherwise stay. Take $`h=O(\log P)`$ so every transition probability at time $h$ or later is in $`[1/(2N_0),3/(2N_0)]`$. Indeed the symmetric lazy matrix on this bounded-degree expander has uniform stationarity and constant gap as in [the representative walk](../l3-observation-height/installation.md#obtaining-uniform-local-capacity-without-changing-the-host). Raising its restriction off constants to that power gives operator norm at most $`1/(2N_0)`$, which bounds every entry error. Give each center its half, including the common midpoint. Conditional on the centers the law of either half from its center is dominated by **three times** the unconditioned walk from that center, by the ratio of the remaining transition probability to the full one. Use symmetry for the reversed half.

For the path padding fix a doubled spanning-tree tour with a specified occurrence for each possible starting socket. Use $`T=O(wm)`$ successive steps starting there, cyclically, enough to supply the desired physical length. This is less than one full tour eventually and each socket occurs boundedly often. For a uniform center each given time of this route hits any fixed socket with probability at most $`3/N_0`$, by bounded visits in the full tour.

The following simultaneous exclusions are possible.

* For halves belonging to **different centers and different contacts**, exclude all intersections. For any two times the collision probability is at most $`9/N_0`$ by conditional independence and the two domination bounds. After removing the conditioning the two unconditioned starts are independent uniform even if the original contacts shared a third center.
* Also exclude intersections of different centers' padding routes, and of a padding route with a half belonging to another center, including a contact involving the padding center. The same bounds follow by the fixed-tour estimate and, for a half, first using conditional domination. Include time zero in all tests.

The union bound is $`O((n^2 h+n T)^2/N_0)=o(1)`$. Fix a successful choice once. The two halves of the **same** contact are allowed to meet more than once. There are at most two distinct centers using any one socket, and if two use it their visits there are confined to their mutual contact. In particular different contacts have different midpoint sockets.

For each center take a tree in the union of its half walks joining its start and all its contact midpoints. Delete stays, cycles and unnecessary ends. The total number of used tree edges is $`O(n^2h)`$. For each center use a fresh channel label on each of its tree edges, copying one bit through the designated path of the fixed cell tree. At each visited socket use a private local copying tree for that center on a cycle edge. If two centers visit, assign these to distinct cycle edges. At a contact midpoint the tuple bearing both private indices connects the two copies by the optional equality. Channel ends on other edges connect by equality tuples to their private index. A channel sharing its edge with the private index uses a fresh bridge on the other cycle edge and two tuples as in [the actual wiring](../l3-observation-height/installation.md#on-the-actual-tuple-vertices). At the starting socket attach the anchor unary by a separate tuple and the pad by a separate channel. Use equality on the minimal subtree joining the designated leaves of each private copy, ignoring all off-tree incidences. With unused branches trimmed in the routing tree there are at least two designated leaves per copy site, counting the potential switches. No supply of arbitrary crossing wires is assumed.

Implement the padding steps by separate channel labels and two-bit turns as in [the long-wire construction](installation.md#realize-long-wires-without-paying-excess-at-every-step), even at an immediate reversal. Every step supplies at least one private interior. Cut the physical path at the desired number of vertices and put the unary there. All these vertices are tuples or tree interiors and have requests to distinct core vertices. The number of used requests is sublinear, leaving an unused core edge for the guard by cubic regularity. The routing and padding use boundedly many channels, private indices and bridges at any socket since a center tree has degree at most three, there are at most two centers there and each tour has bounded visits. Separate the banks by role and by cycle end, using zero for other tuple indices. Even a hundred labels per visit fits the fixed alphabet $`2^{32784}`$. Nothing about these choices depends on the contact bits. This gives the required positive substitution and total overhead on the actual host.
