# Many new slots can carry little to the raw equations

**RECURSE · signed · author tests of stability.** [The sequential obstruction (40)](causal.md#at-a-hypothetical-counting-record) at `cfa841a132567894a66edb354eba9108de2a1f27` requires many positive slots adding independent signals, even on every large coordinate subcube. A single exact change of representation can give this property simultaneously on all of them. It costs $`\Theta(u^2)`$ additional gates, of which only $`O(u\log u)`$ are strict per trial. It works regardless of how the original graph computes the support. The addition can be undone. A version of (39) using only the signals actually reaching the selected rows survives the addition.

## A refined use of the packing

Use the notation of [equations (29)–(31)](packing.md#fixed-signed-substitutions-before-grouping) at `46b341d76dc227ce2811c1726ddcb03679f9f7a4`. After the fixed lower triangular prediction choose $d$ independent raw rows $I$. On any three-quarter family $T$ of the chosen subcube, use

```math
      h_I=\dim\mathop{\mathrm{span}}\nolimits
           \{(R_i-f_i)|_T:i\in I\} .                                         \qquad (47)
```

If $`h_I\le d/4`$ then (39) applies with $`h=h_I`$. Indeed take a basis of precisely these row differences for the common table in (30). No sign-dependent coefficients are needed. This can reduce the charge for predicted errors that cancel in the selected rows. It can also use any ordered prediction, including the one realizing the sequential bound. A good choice maximizes the paid rank less the full cost of changing the graph.

**Stability under an input identity.** Prepend any homogeneous acyclic graph which returns the original price exactly on the whole space, feeding the restored price to all consumers. Keep the original gaps. Let this relay have raw and triangular matrices $`B_0,A_0`$, gaps $`g_0`$ and output $`U w+T_0[g_0]_+`$. Resolve it by a fixed zero-one diagonal $`P_0`$ on one full-dimensional open region of constant signs, fixing persistent ties to zero. Linear maps equal on that region agree everywhere, so

```math
            U+T_0 P_0 (I-A_0 P_0)^{-1}B_0=I .
```

Extend **any** old prediction $P$ by the block diagonal choice $`P_0,P`$. Solving the two triangular systems with the predictions in place of positive parts thus leaves all old transformed raw rows unchanged. The actual old responses are unchanged as well. Refine the old open patches for the relay. The old $I$ and (47) still work exactly. One must still subtract the added cost in (35).

**Other rewrites.** Suppose some distinct selected physical gaps survive at distinct positions, each gap function preserved on the whole space up to a nonzero real factor. For a reference prediction given by the actual signs on a full-dimensional open region of the original graph, refine that region to constant signs of both graphs. On it $`(I-AP)^{-1}B`$ is the linear map of all gaps, including identically zero rows on the region. The corresponding transformed raw rows of the new graph agree up to the same factors. Refine the test patches separately. The actual responses scale in the same way, so independence and (47) persist. The reference resolution is fixed over the whole test. It supplies no deletion by itself. A rewrite preserving only the scalar need not provide such counterparts.

## An adverse change for the sequential count

Take an infinite sequence $`u=2^l-1`$ with $`l\ge3`$ and $`n=3u`$, and put $`K=2^{l-1}`$. Use the prices (27), indexing the $u$ signs by the nonzero binary vectors $`b\in\mathbb F_2^l`$. Form $l$ signs $`d_k=\prod_{b:b_k=1} a_b`$. On **any** coordinate subcube with at least $`u/2`$ free signs, the joint pattern is uniform on its $`2K`$ possibilities. In fact its linear map in binary sign coordinates has the free index vectors as columns. A proper subspace contains at most $`2^{l-1}-1`$ nonzero vectors, too few to contain all of them. Thus the map is onto and all fibers have the same size. This is the binary simplex code calculation, compare [Battaglioni and Cancellieri, first page](https://arxiv.org/pdf/2210.03537v1#page=1) ([publication](https://doi.org/10.23919/FITCE56290.2022.9934548)). Only this elementary rank property is used.

Start with the raw $`A_i,Z_j`$, width $s$ and $`\alpha_i`$ of [the cap construction](cap.md#extract-a-valid-price-on-arbitrary-inputs) at `5fe353446f7a5c89a46419bfb32630f013661ed7`. Each $`d_k`$ is computed at scale $s$ by repeatedly taking $`|x+y|-s`$ on signed copies of $s$. This costs $`K-1`$ gates per pattern bit. If $`s=0`$ the controls are all zero.

Use the first $`l-1`$ scaled pattern bits in place of the prefix bits of the tree in that construction. The root payload has $u$ coordinates

```math
                c_j=\mathrm{clip}(2s+Z_j,3s).
```

Form child widths as before and split by clipping to **three times** the plus width, taking the difference for the other child. For every real input the children sum to the parent. When $`s\gt0`$ exactly one leaf receives the payload. On (27) this payload is strictly between one and three in each coordinate and has row of variation $`e_j^\top`$. Write $`t_b,c_{bj}`$ for the leaf width and payload, now indexing leaves by their first $`l-1`$ pattern signs. Clip the final scaled bit to width $`t_b`$ to obtain $`\delta_b`$. At each leaf use both hinge orientations of $`g_{bj}=c_{bj}+4\delta_b`$. Restore the original reading by

```math
 Z_j^{\rm out}= Z_j-c_j+
             \sum_b\big([g_{bj}]_+-[-g_{bj}]_+-4\delta_b\big)=Z_j .           \qquad (48)
```

This identity holds also off the patches, by subtraction of opposite hinges and summation of the payloads. Feed $`-Z_j^{\rm out}`$ to all consumers of the corresponding register-pair price. Other inputs pass unchanged, including the mixed prices. There is no new oracle, and no dependence on which decoder will be used.

The exact added count is

```math
 E_* = (6u-1)+l(K-1)+(2u+2)(K-1)+2K+2Ku .                                  \qquad (49)
```

The first term includes the absolute values and minimum for $s$, the clips for $`\alpha`$ and the root payload. The others buy the pattern bits, internal nodes, final controls and opposite pairs. At most

```math
    (6u-1)+l(K-1)+2(K-1)+2u(l-1)+2K+2u
```

are strict at any price in (27). Indeed at most one payload node is live at each depth and just one leaf's pairs are strict. Even allowing all width and pattern controls to be strict gives this bound. The gross addition to activity is within the counting record order, while (49) is much larger than its net allowance. At a minimum the added cost is $`o(G(n))`$ by the [reviewed counting lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). On a hypothetical counting-scale graph with few actual strict positions it preserves those orders of both size and activity. It can be removed by (48), paying back exactly the insertion cost.

## What survives every patch and small common set?

On any of the subcubes above take an arbitrary $T$ of relative size at least three quarters. At least $`K/2`$ leaves still occur with **both** values of the last pattern bit. Losing one value costs a full pattern of probability $`1/(2K)`$. Before the final pairs, every response and every slot belongs to the space of vector functions of the leaf alone. Indeed the controls have zero variation. For a live payload its positivity and strict upper bound make its clip signs depend only on the route. Inactive payload clips tie. The final controls likewise have zero variation. Unsplit rows of the final pairs are also leaf functions.

Modulo this whole space, the positive slots of the first hinge in each final pair, on leaves seen with both last bits, are independent. Their rows are the coordinate rows times the indicator of that leaf and positive last bit. Subtract the two evaluations in the same leaf to isolate its coefficients. This works for **all** patch choices. Hence even after initially supplying an arbitrary space of dimension $`h_0`$, the sequential scan through the final pairs must count at least

```math
                              Ku/2-h_0 .                                      \qquad (50)
```

Skipping an erased position here requires supplying both its slots at the start as in the scan. This covers every common $H$ with $`2|H|=o(u^2)`$, including the sets (28) if the given graph meets the hypothetical activity budget. All added raw readings depend only on the controls and $Z$, so their raw variation rank is at most $u$. Every prefix reaching order $`u^2`$ raw rank therefore includes the pairs. Each terminal position responds only on a $`1/K`$ fraction, and yet occurs in every half-dimensional coordinate subcube. The leaf partition is by patterns, so coordinate restrictions alone do not localize it.

**Limit.** This forces many independent splits without needing many strict additions on a single trial. It does not show that these splits are needed to transmit mixed prices. In (48) the opposite responses cancel exactly in transmission after a suitable prediction. The first stability result preserves every old (47) test. There is no cheap example here hiding a full raw basis while defeating that test in every affordable design. Nor does the relay force a particular effective load in (41).

## Replay

[patterns_check.py](patterns_check.py) uses exact scalar variations for one payload coordinate, arbitrary signed prices for the restoration identity and all subcubes of the stated sizes on seven bits. It imports the row elimination in [rank_check.py](rank_check.py). It checks 200 price trials, 379 subcubes and all deletions of two of the eight patterns. Even granting leaf indicators at the start leaves at least two new dimensions on that coordinate. The general identity, structural ranks and quantifiers above are hand proofs.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-erasure
python3 -B "$d/patterns_check.py"
node graph/github_math.cjs "$d/patterns.md"
```
