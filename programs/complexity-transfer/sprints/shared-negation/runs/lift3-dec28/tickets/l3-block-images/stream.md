# One correlated sequence of blocks already costs the cubic exponent

**Main candidate.** The [individual block charge](product.md) extends to **one sequence on one mask** without adding hypothetical costs of independent calls. Impose the restriction on incoming observations only **once**, before the sequence. Then give the receiver every positive binary gate and arbitrary reuse across the entire sequence. It may change representations, preserve intermediate results, choose among lists and compute all the outputs together. Only the earliest information available about the prefix is restricted. A single final set of one flags costs $`n^{3-o(1)}`$ gates. In fact there is a feasible such problem at **every** block boundary with that total order. The full two-sign problem meets an additional obstruction.

## Quantifiers and price

Keep [the original image states](https://github.com/amcnamara/research-complexity/blob/6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#invariant-before-compression) with [the exact matrix and interval assumptions](transfer.md#the-specified-middle-supplier). Choose any fixed $`0\lt \delta\lt 1`$ and growing width $`16\le g\le\log_2 P`$. Use the parameters $n,M,U,f,d,q,N,c,e,k$ of [the relay](relay.md), so $n=2M=32P$, $`k=4ce\lt g`$ and $`2k+1\le f`$. There are two separate versions.

* With spacing $a=1$ give the [individual and patterned two-sign observations](product.md#contract-tested) of the two factors at the single entrance.
* With spacing $a=g$ even give [the projected physical flags](erasure.md#a-price-even-with-almost-all-bits-retained) on the primary slice, keeping all but $k+2$ designated bits of each label across all maps. With $c=e=1$ only six bits are omitted.

Give the entire remaining permission word, fixed wiring, common entrance indices and fixed block schedule. Other information about the varying earlier mask is excluded or charged by [interpolation](product.md#interpolation-at-the-gate-inputs). These are internal observations of the tested circuit. A final decision still receives only its permission mask.

Take

```math
 \begin{aligned}
 h_0&=\lfloor n^\delta/a\rfloor,\qquad
 t_0=\lfloor P/(1000ka h_0)\rfloor,\qquad B=t_0 h_0,\qquad b=t_0(h_0-2),\\[0pt]
 r&=\lfloor P/(1000ka)\rfloor,\qquad s=\lfloor P/(1000k)\rfloor .
 \end{aligned}
```

Here $`t_0`$ counts blocks and $`h_0`$ includes two extra inner positions per block. In particular $`h_0,t_0`$ both grow. The sequence has $`t_0`$ consecutive blocks of length $`1+a h_0=\Theta(n^\delta)`$ with every permission enabled. For one fixed matrix, one admissible trial and all masks of the tests, even the designated final output requires at least

```math
             rsb=\Theta\!\left(\frac{n^3}{k^3a^2}\right)               \qquad (1)
```

physical AND gates. If extra entrance signals have a joint monotone interpolation costing $A$ ANDs, replace this by $rsb-A$. There is no assumption that inner computations for different blocks are disjoint or that their inputs can vary independently. This is a cut in one computation. The observations on either side of the cut are not counted twice.

## Simultaneous tests along the sequence

Use the [two types in the product lemma](product.md#contract-tested). At each low test put one matching ordinary pulse in each factor among all $b$ ordinary indices. At a high test choose one distinguished pair $(i,j)$ and one subset $S$ of **all** $b$ ordinary indices. In each block take the two ordinary row types all-ones and the local restriction of $S$. For the two column types use all-ones and the local complement. Write these words $`x_u,y_v`$ with $u,v$ in $`\{0,1\}`$. Append two positions in **each** block using the rule

```math
 x_u\longmapsto(x_u,e_u),\qquad
 y_v\longmapsto(y_v,p_{0v}^{(l)}+x_0\cdot y_v,p_{1v}^{(l)}+x_1\cdot y_v),
 \qquad
 p_{uv}^{(l)}=[l=1][(u,v)\ne(1,1)] .
```

Here $l$ is the block number starting at one. Arithmetic inside these adjustments is binary. At **every** nonempty block prefix the parity for the maximal factors is one exactly off the distinguished entry. The first block gives those values and every later block adds zero parity. The distinguished supports remain disjoint, including in the new positions. The Boolean product at every such prefix is therefore equal to the parity product. The row and column types of the concatenation are still just two per side. Each vector permission and each of the $k$ switches is set **once** for the entire sequence.

Use [the same ordinary slots](relay.md#realizing-the-two-factors) for these lengths. At the start of each block include a fresh unit $`F_l`$. Follow it by that block's $`h_0`$ columns $`\alpha_i+A_i`$, each followed by $a-1$ new observed units. Read the $`F_l`$, real $A$ and intervening units by $C$ in this exact order after the old chain rows. Keep the terminal $`\Lambda`$ and [suffix](relay.md#size-and-embedding) with $g$ buffer units and spacing $a$ on the $Z$ units. No old column touches an $`F_l`$. There is one sequence, with no inactive copies.

At any block exit, the low row index has read through the next $`F_l`$, or through $`\Lambda`$ at the end. At name $`\beta_j`$ and special label zero the same equations as in [the block calculation](relay.md#the-block-and-the-two-different-lists) impose
```math
       Z=X_{\cdot,I}\,Y_{I,\cdot}\,\beta_j ,
```
where $I$ consists of all the inner positions processed so far. In detail the $`\beta`$ coefficients are the named unit, the $`\alpha`$ coefficients outside $I$ vanish, and those inside $I$ equal the corresponding block coefficients by the primary rows. The observed $A$ coordinates force exactly those block coefficients to be the entries of $`Y\beta_j`$ on $I$. Future $A$ coordinates are still unconstrained. All added unit coefficients are zero. This argument works on the true ON charts and on the actual high span because the chosen label forces all OFF coefficients to vanish.

For the price test demand the correct one flags of this $Z$ at every such exit on the low tests, and no spurious one on the high tests. The same interpolation on $`r\times b`$ and $`b\times s`$ arbitrary Boolean inputs, with the added positions left out of the pulses, forces the **final** $rs$ outputs to compute their Boolean matrix product. [Paterson's rectangular bound](https://doi.org/10.1016/0304-3975(75)90009-2) gives (1). Nothing is summed over the intermediate exits.

Conversely, on the specified clipped observations one may compute all prefix readouts by OR of the corresponding pairs of one flags after an AND for each term. Keep the partial ORs from earlier blocks. The low tests are exact and the high test one flags agree with the maximal parity products by the two added coordinates per block. This gives $O(rs B)$ physical gates for all requested outputs together. Equation (1) continues as a lower bound if actual positive predecessors supply more flags as in [the monotonicity test](incoming.md#additional-flags-do-not-weaken-the-charge). The upper estimate is only for the specified version.

## Rank, lists, labels and size

Use the same $p$ old logical slots as in the relay with the present dimensions. Write $`a_*=1+g+ar`$ and choose
```math
 K=M-g-\big(p+1+t_0(1+a h_0)+a_*\big).
```
Indeed $`p=(1+k)B+(1+k/2)s+(k/2)r+k\le 3P/1000+k`$. Also $`aB,ar\le P/(1000k)`$ and $`t_0=o(P)`$. Thus $`m-K\lt P/100`$ eventually and there are more than enough disabled fillers for [the common embedding](relay.md#size-and-embedding), including [the dense top column variant](incoming.md#strict-omissions-with-a-positive-predecessor). The $k$ switch extras fit in the slack $3g$. The low count and rank at entrance are $K+g+p+1$ and $K+p+1$. The high count and rank each exceed these by $k$. Each subsequent active position increases both numbers by one. The full masks have weights $M,M+k$, both with nullity $g$, and all low-index count guards survive. Hold the last buffer choice fixed throughout a comparison. Either sign of the mark may be realized on the same matrix.

The triangular rank calculation is unchanged with the extra unit pivots. Every normalized span used for the label union bound still has at most $g-1$ trailing slots and at most four choices per slot for a fixed exceptional row. With spacing $g$ there is still at most one real $A$ or $Z$ slot in that window, so the two parity rows and random-row proof in [the spaced calculation](erasure.md#a-price-even-with-almost-all-bits-retained) still apply. These arguments give the prescribed majority through all prefixes, including on the single-switch submasks.

To force changing lists, call the missing rows $`F_1,F_2,\ldots,F_{t_0},\Lambda`$ in order. Give them alternating colors. Keep the early lists of [the simultaneous coverage calculation](relay.md#simultaneous-trial-conditions) with $`F_1`$ in the old role of $F$, and put the last $k$ early auxiliary rows on the first $k$ positions after $`F_1`$. These end before $`F_2`$. Replace the periodic list on the whole expanded segment after $`F_1`$ through the buffer by **two** copies. In each copy zero out the missing rows of one color. The remaining rows keep their original periodic indices. Keep the final list beginning at $`\Lambda`$. Pad by repetitions to $N$.

During the sequence after $`F_1`$ the deficit has length at most $`k+1\le g`$. It reaches at most one colored position since consecutive ones are farther apart than $g$. Choose the periodic copy unaffected on that interval. As before, clearing already present pivots cannot affect the next rows except in the real $Z$ segment beyond the buffer. The last list handles the suffix. This proves coverage, including on the high masks. At each low boundary the actual missing row is identically zero on the current span, so any covering list must have a nonzero auxiliary row there. No list has nonzero rows at two consecutive missing positions. Thus **each** block entrance and exit need different covering lists.

## Limits of the conclusion

The two-test one-flag problem is feasible at school cost. Requiring both output signs for **all** low charts makes a stronger problem infeasible under these observations. Include the low chart of two zero factors. All its entrance signals are dominated by a high test because a common choice turning off every channel supplies the zero pattern, and the ON choice supplies every separate zero tag flag. In the spaced case the kept signature of each primary name is fixed. At the final exit the zero chart needs the zero sign at every entry. A high test forbids that sign off its distinguished entry at the same outgoing label. Positivity gives a contradiction. This also shows why a feasible price comparison should state exactly which bits are being charged.

The restriction concerns information crossing the first boundary. If a computation keeps full incoming labels or accesses earlier raw permissions again, (1) needs a separate interpolation for those additional wires. It gives no unconditional charge to such a computation. The trial maps here are valid simultaneously on all the test masks. This tests universal use of the invariant, leaving distribution-specific routines free to avoid these trials. The [one-bit collision](erasure.md#one-prescribed-erased-bit) is a separate feasibility test with **all** old names.
