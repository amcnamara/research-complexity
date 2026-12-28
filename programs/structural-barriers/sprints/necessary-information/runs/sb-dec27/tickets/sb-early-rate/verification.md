# Checks and dependencies

Run at the repository root with Python assertions enabled.

```sh
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-rate/control.py
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-rate/adverse.py
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-rate/formal.py
```

The [prospective record](prediction.md) was checkpointed and submitted before the new tests. The frozen commit is `e892db406e8ca06894c4403e0c6f6412535c26ff` with file SHA-256 `28be8576d92900fa590c20e0b872e8648bc60c6bc7d1c799f8448a7ec3b1a203`. Prior exposure includes the random exact-cover heuristic at rates strictly above the boundary. The boundary rule allowing two crossings and the converse for arbitrary labels were tested after freezing.

## Hitting and indexing

[The cover test](control.py) enumerates all $105$ matchings and $70$ halves on eight vertices. A fixed half has zero, two or four crossing edges in $9$, $72$ and $24$ matchings respectively. Each matching hits $54$ halves with at most two crossings. The expected number of missed matchings for $16$ independent uniform halves is $`105(16/70)^{16}\lt1`$ with the relaxed rule and $`105(64/70)^{16}\gt1`$ for closure alone. These compare the two sampling tests.

The same enumeration ranks every incident record and checks the inverse on each hit. For every half there are three closed records with three possible completions each and $72$ records with two crossings and one completion each. This needs seven bits, exceeding the available two late bits at that size. The hitting argument and the late alphabet check are separate.

The code checks [the probability recurrence](cover.md#the-probability-of-closure) up to $`j=256`$ and the exact alphabets at every multiple of eight through $1024$. It subtracts one from the integer bit length of $`n^{n/8}`$ and doubles the result to obtain $`T`$. The table compares late bits for $`s=n/2`$ with the bits needed to enumerate **all** records (5).

| Ladders | Early bits | Late bits | Bits for all records |
|---:|---:|---:|---:|
| $8$ | $4$ | $2$ | $7$ |
| $160$ | $80$ | $212$ | $214$ |
| $168$ | $84$ | $226$ | $227$ |
| $176$ | $88$ | $240$ | $240$ |
| $184$ | $92$ | $254$ | $253$ |
| $192$ | $96$ | $268$ | $267$ |
| $256$ | $128$ | $384$ | $377$ |
| $512$ | $256$ | $896$ | $863$ |

For $`n=176,192,256,512`$ six ranks include the extremes and both sides of the change from internal pairs to two crossings. Their decoded records are disjoint pairs covering the given half with zero or two extra endpoints. Each re-encodes to its original value. With the largest possible early half index the script shifts every possible number of late bits forward and checks both floors and the recovered indices. The cover for large sizes is proved by counting. It need not be stored or generated in this free-description model.

## Fractional first designs and randomized labels

[The adverse test](adverse.py) uses all $`3^8=6561`$ vectors in $`\{0,1/2,1\}^8`$ against the same eight-vertex incidence relation. For each vector compute all $70$ distances to half indicators and the minimum over the six choices for each matching. At each of nine radii from zero to four by halves check the union bound directly by counting. Test [the product inequality (22)](adverse.md) at $`t=1/4`$ using integers scaled by $`4^8`$. The complete cube product is maximal at precisely the $256$ binary centres. All $59049$ radius checks pass.

A separate test uses $`r=1/8`$, one early bit and five late bits. Given a matching with $k$ edges across the first half, output one early with probability $`(1+k)/8`$. Both early values have full support on matchings and the probability of one is $`23/56`$. The designs use

```math
u(0)=(1,1,1,1,0,0,0,0),\qquad
u(1)=(1/2,0,1,1/2,0,1,1/2,1/2).
```

For each matching and early value select the closest closed half, breaking ties lexicographically on indicators. Encode that half by its rank within the early cell. The two late ranges have $19$ and $27$ values. The mean normalized distance is $`9/32`$. This tests a legal joint label channel and the geometry of the converse. It does not purport to implement a low-cost ladder protocol.

| Quantity | Bits, rounded |
|---|---:|
| $`I(M;Y)`$ | $4.090134586$ |
| $`I(M;A)`$ | $0.057657401$ |
| $`H(A)`$ | $0.976874013$ |
| $`H(Y\mid A)`$ | $4.142534594$ |

All inequalities are checked exactly. For a table of integer masses $`w_j`$ summing to $b$, use $`2^{bH}=b^b/\prod_j w_j^{w_j}`$. Ratios implement conditional entropy and mutual information. Square the conditional entropy power to compare it with the binary entropy of the doubled distance counts. Logarithms in machine precision are used only to display the table.

## Read price

The [adverse test](adverse.py) uses the sign function from the [pinned rational test](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/control.py) from Git. It checks the signs at both endpoints for the two roots as in [the earlier comparison](https://github.com/amcnamara/research-complexity/blob/c16948413befcca621a9553acb2f3bc4af04d99c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-split-pairs/verification.md#numerical-score). The lower endpoints for $v$ and $i$ are $`4.0996537743368`$ and $`4.1724557697703`$, both with interval width $`10^{-13}`$. Their mean obeys $`4.1360547720535\lt C\lt4.1360547720537`$. Subtraction with the adverse endpoints gives the gap check for $`r=0.49`$. The score test depends on the derivation of the two thresholds.

## Lean

[The runner](formal.py) follows [the previous build](https://github.com/amcnamara/research-complexity/blob/c16948413befcca621a9553acb2f3bc4af04d99c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-split-pairs/formal.py) and requires Lean 4.19.0 with built libraries in the sibling `math` checkout. It verifies all dependency revisions against the manifest and the Mathlib pin `c44e0c8ee63ca166450922a373c7409c5d26b00b`. [EarlyRate.lean](EarlyRate.lean) passes with warnings as errors. The seven axiom reports use only `propext`, `Classical.choice` and `Quot.sound`.

* `ratio_step` derives (2) using the central binomial recurrence. `closure` proves $`1\le R_j\lt2`$ by a separate induction with upper invariant $`R_j\le2-1/(4j+1)`$.
* `twoCrossings` checks the two different counting factors in (3) and (5) assuming the matching-count recursion. `slackStep` proves the polynomial times exponential bound in (6) decreases beyond $64$.
* `repair` and `totalRepair` prove the coordinate and summed costs in (12) given binary indicators, weights in the unit interval, repaired size and the count of deleted endpoints.
* `mixedEntropy` proves the entropy comparison at (15) by concavity and symmetry. The formal statement uses natural entropy, which differs by a positive constant factor from the bits convention.

The combinatorial interpretation of the counts, existence of the covering family, conditional refinement, simulation, read charges, coding protocol, chain rules, averaging and limits remain hand arguments. These are author checks. Priority and independent review are open.
