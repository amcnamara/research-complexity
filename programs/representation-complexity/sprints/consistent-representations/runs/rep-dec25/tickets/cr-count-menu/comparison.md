# Information in the chosen measurements

SYNTH · cr-count-menu · transfer test for MIX · candidate hand arguments

In both models let $R$ include all independent protocol coins, and let $A$ be the actual second list, **including** its length and any durations. Before measuring, $A$ must be determined by $R$ and the message. The final decision can still depend on both full records. A message cap of $b$ bits gives $`H_2(A\mid R)\le b+1`$ for variable strings. This applies even if many messages select one list. The target of estimation determines what further inference is possible.

## Exact count support

Let $S$ be uniform among the $k$-subsets of $`[2k]`$. For [independent thinned counts](converse.md), let $p$ denote average success with $`M=o(k\ln k)`$ expected rows. Even with no message cap, in bits,

```math
 I_2(S;A\mid R)\ge 2kp-o(k). \qquad (7)
```

Indeed, truncate at $`m=\lceil\sqrt{(1+M)k\ln k}\rceil`$, losing $`o(1)`$ success. Apply [the restored comparison (2)](converse.md#a-successful-record-has-to-test-many-sites-at-once) for each tape and average. By Markov, with probability at least $`p-o(1)`$ we have success without overrun and at most $`kN^{-1/6}`$ negatives below threshold. Call this event $G$. Given $`R,A`$ on $G$, the full list is determined and its qualifying family has log cardinality $`o(k)`$ uniformly, by (3)–(4) with this new exceptional count. This condition concerns the original second list on retained paths. For the entropy bound we may disclose the one bit $`\mathbf 1_G`$. Thus

```math
 H_2(S\mid A,R)\le 1+\Pr(G)o(k)+(1-\Pr(G))\log_2\binom{2k}{k}.
```

Independence of $S$ and $R$ proves (7). In particular, charging average information alone would lose a constant in the [worst-case message converse](converse.md#experiment-and-converse).

The coefficient at success $`2/3`$ is attainable. Use the [construction](construction.md) at the displayed saving scale. The number of missed certificates is a sum of independent indicators with variance at most $`a/48`$, so Chebyshev bounds the screening error by $`O(1/a)`$. The no-hit and residual errors are smaller by the displayed exponential and geometric estimates there. With public probability $`2/3+k^{-1/4}`$ run this procedure and otherwise use fixed empty lists and a default output. For large $k$ this succeeds on each support with probability at least $`2/3`$. Given the public choice the selected list costs no information on the empty branch, and at most $`2k`$ bits on the other. This attains $`4k/3+o(k)`$ bits of information at the requested row order. The hard message cap remains near $`2k`$ bits. Separately, the [rotation test](construction.md#what-does-the-second-designer-have-to-know) shows why high joint information does not imply accurate site marginals.

## Two physical pools with early cell disclosure

Use the [physical experiment](../cr-rounds/moments.md#model-and-physical-inputs) and [concealed blocks, (11)–(13)](../cr-rounds/lower.md) of MIX at `7ffde1e5db965ea69be7d7b0c58b1a3478b3367e`. The following deduction is conditional on those local estimates and the neighbor test there. It is separate from independent verification of that model.

The balanced partition into $d$ cells is given before measuring. Masses sum to one with cap $`n^{-1/2}`$ and unknown damping and efficiency as specified there. Two counts of a bipartition cost the chosen integer duration $`1\le t\le T`$ once. The target is simultaneous additive error at most $`\varepsilon`$ on every union of cells with success at least $`2/3`$ for every input and partition. Retain the parent range $`d\in10\mathbb N`$, $`10\le d\le n/4096`$, $`24\ln n\le T\le n`$, $`0\lt\varepsilon\le1/4096`$ and large $n$. Let $`x,y`$ bound the respective worst expected batch durations. Set

```math
 g=d/2,\quad u=\varepsilon/n,\quad B=d/(T^2u^3),\quad H=d/(Tu^2),\quad L=dB/n .
```

For a fixed partition, the prior has independent fair pair signs $`\sigma`$ and independent uniform five-subsets of nine-site blocks. Call the latter $Z$, with $`Z_j`$ the choices in pair $j$. In nats write $`I=I(Z;A\mid R,\sigma)`$. Then

```math
 1\ \le\ C\left(\frac{x+y}{B}+\frac{y I}{d B}\right),\qquad
 I\ \le\ \min\{Cux,(b+1)\ln 2\}. \qquad (8)
```

This prices dependence of the **measurements** on hidden arrangements, even if the message also conveys unrelated information. The second inequality follows from (13) of the parent by data processing, and from the message cap.

For the first inequality, use the parent's chain rule for squared Hellinger distance between neighbors with one sign reversed, including $Z$ for the analyst. Keep the same **full first record** at both endpoints when comparing conditional second laws. Use the arithmetic mean bound on the affinity weights and average over signs, relabeling the reversed endpoint. Only now take the expectation of the local bounds given $`A,R,\sigma`$. This order matters because the decoder sees the full first record.

Here are the details for arbitrary lengths. In a selected pool let $k$ count active sites, $`k_j`$ those from pair $j$, and $`w_j=k_j/k`$ with empty terms zero. Weight that occurrence by $`t w_j`$ and let $`C_j(A)`$ sum those weights over both pools of all second shots. The sum over pairs is at most twice the planned duration. For $`y\gt0`$ set $`r=Ky/g`$. On $`C_j(A)\gt r`$ charge two for the entire conditional squared distance. Averaging over the endpoint law and a uniform pair costs at most $`4/K`$.

For the other pairs use the second estimate in (11) of the parent. Its score $`V_j`$ sums $4$ on selected and $`-5`$ on remaining positions, negating the contribution of the second cell. Given a fixed pool, under a fresh prior draw of $`Z_j`$, $`\mathbb E\exp(V_j^2/(Ck_j))\le3`$ by the parent's bounded independent block estimate. Write $`D_j`$ for the divergence of the law of $`Z_j`$ given $`A,R,\sigma`$ from its prior. Comparing to the prior tilted by this exponential yields

```math
 \mathbb E[V_j^2/k_j\mid A,R,\sigma]\le C(\ln 3+D_j),\qquad
 \sum_j\mathbb E D_j\le I .
```

The sum bound follows by independence across pairs before seeing the list and conditional entropy subadditivity afterwards. The scores and charges at fixed $Z$ depend only on the selected pools and signs. Using $`(tu)^3\le tT^2u^3`$, (12) for the first batch and averaging over reversed pairs yields

```math
 \overline h^2
 \le Cx/B+4/K+C T^2u^3 r(1+I/g)
 \le 4/K+C_K\left((x+y)/B+y I/(dB)\right).
```

For $`y=0`$ only (12) is needed. The [neighbor test](../cr-rounds/lower.md#from-tests-to-duration) requires $`\overline h^2\gt1/64`$, giving (8) on choosing a large constant $K$.

In the strict saving regime $`d/n\to0`$ and $`Tu\to0`$, if total cost is $`O(\max(H,L))=o(B)`$, (8) forces

```math
 I=\Omega\!\left(\frac{dB}{\max(H,L)}\right)
   =\Omega\!\left(\min\left\{\frac{d}{Tu},n\right\}\right).
```

For instance, at $`d=10,T=n,\varepsilon=n^{-1/4}`$ this forces order at least $`n^{1/4}`$ in list information, hence also in bits. The latter necessity already appears independently in [MIX's fixed-menu maximum](../cr-feedback-bits/menu.md) at `0bd874deb2dbf78447792e3f525e878bd8151077`. In the branch $`L\ge H`$ with strict saving, the same calculation requires linear information in $n$. These are necessary conditions. They do not assert that such bit budgets attain the physical duration.

## Failed premise for an exact-support transfer

Hold the signs fixed and vary the five-subsets in **every** active block. Type A always contributes $`5\cdot12+4\cdot10=100`$ mass units and type B always contributes $`5\cdot10+4\cdot12=98`$. The whole target vector of cell totals and all union answers remain unchanged. Consequently the disjoint exact-output events used for (2) are unavailable for these hidden choices, even at zero tolerance. Charging one log likelihood cost per hidden position would be unjustified. The information bound in (8) uses the ability to select informative pools about the signs. It gives no decoder for the hidden arrangements and no matching upper bound for the two-pool bit problem.

## Relation to the recipient's separate analysis

MIX subsequently used [continuous imbalances](../cr-feedback-bits/angles.md) at `1d89f2f3a7bbf33feb3c8efc464b33eb7bea4ec2` to argue for a stronger $`\Omega(\sqrt n/(\ln n)^2)`$ bit requirement in the fixed ten-cell example. Their [coefficient code](../cr-feedback-bits/coding.md) at `ad8fa2f40031bf8bdde1dd88963e03f9fc2d4173` argues for an $`O(\sqrt n)`$ cap. These are the recipient's candidate results, independent of (7)–(8). In particular one should not infer the physical exponent from the concealed five-subsets alone.
