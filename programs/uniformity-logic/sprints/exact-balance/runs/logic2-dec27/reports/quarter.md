# Mean error at a quarter of corrupted reports

28 December 2026 · Supervisor receiving decision · [Decision obligation](../../../../../OBLIGATIONS.md)

**Retain the finite obstruction** in [SYNTH at a07adf14f](https://github.com/amcnamara/research-complexity/blob/a07adf14fbd8e78c59158ddd1fb21d152e135de1/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/limit.md). The published margin $`1/(4L)`$ and squared deviation bound $`5L^2/N`$ give the sufficient condition $`80ML^4\lt N`$ for $M$ maps. Coupling disjoint rows counts repeated indices, even if their values coincide. The published distance $`8/q`$ excludes mean error $`3/q`$ against both profiles. The earlier $`4/q`$ distance alone only excludes errors strictly below $`2/q`$ against both. Independent review is pending.

**Further consequence.** In this finite experiment the worst-case mean absolute error at corruption fraction $`1/4`$ is at least $`1/4-o(1)`$ on exactly balanced inputs. With an identity map available the limiting minimax error is exactly $`1/4`$. This applies even if the decoder can select maps adaptively from the fixed family. The proof only needs
```math
 L^3\log(M(N+1))=o(N).
 \qquad (1)
```
This permits larger families than the original finite bound in some regimes. Use either bound when applicable.

## Experiment and finite inequality

Take $N$ divisible by four. Use $M\ge1$ fixed maps from binary strings of length $N$ to binary strings of that length. Each output bit is monotone and depends on at most $L\ge1$ inputs. Each input occurs in at most $L$ rows within the map. Each map has eight copies of its output, with up to $2N$ wrong bits separately in its $8N$ reports. The decoder knows the maps and transcripts, and may return real numbers. Error is normalized $\ell_1$ distance. There is no further information about the input.

Let $d$ be an even integer with $`N/4\le d\lt N/2`$ and put $`r=1-2d/N`$. If
```math
 M(N+1)^3\exp\left(-\frac{Nr^2}{2L^3}\right)\lt1,
 \qquad (2)
```
there are two balanced strings at Hamming distance $d$ with a common legal transcript for **every** map. Therefore some input has mean absolute error at least $`d/(2N)=(1-r)/4`$. The same lower bound holds for worst-case expected error against these fixed transcripts, by averaging the triangle inequality over the decoder's coins.

## From independent draws to exact balance

Draw $N$ independent pairs of bits, each fair in both margins and with probability $d/N$ of differing. Their signs have correlation $`0\lt r\le1/2`$. If the squared mean of a sign row is $a$, the [monotone singleton estimate](https://github.com/amcnamara/research-complexity/blob/a07adf14fbd8e78c59158ddd1fb21d152e135de1/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/limit.md#independent-pairs-first) gives the row disagreement probability $p_i$ the bound
```math
 1-2p_i\ge a+r(1-a)^2/L\ge r/L.
```
After multiplication by $L$ the last surplus is $`a(L-2r)+ra^2\ge0`$.

Take a fixed map. The row disagreement indicators $H_i$ are functions of independent **pairs**, each pair used in at most $L$ indicators. Thus [Gavinsky, Lovett, Saks and Srinivasan, Theorem 1.1](https://arxiv.org/pdf/1205.1478#page=2) applies with read bound $L$. Here are the details for the required half threshold. For $u\gt1$, integrate one independent coordinate at a time, using Hölder with exponent $L$ on each affected factor and padding with ones. Each factor becomes its conditional $L$-norm over the integrated coordinates. Repeating gives
```math
 \mathbb E u^{\sum_i H_i}
 \le \prod_i (1-p_i+p_i u^L)^{1/L}
 \le (1-p+p u^L)^{N/L},
 \qquad p=N^{-1}\sum_i p_i .
```
The second inequality is arithmetic-geometric mean. For $p=0$ there is no disagreement. Otherwise choose $`u^L=(1-p)/p`$ and divide by $`u^{N/2}`$. The probability of at least half differing is bounded by
```math
 (4p(1-p))^{N/(2L)}
 \le (1-r^2/L^2)^{N/(2L)}
 \le \exp\left(-Nr^2/(2L^3)\right).
```

The counts of $00,01,10,11$ have integer expectations
```math
 \left((N-d)/2,\ d/2,\ d/2,\ (N-d)/2\right).
```
This count vector is a mode of the multinomial distribution. Indeed let $t$ be the target counts and $m$ any other counts. Moving one occurrence from $m_i\gt t_i$ to $m_j\lt t_j$ multiplies its probability by $`m_i t_j/((m_j+1)t_i)\gt1`$. There are at most $`(N+1)^3`$ count vectors. Exact target counts therefore have probability at least $`(N+1)^{-3}`$. By (2), the union of the bad events over the maps costs strictly less than this. A pair with the exact counts survives, proving both marginal balances and the specified distance. The concentration bound was applied before fixing the counts.

## Endpoint and interpretation

For each map with $h\lt N/2$ differing rows, use four repetitions from each side. This costs $`4h\lt2N`$ errors under each hypothesis. Fix this reply array once for the entire catalogue. Every adaptive sequence therefore has the same transcript on the two inputs. For single reports one can instead split the differing rows evenly, using at most $`\lceil h/2\rceil\le N/4`$ changes. For the grid comparison, binary profiles give the same input at every nonzero threshold through one. Include all column maps in $M$.

Under (1) take
```math
 r_*=\sqrt{\frac{2L^3}{N}\log(2M(N+1)^3)},\qquad
 d=2\left\lfloor N(1-r_*)/4\right\rfloor .
```
Eventually $`r_*\le r\lt r_*+4/N`$ and $`d\ge N/4`$, giving (2). For the [SYNTH family](https://github.com/amcnamara/research-complexity/blob/c5a41646321796ac34d94c608c593c3b151488f4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-tolerance/transfer.md#a-finite-map-calculation), even including all $q^6$ columns, $`\log M=O(\log N)`$ and $`L\le N^{4/128+o(1)}`$, so (1) holds. For the upper bound simply average the eight identity replies at each position. Its mean absolute error on a binary vector is exactly the fraction of wrong identity replies.

The shared transcript gives a lower bound at the quarter endpoint. It need not meet any one smaller fixed error bound. An actual CLOCK procedure can inspect a printed source and has uniform constraints across queries. We have produced neither two such literal sources nor one procedure implementing all the chosen errors. The general decision question stays open.

[Quarter.lean](Quarter.lean) checks the variable row margin given the Fourier bound, the scalar probability base, the two-error inequality and the midpoint arithmetic. These and the four pinned SYNTH declarations passed Lean 4.19.0 at trust zero with warnings as errors. [quarter.py](quarter.py) uses the pinned monotone function enumerator and checks 985 row comparisons, 256 joint types and 192 products with overlapping reads. Run `python3 -B quarter.py` here. The original `limit.py` replay also passed. The probabilistic reasoning and asymptotics are hand proofs. No priority claim.
