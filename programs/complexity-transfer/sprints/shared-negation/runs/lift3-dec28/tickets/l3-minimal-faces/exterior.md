# When can shared switch gates actually be removed?

Use [the raw residual product](residual.md#the-same-product-for-both-signs) and all the original costs. Here a receiver needs only **one** correct decision on the full promise, or just on its intersection with the actual reviewed disagreement $Z$. It may forget every report and change its entire implementation. The restriction in this test is on which raw wires reach it. There is a matching redesign when more wires are admitted.

## Exterior queries on the very same permissions

Take every logical socket in the locked pieces. At each choose $`a\ge2`$ distinct tuple permissions, for instance $`a=2`$ permanently. There are enough since both cycle neighbors remain. Use $`S=\Theta(P)`$ sockets and $`n=aS`$ selected **raw ports** $`X_{ji}`$, $`1\le j\le S`$, $`1\le i\le a`$. Each is the nonzero tuple at its own physical vertex in [the direct installation](../l3-product/product.md#the-map-and-constants). In particular it uses only existing edges to trivalent interiors, with a one toward each of the retained incidences of that tuple. Each such interior has a request matched to a distinct core vertex. This follows from the [fixed host construction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge).

Prepare a path longer than any tested region, connected at its last end to a large part of the core. More explicitly, take a simple path of $`2b+1`$ core vertices for $`b=\lceil H_0\ell\rceil+2`$ by [the core stack argument](../l3-residual-cost/paths.md#attach-one-path-per-retained-piece). Deleting its vertices leaves a component of all but $`O(\ell)`$ core vertices by expansion. The component has a neighbor on the path by connectivity. Retain a segment of $b$ edges ending at this neighbor, and a single edge from it into the component. Call the other end of the segment the terminal. For this test discard any locked piece with a needed interior matched outside the large component. There are only $`O(\ell)`$ such pieces, by distinct requests and disjoint pieces. This selection can be made before choosing the common product, including the rows or the circuit. The remaining $M$ and $S$ have the same orders and [the count](residual.md#order-of-choices-and-the-midpoint) applies to them. The core is never actually changed.

For $`T=[S]`$ or any one-element subset, make a support graph $`\Gamma_T`$ consisting of

* the terminal segment and its single connection to a spanning tree of the large component,
* that spanning tree and all the matches from **all** needed interiors to it, including interiors only used by groups outside $T$,
* exactly the edges of the chosen nonzero stars of the sites in groups $`j\in T`$.

It is connected. A vertex on it allows zero and the star of its incident support edges, except that the terminal allows only its support star. At a selected site the nonzero port is controlled by $`X_{ji}`$. At a site outside $T$ allow zero and the same optional port $`X_{ji}`$, although all its one incidences now face zeros. At every other vertex off the support allow only zero. This fixes the non-$`X`$ bits to a pattern $`p_T`$. No values of $X$ are prescribed.

The resulting **entire** subcube is in $Z$ and its answer is

```math
 \bigwedge_{j\in T}\bigwedge_{i=1}^a X_{ji}. \qquad (8)
```

The terminal activates the whole connected support if an address exists. Conversely all its required stars give a solution. Inconsistent lists are affine, so give actual common tables by the [same summation](bypass.md#which-inputs-disappear-from-the-disagreement). Every tested region omits a vertex on the long segment. Dropping that equation allows one from the terminal up to the omission and zero everywhere beyond. The free-boundary tests pass. A response at the terminal would have to carry one through the whole segment since every interior has equality as its direction constraint, whereas a missing vertex has all-zero incidences for a supported response. Hence $`F_-=0`$. These queries lie outside [the marked set](residual.md#one-raw-repair-inside-the-original-disagreement). If the spare core vertex permits $`1111`$ it is on the support and has a matching enabled neighbor along its core tree. The terminal has degree one there and cannot itself permit that port.

The patterns $`p_T`$ form an antichain. At some interior the active incidences change between distinct queries, and its support star in each case is nonzero thanks to its match. The only other enabled star there is zero. The zero port at the terminal is absent on these queries and present on every original switch face, including when that core vertex lies on a bypass.

## A charged wrapper on arbitrary inputs

For each query use the OR $`D_T`$ of all non-$`X`$ ports absent from $`p_T`$. It is zero exactly on its downward closure in those coordinates. Build

```math
 \begin{aligned}
 M_j &= D_{[S]}\land D_{\{j\}}, & A_j&=\bigwedge_i X_{ji},\\[0pt]
 B_{ji}&=M_j\land X_{ji}, & Y_{ji}&=B_{ji}\lor A_j,\\[0pt]
 J&=\bigwedge_j(M_j\lor A_j), & \text{answer}&=J\land C(Y).
 \end{aligned}\qquad (9)
```

Keep all non-$`X`$ ports unchanged in $Y$. The symbol $`B_{ji}`$ here denotes a masked raw bit. The starting decision $C$ may be an **arbitrary** full separator or an arbitrary raw separator just on $Z$. Neither $`M_j`$ nor the exterior supports are free side information.

If $`M_j=0`$, the input is below a query of (8) with the same $X$ bits and group $j$ active. If also $`A_j=0`$, that query is negative and so is the input. Thus $`J=0`$ rules out $U$. If $`J=1`$, any group with $`M_j=0`$ already has all its bits one, hence $`Y=x`$ literally. The two full closures are respected, and even an arbitrary error of $C$ at a word outside $Z$ cannot matter on a required residual input. In particular no cost is assigned to checking whether $`Y\in Z`$. For full $C$ alone one may omit $J$ and the last AND since then $`Y\le x`$ preserves all negatives.

On every switch face all $`M_j=1`$, and $`A_j`$ equals the switch itself, regardless of the sampled row. Low enables at most one of the chosen ports. High enables all. The same $`A_j`$ feeds the guard, all the outputs in its group and the [encoding of the early tests](encoding.md). The producer is effective elsewhere even when the switch decision is constant.

With $`f_T`$ the number of inputs to $`D_T`$, charge the following binary gates once. Each $`f_T\ge1`$.

| Computation | Count |
|---|---|
| Query tests | $`\sum_T(f_T-1)`$ |
| Masks $`M_j`$ | $S$ |
| Shared conjunctions $`A_j`$ | $`n-S`$ |
| Masked inputs and outputs | $`2n`$ |
| Disjunctions, guard tree and last AND | $`2S`$ |

Thus beyond $C$ use $`c_0=\sum_T(f_T-1)+3n+2S=O(P^2)`$ binary gates and zero NOTs. This literal layout charges all branches, with fan-out free. Tests are on physical ports even for a common tree of gates. Removing the guard on the full task saves $`2S`$. No comparison at a saturated cap follows just from the big-O estimate.

## Exact local minimum with arbitrary receiver and feedback

Retain the following access rule only. Non-$X$ bits and $`B_{ji}`$ may be freely available to a receiver for this lower count. It gets no other information about $X$ except through at most $q$ distinct forward signals of a sender. Include raw bypass wires in $q$. The sender uses $b$ binary and $u$ unary gates and may also receive arbitrary feedback, with the entire computation acyclic. Allow arbitrary receiver gates, including NOTs, and require only the final promised answer. For this subcount even the receiver gates may be free. In a physical implementation each gate on either side is of course charged once.

Trim unused sender logic. Now use $q$ for the actual distinct exports. Count one final use per export regardless of external fan-out. Let $e$ count sender input slots supplied from outside, including constants and feedback besides the direct $X$ leaves. Let $D$ count uses above the first of the $n$ raw leaves and the $`b+u`$ sender gates, including exports in the uses. All $n$ leaves must occur. On the all-group query every $`B_{ji}`$ vanishes and every $`X_{ji}`$ is essential. Counting slots plus exports gives

```math
 2b+u+q=n+b+u+e+D,\qquad b+q=n+e+D . \qquad (10)
```

Thus for $`q\le S`$ the sender needs at least $`n-S`$ binary gates. Equality forces $`q=S`$ and no external contact or repeated use. The outputs are disjoint trees. With equality of **physical** sender cost there are no unary gates either. Each tree must distinguish all ones from every single hole among its leaves on the all-group query. All binary gates must be AND. In a positive tree with both branches containing leaves, an OR at all ones masks a hole in either child.

These trees cannot mix groups. On the query of a single group set all other groups to zero. The receiver side signals are constant under any change to that group. If a tree contains a leaf outside that group it is zero and cannot distinguish the hole at a leaf inside the group. Thus there is exactly one tree per group and each must compute its entire $`A_j`$. The same conclusion up to output polarity holds at binary equality with unary gates allowed. Induct from the leaves. At a binary node every leaf of either child is pivotal at all ones, so both child values there must be enabling for the operation. Each child by induction is its conjunction or its complement. An AND thus uses two positive conjunctions and an OR uses two complemented conjunctions. A unary node just swaps the two possibilities.

This proves a genuine local minimum and functional rigidity even allowing the receiver to discard all auxiliary outputs. Individual forward signals cannot be substituted by a raw input or constant to save their gates. There is **no** assertion of a globally minimum wrapper. The access rule is essential.

## Stability with additional contacts

Suppose $`\sigma=b+u+q-n=e+D+u`$. At least

```math
 2S-q-12\sigma \qquad (11)
```

groups still have a clean exported binary AND tree computing exactly $`A_j`$. In particular $`q=S+o(S)`$ and $`\sigma=o(S)`$ leave all but $`o(S)`$ of the groups. The order of this stability test grows linearly, with arbitrary NOT positioning and shared feedback.

Here are details of the count. Delete all unary gates and all forks, meaning sender gates or $X$ leaves with more than one use. There are at most $D$ forks with at most $`2D`$ uses in total. At least $`S-D`$ groups have no deleted leaf. What remains is a binary forest directed from inputs to roots. Treat missing inputs and external slots as marked. At most $`m_0=e+u+2D`$ slots are marked. There are at most $`u+2D`$ nonexported roots, by counting inputs to deleted gates. Each surviving raw leaf is private to one path up to the root of its tree.

In each tree retain only nodes with some private leaf below. At a node with two such children the gate must be AND. Indeed on the all-group query every private leaf must affect the answer at all ones. Changing it can affect the rest of the circuit only through this tree's root, since the masked bits are identically zero and no internal private node forks. The other child and all entering controls cannot change first, by acyclicity. Each private leaf must be pivotal along its path. Starting from value one at the leaf, positive binary gates with fixed other input propagate a pivotal change unchanged. Thus each of the two children is one at all ones and OR is impossible.

There are at most $`m_0`$ nodes with just one private child. Their other subtrees are disjoint and each uses a mark. Remove these nodes too. Each remaining component with private leaves conveys their conjunction, possibly gated by extra inputs into its ANDs. If it had leaves from two groups, the query of one of them with the other zero would mask the first leaf whatever the controls, contradicting (8). That leaf has no alternate path to the receiver on this query. Hence the components are group-pure.

There are at most $`q+u+2D+m_0`$ such components by counting their roots. At most $`u+2D+2m_0`$ can fail to be clean exported trees, counting nonexported roots and cuts above or below one-child nodes. If $G$ groups have all their leaves private, then at least $`2G-(q+u+2D+m_0)`$ of them use just one component each. Subtract the possible unclean components and use $`G\ge S-D`$. This leaves at least $`2S-q-3e-5u-12D`$, which implies (11). Negative bounds are vacuous.

## Cheapest change of these wires

For any $`S\le q\le n`$ split off $`q-S`$ singleton parts, leaving one distinguished nonempty part per group. Send every part's AND, using the bare variable for a singleton. This uses exactly $`n-q`$ binary sender gates as allowed by (10). In (9) use the corresponding part signal in each $`Y_{ji}`$. Use only the distinguished part of each group in $J$ and [the rank sum](encoding.md). Singleton outputs in $Y$ now equal their own raw inputs identically. If the veto passes, all other changed outputs still equal their raw inputs. A failed veto is still impossible on positives. On a single-group query the decision still requires every bit, including all split-off singletons.

This saves **one binary gate per extra wire** without adding a gate to the guard or changing the number of wires entering the rank sum. Use the same number of physical gates for the other computations, including even the redundant masked outputs of singletons. Further simplification is allowed. The [pattern argument](encoding.md) still holds using just the growth of $`|Y|`$ on the switch faces. Taking $`q=n`$ permits removing the entire wrapper and returning to $C$ if the rank calculation is discarded too. Thus the construction refutes deletion from the shared producer boundary just specified and itself demonstrates why that boundary cannot be assumed at unrestricted physical minimality.

## Scope of verification

[Shared.lean](Shared.lean) passed Lean 4.19 at trust zero. It proves the nonmixing deduction for a conjunction partition from isolated holes, the passing-word and veto implications for (9), the slot arithmetic, and the final stability count from the stated forest inequalities. Axiom reports list propositional extensionality and quotient soundness, with classical choice also used except in the stability count. The geometric embedding, forest analysis and re-encoding remain hand arguments.

[shared.py](shared.py) checks 4,854 partitions at equality over five group shapes. Exactly the five prescribed partitions survive. It checks 167,936 cases of the veto and split rule on small antichains, 48 toy activations including the missing-link test, and 1,920 weight calibrations. These are boundary and arithmetic checks. They do not exhaust circuits with feedback or prove asymptotic claims.
