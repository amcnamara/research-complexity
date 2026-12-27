# Limiting the transcript of a shared circuit on separate edges

**Supervisor result for [extraction](../../../../../OBLIGATIONS.md).** Suppose a circuit at the intermediate NOT budget already exists. Then the choices of small covers that defeat the packing argument can be enforced together in one circuit at that same NOT budget, at an additive cost including the covers. This answers the question about consistency for the **separate packing tests** in [the packing bound (13)](../tickets/sn-meet-laws/packing.md). It leaves open the existence of the initial circuit, the cost at the original gate cap and what happens on the union of overlapping marks.

## Statement

Use [the raw ballot](../tickets/sn-raw-ballot/extraction.md). Take an increasing bit $f=H(x,\neg G(x))$ on $n$ bits with $f(0)=0$, positive $H,G$, lower and upper branches $A,B$ and source cost $s$. Each physical binary AND, OR or unary NOT costs one. Inputs, constants, depth, fan-out and wires are free. Write $t\ge1$ for the number of edges in the bipartite pattern, $r$ for its induced matching number and $q=\lceil\log_2(r+1)\rceil$. Put an independent word at each vertex. Let $p_e,j_e$ be the meet and join of the two endpoint words. The target is

```math
U=\bigvee_e A(j_e),\qquad T=U\lor\bigvee_e f(p_e).
```

Assume an arbitrary circuit for $T$ of size $P$ with at most $q$ NOTs. On each edge independently prescribe any positive cover $C_e\ge f$ on one word. Write $c$ for the joint positive cost of applying the covers to their edge meets, excluding computation of the meets. In particular the sum of the individual costs suffices. There is an exact circuit of size

```math
P+c+O\big(t(n+s+\log^2(2t))\big) \qquad (1)
```

with $q$ NOTs whose transcript $R$ is the binary word of inputs to those gates in topological order, most significant first. Retain the stated gates even if some are unused. Take any induced matching. Put the same rejecting word at the two ends of each of its edges and zero elsewhere. Then

```math
R\le\sum_{e\ \text{in the matching}} C_e(p_e). \qquad (2)
```

When another edge apart from this matching receives a rejecting word that fails its cover, the transcript is unchanged. Both assertions hold simultaneously for all such histories. The prescribed covers are fixed before choosing the history.

## Two ways to compute the answer

Compute $F_e=C_e(p_e)B(p_e)[p_e\ne0]$ and the counts

```math
V=\sum_e F_e,\qquad D=\sum_e F_e G(p_e).
```

The nonzero test is an OR of the input bits. If a meet accepts, $F_e=1$. When a flagged meet has low guard, it accepts. Therefore $`T=U\lor[V\gt D]`$. Both counts have positive threshold lists. For example, pad with zeros to a power of two and use a bitonic sorting network, with OR and AND per comparator. Recursively sort the two halves in opposite orders. In the resulting circular interval of ones, comparing diametrically opposite positions puts all ones into the upper half when there are at most half as many ones as positions. Otherwise it fills that half with ones. Each half again has a circular interval of ones. Recursive merging thus takes logarithmically many parallel stages, giving the term in (1) for sorting both lists.

For the other computation mask each vertex word by the OR of the flags at its incident edges. Feed the masked words to the given circuit and OR its result with the original $U$. Masking only decreases the ballot. Every originally accepting meet keeps both endpoints, so this also computes $T$. Let $W$ be its transcript, using initial zero digits to reach length $q$ if needed.

## One copy of each gate

We implement $R=\min(W,D)$ without paying for a separate copy of the initial circuit at every prefix. Feed its old NOT-output wires from the complements of successive digits of $R$. Thus the next old gate input $g$ is reliable while its prefix still agrees. The positive gates in this circuit are used only once.

Keep indicators $I,J$ that the old prefix or the count prefix, respectively, is already strictly larger than the shared prefix. Initially $I=0$ and $J=[D\ge 2^q]$. At a prefix of integer value $u$ with $k+1$ positions still to fill, set $h=[D\ge(2u+1)2^k]$. Use one new NOT to obtain $\neg v$ in the update

```math
v=(I\lor g)\land(J\lor h),\qquad
I'=I\lor(g\land\neg v),\qquad J'=J\lor(h\land\neg v).
```

If an indicator is already one, that side contributes one to the minimum and stays marked regardless of the unreliable signal. Otherwise the side supplies its true next digit and is marked exactly when it exceeds the chosen digit. This proves the invariant inductively, including overflow. At least one side is unmarked. Threshold selection needs no additional NOTs. Start a prefix tree at constant one, enable the two children of each node with the node flag AND the respective sign of $v$, and OR the node-gated tests for $h$ at each depth. This costs $O(2^q)=O(t)$ gates over the whole tree.

At the leaves use the same selection for $[V\ge R+1]$. Let $Z$ be the output of the masked computation using the shared wires, including its final OR with $U$. Return

```math
(I\lor Z)\land(J\lor U\lor[V\ge R+1]).
```

Every unmarked side supplies the true answer. This proves (1). In particular the construction avoids multiplying $P$ by the number of possible threshold values. Compare [the per-threshold construction and its attribution to Fathi](../tickets/sn-four-corners/patterns.md#exact-answer-at-a-fixed-gate-cap).

## What the tests can establish

On the specified matching no other meet is nonzero. Every join rejects, including joins with a zero endpoint. Thus $U=T=0$ and $R\le D\le\sum C_e(p_e)$ over that matching. When a fresh cover fails, all incident flags at its endpoints remain zero. No old masked word or count changes. At the actual previous value $i=R$ even the [odd cut](../tickets/sn-raw-ballot/extraction.md#positive-cuts-of-arbitrary-redesigns) $[2R+T\ge2i+1]$ fails. The result permits jumps on other inputs.

In particular, threshold $L-31$ on a marked packing requires that many successful covers. Removing failed positions preserves a packing. With the fixed covers in [the proof of (13)](../tickets/sn-meet-laws/packing.md), for some yes word the probability that **any** allowed packing tested in isolation reaches that threshold is at most $\Lambda$. Hence the same upper estimate $B_{\rm sep}\Lambda\le N(N+1)$ applies, where $B_{\rm sep}$ is the public separator price and $N$ its input length. The statement concerns a larger circuit at (1), conditional on the starting one. For all marks at once, additional meets can survive. An argument that uses those overlaps or the original tight price could still distinguish the two cases.

[Finite replay](transcript_min.py) checks 44,184 prefix cases including overflow and erroneous replies after a prefix loses, 61,440 assignments on two-by-two patterns and 352 inactive insertions. The general shared-gate construction and the transfer are hand arguments. This is a candidate with no independent verdict or priority claim.
