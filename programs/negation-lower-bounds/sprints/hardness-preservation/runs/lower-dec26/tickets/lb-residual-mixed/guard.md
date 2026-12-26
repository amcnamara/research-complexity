# A legal placement defeats zero pinning on every surviving word

For the [fixed prefix, face and costs](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/result.md#family-pins-and-cost), the old exception number $E$ can equal the entire requested count $r$, even in an exact one-response construction by projections. No choice of a proper subset of the source words to pin to zero makes both tree answers constant on all one-winner probes. This failure already occurs on probes with **no** winner. It does not constitute a gain in capacity.

## A false leaf of score one

Take $C$ inclusion-maximal among losing subsets of the $m$ positions. Put $`H=\mathbb F_m\setminus C`$. We may start the extension at a losing word of weight at least $`k/2`$ by [the product bound](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/compare.md#a-sparse-positive-against-many-negatives). Indeed a sufficiently small fixed positive density gives weight above that threshold and rejection with probability tending to one. The set $H$ has at least two positions. Otherwise one point hits all winning supports, whereas a translate of the identity image avoids any prescribed point since $`k\lt m`$.

A physical leaf with ones on $C$ and data on $H$ has score identically one. By maximality of $C$ its true answer is the OR of the data. Conversely every unmodified winning source contains a point of $H$, since $C$ loses. The masks are nonuniform constants. No free gates for testing membership of an input in a family of supports are used.

## Installation

Use the [group placement](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/attain.md) with $`f=D/2-1`$ free words on the first tree and $g$ graph words there available. Keep $`g'=\min(g,D-f)`$ of those graph words and set the rest to zero. Let $`r=f+g'`$. Since $`gm=(1/4-o(1))Q`$ and $`2Dm\le Q\lt4Dm`$, this gives $`r=D-o(D)`$ at all large lengths. The first tree computes the OR $X$ on its $f$ sources and the graph the OR $J$ on the remaining $`g'`$.

Replace the always-true second tree. Set all its fresh internal leaves to the identity image. At $r$ of its bottom leaves put ones on $C$ and distribute the $`r|H|`$ source positions in $H$ bijectively onto their remaining slots. For instance, choose one index of $H$ and route it from the next word cyclically, keeping all the other slots local. Each of these leaves now mixes sources. Put $C$ alone at each unused bottom. The new second tree has constant score $D$ and computes

```math
L=\bigvee_{i=1}^r\bigvee_{a\in H}x_{ia}.
```

The same source wires can also feed the original first tree or graph for free. Since $`X\lor J\le L`$, the true root answer is

```math
\mathrm{Maj}(X,L,J)=X\lor J .
```

The score calculation and proposals are unchanged. With $`U=\lceil\sqrt D\rceil`$, $`P_0=Q(D/2+U)`$ and supplied graph $Z$, the first tree scores between $`2U`$ and $`2U+f`$, so

```math
2P_0\le W=QS+U|Z|\le Q(D+2U+f+U)=3P_0-Q .
```

The proposals $`(0,1)`$ are legal simultaneously, including the second input's dependence on the first proposal. This uses the one wrapped answer, no additional binary gates and no extra NOTs. The query fixes $`(4D-2)m-fm-r|H|`$ tree positions, $`Q-g'm`$ graph positions and the padding. The number of free **source** bits remains $`rm`$.

## What changes

Every source has an isolated singleton setting turning on a second-tree leaf of base score one and base answer zero. Thus the minimal exception count in [the earlier inequality (8)](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#two-quantities-for-unrestricted-encoders) is $`E=r`$. The graph uses single wires, so the earlier edge exception is zero. For every surviving word a singleton in $H$ also raises the entire second tree after all other words are set to zero, while the requested OR stays zero because $`k/2\gt1`$. In fact forcing $L$ constant by disabling individual source bits at zero requires disabling all $`r|H|`$ of these bits.

There are two ways this example can still be neutralized. Fixing any one word to a losing singleton in $H$ makes $L$ constant one. Alternatively the majority identity already permits substituting one for $L$ in the root expression on all inputs. Thus literal zero pinning is too strong a criterion. The construction does not obstruct all losing restrictions or the use of positive cofactors around the graph.
