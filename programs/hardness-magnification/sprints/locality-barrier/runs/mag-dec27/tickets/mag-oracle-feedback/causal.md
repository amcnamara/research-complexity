# Dense erasures alone have a sharp answer price

The [wide graph](cuts.md#what-this-example-settles) still has many ignored inputs on every trajectory near a suitable background. What does that fact buy **without** any placement or reachability control? In a causal relaxation of [the exact task](reset.md) the answer price is $`\Theta(T)`$. Thus a proof of divergence must use more than a linear erasure count, even if one keeps the order and requires all the projection indices.

## A lower test with no address layout

Fix a common order of the raw positions and a background of cost $o(s)$ on each block. For each formal answer string, and each position in turn, let an erasure flag be determined by earlier raw positions and the string. For every word within $t$ changes per block from the background, require the following.

1. At least $`\gamma N`$ positions are flagged for some constant $`\gamma\gt0`$.
2. For the same formal string, arbitrary simultaneous toggles of the positions flagged on this word have no effect on its observations, at least for resulting words still within the caps.

In particular, owners that are constant in their private bit at the current predecessor settings qualify. Order the private bits by their owner times and place any raw positions used directly as early as necessary. When toggling only such bits, every owner keeps its current output by induction. There is no query restriction. This is a statement about evaluations on fixed formal strings, allowing arbitrary actual feedback.

Mark positions independently with probability $p=t/(2B)$ and XOR an independent fair bit into every marked position. All block mark counts are at most $t$ except with probability at most $`L\exp(t/2)2^{-t}=o(1)`$. Every data choice on a successful mark set belongs to the product of live projections by the [sparse suffix calculation](reset.md#sampling-two-sparse-partners-per-head).

Fix the formal string and reveal marks and data in raw order. Let $F$ count the flags and $Z$ the marked flags. Extend the flag rule arbitrarily to histories exceeding the caps. The flag at a position is already known before exposing that mark, so

```math
 \mathbb E\left[2^{-Z}(1-p/2)^{-F}\right]=1,
 \qquad
 \Pr[F\ge\gamma N,\ Z\le\gamma pN/4]
 \le 2^{\gamma pN/4}(1-p/2)^{\gamma N}
 =\exp(-\Omega_\gamma(T)).
 \qquad (20)
```

The expectation follows by conditional multiplication, including when earlier data change the next flag. If $Q$ is less than a sufficiently small constant times $T$, sum the probability bound over the strings. Some successful mark set leaves at least half of its data choices with at least $`\gamma pN/4`$ marked flags for every string. For $P$ marks each fixed-string fiber meeting such a choice contains at least $`2^{\gamma pN/4}`$ choices. By the counting argument in [equation (10)](sampling.md#many-inputs-with-the-same-observations),

```math
 2^{P-1}\le 2^{Q+P-\gamma pN/4}.
 \qquad (21)
```

This proves $`Q=\Omega_\gamma(T)`$ with no ordinary cost assumption.

## Application to irreversible control with either sign

Allow $N-o(N)$ updates of the following form in any acyclic order,

```math
 y_i=(x_i\oplus y_{u(i)}\oplus c_i)
       \land \mathbf 1_{y_{v(i)}=b_i}.
 \qquad (22)
```

Each state serves once as a first and once as a second predecessor, apart from $o(N)$ defects with $o(N)$ incident exceptions. All constants and signs can vary. This is two arbitrary binary gates per update. Define $`r_j`$ to be the value required of $`y_j`$ by its unique use in the second role. Flag an update if its second predecessor has the wrong value, erasing the fresh bit. Whenever the following three updates are unflagged, namely $i$ and the two updates controlled by $i$ and by $u(i)$, the private bit is forced to equal

```math
 x_i=r_i\oplus r_{u(i)}\oplus c_i .
 \qquad (23)
```

Discard the $o(N)$ sites with missing roles. Some constant background disagrees with (23) at at least $`(N-o(N))/2`$ sites. Even after at most $T=o(N)$ changes, each remaining disagreement requires a flag among the three indicated updates. Each flag can be used at most three times by the two role counts. This gives the test above, including for [equation (17)](cuts.md#a-countermodel-to-three-structural-deductions). Thus $Q=o(T)$ cannot work for these updates even with scrambled addresses. The stronger [sampling bounds](../../reports/2026-12-27-093944-sampling.md) use additional hypotheses.

## A matching causal relaxation on all live words

Keep the exact projection catalogs $`P_i`$, absence handling, local output width $o(N)$ and exact decision. Allow one ordered reading of each raw bit. Each reader can pass the bit or output a constant based only on earlier readings and the answers. Require at least $N/3$ constant readings on **every** word and formal string. After cutting the queries, the local outputs can use only the readings and formal answers. All processing between readings and to form the local codes is free here. This gives the erasure test for every word by induction, so (20)–(21) apply. The construction below uses $Q=O(T)$ and keeps query arity $O(B)$, pins $O(QB)$ and depth $`O(n/\log n)`$. The missing price is precisely the physical ordinary DAG realizing the adaptive processing.

Work in one block in a fixed order. The [padded circuit count](../mag-oracle-incidence/incidence.md#a-probability-bound-for-any-fixed-difference) gives $`\log|P_i|\le H=6n^2\log n`$. Predict the majority of the next bit under the uniform catalog restricted to the **decoded** prefix. Fix ties in advance. Use threshold $`\tau=1/n`$. At an uncertain position, meaning minority mass at least $\tau$, always pass the raw bit. Otherwise pass the bit outside a specified mask and at masked positions give a constant reading and decode the prediction. A mask always has exactly $B/2$ positions. If the catalog becomes empty, use constant readings from that point on.

For any mask and any raw word, while the prefix remains nonempty each uncertain step reduces the candidate count by a factor at most $1-\tau$. There are therefore at most $`H/(-\log(1-\tau))+1=O(n^3\log n)=o(B)`$ such steps, including a possible final failure. At least $B/3$ readings are constant. This holds for even an incorrectly selected mask.

For a live word use the true prefix temporarily to define its exceptions. They are the positions with minority mass below $\tau$ at which the prediction is wrong. Each such step retains less than a $\tau$ fraction of the candidates. By multiplying the true conditional fractions, the number is at most $`K=\lceil H/\log n\rceil=O(n^2)`$. A uniform half mask avoids all these exceptions with probability at least $`3^{-K}`$ eventually, by multiplying the successive chances for the at most $K=o(B)$ forbidden positions to lie outside the mask. A menu of

```math
 \left\lceil 3^K(H+1)\right\rceil
 \qquad (24)
```

independent masks misses some live word with probability at most $`2^H\exp(-H-1)\lt1`$. Fix a successful menu. A membership bit and $O(s)$ bits naming a mask avoiding the word's exceptions are arbitrary queries on this block. On absence choose any mask and give the absence code. Unused names default to a valid mask. For a live word induction gives the true decoded prefix at every step. The uncertain readings are transmitted, and every masked omitted value is predicted correctly.

Use the free processor to output the exact live index or absence in $`\lceil H\rceil+2`$ bits. This costs total width $O(LH)=o(N)$. Group up to $n$ codes at each parent, with one query per parent output bit returning the exact concatenation index or absence and the root returning validity. Each query uses $`O(nH)=O(B)`$ pins. [The projection tree](../mag-oracle-incidence/incidence.md#exact-decision-and-query-accounting) proves correctness, also for rejected inputs, with $O(LH/n)=o(T)$ further answers. A single arbitrary language can reconstruct canonical catalogs and the first successful menu given node, mode and digit headers. These need $O(n)$ pins using two shared constants. There is no computational efficiency premise on that language.

This uses the majority prediction idea in [CHARGE's ordered pair relaxation](../mag-charge-hybrid/causal.md) at `0345c16cba57bc4415808b39d9eb3345cea0df74`. A fixed pair intercept loses information even when both positions are uncertain. Here the reader may always disclose an uncertain position, and a fixed menu masks many of the remaining positions. This distinction permits the bounded ratio. No implementation at $`2N+o(N)`$ ordinary gates follows. Conversely the example preserves the ordered erasures themselves and their validity for all completions of the flagged bits, so that premise alone cannot force divergence.
