# Sharp total loss for saves of individual rows

**Candidate · circuit.** The static part of [the path guarantee](runs.md) at `447958f6c9f3d9e942d11317c34d2525c4c2400e` has a matching adverse circuit. For $M$ logarithmic test regions in the same linear piece, with at most $h$ misses, the optimal worst-case loss is

```math
 \log_2\frac{M}{h+1}+O(1)\quad\text{bits}.
```

Here the law may know $h$. If **one law must serve all miss budgets**, the smallest possible worst additive overhead above this expression without its constant is $`\log_2\log_2 M+O(1)`$ bits. We prove the stronger profile result below. The adverse circuit works against all laws, even without the hardness requirement. It remains correct on both full host closures.

## The test

Use [the fixed setting](law.md) and the [all-owner installation](runs.md#initial-hardness-and-the-charge-paid-by-conditioning) with the three lower premises. Choose the $`M=\lfloor cP/\ell\rfloor`$ regions $`U_i`$ once as there, reducing $`c\gt0`$ if necessary. Each raw regional row specifies internal binary edge addresses and zero at all crossing incidences. The regions are disjoint and **no physical edge directly joins two of them**. An omitted link uses a tree with private internal vertices and no leaf-to-leaf edge. Requests from guests go to the exterior core. These are properties of the [fixed geometry](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`.

All regions start high. At vertices of $U$ outside these regions require zero on the incidences going into the regions and enable all tuples compatible with those zeros. Outside $U$ use any one coherent singleton orientation with crossing bits into $U$ zero. Fix it throughout. Thus the static background retains all stars allowed by the initial edge restrictions of the law in the path guarantee. These settings are physical restrictions of the high start. The count here starts **after** fixing this background.

Each paid step sets a nonempty group of fresh regions to one exact raw row each and leaves everything else unchanged. Demand a strict decrease in the actual integer. We can also require beating the preceding negative maximum. Use the maximum over the whole cone or the clipped original columns as in (1). Unused regions may remain high. There is no requirement to reveal the order in advance. Allowing simultaneous groups strengthens the adverse test.

For a law $`\mu`$ on raw rows of $U$ measure mass from the original distribution, paying for any initial internal restrictions. Let $`\tau_H`$ be the **minimum over orientations**, then the **maximum terminal mass** for at least $M-H+1$ paid steps, for $`1\le H\le M`$. Thus $h=H-1$. If infeasible set the maximum to zero. The order and row choices can use the entire circuit, law and orientation. The score is fixed at $`W=\alpha=1`$, $j=0$. Successful runs give at least $M-H+2$ words.

## Achievability on every separator

Fix any separator at $`P^8`$ as in the path guarantee. For a chosen $H$ the proof of (9) applies with the number of specified misses equal to $H$. Since $`\log_2 S_0=O(P)`$, the required number of global vectors is at most $`C_1 M/H`$, for a fixed $`C_1`$. Choose the first successful vector before executing the run, then save winning rows one region at a time. Even requiring negative witnesses gives

```math
 \tau_H\ge H/(C_1 M).
```

This uses the uniform law on that list with the same independent remaining addresses as before. It works for every order given with the orientation. More generally for **any** nonnegative weights $`w_H`$ summing to one, a single precommitted mixture gives

```math
 \tau_H\ge w_H H/(C_1 M)\qquad\text{simultaneously}.          \qquad (10)
```

Use the policy for the requested $H$. All laws and the mixture have (2), and paths of sublinear loss retain exponential hardness. This remains true if a fixed fraction of the mixture is reserved for the adaptive and prescribed schedules of the path guarantee, with the corresponding constant change in (10).

## One circuit can bar a chosen row in every region

Take **any** correct source $C$ with $k$ NOTs, size $s$ and ordered integer $`p_C`$. Give each internal edge of each region a distinct programming edge wholly outside $U$. There are enough. The all-owner piece has $`|U|\le v/10`$ by the guest count and the choice of skeleton order in the fixed geometry. At least $`2v-4|U|`$ edges lie outside it, whereas at most $`2|U|`$ programming edges are needed. Each orientation can independently choose any target raw row $`t_i`$ per region, all at once.

Build a positive gate $E$ detecting either of these events.

* Two ports are enabled at the same vertex outside $U$.
* Some enabled tuple **outside a test region**, on an edge going into that region, has a one at this incidence.

Compute also $A$ requiring a nonempty list at every vertex outside $U$. With $A=1$ and $E=0$, the chosen ends of the programming edges give both signs of their bits by separate ORs over tuple ports. Read just one designated end of each programming edge. The decoded choices always define raw rows inside the regions, even if the actual exterior singletons disagree with each other. At each regional vertex OR over the compatible tuples the AND of its port and the programming bits requiring that tuple. Conjoin over the vertices of $`U_i`$ and with $A$ to obtain $`F_i`$. Under the indicated conditions $`F_i`$ tests exactly $`t_i\subseteq x|_{U_i}`$.

Make $E$ the first NOT input. OR $`(\neg E)\land F_i`$ into **every** input port of region $i$, obtaining a word $S(x)$, and return $C(S(x))$. Charge $O(P)$ binary gates since there are sixteen ports per vertex and every region is used once. The number of NOTs is $k+1$. Its actual integer is

```math
 p'(x)=2^k E(x)+p_C(S(x)).                                   \qquad (11)
```

**Full closure check.** The new word contains the old one, preserving every positive. For a covered negative take its actual common edge tables. If any region is filled then $E=0$ and $A=1$. On every edge internal to a filled region replace both table entries by the old value at its decoded address. On edges leaving a filled region use the old value at zero for both entries. No two prescriptions conflict. At each filled vertex every tuple now gets exactly the four values of the enabled target tuple, hence satisfies the prescribed charge. At all other vertices an enabled tuple uses zero on each modified incidence, by $E=0$. Its addressed values have not changed. This supplies common tables covering the enlarged word at the original singleton charge, including on inputs far outside the static test.

On a static background $E=0$ and $A=1$. A change from high to the programmed row leaves the entire input to the old circuit unchanged on that region. In any strict step at least one of the new rows must therefore **differ** from its target. Select one such region per paid step. They are distinct. This fact holds even when the other new rows in that step equal their targets.

With the reviewed [width-seven source](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197` the construction costs $`O(P^6)\le P^8`$ with at most $`\lceil\ell\rceil-16`$ NOTs. The source may itself be a clipped grid. Applying another grid **after** (11) could charge weight changes that (11) ignores. The [separate last-grid obstruction](grid.md) concerns (1) at one reached top. If $`2^k=o(P)`$, doubling the word budget preserves this hypothesis, with size $s+O(P)$ including the extra NOT. The same cap needs that much slack. An exact-cap optimizer is not covered by that transformation without a slack proof.

## A simultaneous obstruction to all budgets

For (11) fix any law and write $`\mathcal H=\{1,4,16,\ldots\}\cap[1,M/8]`$. We claim

```math
 \sum_{H\in\mathcal H}\frac{M}{H}\tau_H\le 16.                 \qquad (12)
```

A cylinder prescribes one exact raw row on each of a subset of regions. It is the event that the corresponding restrictions of the original random row are exactly those local rows. Its domain omits at most $H-1$ indices at scale $H$. Intersecting cylinders agree on every common index. Every successful path at that scale gives such a cylinder by keeping just the differing representative per step. Its mass dominates the terminal mass. Every specified row of this cylinder **avoids** its target.

Go through $`\mathcal H`$ from large to small, skipping zero guarantees. At scale $H$ collect $`\lfloor M/(8H)\rfloor`$ cylinders of mass at least $`\tau_H`$ disjoint as events from every previously collected cylinder, including the earlier ones at this scale. Suppose this becomes impossible. The collection so far has at most

```math
 \frac{M}{8H}\sum_{i\ge0}4^{-i}=\frac{M}{6H}
```

members. Each specifies at least $7M/8$ indices. Assign to each member $H$ distinct indices from its own domain, using no index twice anywhere. Greedy choice works since the total demand is at most $M/6$. Program each assigned index to that member's indicated row and fill all remaining targets arbitrarily.

For this orientation there is a successful path with terminal mass at least $`\tau_H\gt0`$ by the minimum-maximum definition and finiteness. Its cylinder must intersect a collected one, or we could continue the collection. Of the $H$ target indices assigned to that member the new cylinder omits at most $H-1$. It agrees at a common assigned index by intersection. That contradicts target avoidance. This proves the collection exists. Its total mass is at most one and $`\lfloor M/(8H)\rfloor\ge M/(16H)`$, proving (12). The hostile orientation can be different for each failed scale. The circuit and law in (12) are the same throughout.

For a single $`H\le M/8`$ the same argument at that scale alone gives $`\tau_H\le 16H/M`$, and for larger $H$ use one as an upper bound. This and (10) give the single-budget claim. For all budgets, some scale in (12) has $`\tau_H\le16H/(M|\mathcal H|)`$. Conversely mix uniformly over $`\mathcal H`$ in (10) and round any requested $H$ down to the largest available scale no greater than it, losing a factor of at most 32 for large $M$. Since $`|\mathcal H|=\Theta(\log M)`$ this proves the stated simultaneous cost. Neither bound charges selecting a score after observing a path.

**First failed extension.** A mask retaining several regional rows can omit its target without fixing a single row. Intersecting such events need not agree on a unique row to be programmed. Also, a second edit of an already changed region need not supply a new representative. Thus (12) answers the individual-row question. It does not bound the number of drops of an arbitrary nested walk.
