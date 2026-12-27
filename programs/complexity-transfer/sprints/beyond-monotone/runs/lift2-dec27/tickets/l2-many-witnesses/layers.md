# Reusing the host with one fixed decoder

**Positive control.** Fix $`\alpha\gt0`$ and a simple four-regular host $H$ of order $v$ with edge expansion at least $`\alpha`$. Keep any odd charge fixed. Let $`g=\log_2 v`$, $`r=2^k\asymp v/g^2`$ and $m=v/r$. For each $`1\le b\le r`$ there are menus of at most $b$ entries for both directions, with one fixed name per host vertex at most. Every block may have order

```math
n=\left\lfloor c\,m\min(1,b/g)\right\rfloor
=\Theta\big(\min\{g^2,bg\}\big),
\qquad (13)
```

for sufficiently small $`c\gt0`$. Indeed any independent connected simple blocks at this order, with degree at most a fixed $D$ and with arbitrary odd charges, work. The constant depends only on $`\alpha,D`$. In particular one may use four-regular expanding blocks. This claim uses the [expander minor theorem](https://arxiv.org/pdf/1901.09349v2#page=3). It holds on every such host, including those used for the negative result.

## Protect only the possible outputs

Let $Z$ be a set of forbidden vertices of size at most $`\alpha v/32`$. There is a subgraph avoiding $Z$ with more than $v/2$ vertices and edge expansion at least $`\alpha/4`$. First delete all edges incident to $Z$, at most $`\alpha v/8`$ edges. If a component of order above $v/2$ has expansion below $`\alpha/4`$, separate a witnessing shore of at most half its order. The smaller shores removed at successive steps are disjoint. This costs at most $`\alpha v/4`$ further edges. If the process ever leaves only components of order at most $v/2$, their original boundaries in $H$ sum to at least $`\alpha v`$, requiring at least $`\alpha v/2`$ deletions. This contradicts the cost. The surviving large expanding component avoids every isolated vertex in $Z$. This is the elementary static version of the [residual expander argument](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/positive.md#sufficient-host-conditions).

Partition the blocks into $b$ fixed nonempty groups of sizes at most $`\lceil r/b\rceil`$. For each group take the [one-subdivision layout](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/fit.md) with its two choices of constants. A block of order $n$ contributes at most $`(D+1)2^D n`$ path sites there, and order plus edges of the guest are at most 13 times the number of sites. Group order in source vertices is at most

```math
\lceil r/b\rceil n\le 2cv/g .
```

At each stage use the surviving expanding component for the next minor. At expansion $`\min(\alpha/4,1/2)`$ and degree bound four the combined size budget is at least $`\gamma v/(2g)`$ for a fixed $`\gamma\gt0`$. It suffices that $`26(D+1)2^D c\le \gamma/2`$. Median paths convert this subcubic minor to a subdivision.

After placing a group protect **only** the representatives of the first path sites, one per source port. They are the only possible defects on the chosen witnesses below. At every stage the total protected count is at most $`2^D rn\le 2^D cv`$. Choose also $`2^D c\le\alpha/32`$. Thus the next placement is available. Edges and all other vertices can be reused, even when the earlier subdivision used nearly the entire host. The assignment of one label to each protected vertex is permanent.

## Full closures and separate maps

Each group has an actual monotone projection to the whole host, including zero addresses on unused incidences and equality on subdivision paths. The projections for different groups can be different. In each, the first site of every source tuple path has its all-one port on used incidences controlled by that one source port. All other host port decisions are constants. The charge correction uses the fixed host charge and a tree of the **whole connected host**, even for a placement inside the surviving component.

* In OR the separate row uses a coherent row of its own block with other words zero. Within its group this lifts to one host row by the selected paths. The joint side puts one covering host column per group in the menu, using the negative witnesses of all members of that group.
* In AND the joint side uses one contained row per group built from its members' simultaneous positive witnesses. The separate column lifts its own negative column with the other words one. Its effective singleton is at its own unit root. The correction to the actual host charge needs no input from any other block.

These implications on all enabled tuples are proved in [the two choices of projection](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/fit.md#projection-on-the-guest). A directed difference on a successful comparison must be at the first site controlled by a source port. Its source tuple is enabled on the row and disabled by the column in the requested block. This also follows by comparing the two entire projected words on that site. The fixed name decodes every defect. The separate map can use the fixed group of its own index, with no slot received. Extra positive ports and missing negative ports do not affect these witness choices. No semantics are imposed in the gap.

Thus $`\lceil\log_2 v\rceil`$ slots suffice to reach order $`\Omega(m)`$ everywhere. If one takes the [checked fixed family](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) as the **sources**, then at this many slots all the blocks have log monotone size $`\Omega(m)`$ under its three stated premises. With (9) this gives a matching menu threshold for linear **minimum source hardness** under those premises. It is a statement about comparisons on a given host. The several projections cannot be treated as a single projection without another proof.
