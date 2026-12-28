# Replay and scope of the checks

Run from the repository root with ordinary Python, assertions enabled.

```sh
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-hidden-pairs/control.py
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-hidden-pairs/cycles.py
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-hidden-pairs/formal.py
```

## Prediction record

The numerical forecast and adverse test were checkpointed before testing. The [frozen file](https://github.com/amcnamara/research-complexity/blob/ca93a087db6dbb33c7b72b65ee6a17337ec0d060/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-hidden-pairs/prediction.md) was submitted for publication before testing and landed after the publication queue advanced. Its SHA-256 was `1569b6a51764913c70d4d600f817b484fd94897e1b962f29516e5b697f041822`. The [current copy](prediction.md) changes only the destination of the known-pair link from `return.md` to `scale.md`. The score table was already at the specified pin. The later handback was not.

## Finite experiment in both directions

[The control](control.py) enumerates the matching and flip law on $`n=2,4,6,8`$ at $`p=1/16,1/4,1/2`$. It checks the weight distribution and the conditional matching probability for every compatible and incompatible labelling. At $`p=1/4`$, the count laws in [equation (1)](transport.md) give the following diagnostic values. Divergences and square roots here use floating point. Total variation is computed as a rational before display.

| $n$ | Divergence in nats | Total variation | Allowance in (5) |
|---:|---:|---:|---:|
| $2$ | $`0.562335145`$ | $`0.375`$ | $`0.530252367`$ |
| $4$ | $`0.712690681`$ | $`0.46875`$ | $`0.422105046`$ |
| $10$ | $`0.840130411`$ | $`0.499511719`$ | $`0.289850032`$ |
| $100$ | $`0.850423940`$ | $`0.500000000`$ | $`0.092218433`$ |
| $1000$ | $`0.846936801`$ | $`0.500000000`$ | $`0.029102179`$ |

The conditional test uses a small subexperiment with two independent fair top differences per ladder, one first vote each, and all remaining top differences zero. The top endpoint XOR is the XOR of the two fair differences. Use $`p=1/4`$, corresponding to $`\eta=2^{-10}`$. The two paid replies are independent fair bits and independent of the two noise bits. Couple those replies identically across worlds. It remains to couple the hint XOR the two paid replies. This reduced record is the flip XOR the two paid errors, whose parity has probability $`3/8`$ of being odd.

The test enumerates the conditional law of both true differences for every flip, hint and paid reply pair. For each choice of fresh edge it also checks the joint law of the first true difference and fresh reply under [the local posterior](simulation.md#why-the-observer-can-supply-the-rest-of-the-virtual-data). This avoids identifying a paid vote with an unknown truth.

Across ladders, let $a$ be the vector of reduced records. Stop if all zero. Otherwise purchase one fresh vote on ladder $`|a|\bmod n`$ using Hamming weight and zero-based indices, choosing the edge by XOR of the first and last record. The actions on the paired records can differ. Only the **virtual** choice is purchased. The test checks each first marginal, both conditional flip marginals at every coupled first pair, and both reconstructions by conditional sampling. Finally it restores the matching and checks the labelled joint law. All those comparisons are exact rational identities.

| $n$ | First pairs | Joint cases each way | Labelled cases | Mean charges | Probability lists differ |
|---:|---:|---:|---:|---:|---:|
| $2$ | $6$ | $36$ | $8$ | $`0.461280907`$ | $`0.023437500`$ |
| $4$ | $54$ | $2916$ | $192$ | $`0.717604265`$ | $`0.027154311`$ |

**Adverse order.** At two ladders first couple the flips, then copy the paid noise parities across the experiments. Given the all-zero independent reduced record, the independent probability of odd flip count is $`5/18`$. Also seeing an odd reduced record on the paired side would force that probability to one, since paired flips are even and the noise parities were shared. The event has positive mass. This coupling cannot be sampled at selection from the independent first record without changing the conditional law. The order in (3)–(4) prevents this issue.

## Matching information

[The cycle test](cycles.py) checks [equations (14)–(17)](visibility.md) on $`n=2,4,6,8`$. For each ordered pair of matchings and $`p=1/4,1/2`$ it sums the likelihood product under the independent law and checks the component formula exactly. It checks (16) at $`t=2,n,n+1`$. For no label, the partner of the first ladder and the full matching it checks the mixed second moment exactly and the logarithmic bounds numerically.

At eight ladders there are $`11025`$ ordered pairs. For $`p=1/4`$ the three average conditional divergences in nats are $`0.81897749`$, $`1.34403175`$ and $`2.24934058`$. At four ladders a single named partner already fixes the matching. These finite examples make no claim about a finite optimum. The $`o(n\ln n)`$ conclusion is a hand proof.

## Formal coverage

[The runner](formal.py) uses Lean 4.19.0 and the sibling `math` checkout, checks the package revisions against its manifest, and requires Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. In [HiddenPairs.lean](HiddenPairs.lean) the following five results pass with warnings as errors. Each `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound`.

* `restore` cancels a conditional denominator even for a zero-mass row.
* `replay` proves the finite joint law of the simulated records and flips from a coupling of first records and conditional couplings of flips having the specified one-sided marginals. Interchanging the two sides gives the reverse use.
* `average` derives a squared mean charge bound from a pointwise squared bound on histories.
* `charges` sums the two contributions over ladders in (4) using the divergence budget.
* `cover` checks the margin comparison for (9) and (10).

The finite formalization assumes the marginal identities, the conditional Pinsker bounds and the total divergence budget as applicable. The channel analysis, existence of the stated couplings, posterior and masking reduction, coding, asymptotic limits, cycle estimates and independent ladder prices are outside this formalization. The control separately replays the rational price brackets in [the pinned comparison](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/control.py) using its Git blob. No independent review is claimed.
