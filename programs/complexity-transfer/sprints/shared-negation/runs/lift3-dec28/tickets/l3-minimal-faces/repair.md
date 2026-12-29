# Eight gates extend a decision from outside the socket cubes

CERT · circuit · candidate

Use [the fixed comparison](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep the labelled connected simple four-regular ordered split graph, link trees, request order, matching and first-core singleton charge. At $v$ vertices there are $`P=16v`$ ports. Let $U$ be all supersets of a coherent global binary edge-address row and $V$ all subsets of a word allowed by common two-entry edge tables at the specified parity tests. Require acceptance on $U$ and rejection on $V$ with zero error. Leave other answers free. Count each physical binary AND, binary OR and unary NOT once, including input complements. Constants, inputs, wires, fan-out and depth are free. Use deterministic nonuniform circuits.

Write $`s_k`$ for the minimum physical size with **at most** $k$ NOTs before applying the cap $`P^8`$. Feasibility at the cap is tested separately. Let $`s_k(-E)`$ denote the same minimum with both sign obligations dropped on a set $E$ of raw inputs. It is the **entire** decision outside $E$ that must be preserved. No internal signal, off-promise bit or record is prescribed.

## A common exclusion

Select any [socket installation](../l3-formula-front/sockets.md) at `893d29e39f70d80513b86acdc3233872f70acc88`. Include **all** choices of coherent rows, every setting of their high and low switches and every permitted face. For each block the unit tree has an anchor $a$ joined to a trivalent tree interior $u$ by an edge $e$. Indeed [the tree](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` has more than two leaves. The [physical substitution](../l3-product/product.md#the-map-and-constants) at `40cdfd0e51d172679391ac8538b1ddabe8a2018e` enables the zero tuple $p$ at $u$ by even parity and fixes the anchor to its tuple having one on $e$. Thus every switch point satisfies

```math
 p\in x,\qquad H\cap x=\varnothing,
 \qquad H=\{\text{eight ports at }a\text{ with address zero on }e\}.
 \qquad (1)
```

Here a word is its set of enabled ports. Write $Z$ for the whole raw set in (1). One active anchor suffices. The same exclusion holds even for arbitrary permission vectors through this installation. It uses the tree constants, regardless of how the rows are found. There is no claim of one such witness across different installations with no common active anchor.

## A bound for exact minima

For **any** $`E\subseteq Z`$ and any allowance $k$,

```math
 0\le s_k-s_k(-E)\le8 .
 \qquad (2)
```

Pass all inputs unchanged except that **all** uses of $p$ now receive

```math
 x_p\land\bigvee_{i\in H}x_i .
 \qquad (3)
```

This is seven binary OR gates and one AND. Its image misses $Z$. Every coherent row contained in the input remains, since if it uses $p$ it also uses one of the eight ports. Every covered word stays covered by the same tables, by deletion. Hence an exterior separator composed with (3) is correct on both complete closures. Even arbitrary failures of both signs on $Z$ are repaired. The reverse inequality follows by forgetting constraints.

This is one elementary support test of the kind used by [Lift2 consistency pruning](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-remote/pruning.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The cost in (2) is for just this one removal. If several such violations are specified and every discarded point has at least one of them, one may clear $m$ specified violations for at most $`8m`$ gates when the tested neighbor bits are never targets of another removal. This follows by parallel substitution. In particular the anchors of disjoint installed blocks allow this. For the **intersection** of their violations (2) uses only eight gates.

Consequences at the original allowance include the following.

* Restrict any minimum-size implementation to the obligation outside (1) without deleting gates. It is within eight physical gates of the new optimum. No redesign preserving that exterior decision can save nine gates, even if given free answers on all the selected cubes. Equivalently, a proposed simplification gaining nine or more gates at the same allowance must break a required answer outside this region. This concerns the **net** gain after counting all new gates and retaining all gates with surviving consumers.
* An exterior implementation of size $`\le P^8-8`$ extends at the same cap. At the last eight gate counts this inference is unavailable. A starting minimum at the cap needs no spare room to rule out a claimed net exterior saving greater than eight, since the saving itself supplies the repair cost.
* Define $`\Delta_k=s_k-s_{k+1}`$ and define $`\Delta_k(-E)`$ analogously. Then $`|\Delta_k-\Delta_k(-E)|\le8`$ by subtracting two instances of (2). An edit from a minimum at $k$ saving $b$ gates outside $E$ while using at most $`k+1`$ NOTs implies $`\Delta_k\ge b-8`$. An exterior edit with at most $`k-1`$ NOTs implies $`s_{k-1}-s_k\le8-b`$ for $`k\ge1`$. In particular at $`k=K_8(P)`$, such an edit is impossible whenever $`s_k-b+8\le P^8`$.

All three statements use only promised decisions. None assumes that a minimum preserves the record of any larger circuit.

## Which eight-gate cost is sharp?

Consider a standalone map $L$ of the raw inputs with $`L(x)\subseteq x`$ everywhere, preserving positivity. Its gate cost below is independent of incoming reusable wires from a separator. A binary DAG output depending on $b$ distinct raw inputs requires at least $`b-1`$ binary gates even with unlimited unary gates. Count input slots in its connected ancestor graph, or start with $b$ separate components and observe that one binary gate joins at most two.

**Monotone removal of even one point.** If $L$ is monotone and changes any point, some enabled port $`p'`$ is deleted there. The output at $`p'`$ depends on the input $`p'`$ since it is one on coherent rows using that port and is bounded by the raw bit. The observed zero coordinates at the changed point must meet every coherent row containing $`p'`$. Otherwise monotonicity and equality of all observed data with a subword of the point would force the output to be one. Here $L$ fixes every coherent row because no proper subset contains a row.

On a uniform row conditional on the given tuple at a vertex, a different port there has probability zero. At another vertex its probability is at most $`1/8`$, since simplicity leaves at least three fresh independent edges there. Seven other observations cannot meet all these rows. At least nine inputs and eight binary gates are necessary. This includes monotone removal avoiding any one nonempty face by changing its points.

**Arbitrary removal avoiding the full violation on positives.** Suppose even with NOTs that $`L(U)\cap Z=\varnothing`$. If the output at $p$ observes only seven raw bits besides $p$ or fewer, let $J$ be those other bits. Take a coherent row $R$ using $p$ that avoids $J$ by the same conditional argument. Also choose a row $T$ with edge $e$ equal to one avoiding $J$. Under the latter conditioning all ports have probability at most $`1/8`$. Form

```math
 x=(R\setminus H)\cup T .
```

This positive is in $Z$, agrees with $R$ on every observed bit and therefore retains $p$. A deletion cannot add an element of $H$, contradicting avoidance. The same eight binary gates are necessary. The assumption that **all** these violated positives are cleared is used for the nonmonotone case.

This proves sharpness of (3) for the specified input repairs. It does **not** assert that (2) attains its upper bound on the difference of the two decision minima. A combined circuit may use existing signals, change other computations or have no failures to repair.

## Compare an output splice

Let $D$ drop correctness only on one positive socket face. To splice a constant one onto the output by OR, a safe trigger $G$ must accept the face and reject every negative. One coherent row inside the bottom of the face lies below all its points. Conjoin its $v$ ports to implement $G$ and pay one OR with $D$, for $v$ binary gates in total. This uses zero new NOTs.

From raw inputs alone, $G$ costs at least $`v-1`$ binary gates. At a fixed point $z$ of the face, blank the full list at one vertex $w$, obtaining $`z^{-w}`$. It is negative. Set all edge slopes zero and the right sides one at $w$ only. The difference from the prescribed charge is even and hence realized by offsets along a spanning tree. This column covers the punctured word. So the trigger must read some port at each vertex. Equality in the raw binary count with no unary gates requires a tree using one port per vertex. Each single deletion must change the accepted point to a rejection, forcing AND at every join. The chosen ports must be coherent, since two disagreeing star tuples on a shared edge have a negative cover by placing slope one there with the two inconsistent local right sides and adjusting offsets. Thus the raw cost is sharp for this splice.

For any available reusable wire $u$ charge its actual change set

```math
 D_u=\{w:u(z)\ne u(z^{-w})\}.
```

If $`\tau`$ is the fewest such sets covering all vertices, including raw wires among the choices, then any new trigger reading only these sources costs at least $`\tau-1`$ binary gates. Otherwise its sources would coincide on some required pair. An input to the new OR can already be present. A receiver allowing additional changes or a different splice requires its own accounting. Charging $v$ afresh without checking reuse would be unsound. In particular the cheap input repair above prevents turning the raw output cost into a bound on general redesign.

## Checks

[Repair.lean](Repair.lean) proves the closure repair given coherent subwitnesses, the eight-to-one avoidance bound given marginal counts, and the required trigger change at each hole. [repair.py](repair.py) checks the local map on the four-regular complete graph of order five, including all 1,024 rows, 16,384 column descriptions and 512 local states. It also constructs eight pairs of positives with disjoint change sets away from $p$ for the second lower test. The host geometry, marginal probabilities, binary gate count and use of the lemmas remain hand arguments.
