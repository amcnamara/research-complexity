# Independent check of positive faces and reached histories

**Both statements hold under the three specified premises.** For each sufficiently large order, each eligible separator and each topological NOT order, one positive cube on $`\Theta(P)`$ switches works for every face fixing at most $`\delta P`$ switches. A nested chain in that face realizes at least $`aP/\ell`$ distinct actual NOT-input words. The same constants $a$ and $`\delta`$ give

```math
 \max_{x\text{ positive}}\sum_{i=1}^j\left\lfloor\sqrt{L(h_i(x))}\right\rfloor
 \le\delta P
 \quad\Longrightarrow\quad
 2^{k-j}\ge aP/\ell .
```

Agreement only on positives with the indicated history suffices. No restriction is needed at an unreachable history.

**Scope and exposure.** I checked [the switch construction](https://github.com/amcnamara/research-complexity/blob/d29805d74f4b3913b0f4c7e83f78a7610872bfb3/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-formula-front/sockets.md) and [the reached-history deduction](https://github.com/amcnamara/research-complexity/blob/d29805d74f4b3913b0f4c7e83f78a7610872bfb3/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-formula-front/result.md#what-can-be-charged) at `d29805d74f4b3913b0f4c7e83f78a7610872bfb3`, designated after the freeze in the [supervisor report](https://github.com/amcnamara/research-complexity/blob/570dc500ef509dfb9874f879449eeaba8e9ff428/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-003129-core.md). The eleven parent files and result match the pin. The original [whole-block argument](https://github.com/amcnamara/research-complexity/blob/d29805d74f4b3913b0f4c7e83f78a7610872bfb3/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-formula-front/proof.md) and script are byte-identical to the [earlier checked pair](https://github.com/amcnamara/research-complexity/blob/6b215e7386dd6cc2b8730e9df485eb579194f08b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-formulas/review.md). The boundary examples, exact optimization over faces and scattered NOTs are outside this verdict.

I had checked whole blocks, two outputs, short scores, wider windows and the alternating cover. I knew the optional component recovery and saw the supervisor's statement of the socket estimate. Before opening the new pinned files I tested removal of the charged socket, both signs of exterior pins, conditioning on boundary addresses and conflicting history prices. The proof below uses a direct table witness, a cut bound that needs only middle cuts and a separate count of signed faces.

## Experiment and scale

Use the [fixed labelled ordered split family](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds). Keep all constants, trees, request order, matching and first-core-vertex singleton charge fixed before the circuit or budget. The deterministic nonuniform separator accepts all supersets of coherent binary address rows and rejects all subsets of common two-entry table columns satisfying local parity, with zero error and other answers free. Count each physical binary AND, binary OR and unary NOT once, including shared producers and input complements. Wires, depth, fan-out, constants and inputs are free. Let $`s\le P^8`$ be its size, $k$ the number of NOTs, $P=16v$ and $`\ell=\log_2 P`$.

Use the same logarithmic block scale as the pin. With skeleton degree bound $`\Delta`$, expansion $h$ and packing fraction $`\rho`$, write

```math
\begin{aligned}
 q&=2^{32784},\quad D=\Delta+1,\quad A=(4D+2)q^3,\quad n=\lfloor P/(160A)\rfloor,\\[0pt]
 \lambda&=\frac{h}{3(1+(\Delta+h)/2)},\qquad B=768\lceil\log_2(4P^{14}+2)\rceil,\\[0pt]
 T&=2\max\{4,\lceil\log_2 n\rceil,1+\lfloor B/\lambda\rfloor\}.
\end{aligned}
```

Eventually this integer is in the assumed packing range. Take $`M\ge\rho n/T`$ disjoint owner sets. The [socket graph](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#split-the-degree-once) of each has $N=DT$ vertices, maximum degree three and inclusive middle-third boundary at least $`\lambda T\gt2B`$. Indeed a cut of size $d$ splits at most $d/2$ owner cycles. Rounding by representatives leaves smaller owner count $b$ with $`hb\le d+\Delta d/2`$. The smaller original shore has size at most $`D(b+d/2)`$, giving the bound.

Use one switch per socket, $`S=MDT\in[\rho Dn,Dn]`$, so $`S=\Theta(P)`$ and $`S\le P`$. Sample every logical edge address independently and uniformly from $q$ values. At zero allow only the local tuple of this sample, at one every tuple. In [the direct installation](https://github.com/amcnamara/research-complexity/blob/40cdfd0e51d172679391ac8538b1ddabe8a2018e/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants) each permission therefore becomes a constant one or a switch. At the physical vertex for that tuple allow the zero port and, subject to permission, the port selecting all retained cell edges and the chosen unit edge if present. Pad missing links with address zero. Allow only the zero port at unused tuple vertices. Force all unused incidences to zero. On a retained tree impose even interior parity. The chosen unit tree has a one at its anchor. These rules use only constant ports and wires. For each sample, paths connecting the two selected tuples of each cell and the path from the chosen unit anchor to its selected tuple give a coherent row below every image. Selecting a switch low cannot empty a socket.

## What survives when every block is touched

Fix the signed face before exposing labels. Call a block good if its number $r$ of pinned sockets satisfies $`r\lt\lambda T/6`$. Delete those sockets in the logical graph only. A union of surviving components has boundary at most $3r$ originally and hence cannot be in the inclusive middle third. More than two thirds of the vertices remain. If no component were larger than two thirds, each would be smaller than one third and the first partial union reaching one third would be a contradiction.

Take the unique giant component $U$. For any inclusive middle cut in $U$, add the entire exterior to the smaller side. The opposite side has size between $`\lvert U\rvert/2\gt N/3`$ and $`2\lvert U\rvert/3\le 2N/3`$. Padding adds at most $3r$ cut edges. Hence the internal cut exceeds $B$. This sufficient threshold is more conservative than [the source estimate](https://github.com/amcnamara/research-complexity/blob/cb9cb2c48173da348bcd6f33c150d992ad24941a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/pins.md#keep-a-large-middle-boundary). I also checked its sharper loss. If $e$ edges leave $U$, expansion $`3\lambda/D`$ bounds the shortfall on the smaller side by $e/3$, while the larger side has the full middle bound. Summing the two original boundaries counts the internal cut twice and $e$ once, giving internal size at least $`\lambda T-2e/3\ge\lambda T-2r`$.

On $U$ use coherent rows versus columns of arbitrary $q$-entry edge tables with a singleton at any vertex. A monotone separator with $`g\le P^{14}`$ binary gates gives at most $2g+1$ [rectangle nodes](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L23-L35) including sinks by connectivity and wire count. Each gate uses the product of rows yielding one and tables yielding zero. The root is full. OR chooses on the row, AND on the table. A differing permission identifies a violated socket. The assumed [full-product Index lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) bounds three times the rational degree by $B$. This contradicts [connected Tseitin exclusion](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L66-L79) with [inclusive shores](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L23-L27) since $U$ has order at least four. The graph packing and these two implications remain premises.

## Conditional comparison with a direct negative witness

Expose every label except those internal to the chosen components. Pinned tuples are now determined. Start all free switches high. Process good blocks in order, lowering all free switches of the current block together. Leave other blocks unchanged. Each step starts with an input determined before its internal labels are revealed. Outside $U$ in this block use the after-step permissions. Within $U$ copy a logical permission only to its extension by the exposed crossing labels and set all other permissions to zero. A coherent internal row now produces the exact after-step word. Every comparison input is below or equal to the before-step word. This inclusion may be strict even at the internal top.

An explicit column verifies the negative side even if the old unit socket was removed.

1. Extend the internal tables by zero to all other logical edges in the block. On a path in the original socket graph from the new singleton to the old unit socket, toggle every entry of every path table. An allowed tuple has table parity one precisely at the old unit socket. At each socket outside the component this works for **every** tuple since its incident tables are constant.
2. Give each physical edge of a retained cell tree the adjusted table entry of that cell as slope. Use slope one on the chosen unit tree of this block and zero everywhere else. On enabled physical tuples the addressed slope terms sum to zero at each tuple vertex, by cancellation with the unit incidence where needed. They also cancel at tree interiors by even parity. Only the chosen anchor contributes one.
3. Give edges along a physical path from that anchor to the charged core vertex offset one and all others offset zero. The two entries on each edge are its offset and its offset plus its slope modulo two. This one table covers the whole word, including other blocks and all unused ports that are enabled. No public charge or matching changes.

Read actual NOT inputs as an integer in topological order, highest bit first. At a first difference on comparable inputs all earlier outputs agree, so this integer is monotone. Freeze the NOT outputs to complements of the before-step digits. AND the frozen output with each frozen producer whose prior digit is one. On equality this returns the actual output. On a smaller word the first differing producer is accurate and zero. The [top test](https://github.com/amcnamara/research-complexity/blob/032c4779909e67cf20ecb590b29ec4995ba899ce/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-formulas/Top.lean) applies even when the before-step word lies above the whole comparison image. It costs at most $`(s-k)+k=s`$ binary gates, keeping every shared producer. It rejects all internal columns and accepts exactly the rows tying the before-step transcript.

If a fraction at least $`P^{-4}`$ of rows tied, independently relabeling each edge alphabet consistently at both ends would preserve the column family and send each fixed row uniformly over the row set $R$. The OR of $`m=\lceil P^4(1+\ln\lvert R\rvert)\rceil`$ translated tests has expected uncovered count at most $`e^{-1}`$. Some fixed list therefore separates. Its size $`ms+m-1\lt P^{14}`$ eventually since $`\ln\lvert R\rvert=O(T)`$. Only the auxiliary contradiction uses this larger cap. Conditional on the past, the next component's labels are still fresh, so a tie has probability below $`P^{-4}`$.

## Simultaneous faces and the path budget

Choose $`0\lt\gamma\le1`$ with $`M\ge\gamma P/\ell`$ eventually, possible since $`T=\Theta(\ell)`$. Set $`z=\gamma/64`$ and choose

```math
 0\lt\delta\le\min\left\{\frac{\rho\lambda}{3840A},
 \frac{\gamma}{16\log_2(1/z)}\right\}.
```

At most $`6\delta P/(\lambda T)\le M/2`$ blocks are discarded because $`n\ge P/(320A)`$ eventually. For a specified face with $`G\ge M/2`$ good blocks, the probability of at least half its steps tying is at most

```math
 2^G P^{-4\lceil G/2\rceil}\le 2^{-G\ell}\le 2^{-\gamma P/2}.
```

Indeed the bound for specified ties multiplies by conditioning in order. Independence of tie events is unnecessary. Weighting each fixed coordinate by $z$ bounds the number of signed faces by

```math
 z^{-\delta P}(1+2z)^S\le 2^{\gamma P/8}
```

since $`\log_2(1+2z)\le4z`$. The union bound is strictly below one. Thus a **single** sampled cube works even for an adversarial choice after exposure. Each certified nested chain has more than $G/2$ strict drops, and each gives a new word. One may refine simultaneous switch changes into single-coordinate steps by monotonicity. Take $`a=\gamma/4`$. In the pin's count (6)–(7) the floor also works, since $`d=E_C+1`$ gives $`H_C\lt P^{3d}`$ strictly, including exact powers.

Fix $`0\le j\le k`$. On a face with constant first $i-1$ inputs all points have the same **reached positive** history. The given formula need agree only there. Substitute the wire map and earlier pins. Binarization preserves variable occurrences and simplification can only decrease them. For a nonconstant formula the product of lengths of two same-sign forcing lists, one per answer, can be bounded by the variable-leaf count. At AND concatenate the one lists and use the shorter zero list, at OR exchange the roles. Multiply the minimum by the sum and bound by the sum of child products. Constants cost zero. Thus at most $`\lfloor\sqrt{L(h)}\rfloor`$ new switches suffice. Repetitions are compatible and every resulting face remains nonempty.

Any final point witnesses **all** the histories actually paid for. The total number of pins is therefore at most the stated maximum of path sums. Summing maxima over separate positions could overcharge. The resulting face supports at least $`aP/\ell`$ words and just one prefix of length $j$, proving the second assertion. This includes $j=0$. At $j=k$ the hypothesis would eventually force more than one word into one slot. No formula gate was added to the separator.

## Verification and limits

From the checkout root run

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-faces
python3 -B "$d/verify.py"
python3 -B "$d/exterior.py"
```

[Component.lean](Component.lean) proves the large component from the absence of middle unions, the padded shore bound and the cut arithmetic. [History.lean](History.lean) uses the [earlier forcing lemma](https://github.com/amcnamara/research-complexity/blob/10b44afdd74849045cba0f28cce2d7eff4b5438b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-formulas/Forcing.lean). It checks composition of switch assignments and maintains the cost bound for every point left on each face, assuming the substituted formula on that face. [Verification](verify.py) used Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with trust zero. Printed axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The graph interpretation, physical table and gate constructions, distributional estimates and asymptotic choice of constants above are hand deductions.

[Independent controls](exterior.py) use a seven-cycle with one chord and two nonadjacent deleted sockets including the old unit. For each of 16 boundary assignments and four pin patterns, every one of the 16 internal binary address rows occurred once, giving 1,024 cases. All 81,920 column cases passed the path adjustment, including 49,152 with a leaf as the new singleton. A separate history example checked 12 forcing paths. The path budget is three and the sum of position maxima is five. These small cases test the mechanisms only. I also replayed the three pinned Lean files and the whole-block and socket scripts from Git objects. The socket test covered 65,536 images, 3,905 exposure fibers and 1,005 budgets. The parent sampling theorem assumes the required resampling permutations and rarity. Within each fixed face, translations of the currently hidden internal labels preserve all earlier steps, as required.

[Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) conditions on a shared prefix for disjoint OR copies. [Amireddy, Jayasurya and Sarma v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) interpret NOTs as adaptive monotone queries. The previous whole-block estimate guarantees order $`P/\ell`$ pins. The change here is recovering an internal comparison in a touched block and making it work across all sparse signed faces. I searched the shared program and historical indexes lexically and semantically and checked academic titles and both citation directions for `2608.07611` and its DOI and for `2301.00136` and `10.1007/978-3-030-58150-3_23`. S2AG CS v2 of 10 November 2026 covers citing years from 2020. The respective citation and reference counts were zero and five, one and 23. Crossref to arXiv dates to July 2026, arXiv metadata to 25 December and the selected OpenAlex update to 26 December. Historical vectors warned of staleness. Recent coverage and edition links are incomplete. Priority remains open.

**Next decision.** Determine whether an implementation promised a growing saving must admit a face with few prefix values under the same pin budget. Neither the size cap alone nor the price of unfolding a shared circuit establishes that requirement.
