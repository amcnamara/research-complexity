# The sparse deletion test after a base is fixed

**Obstruction for both orientations.** Consider just one source block. On any graph of bounded degree the proposed well-separated deletions give an easy deterministic communication tree after the idle condition. This holds for **every actual base** in the indicated domain, even when the base is chosen after finding the dense options. No finding of a dense set can make these anchored tests hard. The [subdivision argument](paths.md) gives an obstruction for a broader class of deletions.

## Information and quantifiers

Let $G$ be a simple graph of order $n$ and degree at most a fixed $D$, with fixed public odd-total charge $`\sigma`$. Alice has one bit $`x_e`$ per edge. Bob has two arbitrary bits written $`(t_e,t_e+s_e)`$ per edge. Write $`\partial`$ for binary incidence, $s x$ for componentwise product, and

```math
 d(x;t,s)=\sigma+\partial(t+s x).
```

A common leaf answer must name a vertex with bit one. All defects are legal. If the intended answer also needs the incident address and table bits, they can be revealed for $O(D)$ more bits. Every formula uses inputs of the full two-address block. A product restriction is used only for testing a lower bound.

The [ordered extraction](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/ordered.md) fixes an option set for the joint side of this block and an idle joint option called the base. The other side may be restricted afterwards. Assume that the defect vector at the base, as a function of the separate input, can be specified in $p$ bits. The separate player sends it first. In particular $p=0$ for a fixed singleton and $`p=\lceil\log_2 n\rceil`$ suffices for a private singleton. A public set of $f$ possible vertices containing all idle defects gives $`p\le f`$. In this argument the idle cost is measured on **source vertices**.

The maps to actual block inputs can be arbitrary, many-to-one and known to the appropriate party. The anchor property must hold against the same separate domain that the tree is tested on. It need not be possible to change the joint option with all earlier blocks fixed. The results below are uniform over the unused information on either side.

## OR with Bob joint

Let $`(t^0,s^0)`$ be the public base table. Write $`d^0=d(x;t^0,s^0)`$. After learning it Bob has a private odd vector $`c=d^0+\partial(t+t^0)`$ and the identity

```math
 d=c+\partial((s+s^0)x).                                      \qquad (1)
```

Suppose both the base and each active table have slopes one except on a matching. Matchings need not be disjoint from each other. The graph $J$ on all vertices with edges where $`s\ne s^0`$ has maximum degree two. Bob knows $J$. He picks a component with odd sum of $c$. The sum of $d$ there is the same, by endpoint cancellation.

A component is a path, a cycle or a singleton. Bob orders it accordingly and halves an odd interval until reaching a vertex. To learn the true sum on one half he needs just the at most two crossing bits of $x$. He sends their physical names and Alice replies with their values. An interval in the cyclic order also has this boundary bound. Bob announces the final vertex. This gives depth

```math
 p+O_D(\log_2^2(2n)).
```

The argument permits arbitrary active offsets. A base with all slopes zero generally does **not** meet the matching hypothesis. The difference graph, rather than either mask by itself, is what matters. Compare [the earlier interval protocol](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/cubic.md) for degree-two active graphs.

## AND with Alice joint

Let $a$ be **any** public base address, $`d^0=d(a;t,s)`$ and $`u=x+a`$. Bob sends $`d^0`$. The remaining identity is

```math
 d=d^0+\partial(su)
   =d^0+\partial u+\partial(\mathbf 1_{D_s}u),
 \qquad D_s=\{e:s_e=0\}.                                    \qquad (2)
```

Assume $`D_s`$ is an induced matching. No endpoints of distinct deleted edges are adjacent. This includes the suggested rule deleting marked edges with no marked conflict in a fixed positive neighborhood. Alice knows the odd set $A$ supporting $`d^0+\partial u`$. The correction in (2) toggles the endpoints of a submatching of $`D_s`$.

* If $A$ has a singleton component in the induced graph, Alice names this vertex. If it is still defective, it works. If it was toggled, its partner outside $A$ has become defective. Reveal the relevant star to distinguish these cases.
* Otherwise some connected component of $A$ has at least three vertices, by odd cardinality. Alice names three vertices forming a path there. They cannot all be toggled. The endpoints of the toggling edges induce disjoint pairs. Reveal the three stars to find a surviving defect.

This gives depth $`p+O_D(\log_2(2n))`$. It allows every possible choice of the light vertex. Neither expansion nor any density assumption entered either protocol.

## Where the full-product test changes

The unanchored linear deterministic depth conclusion is granted provisionally for the full two-address product. Its proposed restriction chooses a random sparse deletion, uniform Alice bits and independent uniform offsets. At fixed slopes, on a connected graph the offset boundary is uniform on the $`2^{n-1}`$ even vectors. In (2) a public singleton $`d^0`$ fixes this boundary exactly. For a prescribed base the fraction of Bob inputs giving that singleton is $`2^{1-n}`$ conditionally on **every** slope word. Every cut character of the offsets is then fixed given the slopes, even though one can still vary individual offsets by a circulation.

In (1), if the support graph of $`s^0`$ is connected, the map $`x\mapsto\partial(s^0x)`$ also has image the even vectors. A fixed singleton against this predetermined base leaves only $`2^{1-n}`$ of the uniform address words. In both cases the image assertion follows by pairing odd entries along paths. These counts concern the **separate** side after the base has been chosen. The small joint deficiency in ordered extraction does not pay for this conditioning. Even an improved density estimate would have to respect the actual shallow trees above.

These are upper bounds for returning a real **block** defect. If every such defect on a proposed restricted product can be converted into an answer to another demanded relation using $c$ extra bits, the bounds increase by at most $c$. For instance the sets of tuple locations in [the earlier anchored test](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/anchor.md) have fixed logical labels. The old test uses other slope patterns. These protocols impose no requirement that an arbitrary source answer invert to a host defect.
