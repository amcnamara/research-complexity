# Decisions that depend on the preceding NOT inputs

We can also weaken the [adjacent-rank hypotheses](adaptive.md#statement) to conditional tests when the number of different increments near the leaves is controlled. The key is to spend **more padding on the few early branches**, and to match the data to dummy sites only at late branches.

## A conditional guarantee

Keep the fixed model and notation of [the comparison](scores.md) and [the dispersed routing](adaptive.md). In particular $`P=16v`$, $`p`$ is the actual NOT-input word in topological order, and $`Q=2^k=o(P)`$. A node is a proper prefix of $p$, with zero and one exits. Exempt at most $B$ nodes entirely. As before fix the designated hidden labels and a menu of $A$ sums of real local scores, nondecreasing when adding the designated tuple to a singleton. At each other node require the following certificates, **only on promised words reaching this node with the same visible labels**.

* Every word taking the one exit has a list of at most $J$ menu scores such that reaching at least their values forces this exit.
* Every word taking the zero exit has such a list with at most their values forcing this exit.

Here $J$ is fixed and positive. Choose the lists as functions of the word, with no look ahead to the random order used in the proof. For example, the next bit at each prefix can be any monotone Boolean-valued function of its own $J$ scores, chosen separately for each visible assignment. No decoder is free. The condition also permits word-dependent lists within a node.

For each score $j$ let $`b_j`$ be the number of distinct real increments obtained by adding a designated port to any other singleton, across all vertices. Let

```math
 s_*=\lceil\log n+5\log\log(2n)\rceil,\qquad
 n=\lfloor P^\epsilon\rfloor.
```

Number exits from the bottom, with $`i=0`$ at the last NOT, up to $`i=k-1`$. For each root-to-leaf path choose one possible certificate list for each ordinary exit on that path. Choices at different exits can come from **different inputs**, but must have the specified prefixes and exit signs. Ignore exempt and unreachable exits. Suppose for every such choice on every realized path,

```math
 \prod_{\substack{\text{ordinary exits on path}\\[0pt] i\lt s_*}}
 \ \prod_{j\ \text{in chosen list}}\min(n,b_j)
 \ \le\ n^{a+o(1)} . \qquad (10)
```

This needs only hold for the fixed certification rule. Take fixed $`a\ge1`$, $`\beta,\delta\ge0`$ and $`\epsilon\gt0`$ with

```math
 r=B+1=O(P^\beta),\qquad \log(2A)=O(P^\delta\log P),\qquad
 \beta+\delta+(1+a)\epsilon\lt 1/2 . \qquad (11)
```

Then for sufficiently large orders and sufficiently small fixed $`c\gt0`$, the conclusion of [the adaptive theorem](adaptive.md#statement) holds at $`d=\min(n+1,\lfloor cv/Q\rfloor)`$. One map of constants and wires per matrix and window suffices, with one cut. Without exceptions all words throughout the window even have the same transcript. This result uses **no minor hypothesis**.

For example, allow a completely different subset of the input ports and threshold at each node. Then $`b_j\le2`$, $`J=1`$, so $`a=1`$ works. With no exceptions a polynomial menu permits **every** $`\epsilon\lt1/4`$. More generally increments in a bounded set of $b\ge2$ values per score suffice with $`a=J\log b`$. A fixed number $T$ of additional arbitrary-real score entries along any path costs at most $T$ more in $a$. No increment alphabet restriction at all is needed above the last $`s_*`$ levels.

## Simultaneous choices for every path

We give the changes to [the adaptive proof](adaptive.md). All choices defining the permission sites will again be made before any reference word is inspected. The graph parameters and $`\gamma,\lambda`$ there can be taken with

```math
 \beta+\delta+(1+a)\epsilon\lt\gamma\lt\lambda\lt1-\gamma .
```

The $`M=\Theta(v^\gamma)`$ channels still suffice for the $`O(M\log M+rn^2)`$ routed size. Handle $`k=0`$ by just routing the original matrix. Suppose now $`k\ge1`$.

At height $i$ use the top $`\lceil\theta_i v\rceil`$ vertices of each score by singleton maximum, where
$`\theta_i=\theta/(i+1)^2`$.
Write $`W_{ij}`$ for the last value in that set. Use $`\theta\gt0`$ sufficiently small depending on the fixed parameters. There are at most $`Ak`$ such requirements.

1. In the [random pad construction](adaptive.md#a-linear-supply-of-padding) require for each $(i,j)$ at least $`c_1 v/(i+1)^2`$ pads with increment at least $`W_{ij}`$. The same distance-three sampling and exponential tail apply since the smallest expected number is $`\Omega(v/\log^2 P)`$. Retain linearly many pads. In particular the requirement at height zero provides this count.
2. In [sampling the dispersed sites](adaptive.md#place-dispersed-sites-with-no-minor-premise) require at most $`M/(8J(i+1)^2)`$ top sites for each $(i,j)$. The hit probability per draw is at most $`3\theta_i/c_2`$. Indeed summing over prescribed hit times as before and using $`\binom{5M}b\le(5eM/b)^b`$ gives failure at most $`\exp(-\Omega(M/(i+1)^2))`$ for sufficiently small $`\theta`$. This still beats $`Ak`$. On any path the union of all these top exceptions in the chosen lists loses at most $`(M/8)\sum_{i\ge0}(i+1)^{-2}\lt M/2`$. At every remaining site each relevant increment lies in $`[0,W_{ij}]`$ at its height.
3. For heights $`i\lt s_*`$, split that interval into $n$ equal bins, or use exact values if fewer. For zero width take one bin. Other heights need no partition. The path and list choice leave a joint cell of size at least $`M/(2n^{a+o(1)})`$ by (10). Randomly assign sites to the same $`2rn`$ parts as in [the programming lemma](adaptive.md#one-programming-works-for-every-list). Each cell misses a specified part with probability at most $`\exp(-M/(8rn^{1+a+o(1)}))`$. There are at most $`Q(1+A)^{Jk}`$ choices of path and lists. The union bound including all parts tends to zero by (11). Program all switches just once.

At a trial, for a **single reference path**, remove $`\ell`$ enabled dummy permissions from its joint cell in the current copy, where the window starts at $`\ell`$. Put each data wire on one site of the cell for that variable, keeping the others off. For any score in a selected list at height $i$, the absolute change relative to this reference is at most $`u_i W_{ij}`$, where

```math
 u_i=\begin{cases}
 d & i\lt s_* ,\\[0pt]
 n & i\ge s_* .
 \end{cases}
```

At the bottom this is the same matched-site estimate as in [the adaptive proof](adaptive.md#protect-one-rank-from-both-directions). Above, the two sums being subtracted are both in $`[0,nW_{ij}]`$. We still have the full closures and the equal-weight product witnesses.

## Trim exits instead of whole ranks

Take padding blocks as before but now of length

```math
 m=\left\lceil C (n+\log(2Av))\log^6(2P)\right\rceil .
```

Here $C$ is a sufficiently large fixed constant. We have $`m=o(v/\log^2 P)`$ by (11). Require each block to contain at least $`\rho m/(i+1)^2`$ good pads for each $(i,j)$. This follows by the same sampling argument as in [the block proof](adaptive.md#protect-one-rank-from-both-directions). A fresh block has conditional hit probability at least a constant times $`1/(i+1)^2`$ at each draw by the preceding smallness of $m$. The failure probability per requirement is at most $`\exp(-\Omega(m/\log^2 P))`$. Discard the remainder, keeping length at least $`c_3v`$ for a fixed $`c_3\gt0`$.

In each block reference words have saved copies fixed, current and later data off, dummy sites of past and current copies on, and **future dummy groups off**. Earlier padding blocks are on and later ones off. As the current block is turned on in a uniform random order, reference transcripts are nondecreasing. Each exit is followed during a contiguous interval of indices, possibly empty. For a one exit choose the certificate from the **first** reference taking it and trim from this end until at least $`u_i`$ good pads for each listed score have been added. For a zero exit choose its **last** certificate and trim from that end using removal of pads. Do nothing at exempt nodes.

Here are the details justifying the block price. Call the order good if each outer third has at least $`\rho'm/(i+1)^4`$ good pads for every $(i,j)$, taking integer outer thirds as before. This has probability at least one half. Indeed expose $`\lfloor\rho m/(4(i+1)^2)\rfloor`$ draws from the indicated end, with success probability at least $`\rho/(2(i+1)^2)`$ conditionally, and apply the exponential moment bound. Choose $`\rho'`$ sufficiently small. The failure probability per requirement is at most $`\exp(-\Omega(m/\log^4 P))`$. This many good pads in an outer third also exceeds $`u_i`$ for large orders.

Only count trimmed middle indices on good orders. For a one exit its first visit is a stopping time in the forward exposure. If this visit is too late for a middle loss, or too few good pads remain for a listed score to allow a good order, the indicated loss is zero. Otherwise use the uniform **unconditioned** remaining permutation. The expected time for a listed score to get $`u_i`$ hits is at most $`2u_i(i+1)^4/\rho'`$ by the gap argument. For a zero exit use the reverse exposure at its last visit. Thus each exit costs at most $`C_0 u_i(i+1)^4`$ discarded middle indices in expectation including the indicator of goodness, with $`C_0`$ depending only on the fixed parameters.

At a surviving middle index take its reference path and the selected lists for its ordinary exits. For each such exit the score error is covered by the good pads between the certifying endpoint and the selected index. Consequently any projected word reaching the corresponding node must take that exit. This uses **only** the conditional certificate at the node. Any first difference from the reference therefore occurs at an exempt node.

For a block with endpoint reference transcripts $p_0,p_1$ let $`E_i`$ count all exits at height $i$ whose sets of leaf integers intersect $`[p_0,p_1]`$. The endpoints are fixed before ordering the block. If no order leaves a surviving index, expected losses on good orders are at least $`m/8`$. We may skip the block, enabling all its pads, at price

```math
 m\le 8 C_0\sum_{i=0}^{k-1} E_i u_i(i+1)^4. \qquad (12)
```

Using the intersecting intervals avoids assuming that the set of actually visited exits was fixed in advance.

## Adding the prices, including exempt branches

When an index survives, try the comparison using the **reference transcript itself**. If a no is higher, save it in the current copy. Its first discrepancy is an exempt exit split, crossed upward. Otherwise, if a yes is lower, its first discrepancy is again at an exempt split with the reference on the high side. In that case save zero in the copy, which is false for a nonconstant predicate. In either case restore the current dummy group permanently, complete this block and pass to a fresh copy, activating its dummy group only for the new reference. All future trials contain both the current reference word at the trial and the saved data with that padding. In particular future references and projected words are on the high side of that split forever. Each exempt node can pay once, so $r$ copies suffice. This also explains why a failure with a low yes need not be answered by saving a yes.

**Correction to `4feec2450`.** Future groups must stay off until their own copy starts. Otherwise a later removal can lower a previously saved transcript, as in [the all-on regression](trials.py). The current group alone suffices for the within-block matching. Restoring it and activating the next creates only additional ones, and any later dummy changes concern groups still zero at the earlier trial.

Across the skipped blocks the endpoint intervals are ordered, meeting at most at endpoints, since the underlying references only increase even after a change of copy. At height $i$ there are $`Q/2^i`$ consecutive exit intervals partitioning the leaves. Over $N$ skipped blocks the sum of $`E_i`$ is at most $`Q/2^i+N`$, by charging the first interval of each block separately and all further intervals to distinct boundaries crossed. Hence (12) gives

```math
 Nm\le 8 C_0\left(
 Q\sum_{i=0}^{k-1}2^{-i}u_i(i+1)^4+
 N\sum_{i=0}^{k-1}u_i(i+1)^4\right).
```

The first sum is $`O(d)`$ because $`\sum_{i\ge s_*}2^{-i}(i+1)^4=O(2^{-s_*}(s_*+1)^4)`$ and $`n\,2^{-s_*}(s_*+1)^4=O(1)`$. The second is $`O(n\log^5(2P))`$ since $`d\le n+1`$. Absorb its entire term into half the left side by the block length. Thus skipped blocks consume $`O(Qd)`$ pads and exempt failures at most $`Bm=o(v)`$ by (11). Choosing $c$ small compared to $`c_3`$ leaves a successful block. With no exemptions there can be no first discrepancy at a surviving trial. Apply the [single comparison](scores.md) on the original host circuit, replacing each physical NOT by at most one binary gate and leaving the other gates shared.

## Limit of this proof

The [fixed-menu proof](scores.md) allows a monotone decoder of arbitrarily precise scores at each prefix with unrestricted real increments, but keeps the menu constant. The [adjacent-rank result](adaptive.md) permits new real scores for every rank, provided each needed certificate applies globally at fixed visible labels. This argument handles changing scores on **conditional** prefixes, including different individual port subsets at every one, at the cost of (10) and (11). The [earlier exceptional-prefix result](../../reports/2026-12-27-180342-prefixes.md) also handles observations which are not sums of local scores. There is no general containment.

A separate arbitrary weighted threshold at every conditional prefix could give $n$ bins in every one of order $`\log n`$ bottom levels. Even using the displayed error allowance, the resulting product bound would be superpolynomial. It is the common supply of sites across one realized path that the present counting argument would no longer guarantee. Neither this limitation nor the [pair obstruction](pairs.md) proves failure for unrestricted placement.
