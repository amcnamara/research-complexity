# A long positive chain tests even scattered transcript bits

CERT · circuit · candidate obstruction

Use the [fixed comparison](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Set $`P=16v`$, $`\ell=\log_2P`$, $`J=\lceil\log_2\ell\rceil`$. Freeze the ordered split host, labels, request order, matching and first-core singleton charge. Accept every superset of a coherent binary address row and reject every subset of a word from common two-entry tables with the prescribed local parity. Gap answers are free. Count actual binary AND, OR and unary NOT gates once including input complements with inputs, constants, wires, fan-out and depth free. The gate cap for the comparison is $`P^8`$. All costs below specify when this cap is met.

## What fails

For an implementation with a growing saving, the proposed proof seeks one good socket cube and one face after at most $`\delta P`$ pins with few different first $J$ actual NOT-input strings. Here $`\delta\gt0`$ is sufficiently small and fixed. **There is a conditional obstruction even to a gain by an unbounded factor.** Re-encode a proposed separator by the [coarse shift](../l3-cert/shift.md) or the [clipped grid](../l3-spread/grid.md). In the full versions with enough range reserved for weight, the new circuit has **at least a fixed positive fraction of all its full NOT-input words on every such face**. For the shift this holds on every row choice. For the clipped grid use any rows meeting the simultaneous chain guarantee below. Consequently every choice of $d$ positions sees $`\Omega(2^d)`$ patterns, even after seeing the face. In particular $d=J$ gives $`\Omega(\ell)`$ instead of a bounded number. A function recovering $d$ deleted bits from the others on the face requires $d=O(1)$, regardless of the complexity of the recovery.

This is conditional on the source circuit and the indicated size allowance. One additional NOT preserves $`2^k=o(P)`$ along the same orders. The transformation itself supplies no such source circuit. All references to sibling tickets here are as of `6b215e7386dd6cc2b8730e9df485eb579194f08b`.

## Two chain lengths

Recall [the installation](../l3-formula-front/proof.md#one-installation-and-its-price) and [socket calculation (6)–(8)](../l3-formula-front/sockets.md) at `893d29e39f70d80513b86acdc3233872f70acc88`. They use induced packing, fixed-alphabet Index lifting and the connected rational Tseitin degree exclusion. Use $M$ disjoint blocks of $DT$ sockets each, $`T=\Theta(\ell)`$, total $`S=MDT=\Theta(P)`$. In one block choose a coherent assignment of $q$-ary cells to its internal edges. The low state of each socket permits just its corresponding tuple. The high state permits every tuple. These switches read through a **single** substitution by constants and positive wires. Every point of this cube is positive.

Each high-to-low switch turns off at least one distinct port. Indeed each of the socket's at least two internal cycle incidences has $`q=2^{32784}`$ possible labels, the logical tuple permissions are separate, and each has its own controlled physical tuple port. No port rises. Thus on a face with at most $`\delta P`$ pins a descending chain flipping all free switches one by one has $`\Omega(P)`$ edges and strictly decreases the host weight at every edge. Call this the fine chain. It works even for atypical rows. Along it every topologically ordered transcript is weakly decreasing as an integer. At the first differing bit all earlier NOT outputs are fixed and the current producer is monotone.

For a particular correct implementation, call rows **good** if on every allowed face the canonical block chain of the socket calculation has at least $`m\ge aP/\ell`$ strict transcript decreases, for a fixed family constant $a\gt0$. The chain starts at free switches high and processes blocks with fewer than $Q$ pinned sockets in a fixed order, lowering all free switches of each at once. Here $Q$ is the recovery threshold of that calculation. Such rows exist under its three premises at the cap. The proof only needs these strict steps. It would be insufficient to assume a large number of words somewhere on the face with no chain witness.

Refine each block step into individual switch flips. This is part of a fine chain, and each strict step supplies at least $`DT-Q+1\ge b\ell`$ such flips, with a fixed $b\gt0$. Indeed $`Q\le\lceil\lambda T/3\rceil`$ in that construction. Keeping any constant fraction of the strict block steps supplies $`\Omega(P)`$ fine edges. Throughout, the charge is the number of distinct sockets actually fixed, with separate recovery of each lightly touched block. We never identify the two-point row choice with a hard block.

## Count visits rather than the endpoints of a range

Let an ideal record have $h$ digits and $`R=2^h=O(P)`$ possible words. Suppose each ideal word under consideration occurs at most $`B\le cP/R`$ times on a fine chain. For any $d$ prescribed digit positions and any pattern, there are only $`R/2^d`$ compatible words. Therefore

```math
 \#\{\text{visits to that pattern}\}\le BR/2^d\le cP/2^d .
 \qquad (1)
```

On $`\Omega(P)`$ usable points this forces $`\Omega(2^d)`$ different patterns. For $d=h$ there are $`\Omega(R)`$ full words. The same calculation bounds any nonnegative score on these positions, summed over the usable points, by $cP$ times its mean on uniform patterns. It also works in a coarser form on the original block chain, since successive processed blocks lose at least $`b\ell`$ ports. This argument permits arbitrarily large jumps in the old transcript. A lower bound on the difference between two transcript values alone would not prove (1).

### The coarse shift

Start with size $s$, $k$ NOTs, a chosen topological order, and $`1\le t\le k`$. Put $`N=2^t`$. In [CERT (9)](../l3-cert/shift.md#the-ordered-segments-and-the-price) take $N$ singleton segments or any permitted $F$ segments, $`R=2^h\ge F`$ and $`H=R-F+1\ge\eta R`$ for fixed $`\eta\gt0`$. The actual leading $h$ bits encode

```math
 I(p(x))+\left\lfloor |x|/w\right\rfloor,
 \qquad w=\lfloor P/H\rfloor+1,
 \qquad (2)
```

where $p$ is the old $t$-bit prefix and $I$ its segment index. Both summands decrease weakly down the chain. Equal codes force the same weight bin, containing at most $w$ fine points. Thus $B=w$ works, on every choice of rows and face. Even a remaining unrelated suffix cannot change that claim on the $h$ designated positions. If all $k$ are transformed, (1) holds for any positions in the resulting entire word. In that case, on each face even unrestricted recoding of the attained words into shorter lossless strings of one fixed length saves at most a constant number of bits.

Let $`u_t`$ count binary gates lying on paths between two of the first $t$ NOTs. The sufficient cap test, including the shared table, repeated passes and unchanged suffix, is

```math
 s-t+h+h u_t+2P^2+(h+1)(6Rh+4(N-1)+4t)\le P^8 .
 \qquad (3)
```

Taking $h=t+1$ always supplies the needed range. Taking $h=t$ requires a fixed fraction of room in the ordered segments. The number of NOTs becomes $`k-t+h`$. Already $`t=J-1`$, $h=J$ serves for this prefix in the indicated order. For $t=k$ the full version also addresses arbitrary permutations of the record.

### The clipped grid

Use [SPREAD (8)–(10)](../l3-spread/grid.md) with $`N=2^k`$, $`\eta N\le H\le N`$, level count $D'$ through the highest negative and $`h=\lceil\log_2D'\rceil`$. Thus $`R\le2N`$. The integer level advances on comparable positive cells by at least the advance of $`\lfloor H |x|/P\rfloor`$. Below the final clipped code each code therefore occurs at most $`\lceil P/H\rceil=O(P/R)`$ times on a fine chain. The top code can have a long plateau. A common error would be to count it as one fine point.

For any good rows of the grid circuit discard each strict block interval touching that top code. At most one strict interval is lost because the code only decreases. Refine the remaining strict intervals. Their disjoint upper endpoints of individual flips give $`\Omega(P)`$ usable points at nonclipped codes. Apply (1) including at $d=h$. This also proves the assertion under the weaker condition that there are enough strict block intervals, without requiring a particular sampling procedure. For arbitrary rows the calculation proves (1) **below the clip** only.

Writing $u=s-k$, $`u_k`$ as in (3), SPREAD's sufficient cap test is

```math
 u+h u_k+P(P+1)+(h+1)(2N+4k)+16NR+h\le P^8 .
 \qquad (4)
```

The grid uses $`h\le k+1`$ NOTs. Its specified active flags and lower last-pass targets on unused leaves also defeat simultaneous fixing of any nonempty subset of its NOT outputs to constants. A permutation of the record alone changes neither (1) nor the number of distinct words.

## Pruning and arbitrary new output gates

Here is a stronger modification test for **the full grid**. It also applies to any exact binary selector for a monotone integer code satisfying the same visit bound, with an optional top clip. Keep the split rule of [SPREAD's pruning test](../l3-spread/pruning.md#what-is-optimized). From a root flag equal to one, each round computes whether the ideal code reaches the **least** right-child threshold among active parents. No flags give zero. The grid implements this even when flags duplicate, by its [minimum-target pass](../l3-spread/grid.md#monotone-queries-from-one-pass). Every right child requires its parent and the common result. At retained rounds one NOT supplies the opposite for every left child. At omitted rounds use any positive replacement on available wires for each left supply, still gated by its parent. Allow $A$ other NOTs anywhere, arbitrary sharing and an arbitrary new decision. Use any schedule respecting these rounds. Require correctness at the same physical cap and use **good rows for this modified circuit**. Neither an unchanged suffix after a fault nor a charge for each reuse is assumed.

Suppose the first $l$ **retained** rounds are considered, possibly after arbitrarily many omissions. A fault is the first wrong left supply on the unique live path, before or at the round of the $l$th retention. A missing required left kills every flag, so every subsequent retained input is zero. A spurious left beside the true right keeps a lower sibling. Its successive rightmost descendants certify that every later common split is one, whatever else is supplied. This is the first-fault observation in the pruning test, now used on a refined switch chain.

Every faulty point therefore has a full actual word with a constant retained suffix starting at or before retained bit $l$. There are at most $`2^{l+A}`$ such words. Indeed for the upper bound keep the first $`l-1`$ retained bits, the common remaining bit, and all $A$ extras. On clipped points all retained inputs are one irrespective of faults, accounting for at most another $`2^A`$ words. Without clipping omit this last charge.

Along the refined chain one actual word meets at most **two** strict block intervals. For three such intervals the entire middle strict step would have equal endpoints by monotonicity. Consequently at least

```math
 m-2(2^{l+A}+2^A)
 \qquad (5)
```

strict block intervals are wholly clean, including their interiors. This step uses the full actual word **after** pruning. Counting ideal endpoints alone would miss faults inside the steps.

If $`2^{l+A}=o(P/\ell)`$, these clean intervals still give $`\Omega(P)`$ fine points. On them the first $l$ retained bits equal the corresponding ideal bits, wherever located. Apply (1) to any $d$ of these retained positions. In particular for fixed $A$ take the actual first $J$ NOTs in the schedule. At least $`J-A`$ are retained and (5) applies with $`l\le J`$. The prefix has $`\Omega_A(2^J)`$ patterns on **every** good face. There are enough total bits by block descent. Even a growing number of other NOTs is covered quantitatively by (5) and the number of retained positions observed.

The modification test keeps the specified minimum-target comparison on reachable flags. Removing or changing that comparison, replacing the entire implementation before looking for a face, or asking for agreement on arbitrary late surviving digits after faults are different problems. In particular this does not claim that all correct redesigns have to spread.

### A bound back on the block steps

Suppose $A$ is fixed and $`l\le J`$, with $l$ positive. Write $r$ for the ideal round of the $l$th retention. Along the clean parts, the retained inputs through round $r$ and the extra NOT inputs determine the ideal prefix through $r$. Indeed, take two comparable clean points with those bits equal. At the first unequal ideal bit a retained level would disagree. At an omitted level the same parent is active and the left substitute would be one on the lower point and zero on the higher one. This violates monotonicity with the earlier actual NOT outputs held equal. The reasoning uses the [loss-of-path argument](../l3-spread/pruning.md#two-facts-about-changing-the-supplies) only on comparable faithful points.

So at most $`2^{l+A}`$ ideal prefixes cover $`\Omega(P)`$ clean fine points. By (1) one prefix covers $`O(P/2^r)`$. Hence $`r-l\le A+O(1)`$. In particular, a fixed number of extra controls cannot hide a growing number of omissions before retained bit number $J$ if it exists.

Take one upper endpoint per strict block step, with the actual first $J$ bits observed. Use $l$ equal to the number of retained bits among them. Endpoints from unclean steps number $`O_A(2^J)`$ in total by (5). Any one actual prefix on clean endpoints uses at most $`2^A`$ ideal prefixes through round $r$. Within one such ideal prefix below the clip, the host weight changes by at most $`O(P/2^r)`$, by the weight bins of (2) or the positive grid charge for a code interval of length $`R/2^r`$. Consecutive endpoints differ by at least $`b\ell`$ in weight. Thus any of the $J$-bit prefixes accounts for at most

```math
 O_A\big(2^J+1+P/(2^J\ell)\big)=O_A\big(P/(2^J\ell)\big)
 \qquad (6)
```

of these strict steps. This controls every nonnegative score on those actual early bits by summing over patterns. It concerns the explicit strict-step selection, with no guarantee for arbitrary other choices or a subsequence picked for its good score.

## What this says about interleaved selection

The [interleaving calculation](https://github.com/amcnamara/research-complexity/blob/60cd8ddfa1018a5a47c825b8236b427170b2b9e7/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-001629-interleaving.md) recovers selected bits as a function of the remaining bits under a certificate price that counts physical data contacts and chains of controls. For either unpruned full transformation, (1) with $d=h$ directly prevents this implication for every unbounded deletion size on the indicated faces. Indeed $`\Omega(2^h)`$ words cannot inject into $`2^{h-d}`$ when $d$ grows. This includes any choice of scattered positions and any method of predicting them exactly. If all the interleaving hypotheses hold, its sufficient price must exceed the allowed pins for such a deletion. For a pruned selector, (5) concerns variation of retained positions. Variation alone does not exclude determination by the remaining positions.

Under (3) or (4) the obstruction carries from a hypothetical growing saver to another at the same cap. Without the gate test a full transformation gives only $`O(P^8\ell)`$ size starting from $`s\le P^8`$. Thus at fixed degree eight the first missing implication is budget slack or a different transformation. No source with an unbounded saving is exhibited.

## Finite stress tests

Run [chains.py](chains.py) with Python 3. The tests check 409,600 small grid runs with omitted levels, including 280,000 faults, and 128,128 interval charges, including 2,972 tight nonzero cases. The 308,880 pattern tests allow old jumps, with 19,025 paths skipping at least one level. These finite checks exercise the flag behavior and counting. They assume no large-order hardness or physical realization of every abstract path.
