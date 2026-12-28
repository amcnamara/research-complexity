# Can the Bob base come from outside the test distribution?

**Yes for a fixed jointly served group. It need not be possible in ordered extraction from a supplied adaptive menu.** This distinction matters only in OR here. The [AND obstruction](sparse.md#and-with-alice-joint) works for every Alice base.

## The cheap anchor when it is available

Use [the menu and sparse sequence](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/menu.md#menu-rule). Let $`g=\log_2 v`$, $`r\asymp v/g^2`$, $`1\le b\le g`$, $`m=v/r`$ and let $`n_*`$ be the smallest block order. In OR, a table with all slopes zero can force **any** singleton independently of every Alice input. Add a common offset to both entries along paths realizing the even difference between the singleton and the original charge. Every requested singleton must therefore be listed. If $`K_i`$ counts host vertices listing some vertex of block $i$, then $`\sum_i K_i\le\lambda v`$ and $`n_i\le\lambda K_i`$, where $`\lambda`$ is the fixed list bound.

Suppose there is a fixed set of $`s=\Omega(r/b)`$ blocks jointly served by one supplied entry for each tuple, where the number of the entry may change. This includes a predetermined partition, and always holds for $b=1$. It suffices that the same assertion holds on the base and the tuples varying just one of these blocks through its full domain from that base, with one prescribed flat table per block chosen as follows. Take the singleton with fewest listings. Let $`F_i`$ be its set of host locations. Then $`n_i|F_i|\le\lambda K_i`$. Use full Bob options against full Alice inputs. Earlier blocks need no agreement in the ordered version.

Grant **only** the provisional linear depth for the full binary block on every bounded-degree expander in the assignment. For $`n_*`$ sufficiently large this gives $`D_i\ge c n_*`$ for deterministic communication depth on each such option set. The [ordered splitting estimate (3)](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/ordered.md#the-resulting-communication-bound) gives disjoint host edge sets $`U_i`$ and costs $`h_i`$ with

```math
 D_i\le h_i+j(U_i)+O(\log_2(2K_i)),\qquad
 \sum_i h_i\le 3B(H)+4\lambda^2 v/n_* .                       \qquad (5)
```

The constants include the $`\lambda(D+1)`$ bits checking every candidate of the active block at a returned host vertex. Every directed defect must pass this test. Here $j$ is the largest number of non-tree edges of one component, and $`B(H)=O(v/g)`$ is the independent marking bound used in the pinned proof. All depth statements use a common output at every leaf.

Restrict to one block simultaneously at most four times average in $`K_i,h_i`$ and $`|U_i|`$. Each exclusion loses less than a quarter. The local sparsity bound on the single four-regular sequence gives $`j(U_i)=O(1+v/(s\log_2(2s)))`$ by the [component calculation](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/menu.md#proof). Thus

```math
 n_*=O\left(\log_2(2bm)+\frac{bm}{g}+\frac{bm}{n_*}\right)
     =O(bg).                                                   \qquad (6)
```

Indeed $`m=\Theta(g^2)`$ and $`\log_2 s=\Theta(g)`$. For $`n_*\ge g`$ even the last summand is $O(bg)$, and smaller orders already suffice. This use of the full-product input needs no assumption about its survival after a density loss.

## An actual menu forcing different slots

For every integer $`2\le b\le g`$ put $`d=\lfloor b/2\rfloor`$. Use the same host family and original charge. Take $d$ balanced fixed groups of blocks of common order $`\Theta(dg)=\Theta(bg)`$, with the [three-edge subdivisions](paths.md#which-blocks-this-permits) as blocks. Round down to a permitted order and use a sufficiently small fixed leading constant. This part uses the [expander minor theorem, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3).

We can prescribe **any** binary color of the local Bob table at each block. There is an OR menu with just two entries per group for which the only successful entry for any request is that group's entry of its actual color. Lists have size at most one. This uses two modifications of [the group placement](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/layers.md#protect-only-the-possible-outputs).

1. Include one isolated guest edge per block in its group, disjoint from the entire original guest. Its subdivision is a path. These additions cost three per block in guest vertices plus edges. A group's total is still bounded by a constant times $`\lceil r/d\rceil dg=O(v/g)`$ and can meet the minor budget by reducing the leading constant and taking $v$ large. In addition to the labeled first sites, protect each group top root and the two endpoints of each extra path from **later** placements. This adds $`d+2r=o(v)`$ protected vertices. The earlier first sites cost $`O_D(r n_*)`$, at most $`\alpha v/64`$ by the same choice of constant for host expansion $`\alpha`$. Thus the $`\alpha v/32`$ deletion budget of that placement is respected. Keep roots and extra endpoints unlisted everywhere.
2. Use the original [OR row and slope construction](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/fit.md#projection-on-the-guest), including its correction to the actual host charge. The effective singleton is at this group's top root. On the extra paths use the [slot selection device](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/price.md). A separate row for block $i$ uses address one throughout the path for $i$ only. In an entry of color $a$ the joint column uses slope one on the extra path for $j$ just when the actual color at $j$ differs from $a$. These substitutions preserve every offset.

Within the right group a color match adds no products and gives exactly the valid original comparison for every separate input. A mismatch makes both unlisted endpoints of path $i$ defective, since the changes on its interior cancel. The two possible wrong-group comparisons also fail.

* An earlier row against a later column cannot have any defect at a vertex labeled for the requested earlier block. The later column has zero incident slopes and zero effective charge there. Some defect exists by odd total.
* A later row against an earlier column has the zero address on every edge incident to the protected earlier root. The earlier effective singleton makes that unlisted root defective.

This proves exact service, even if wrong entries need fail on only one separate input. All these maps are deterministic on the full raw product. To extend to the two order closures select a contained row or a covering column locally, as in the pinned comparison. Neither layout labels nor the row map receive the selected color. This is a supplied menu. It can be redesigned by removing the extra tests, so no conclusion about all other menus on this host follows.

## What the order enforces

Color by whether the physical support graph of the slopes has at most $q+1$ components, for any public $`q=o(n_*)`$. Use either color as the first slot. In particular connected slopes and flat slopes have different colors for all sufficiently large orders.

Take **any** common set $I$ of at least two requested indices, a base tuple served together on $I$, any ordering of $I$, and any options witnessed by jointly served tuples preserving the base at all later indices. These are exactly the freedoms of [the ordered extraction](https://github.com/amcnamara/research-complexity/blob/409e4dfe8ab830886295e181ed59763634a4b164/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-many-witnesses/ordered.md). Even the omitted blocks and all earlier coordinates may vary. The indices in $I$ must belong to one group and have the same base color. At every index except possibly the last, one later base fixes the color of the common slot. Therefore every active option at that index has the base color too.

In particular, an active test on connected masks cannot use a flat base there. Even allowing supports with at most $q+1$ components on the active side forces that same condition at the base. With a fixed idle defect, (3) of [the path argument](paths.md) gives sublinear depth. The other color supplies no such active masks at all. For an intended uniform multiplicity cap $`L=2^{o(n_*)}`$ one may set $`q=\lceil\log_2(n_* L)\rceil`$ by (4). A last index really can switch colors when no later coordinate is fixed. One uncontrolled index cannot support the averaging of (5) across $`\Omega(r/b)`$ indices.

This failure is independent of the option densities. It concerns basing the **ordered** comparison on this specific family of products. The construction attains the scale of the proposed order bound and provides no counterexample to the bound itself.
