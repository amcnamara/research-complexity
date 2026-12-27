# Keeping genuine answers away from the threshold

ONLINE · Additional receiving test · [Literal prefixes](tiles.md) · [Uniform loading](loading.md)

After the original [SYNTH statement](../tape-synth-split/split.md) at `4c6461f711cbfba32c0c569660e43146856f762e`, the [shared-gate comparison](../tape-synth-split/shared.md#preserved-layers) at `8022936ed5902bd4629a7189916104751f54cf8c` protects further genuine answers. Those conditions can be imposed simultaneously with (8) and the elapsed time in (12), at the fixed power schedule. This note checks the slack needed by the literal addresses and simultaneous switches.

Keep $`m=2^h`$, $`s=\lfloor m^\nu\rfloor`$, $`\ell=\log_2 s`$, $`L=s\ell`$ and put

```math
\Delta=\left\lfloor s/\sqrt\ell\right\rfloor,\qquad
r=\lfloor\Delta/2\rfloor .
```

In addition to all the [coordinate and margin guarantees](tiles.md#precisely-which-circuit-information-is-preserved), the modified positive set $`A'`$ can satisfy

```math
Y_h(s-r)\subseteq A'\subseteq Y_h(s+\Delta).
\qquad (18)
```

Every changed word has both restricted costs strictly between $`(s+r)/2`$ and $s$ on **every** address bit. Every added word costs strictly more than $`s+r`$. Thus all genuine answers with one sufficiently small cofactor, and all sufficiently far from the threshold, survive. These assertions use actual minimum circuit costs.

## Reserving room for the machine's prefixes

Use the same [grid construction](tiles.md#building-a-population-of-genuine-tables) with the two budgets replaced by

```math
T=\lfloor 7\Delta/8\rfloor,\qquad U=\lfloor(s-\Delta)/2\rfloor .
```

Here $`D=1+b_h`$ is specifically the width from [(4)](sweeps.md#query-format). The overhead for writing arbitrary prefixes is $`O(Dh)=O(s/h)=o(\Delta)`$. For either grid budget $V$, the row and column and subset overheads are $`O(V/(\log V)^2)=o(\Delta)`$, and masks add $`O(h)=o(\Delta)`$. The two data counts are $`W=T\ell+O(s\log\ell)`$, $`P=U\ell+O(s\log\ell)`$, since $`\log_2 V=\ell+O(\log\ell)`$. The error is $`o(\Delta\ell)`$. This gives the following bounds after prefix overwrites.

| Word or restriction | Circuit upper bound |
| --- | --- |
| Matched full word | $`T+2U+o(\Delta)=s-\Delta/8+o(\Delta)`$ |
| Mixed full word | $`2T+2U+o(\Delta)=s+3\Delta/4+o(\Delta)`$ |
| Leading half | $`T+U+o(\Delta)=s/2+3\Delta/8+o(\Delta)`$ |
| Other single-coordinate half | $`2T+3U/2+o(\Delta)=3s/4+\Delta+o(\Delta)`$ |

The first row is strictly below $s$. The second is below $`s+\Delta`$. Both restricted bounds are strictly below $s$ for sufficiently large $h$.

## Excluding the newly protected cells

With original independent grid bits, use the following counts of visible independent bits **before** overwriting. The common-data pair is matched, while a mixed pair comes from independent triples. For either type the leading halves each expose $`W+P`$ bits. On any other split a matched half exposes $`W+P`$ and a mixed half $`2W+P`$, by recovering the two shared functions separately on their own leading branches. The original full word exposes $`W+2P`$ bits for a match and $`2W+2P`$ for a mixture.

By [(9)](tiles.md#building-a-population-of-genuine-tables), for costs $v$ between $`s/2`$ and $`2s`$ the logarithm of the count is at most $`v\ell+O(s)`$. Overwriting loses at most $`2D`$ bits. The differences between the visible bit counts and the forbidden log counts, including this loss and integer rounding, are at least

```math
\begin{aligned}
W+P-2D-(s+r)\ell/2-O(s)&=(1/8+o(1))\Delta\ell,\\[0pt]
W+2P-2D-(s-r)\ell-O(s)&=(3/8+o(1))\Delta\ell,\\[0pt]
2W+2P-2D-(s+r)\ell-O(s)&=(1/4+o(1))\Delta\ell .
\end{aligned}
```

The first excludes a cofactor of cost at most $`(s+r)/2`$ in either type, the second excludes a genuine matched cost at most $`s-r`$, and the third excludes a mixed cost at most $`s+r`$. Each failure has probability $`2^{-\Omega(\Delta\ell)}`$. Duplicates and protected entries have the previous exponentially small probabilities since $`P=\Theta(L)`$. The logarithm of the total number of trials in [the pool argument](tiles.md#simultaneous-control-of-every-address) is $`O(D+\log s+\log h)=o(\Delta\ell)`$. Hence one can still select the full pool for all addresses, use the same cost-matched partners and all the required switches. This proves (18) and leaves the [loading proof](loading.md) unchanged.

In particular for any deleted genuine positive, take any witness of size at most $s$. On any coordinate let $`R_0,R_1`$ be the two surviving sets of original gates after restriction and pruning. The two cofactor costs sum to more than $`s+r`$. But their sum is at most $`|R_0|+|R_1|\le s+|R_0\cap R_1|`$. Thus more than $r$ original gates survive on both sides, as in [SYNTH's overlap test](../tape-synth-split/shared.md#gates-shared-across-a-split). This protects any genuine positive having even one witness and one split with overlap at most $r$. Agreement still does not extend to the whole joint circuit predicate.
