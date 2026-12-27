# Savings below four pins per position

The [sharp bound at a fixed deficit](upper.md) admits a refinement for smaller deficits. Two effects then matter. The number of parity buckets can stay large while the number of positions with just two prefix readings shrinks. Also, naming even a vanishing fraction of the raw wires as part of the interface can remove the list ambiguity.

## Cost with a marked set

Keep the notation of [the matching upper bound](upper.md). All assertions here use the same nonuniform one-language model with paid tags and an exact final answer on every input. Write $W$ for raw pins, $`W_{\rm total}`$ for all pins, and $`L=N/B`$. Take $`L\le p\le N`$, an integer. Mark any $p$ positions. Set $`D_*=p/L`$. For **every** nonempty catalog of log size at most $h$ in that bound, one can achieve

```math
 \begin{aligned}
 W&=4N-p-r,\qquad W_{\rm total}=W+O(hL),\\[0pt]
 Q&=O(L),\qquad A\le B,\qquad J\le(2+o(1))n/\log B,\\[0pt]
 b&\le (1+o(1))\frac{h}{n}\log D_* + O(h/n).
 \end{aligned}
 \qquad (1)
```

Here $r$ is the number of marked positions given their own paid identity queries. We may take $`r\le N^{1/3}`$ or increase it up to any $`O(L)`$ not exceeding $p$. The construction uses no raw taps at the interface. Every raw occurrence is counted even if the same bit supplies both stages.

**Marked part.** Use the [two-part graph](upper.md#two-extra-conditions-on-the-graph) on just the $p$ positions, keeping the original $`m=\lceil(1+n^{-1/3})L\rceil`$ buckets on **each** side. Removing positions only helps the maximum load and short-cycle estimates. The diameter proof for the projection onto these positions still applies, with $`K=\lceil (2+1/\log n)h/n\rceil`$, since the number of projected pairs is at most $`2^{2h}`$ and $m$ is unchanged. In the weighted estimate take $`\lambda=1/(4D_*)`$. Each term at weight $j$ is bounded by

```math
 \binom pj (j/m)^j \lambda^j\le (e/4)^j.
```

Choose a successful graph as before. Remove one edge per short cycle and optionally more edges, recording all $r$ removed bits individually. This only refines the label. The [diameter-pair argument](upper.md#a-diameter-bound-pays-half-the-exponent) gives $`b\le K+3+(K/2)\log(4D_*)`$ on projected positives. These calls cost $`2p-r`$ raw pins.

**Complement.** When nonempty use three independent assignments to $m$ buckets each, with one parity query per bucket. For pairs of positive projections differing on at least $K$ positions the first two assignments already suffice with high probability by the same diameter estimate. For $`2\le j\lt K`$ the expected number of missed supports of size $j$ is at most

```math
 \binom Nj (j/m)^{3j/2}
 \le \left(eN\sqrt{K}/m^{3/2}\right)^j .
```

The sum is $`o(1)`$ and no singleton is missed. Degrees fit by the original load estimate. Thus there exist choices identifying every positive complement, with exactly $`3(N-p)`$ raw pins. This is the degree-three detector argument from [the previous transfer](https://github.com/amcnamara/research-complexity/blob/ec67df9554aec0a443ba4244e83cde6ae84cb0be/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-sparse/transfer.md#nearby-pairs) with smaller buckets. No extra coordinate samples of the raw table are necessary. For exact counts even a singleton bucket uses a gate.

**Joining the records.** Pass the concatenation of both records and its short affine identifier, injective on the concatenated positive records. A fixed positive record now determines the complementary projection uniquely. Hence the marked list estimate bounds the full list. The circuit must check the concatenated record for validity, since two separately realizable projections need not coexist. Choose a common representative for each valid joint record.

In the suffix use disjoint chunks within each part. Check the **entire** complement directly against that representative by parallel chunk tests and AND. Injectivity on positives does not suffice to force agreement for negatives. For the marked part use the [supervisor's flag argument](https://github.com/amcnamara/research-complexity/blob/062e28b934dbd979a349f8a0d1d680cd782620d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.md#one-flag-per-block) with a uniform partition of the $p$ positions. In the placement bounds replace the number of positions in the denominators by $p$ and the chunk count by $`\lceil p/(B-c-2h-2)\rceil`$. The same upper bounds on the number of even sets apply, and $`\log p=n-O(\log n)`$. Thus both failure estimates still tend to zero. An accepted table agrees with the complement and has a uniquely determined marked difference from the representative. The final gate tests that joined table in the original catalog.

The two branches use exactly $N$ fresh raw pins. Each chunk takes $`O(h)`$ extra wires. Aggregating chunk checks and compressing and verifying the $`O(L)`$-bit joint record uses $`O(hL)`$ additional pins, including the headers and all repetitions. In detail, the smaller-scale detector has $`O(L)`$ leaf incidences and its dense forms use $`O(h L^{9/10})`$ incidences after padding by a constant factor. The flag measurements have $`O(hL)`$ leaves. Internal tree wires cost at most the number of tree gates in those trees. Even charging $`O(\log k)`$ repeated digit outputs on the count tree with $`k=\lceil16h/n\rceil`$ takes $`O(L\log^2 k)`$ data pins. There are $`O(L)`$ calls including the $`O(L)`$ initial buckets, each with $`O(n)`$ tag pins. All branches fit the same depth as [the three-pin construction](upper.md#accounting-after-the-refinement). This proves (1).

## Consequences at the square threshold

Let $`\sigma`$ be the requested saving from $`4N`$ and let $`\tau`$ bound optional raw taps as in [the lower bound](lower.md#model-and-transition). Use the paid square catalog with $`h=H+O(s)`$. The following refine the fixed-fraction result.

* **Strict raw cap.** Take $`p=N`$. Omitting the complement preserves the leading query count in [upper.md](upper.md) when $`r=o(L)`$. Even with no deliberate extra removals the raw count is at most $`3N`$. Thus the optimum at raw cap $`3N`$ is $`(8+o(1))n\log^2 n`$ bits. For any fixed $`C>0`$, take $`r=\lceil CL\rceil`$ and still use $`O(L)`$ calls. This attains the same list bound at raw cap $`3N-CL`$. With $`\tau=O(L)`$ the order of the possible raw saving below three is tight for any $`b=o(H)`$ by [the one-reader argument](lower.md#evaluating-the-tradeoff). This does not establish the strict **total** cap $`3N`$.
* **Vanishing raw savings below four.** Suppose $`\sigma=o(N)`$, $`\tau=o(\sigma)`$ and $`D_\sigma=\sigma/L\to\infty`$. By [the degree count (4)](lower.md#charging-the-suffix-and-counting-low-reader-degrees), a raw cap of $`4N-\sigma`$ forces $`m_2=\Omega(\sigma)`$. Apply [the packing estimate (9)](lower.md#evaluating-the-tradeoff) and take $`p=\lceil\sigma\rceil`$ in (1). The optimal list cost is $`\Theta(n\log n\log D_\sigma)`$. Moreover when $`D_\sigma/(n\log n)\to\infty`$, [the reader estimate (2)](coefficient.md) gives the sharp value

```math
 b_{\rm opt}=(2+o(1))n\log n\log D_\sigma.
 \qquad (2)
```

For example, $`\sigma=N/n^a`$ with fixed $`0\lt a\lt3`$ gives coefficient $`2(4-a)`$ in units of $`n\log^2 n`$. When $`\sigma=O(L)`$, instead mark $`p=\lceil L+\sigma\rceil`$ positions and remove all $p$ marked edges. This achieves zero list bits without any raw taps at the interface, with $`W=4N-2p`$.

* **Total cap.** Equation (2) also holds for total pins capped at $`4N-\sigma`$ if $`\sigma=o(N)`$, $`\tau=o(\sigma)`$ and $`\sigma=\Omega(HL)`$. Choose $`p=\lceil \sigma+C hL\rceil`$ for a sufficiently large fixed $C$ to absorb the extra pins of (1). Then $`\log D_*=\log D_\sigma+O(1)`$. This includes $`a=2`$ in the example. For smaller savings the raw bound need not price the repeated identifier wires accurately.
* **Why the tap count matters.** If only $`\tau=o(N)`$ is specified and the designer can choose it, every positive $`\sigma=o(N)`$ is attainable below $`4N`$ total pins with $`b=0`$. Take the same $`p=\lceil\sigma+C hL\rceil=o(N)`$ and name all $p$ marked raw wires to the suffix as taps in the interface. These are exactly the wires already feeding the marked chunk comparisons. Count every such occurrence. There are no duplicate reads needed to mark them. The complement record identifies each positive complement. The taps supply the rest, so the joint label is injective on positives. This observation depends on the convention that a raw tap is a wire to its consuming gate. The fixed-deficit theorem allows every choice of $`o(N)`$ taps.

## Dropping the carried affinity hypothesis

Move the interface of the [three-pin construction](upper.md) to just before its last call. Carry only the compressed record name, validity, saturated flag count and flag support measurements, in all $`O(H)`$ bits. On a positive, validity holds and the count is at most $k$. The name specifies the joint record and representative. The measurements specify the touched chunks. By the [two placement properties](https://github.com/amcnamara/research-complexity/blob/062e28b934dbd979a349f8a0d1d680cd782620d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.md#one-flag-per-block), these data determine the difference and hence the table. The last gate still makes the exact decision with no fresh raw pins.

Consequently allowing a nonlinear carried map gives **zero** list bits even at $`(3+o(1))N`$ total pins. This control is stronger than simply carrying the decision itself, which leaves the entire positive set in one list. The sharp lower bound permits nonlinear internal processing but needs affinity of every signal crossing the specified cut. No unrestricted decision lower bound of three follows.
