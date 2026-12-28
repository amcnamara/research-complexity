# What a cheap separator has to share

**GUARD · reuse · candidate hand proof.** Under the three Lift2 lower premises, one fixed product with $`m=\Theta(P/\ell)`$ blocks forces at least $`m(m+1)/2`$ distinct pairs of a block and a transcript split with a difficult monotone comparison. At one stage of the proof a single split works against many blocks at the **same exterior**. The count concerns separation problems. A shared physical gate can handle many of them.

Use the [guard model](guard.md) and binary logs $`\ell=\log_2 P`$. The graph, singleton charge, ordered split convention, exact closures and physical gate count stay fixed. Consider any separator of size $`s\le P^8`$ with $`k\le\lceil\ell\rceil`$ actual NOTs. This covers any proposed growing saving at eight. Write $`Q=2^k`$. All repository sources below are taken at `c060812c806717c8acbca153a2de1d39121b3dfc` unless otherwise marked.

## Products and budget

After seeing the circuit one may use **one** wire substitution on $m$ independent blocks. In fact the host application below permits choosing the product first. In every block choose finite nonempty positive and negative sets including the all-ones positive. Demand that all-positive choices map into the upper host closure and a negative in any one block with all others positive maps into the lower closure. Every choice is covered, including previously saved positives. Assume each single-block monotone binary separation cost exceeds a threshold $M$.

Here is the budget for the two deductions below. For a nontrivial interval of words with endpoints differing by $d$ the selector overhead in [equation (5)](guard.md#the-physical-guard-and-an-interval-price) is at most $`3d+8k`$. In the first deduction use the actual common test cost $T$ in each interval. In the second let $U$ be the maximum price allowed for a monotone separation on one ordered pair of complete labels. It suffices respectively that

```math
\begin{aligned}
s+T+3d+8k &\le M,\\[0pt]
s+\binom{d+1}{2}(U+1)-d+3d+8k &\le M .
\end{aligned} \qquad (8)
```

Use $s$ alone for a single label. In the first line at prefix length $j$ we can take $`d\le2^j-1`$. In the second, $`d\le Q-1`$. At $`U=P^8`$, even $`T\le(2^j-1)P^8`$ in the first line, both fit $`M=4P^{10}`$ eventually since $`Q\le2P`$. This increases the **block hardness requirement**, leaving the host circuit at its original cap. The application specifies the coefficient of the logarithmic scale needed for this. Hardness only above $`P^8`$ would not by itself justify this use of all the tests.

## When only a few early splits are expensive

Fix $`0\le j\le k`$. For the entire product, suppose all but $e$ proper prefixes of length below $j$ have tests (1) in [the guard](guard.md) at the common price in (8). For example, each nonexceptional test can cost at most $`P^8`$, yielding the joint upper bound by summation. The tests can depend on the chosen circuit and product. One fixed choice must serve throughout the descent. Then

```math
 m+1\le (e+1)2^{k-j}. \qquad (9)
```

Each proper prefix has a unique boundary between consecutive $j$-bit words, the first index of its high child. Break the ordered list there for every exception. Within any resulting interval $I$ every split with both children represented has a test. Make the replacement (3) on the first $j$ gates for this interval. As a mathematical label for each input take the index of the interval of its **actual** prefix, then the word of inputs to the $`k-j`$ remaining NOTs **in that interval's modified circuit**. This word can differ from the original suffix. The label is nondecreasing on comparable inputs. The actual prefix is nondecreasing by the first different input to a NOT after identical earlier outputs. Within one interval the modified suffix obeys the very same argument, since the replacement circuit is positive up to those NOTs.

A comparison at any one proposed label uses only that interval's pass. Freeze its suffix at the proposed bits and guard the suffix by the fixed comparison, with the original modified output on a tie. Apply the early sweep (4) **outside** the suffix guard. It accepts every positive at or above the proposed label and rejects every negative at or below it. Exterior words of the required signs are forced by the interval proof. An interior early error already forces the correct answer. On an early match the suffix comparison is correct through its first discrepancy, or gives the true answer on equality. The suffix sweep replaces each remaining NOT by at most one binary gate. Thus the first line of (8) applies without multiplying $s$ by the number of intervals.

Start with all blocks high. Vary one fresh block at a time, save a positive of minimum label, and keep later blocks high. Its minimum must be strictly below the maximum negative label or one comparison at the minimum separates the block. That maximum cannot exceed the previous label. Including the start gives (9). No agreement of negative prefixes has been imposed. This reasoning also works with a partition into consecutive ranges of complete words, each range a union of consecutive whole cylinders at its own depth $`j_I`$. Require the tests just for the splits inside each range at its depth on its words. The capacity then becomes $`\sum_I 2^{k-j_I}`$.

At $`m=\Theta(P/\ell)`$, (9) would gain the factor $`2^j/(e+1)`$ over the basic count. The missing premise is a bound on $e$ at the **joint** scale on one product. A count of exceptional positive labels alone does not bound the cost of their tests.

## An unconditional consequence of single-block hardness

Here no tests are supplied and no early description is assumed. Use the actual full $k$-bit word throughout. For a fixed exterior consisting of positive choices elsewhere, let $`R_c,D_f`$ denote respectively the positives of the active block with transcript $c$ and the negatives with transcript $f$. Costs are for monotone circuits on this block. A pair is called hard below if separating $`R_c`$ from $`D_f`$ needs more than $U$ gates.

**On every such slice there are $`c\lt f`$ forming a hard pair.** In fact let $a$ be the minimum positive word and $b$ the maximum negative word. The fixed comparison excludes $`a\ge b`$. Take $`d=b-a`$. If all inverted pairs in $`[a,b]`$ had cost at most $U$, build (1) at each split of that interval. For a given left label AND its tests against every right label. OR over the left labels. For $x$ left labels and $y$ right labels this costs $`xy(U+1)-1`$ including combination, with constants for empty promises. Each ordered pair is used once at its first difference, and exactly $d$ nodes branch. The joint test cost is at most $`\binom{d+1}{2}(U+1)-d`$. Equations (4)–(5) and the second line of (8) now contradict block hardness. In particular the split problem at the first difference of the hard pair itself costs more than $U$.

**One exterior for many hard comparisons.** Start at transcript $`t_0`$ on all ones. At round $`i=0,\ldots,m-1`$, consider each of the $`m-i`$ remaining blocks separately as the next active block, with the same saved positives and every other remaining block at ones. Save a positive attaining the minimum over **all** these choices, with word $`t_{i+1}`$. For each candidate block, its hard pair at this exterior satisfies

```math
 t_{i+1}\le a\le c\lt f\le b\le t_i .
```

The last inequality follows from transcript monotonicity. The split between $c$ and $f$ has boundary $r$ satisfying $`c\lt r\le f`$. Consequently every round uses a disjoint set of possible boundaries $`(t_{i+1},t_i]`$, even if two rounds share a word. This proves the triangular count. It also proves the following sharper resource test.

Let $J$ bound, for one fixed exterior and **one fixed proper prefix**, the number of still fresh blocks that have a hard pair first differing there. It suffices to bound this quantity on the chosen trajectory. For $`d_i=t_i-t_{i+1}`$,

```math
 m-i\le Jd_i,\qquad
 \sum_{i=0}^{m-1}d_i\le Q-1,\qquad
 2^k-1\ge\sum_{r=1}^m\lceil r/J\rceil
 \ge\frac{m(m+1)}{2J}. \qquad (10)
```

A prefix identifies the same physical next NOT and the same earlier bit values. The challenging separation is in the reverse direction to that producer. The producer need not itself solve any such separation.

For example at least $`\lceil m/2\rceil-\lfloor m/4\rfloor`$ rounds in the first $`\lceil m/2\rceil`$ have $`d_i\le4Q/m`$. Otherwise the sum exceeds $Q-1$. In each, at least $`m^2/(8Q)`$ distinct fresh blocks have a hard pair at **one common split**. The splits selected in different rounds are distinct. At the matched scale this is $`\Omega(P/\ell^2)`$ blocks per such split for at least $`\Omega(P/\ell)`$ different splits. This gives a necessity for arbitrary sharing without summing the costs of shared gates.

If, for every putative cheap separator, a product as above had $`J=O(m/\ell^\gamma)`$ for some fixed $`0\lt\gamma\le1`$, then (10) would give $`k\ge\ell-(1-\gamma)\log_2\ell-O(1)`$. A uniform small $J$ on **every** such product is too strong, as tested separately on the actual split selector. Existence of a favorable product for each candidate remains open.

## The exact host input and scale

Use [Lift2's uniform review](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) with its [simultaneous product](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/independent.md) on the ordered split choice. Retain [simultaneous induced packing](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md), [fixed-alphabet rational Index lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) and the [connected rational Tseitin degree bound](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) as premises. No independent verification of those inputs is claimed.

In the review's notation take $`q=2^{32784}`$, $`A=(4(\Delta+1)+2)q^3`$, $`n=\lfloor v/(10A)\rfloor`$ and $`\lambda=h_0/(3(1+(\Delta+h_0)/2))`$ for the positive skeleton expansion $`h_0`$. At any integer $`\lceil\log_2 n\rceil\le t\le n`$ use up to $`\lfloor\rho n/t\rfloor`$ disjoint pieces, each with at most $At$ vertices. The latter bound follows from at most $`(\Delta+1)tq^3`$ ambient tuple vertices, at most three tree leaves per tuple plus $t$ anchors and at most one internal tree vertex per leaf. Unused links are omitted as in the review. For a block separator with $g$ binary gates the reachable cone gives at most $`2g+1`$ rectangle nodes including input sinks. The reviewed cut and degree estimates give

```math
 \log_2(2g+1)\gt\lambda t/768-2 .
```

In particular take $`t=\lceil(768/\lambda)(10\ell+6)\rceil`$ for (8). Then $`2g+1\gt16P^{10}`$ and $`m=\Theta(P/\ell)`$ is available. Only a constant in the block size was enlarged.

For clarity, use the actual four-bit tuple ports of each piece. A block positive contains an address row supported on internal edges, zero elsewhere on its incident edges. A block negative lies below a word imposing parity from slopes on internal edges and a single right side at the chosen anchor. The reviewed path-through-cell construction maps all independent lifted rows and columns into these sets. Send the block wires to the host, with all other ports one. Internal address choices combine because supports are disjoint. For a negative block, offset both entries of each edge on a path from the charged core vertex to that anchor by one, and use the given slopes, zero elsewhere. This leaves exactly the active equations and enables **every** outside tuple, including on that path. The fixed projection therefore works for all completions. In particular the size inequality applies before adding any auxiliary pad positions.

## What is checked

[Bands.lean](Bands.lean) checks disjointness of chosen split positions, the bound by load on one interval and the telescoped triangular bound. Its `commonPad` verifies the monotone specialization used in the selector test. The graph construction, circuit statements, hardness transfer, greedy selection and asymptotic choices are hand deductions. With mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and Lean 4.19.0 the four reports use only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-guard
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Bands.lean")
node graph/github_math.cjs "$d/bands.md"
```
