# Assembling signed circuits on unequal blocks

**BAND · sim-band-local · [partition](../../../../../../OBLIGATIONS.md)**. The [fixed K3](../../../../../../../negation-bounds.md) application assumes eventual ordinary size $`n^A`$ with one fixed $A$. The assembly lemma below only needs supplied local circuits. In the full-cube application one positive rank cut per boundary suffices even though the answer on each block may use NOTs.

## Exact price given the ordered comparisons

Let $`f(0^n)=0`$. Partition weights $`1,\ldots,n`$ into consecutive nonempty blocks $`[a_i,b_i]`$ in order. Circuit $`C_i`$ has total size $`s_i`$, including $`q_i`$ unary NOTs, and answers $f$ on every input in its block. No off-block constraint. All size conventions are as in [the extraction lemma](windows.md). Use a fixed topological NOT order per circuit and let $`R_i`$ be its binary transcript of NOT **inputs**. For each positive-weight word in block $i$ form the key

```math
(i,R_i(x),C_i(x)).
```

List the distinct keys in lexicographic order, **including both rows** when one block and transcript have both answers. Read their answer bits in this order. Let $D$ count adjacent transitions from one to zero, including across block boundaries. Put $`K=D+1`$. If $`D_i`$ is the count within block $i$, $`t_i`$ its number of attained transcripts, and $`l_i,u_i`$ its first and last answer bits, then

```math
K=1+\sum_i D_i+\sum_{i\ \mathrm{nonfinal}}[u_i\gt l_{i+1}]
\ \le\ \sum_i (D_i+1)\ \le\ \sum_i t_i\ \le\ \sum_i 2^{q_i}. \qquad (7)
```

Within a transcript, zero precedes one, so only its boundary with another transcript can contribute an internal drop. One transcript per block is the positive-block case. Even one NOT can create a drop at two **incomparable** words of the same weight.

**Interface.** Supply the live bit $`[|x|\ge1]`$ and all clipped local score comparisons as the decoder's only inputs. For a fixed even or odd comparison $H$ from [equation (3)](windows.md#one-not-and-the-comparability-problem), its clipped version is

```math
W_{b_i+1}\ \lor\ (W_{a_i}\land H),\qquad W_j=[|x|\ge j]. \qquad (8)
```

Use $`W_{n+1}=0`$. Equation (8) is zero below the block, exact on the block and one above. Each supplied bit cuts a suffix of the ordered rows. Conversely every nonempty suffix is available. For its first row $`(i,r,y)`$, use $`E_r`$ for $`y=0`$ and $`O_r`$ for $`y=1`$. Hardwire the empty suffix low. Even a gap or unattained code causes no issue.

**Exact count.** The minimum number of NOTs for any decoder of this interface is

```math
p=\lceil\log_2 K\rceil. \qquad (9)
```

For necessity, the supplied bits on the ordered rows form a chain. The numerical transcript of a decoder is nondecreasing along this chain and must increase at every answer drop. At equal transcript all its NOT outputs are identical, leaving increasing dependence on the supplied wires. Thus at least $K$ transcript values are needed. This is [Markov's decrease argument](https://doi.org/10.1145/320941.320945) on the **cut vectors**. The original inputs realizing successive rows need not be comparable.

For sufficiency give each row rank $r$ equal to the number of preceding drops, counting also the drop into this row. Then $`2r+f`$ is nondecreasing along the row list. Its $`K-1`$ internal even tests $`[r\ge j]`$ and $K$ odd tests $`[2r+f\ge2j+1]`$ are individual suffixes. On the live inputs the odd test at rank $r$ is exact. Apply [CHECK's pair decoder](https://github.com/amcnamara/research-complexity/blob/3d7a447baf23e513efaeadef4132cf9cdee1e655/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-intervals/review.md#independent-construction) to these even tests and odd answers. Recursively decode the paired rank $`\lfloor r/2\rfloor`$ using the even-indexed rank thresholds. Each active parent AND its split threshold gives the right child. One shared NOT of the union of right children recovers the left masks under their parents. Carry an unpaired parent unchanged. Over all levels this costs $`3(K-1)`$ gates for the masks and $`2K-1`$ for the answer. At zero the live bit disables all masks.

Let $H$ now denote the maximum local size. Only the $`2K-1`$ selected comparisons need to be built. Their positive implementations, including clipping and the one shared bank of weight thresholds, give a total price at most

```math
n(n-1)+(2K-1)(H+2)+5K-4. \qquad (10)
```

One may sum the actual costs for the requested blocks instead of using $H$. Forming the **entire** uncompressed list if desired costs at most $`\sum_i 2^{q_i+1}(s_i+2)`$ on top of the shared bank, using two cuts per address. Reading only the required suffixes is legitimate nonuniform advice. There is no assumption about computing which keys occur.

**Sharpness and scope.** Take $`f=x_1`$ and, on block $i$, include NOTs on distinct bits $`x_2,\ldots,x_{q_i+1}`$, ORing their contradictions with $`x_1`$. If that block contains a weight between $`q_i+1`$ and $`n-q_i-1`$ inclusive, every transcript occurs with both labels. Do this for every block meeting the condition, choosing the partition so all meet it. Then $`K=\sum_i 2^{q_i}`$. For example at $`n=12`$ use blocks $`[1,3],[4,8],[9,12]`$ with NOT counts $`1,3,2`$. The interface needs four NOTs even though the raw output costs zero. The bound in (9) has no lower-bound force with raw inputs, internal taps or a different representation. In particular (7) replaces a mandated block index by just the information needed for this single output.

## Sharing the source gates across alternative addresses

Here is another implementation at the same NOT budget, useful if the local circuits are large. Use $`P=2^p`$ leaves for binary search on the $K$ runs, padded at the right. Each internal node asks for its middle rank threshold. Each leaf asks for the odd answer at its rank. A padded query returns zero. Each real query is one predetermined clipped local test, or constant zero. At a given depth the queries are either all even or all odd. Use $`q_*=\max_i q_i`$. The total size is bounded by

```math
n(n-1)+(p+1)\sum_i(s_i+3q_i+4)
+(2P-1)(q_*+1)+2(P-1)+p. \qquad (11)
```

Start with the live flag and propagate one-hot flags down this tree. For each block requested at the current level, OR the flags naming it. For each bit of its local address, OR the flags requesting a **zero** in that bit. Use constant zero for an empty OR. In the selected block this gives exactly the complemented address $z$. This wiring costs at most $`q_*+1`$ gates per query node over the whole level, since each flag feeds at most that many OR trees.

For each such block keep the original binary gates once in this level, connecting $z$ in place of NOT outputs at all uses. For an even query start with one, for an odd query use the frozen output. In reverse NOT order replace the running answer $y$ by

```math
(u\land z_j)\lor((u\lor z_j)\land y),
```

where $u$ is the frozen incoming wire at that NOT. For a fixed address this specializes to the two sweep operations in (3). This is [GLOBAL's variable-address sweep](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md#a-comparison-with-no-address-promise). The block uses $`s_i-q_i+4q_i`$ gates, two more to clip and at most two to mask and combine. Other blocks have zero flags, so their responses are immaterial. Use the resulting bit and one NOT of it to split every parent flag at the level by two ANDs. At the final level simply return the combined answer. This proves (11), including unbalanced block sizes and unused transcript values. No complemented address is supplied externally.

## Exponential local lists and singleton replacement

For a block of width $`w_i`$ one may instead pay $`w_i`$ positive singleton slots, without enumerating any transcripts. At weight $t$ the complement of input $`x_j`$ equals the test that at least $t$ of the other inputs are high. Prefix counting separately for each omitted input takes at most $`n^3`$ gates **once for all weights**. Then propagate both signs of the local circuit at cost at most $`2s_i`$ per singleton, swapping wires at NOTs. Keep the cheaper of the original $`D_i+1`$ runs and this replacement on each block. Recompute the ordered list across the resulting blocks. Thus one polynomial-size guarantee at polynomial local size uses at most

```math
\left\lceil\log_2\sum_i\min\{w_i,D_i+1\}\right\rceil
\ \le\ \left\lceil\log_2\sum_i\min\{w_i,2^{q_i}\}\right\rceil
\qquad (12)
```

NOTs. The new list can only have fewer runs than or as many runs as the sum used here. The old interface's exact lower bound no longer applies to a replaced block. For a gate bound use (10) with the new $K$, $`2H`$ in place of $H$ and the extra shared $`n^3`$. Even when some $`q_i`$ are large, the degree is fixed.

## A signed central window on K3 gives full-cube savings

Use the [same fixed K3 assumptions](windows.md) and the [ignored-bit placement](https://github.com/amcnamara/research-complexity/blob/cbf6506143530cb9c7d5157969d540ef378ec9d1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile/layers.md#one-circuit-for-both-endpoint-tests). Suppose one signed circuit is correct throughout $d$ consecutive middle-third weights beginning at $L$. Let $r$ be the number of designated active coordinates and $`p_0=n-r`$ the number ignored. Here $`r\le3n/16\le L`$ and $`L+d-1\le p_0`$. A block starting at $a$ of width at most $d$ uses the original active input $x$ and the chain of ignored inputs with prefix length

```math
z=\min(p_0,\max(0,|y|+L-a)),
```

where $y$ is the actual ignored word. On that block $`|x|+|y|+L-a`$ lies in the original window, so clipping has no effect. This substitution uses only positive thresholds $`[|y|\ge a+j-L]`$ for prefix bit $j$, with out-of-range thresholds constant. All copies can use the same $`p_0(p_0-1)`$ bank. The shifted answer is required at every point of the requested block. No monotonicity of the signed answer away from its promise is used.

Write $`n=bd+e`$ with $`0\le e\lt d`$. Suppose the central ordered list has $J$ runs, $`J\le2^q`$. After the shift, each local row sequence is a subsequence of that list, using the source NOT order. Deleting rows cannot create more drops. Tiling by $b$ full blocks and the remainder gives a polynomial-size full-cube circuit with at most

```math
\left\lceil\log_2\big(b\min(d,J)+\min(e,J)\big)\right\rceil \qquad (13)
```

NOTs. This is also the best sum of the separate charges $`\min(w,J)`$ for a tiling of maximum width $d$. Moving units from a shorter to a longer block until the former vanishes or the latter fills never increases the sum, since marginal costs are nonincreasing. The exact row count (7) may save more.

Thus $`d/J\to\infty`$ suffices for a growing saving at one polynomial degree. This includes $`d/2^q\to\infty`$. Conversely a polynomial full-cube circuit with a growing saving restricts to the middle third with $`d/2^q\to\infty`$, since $`d=\Theta(n)`$. For the $J$ version one need not materialize the potentially exponential original list. Use (8) only at the selected boundaries. This equivalence with unrestricted $q$ shows why the local signed premise itself remains substantial. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) permits a different degree for each fixed saving. Such a sequence of degrees does not give the joint hypothesis here.

## Verification

[Glue.lean](Glue.lean) imports the unchanged gate model, selector and transcript theorem at CHECK revision `3d7a447baf23e513efaeadef4132cf9cdee1e655`. It proves necessity and sufficiency of $`D+1\le2^p`$ on the finite ordered row interface and the pointwise clipping identity. The initial store there contains all increasing wires on that chain, exactly the suffixes with constants. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice`, `Quot.sound`. Turning a circuit into the list, the gate charges outside the decoder, singleton replacement and application to K3 are hand proofs.

[glue.py](glue.py) checks 43,690 ordered bit lists with block boundaries through eight rows, comparing the drop count to independent segmentation. It builds both decoders on 6,480 five-input examples across all partitions, including nested NOTs, arbitrary off-block responses and missing addresses. Both outputs agree at every word and (11) holds in the gate counts. In 5,296 of these constructed examples the NOT count dropped relative to charging the number of attained block-transcript pairs. The examples test the finite assembly claim which does not require monotonicity of the target. No prevalence is inferred.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local
sh "$dir/check-lean.sh"
python3 -B "$dir/glue.py"
node graph/github_math.cjs "$dir/glue.md"
```
