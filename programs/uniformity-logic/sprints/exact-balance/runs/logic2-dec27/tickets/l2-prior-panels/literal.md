# Why separate bit reports do not supply a direct-product symbol

PRIOR · [decision](../../../../../../OBLIGATIONS.md) · paid adverse case for [the word-fraction comparison](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md)

## Source predicates at the literal width

Use the original [table syntax and inclusive clock](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) and set

```math
 \eta=1/2,\qquad \tau=1/256,\qquad n=256b,\qquad
 N=2^n,\qquad q=2^b,\qquad a=n+b .
```

Take the empty word prefix and the middle grid threshold $`i=q^6/2`$. At each length $`N\le r\lt 2N`$ each table accepts either every input or none through tick $`2^a`$. The fractions are zero or one, so there are no near labels at $i$. These six exact support predicates are used in [literal.py](literal.py). Write $A$ for the lengths congruent to zero modulo four and $B$ for the even lengths in the shell.

| Table | Support | Bits before alphabet padding |
|---|---|---:|
| `quarter` | $A$ | 167863 |
| `grow` | Add the class $`1\bmod q`$ to $A$ | 167869 |
| `grow2` | Add classes $`1,2\bmod q`$ to $A$ | 167875 |
| `swap` | In $A$ replace class $`0\bmod 2q`$ by $`1\bmod 2q`$ | 167858 |
| `half` | $B$ | 167875 |
| `exchange` | In $B$ make the same replacement as in `swap` | 167874 |

Thus `quarter` versus `grow` is a nested pair at distance $`1/q`$. The two exchange pairs have this same distance and common density $`1/4`$ or $`1/2`$. The second nested pair using `grow2` has distance $`2/q`$. The shell length is a multiple of $2q$.

**How the rows realize these lengths.** Each machine has 273 states, three one-sided tapes, five symbols initially and 582 rows. Counting the input rightwards, the second tape holds a little-endian binary counter. Symbols three and four mark its low digit at the origin. The other digits use one and two, and zero is blank. One row consumes the next letter. A carry through $j$ trailing ones needs at most $2j+2$ extra rows, including return to the marked origin. The total of these trailing run lengths over the first $r$ increments is $`\sum_{j\ge1}\lfloor r/2^j\rfloor\le r`$. The counter thus costs at most $5r$ transitions plus fixed initialization. Either input letter has the same effect on counting.

At the blank the machine scans the $n$ higher digits, marking tape three once per 256 digits. This gives exactly $b$ marks above the origin marker. Return to the low digit. Read $b$ bits against those marks, keeping the low two and whether bits two through $b-1$ are all zero. Inspect bit $b$ too. These statistics decide the listed predicates. Return sweeps and final decisions fit within $`4(n+3)`$ additional steps including initialization. No move crosses the left boundary. On the stated shells and for large $b$, $`5r+4(n+3)\lt2^{n+b}`$. The result depends only on length.

Take for instance $b=262144$, so $n=67108864$. Increasing the declared alphabet by the difference between $b$ and the printed width adds precisely that many unary header bits. Every table now has exactly $b$ bits, and no row tests or writes an extra symbol. The same padding is available for every larger $b$. The test works also for the unpadded, fixed descriptions. The computation of a shell's binary exponent is in the table behavior itself. No length-specific advice enters the rows.

## Adverse tuples and error sets

First consider the direct substitution that reads one product tuple as separately reported projections. For the example, let row $`z\in[0,N)`$ read the $2q$ input positions $`(z+j)\bmod N`$, $`0\le j\lt 2q`$. The length label for position $u$ is $N+u$. Every slot visits every label once. These are diagnostic projection tests. CLOCK uses different monotone trees.

Every tuple contains both changed residues for either exchange and two changes for `grow`. For `grow2` it contains four changes. Thus the two **whole-symbol** words disagree at every position in each example. Yet each slot separately has distance just $`1/q`$ or $`2/q`$. In the $8N$ query lengths repeat rows eight times exactly as in [equation (10)](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md#one-deterministic-recovery). For every slot report the second input's projected bit in all eight copies. Even under the first input the number of erroneous replies in each slot is at most $`16N/q`$, within the per-table $`2^{-36}`$ allowance for $`b\ge37`$. All eight-vote majorities preserve these wrong bits. Under the second input the same reports cost zero. The `grow2` pair precludes any unique decoder recovering both at strict error below $`1/q`$. This is ambiguity at the **report interface**. The descriptions themselves are visible in the actual problem, so this is no indistinguishability claim against an arbitrary machine.

Two versions of the obstruction distinguish exact and approximate tuple agreements.

1. In any family of projection slots that are individually permutations, a report from a different word at distance $`2/q`$ still meets every slot budget. Even a list cannot be assumed short from that promise alone. Against the all-zero report take $`q/2`$ possible words, each supported on one of $`q/2`$ disjoint blocks of size $`2N/q`$. Their pairwise distances are $`4/q`$. Any list reaching strict error below $`1/q`$ for all of them has at least $`q/2`$ entries. This last counting test is for arbitrary source strings.
2. Put an error at row $z$ in slot $j$ when $z+j$ is divisible by $`2^{36}`$. With both dimensions divisible by $`2^{36}`$, every slot and every tuple has error exactly $`2^{-36}`$. Hence there need be **no** tuple with error at most $`C/q`$ for a fixed $C$ and large $q$. Markov's inequality could give many tuples with small constant error. This would be too large for an inner accuracy requirement on the scale $`1/q`$. The pattern needs separate reports, as allowed here. It is a numerical test of a proposed implication from componentwise error rates.

## What fits and what must be charged

Use the [payload and branch bounds (11)–(12)](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md#paid-sizes-and-clocks) with the [literal movement loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md#description-charge) and [joint replay of a legal source history](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence). These are premises about previously proposed implementations.

* At the displayed example the literal query cap is $`\lfloor(n+3)/2\rfloor=33554433`$ bits. In the [original index calculation](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md#fitting-the-entire-family) the maximum depth is 76, the sum of arity exponents at most $4b$, and the extra coordinate width at most $`16b+4\cdot76\cdot27=4202512`$. Indeed even this bound leaves the evolving coordinate width below $`2^{27}`$, justifying all ceiling terms by induction. The schedule length uses seven bits, each arity exponent 21 bits, and the thresholds together at most $4b$ bits. This gives at most 5252691 address bits including the suffix.
* For a concrete envelope include two fields of $b$ bits each, two 19-bit lengths, a 27-bit exponent, a 55-bit self-delimited $n$, and $6b$ bits for $i-1$. The total payload bound is 7349963 bits. The loader's leading cost is less than $`5/2`$ times this number. Its additive term $`O(\sqrt P\log(P+2))`$ for payload length $P$ includes the fixed interpreter and auxiliary moves. Since its constant is unspecified, **the numerical comparison only prices the leading term** for a loaded query. The source table sizes above are exact. The full loaded bound is asymptotic, $`70b+o(n)`$ against $`(n+3)/2`$.
* Leaves are positive occurrences. Up to $`q^{20}`$ trials per occurrence cost $`q^{24}`$ trials per row. There is a separate $`q^{12}\mathrm{poly}(n+1)`$ tree-generation bound. With $`2^a=Nq`$, the branch charge is $`O(N^{1+25/256}\mathrm{poly}(n+1))`$, below the query deadline eventually. Choosing a different code requires both its address and a way of certifying the indexed output within that time. A representation of one attempted codeword in the decoder cannot give those bits to the verifier.
* Even granting **one complete tuple per row for free**, enumerating all ordered $k$-tuples with $k=2q$ would require $`N^{k-1}`$ panels of $N$ rows, or $`(k-1)n`$ address bits. This exceeds even the entire literal cap before loading. Allowing each of the eight repeated lengths to serve a different row would save at most three bits. This is a cost for listing every tuple. It places no limit on using a different set system.

## Easy schedules and replay

Keep the [one fixed image](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/prefix.md#image-and-batch) under the [compiler premise](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). On a candidate graph order test $`S(j)=2c(2j+4+(j+2)^d)^2`$ by exact division, square root and monotone inversion with the fixed $`c,d`$. Parse the binary numeral of $j$ as the leading one followed by the two length frames and the all-ones exponent. Detect the chosen description, shell and exponent and use the corresponding residue rule. This costs polynomial time in the binary length of the graph order, including reading the word frame. It gives the truth bit on these schedules despite the adverse projection behavior. No graph or list of histories is supplied. Outside this subfamily the procedure makes no prediction.

Run `python3 -B literal.py` in this directory. The parser round-trips each row table and its padding. There are 4,032 complete runs with the digit grouping period reduced to two, and 1,248 actual period-256 runs starting from the binary configuration **after** counting, for $`b=2,3,5,8`$. The exact-width run checks the serialized bit counts and the address arithmetic, with no full scan at that enormous length. The script also checks 28 small tuple cases, the repeated error counts and a reduced regular error pattern. The asymptotic behavior and transfer to the compiler use the hand arguments above.
