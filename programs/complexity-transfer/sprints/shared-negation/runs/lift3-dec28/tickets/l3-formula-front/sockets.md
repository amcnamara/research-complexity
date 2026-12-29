# Keeping the logarithmic factor by choosing rows at sockets

[Whole-block proof](proof.md) at `69abc1771c4cc9967053ec15ec55f2b5eab2b547` · [PRODUCT recovery](../l3-product/pins.md) at `cb9cb2c48173da348bcd6f33c150d992ad24941a` · [Prior CERT charge](../l3-cert/result.md) at `7f86266ef9c2033d3c1fc310b20bb9fe88a81e16`

**Stronger candidate.** Use exactly the experiment, three premises, descriptions and physical $`P^8`$ cap of [the first proof](proof.md#one-installation-and-its-price). For a sufficiently small **fixed** family constant $`\delta\gt0`$, every such separator satisfies

```math
 \sum_{i=1}^j\lfloor\sqrt{L_i}\rfloor\le\delta P
 \quad\Longrightarrow\quad k\ge j+\ell-\log_2\ell-O(1).
 \qquad (5)
```

There is no upper bound on $j$ beyond $`0\le j\le k`$ here. At $`j=\lceil\log_2\ell\rceil`$, for example, each description may have $`(\delta P/j)^2`$ leaves. A growing saving at the same cap would force, at all sufficiently large orders realizing it and in **each** order of the NOTs, some setting among these early producers needing more than this many leaves. This is a conditional restriction on a hypothetical saving.

## The bound before taking limits

Start with the $`M=M_0`$ blocks and $`T,D,Q`$ of [the first proof](proof.md). There are $`S=MDT=\Theta(P)`$ sockets in all. For any integer budget $`0\le C\le S`$ put

```math
 H_C=\sum_{u=0}^C\binom Su 2^u,\qquad
 E_C=\left\lfloor\frac{\log_2 H_C}{3\ell}\right\rfloor .
 \qquad (6)
```

Given the actual separator, order and $C$, there exists **one** choice of a coherent address row in each block with the following property. Use a switch per socket. At zero permit only its tuple from this row. At one permit all its tuples. Every switch word gives an all-positive completion. Each physical port reads a constant or one positive switch wire, including after composition with the direct map.

Take **any** face pinning at most $C$ switches, even one selected with full knowledge of the rows. Write $`r_i`$ for the number of distinct pinned sockets in block $i$, counting all tests together. Suppose on this face the first $j$ actual NOT inputs take at most $w$ different values. Then

```math
 \begin{aligned}
 w\,2^{k-j}
 &\ge 1+\#\{i:r_i\lt Q\}-E_C\\[0pt]
 &\ge 1+M-\lfloor C/Q\rfloor-E_C .
 \end{aligned}
 \qquad (7)
```

In fact the premise about $w$ need hold only on the chain below. Both the socket loss and the exceptional steps are included. The count of prefixes and of gates uses no independence assumption about the producers.

## Why an unpinned component still forces a drop

Sample each logical edge label independently and uniformly from $q$ cells. Fix one face **before** exposure. In every block with $`r_i\lt Q`$ use the large component $U$ of the graph with those pinned sockets removed. These choices depend only on pin locations. By [the component estimate](../l3-product/pins.md#keep-a-large-middle-boundary), $U$ has more than two thirds of the sockets and inclusive middle boundary at least $`\lambda T-2r_i\gt B`$. Thus on $U$ the coherent rows against the $q$-entry table columns with a singleton at any one of its sockets require more than $`P^{14}`$ monotone gates. This is the auxiliary exclusion from [the same three inputs](proof.md#one-installation-and-its-price). No new assumption about a damaged physical graph is used.

For this face expose all labels **except** those on internal edges of these chosen components. In particular every pinned socket's sampled tuple is determined. Start all free switches high. In a fixed order process the retained blocks, setting all their free switches low in one step per block. Never process the discarded blocks. Reveal the internal labels of a component at its step. Just before each such reveal the labels seen so far determine the earlier steps, their transcripts and the current input. The new internal labels are still independent and uniform. Here is the comparison in detail.

1. Hold all other blocks at their current switch words. Within the active block, outside $U$, use the **after-step** permissions. Every one includes the sampled exterior tuple. A socket pinned high can permit many more tuples.
2. In $U$ install a new permission vector on the internal graph. Copy an internal permission to the tuple having the sampled labels at every crossing and use zero on tuples with other crossing labels. This is a fixed wire map before any internal label is revealed. A coherent internal row maps to exactly the after-step positive for those internal labels. The all-ones internal word maps **below or equal to** the before-step input. Equality need not hold, either at crossings or outside $U$.
3. Every internal column maps to infeasibility. Indeed a feasible original solution would have odd coefficient total at every socket by connectivity and the old unit equation. Summing over crossing coordinates inside $U$ gives supported coefficients with matching internal cell sums and odd total there. This contradicts the internal column parity test even if the old unit socket is outside $U$ and the exterior has alternate witnesses. By the direct installation, one infeasible block suffices for the full negative closure.
4. Use the [guard at maximum column transcript](proof.md#a-row-rarely-misses-a-drop) in this fixed exterior. Every column is below the internal top coordinatewise, so its transcript is at most the before-step value. Every internal row failing to give a strict drop is accepted by the guard. That guard rejects all columns and has at most $`(s-k)+k\le P^8`$ gates. The translation and OR calculation on the internal graph therefore bounds the conditional failure probability by $`P^{-4}`$. It is enough to resample the internal edge labels. No row outside this component changes, even at a pinned neighbor.

The comparison map only certifies a step. The counted positive words themselves belong to the original single switch cube. This avoids assuming that a cube on two positive choices can serve as a hard task.

## Paying for adaptation

Set $`d=E_C+1`$. For one face and any $d$ specified retained steps, simultaneous failure has probability at most $`P^{-4d}`$ by the conditional bound. There are at most $`H_C M^d\le H_C P^d\lt P^{4d}`$ choices. A single sample therefore has at most $`E_C`$ failures per face, simultaneously. A chain with fewer than $d$ steps also meets the claim. The integer transcript is nonincreasing throughout, so each strict drop gives another word. At most $`w\,2^{k-j}`$ words are available, proving (7).

Apply the [formula lemma (4)](proof.md#force-a-positive-prefix) on this successful cube with $`C=\sum_i\lfloor\sqrt{L_i}\rfloor`$. At every stage substitute the earlier pins and the complements of the reached NOT-input bits. The variables still available are precisely free switches, possibly repeated in the formula. The cheaper forcing assignment adds at most the stated number of new socket pins. All row choices are compatible, including when the same edge or producer is used repeatedly. Use $w=1$ in (7). More generally, **any** method finding such a low-cost face in every row cube works. The formula hypothesis is one sufficient method.

To see the scale, use $`Q\gt\lambda T/4`$, $`M\ge\rho n/T`$ and $`S\le Dn`$. For $`1\le C\le S`$, put $`z=C/(2S)`$. Then

```math
 H_C\le z^{-C}(1+2z)^S\le (2eS/C)^C.
 \qquad (8)
```

For $C=0$ both losses vanish. For $`C=o(P)`$ both are $`o(P/\ell)`$. More quantitatively write $`M\ge aP/\ell`$, $`Q\ge b\ell`$ and $`S\le AP`$ eventually with positive fixed constants (the earlier $A$ suffices). Choose $`\delta\gt0`$ small enough that $`\delta P\le S`$ and

```math
 \delta/b + \delta\log_2(2eA/\delta)/3 \le a/2 .
```

Since $`x\log_2(2eA/x)`$ is increasing through $`0\lt x\le A`$, (7) gives at least $`1+aP/(2\ell)`$ words whenever $`C\le\delta P`$. This proves (5). The square-root charge is exact for a disjoint conjunction of $t$ disjunctions of $t$ independent bits. To force one needs a one in every group and to force zero needs all zeros in one group. Disjoint copies add for simultaneous fixing. This checks the certificate estimate only. Sharpness for separators under redesign is open.

## Verification boundary

[Formula.lean](Formula.lean) proves the budget product for a nonconstant AND/OR tree with repeated variables and the cheap assignment dichotomy including constants. [Sampler.lean](Sampler.lean) proves the finite resampling step by double counting, the product bound for specified failures, and the final simultaneous selection. In that file a permutation adds a fixed vector to the current internal labels modulo $q$. Range over all such vectors. Each preserves previous failures for this face and visits each candidate internal label vector once. The parameter for reciprocal failure probability there is $`P^4`$. Instantiate its event index by a face and $d$ attempted failures. The geometric recovery, guard interpretation, rarity calculation, face enumeration and asymptotics are hand proofs.

The [socket replay](sockets.py) uses the triangle inside the four-vertex complete graph with binary labels. It enumerates every internal permission word, every crossing choice and both row and top at the outside socket. It finds 40,848 feasible and 24,688 infeasible images, including 128 row cases, checks all 32 distinct internal columns, and sees strict containment for all 16 top images. It separately checks 3,905 exposure fibers from 5,184 samples and 1,005 integer budgets. This small graph tests the implication at a crossing and label disclosure. It supplies no hardness premise.
