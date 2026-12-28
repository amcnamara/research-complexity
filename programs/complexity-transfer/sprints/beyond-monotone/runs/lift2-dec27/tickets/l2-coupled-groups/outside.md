# What the full host adds

The [selector](selector.md) is physically compatible with a correct separator. Its particular saturation outside the tested layouts also gives a large monotone restriction. These facts point in opposite directions for two proposed uses of the same example.

## Use every actual negation

Let $F$ be the OR of the conjunctions of enabled ports of each coherent host row. This DNF accepts every upward positive, rejects every downward negative by the odd charge, and costs $`v2^{|E(H)|}-1`$ binary gates. Compute (2) once. For its actual NOT input $p$ and corresponding output $u$ use the [normalization](https://github.com/amcnamara/research-complexity/blob/cbd7efb2520e767995b9eb0a97c1aa3348e1530e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-residual/counter.md#even-a-literal-cut-can-enforce-the-comparison)

```math
 Y\ \longmapsto\ (u\land p)\lor ((u\lor p)\land Y).
```

Start at $Y=F$ and surround it in reverse NOT order. The additional price is $4k$ binary gates, with no new negation. A live complementary pair preserves the old answer. A first mismatch forces the proposed NOT output regardless of what the remaining gates do. In particular a literal simultaneous constant cut now has precisely the comparison semantics of (3).

On the raw all-zero-address row $T=0$. On a four-regular host the flat column empty at one vertex and full elsewhere has $`T\ge4v-8`$, because every direction with both ends full succeeds immediately. For large $v$ this gives $J=r-1$. Thus each NOT is individually sensitive to being replaced by either constant at **all** of its uses. Fixing the output to zero loses that positive and fixing it to one accepts that negative. Only the producers are cheap in this full-host construction.

Even the constant leading bits that a high offset $W-M$ might give on the equal groups can be avoided if desired. For that version use the same count, subtract the common offset $W-M$ with a floor at zero, and divide the integers $`0,\ldots,M`$ into $r$ consecutive bins via index $`\lfloor rj/(M+1)\rfloor`$ at count $j$, saturating above $M$. These are still just thresholds on $T$. Replace $L$ by the maximum width $`\lceil(M+1)/r\rceil`$ and use each bin's actual endpoints for (10). On the cubes (4) and (7) use differences of the shifted count, and the proof of (11) only uses the two endpoints. In particular the **same variant** works for all equal groups. In OR every weight from $n$ to $M-16h$ occurs on each sign, by filling above one positive row or deleting below simultaneous flat columns. For AND use $hn$ to $M-16$. Each range occupies a fraction tending to one of the $M+1$ integers. Since $`(M+1)/r\to\infty`$, each range hits more than half of the $r$ ranks. Each digit therefore takes both values on each sign in every group. Surrounding either answer by the normalization also works for this variant.

## A necessary continuation cost

Suppose a full separator on a bounded-degree expander with this NOT budget has these actual producers, or even just this full rank on all inputs. We show for both selector versions

```math
 \log_2(2s+1)=\Omega_{\alpha,\Delta}(v/\log v) .               \qquad (12)
```

This uses the [checked fixed gadget result](https://github.com/amcnamara/research-complexity/blob/57edd0c1c5b663d3f2c4e0790afdc01cb016b1be/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check/review.md) under its fixed-alphabet lifting, degree and minor assumptions. The proof is independent of the packing premise for hard sources. The cheap continuation of (11) cannot decide the whole host under these premises.

On a four-regular host take $O(v/g)$ disjoint edges and fix every port at their endpoints to one. Each edge contributes two successful starts even in the absence of any other enabled tuples. Take $`\lceil(W_0+r)/2\rceil`$ edges. Indeed the last bin in (2) starts at $`(r-1)L`$, which can exceed $`W_0`$ through rounding. Since $`L=\lfloor W_0/r\rfloor+1`$ for integer $`W_0`$, we have $`(r-1)L\lt rL\le W_0+r`$. This target also suffices for the balanced variant since $`W\le W_0`$. It still costs $O(v/g)$ edges since $`r\asymp v/g^2`$. A greedy matching supplies linearly many choices. The same argument needs a small extension when the host has long degree-two paths or leaves.

For **general hosts**, bounded degree and uniform expansion suffice to make saturation cheap even when subdivisions are long.

* There are $`\Omega_{\alpha,\Delta}(v)`$ vertices of degree at least three. For a direct proof take a spanning tree of the whole graph and a centroid of the tree. Each branch has at most $v/2$ vertices. Some branch has at least $`(v-1)/\Delta`$ vertices. Its tree boundary is one, so at least $`\alpha(v-1)/\Delta-1`$ additional edges are necessary. The degree sum therefore exceeds $2v$ by a linear amount, proving the assertion.
* Choose $`W_0+r`$ such vertices, possible for large orders. Fix their ports and the ports of their neighbors to one. Each chosen vertex supplies at least one distinct start, using any enabled triple followed by the singleton on arrival. Thus $`T\ge W_0+r`$ throughout this face. Its fixed vertex set $X$ has size $`O_{\Delta}(v/g)`$.

For either choice of $X$ use the [pruning calculation](../../../../CONTROL.md#keep-a-large-connected-graph) with $`|X|\le\alpha v/(16\Delta)`$ for sufficiently large orders. It gives a connected induced subgraph on at least $13v/16$ vertices, expansion at least $`\alpha/2`$, disjoint from $X$. Set all exterior port vectors to **one**, including $X$. Restrict the surviving inputs to tuples with crossing addresses zero, other ports zero. A coherent internal row extends by zeros and remains covered. For a negative choose constant tables on exterior and crossing edges solving all exterior equations, routing each exterior tree to one crossing edge. Subtract those crossing contributions from the surviving charges. Their total remains odd. Every exterior tuple is covered. Every internal column for the adjusted instance extends, so the substitution preserves both full closures. The host's actual charge was never changed.

Here all actual NOT inputs equal one. Fix every NOT output to zero. Gate order shows this preserves the full restriction. The remaining binary circuit is monotone. A gate gives a rectangle of rows evaluating to one and columns evaluating to zero, covered at OR on the row side and at AND on the column side. Each input sink gives a defect. There are at most $2s+1$ reachable gates and input nodes by the binary wire count. The cited theorem applied at the reduced expansion gives (12).

## Decision boundary

For arbitrary small producers there need not be any such saturating face. For arbitrary full separators one cannot assume their ranks coincide with (2). Conversely for the particular ranks here **only** the layout tests are cheap. Thus the missing premise in a transfer using the combined tests is additional correctness on host inputs beyond their generated closures. It would be meaningful to show that *every* inexpensive producer network either yields a large comparison somewhere or has an expensive continuation elsewhere. This example establishes the second alternative only for the given ranks. It leaves the general-host lower bound at the requested exponent open.
