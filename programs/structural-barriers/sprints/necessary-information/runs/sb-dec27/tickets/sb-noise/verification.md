# Exact small test and scope of the formal check

[Prediction](prediction.md) at `3cb9e7d82b683b4ce2b9757bef19faa62a703b68` · [Hand argument](proof.md) at `750cfc90afb531a2b2f0edd208086e6e03715b42`

## Smallest matched comparison

Take $`L=k=2`$, $`m=4`$ and $`\delta=1/2`$. Write the coordinates as $`0,1,2,3`$. Keep all singletons. Add parities of pairs $`\{0,1\},\{2,3\}`$ for blocks, or $`\{0,1\},\{0,2\}`$ for the common core. The two costs in the first two columns count the **maximum** number of reads before disclosure. A fixed schedule can be randomized independently of the data. Both late constructions use a four-bit report. All read lower bounds allow the full transcript.

| Family | Adaptive | Fixed schedule | Question first, worst case | Optimal worst bias at the adaptive cap |
|---|---:|---:|---:|---:|
| Blocks | 7 | 8 | 4 | $`11/32`$ |
| Common core | 5 | 6 | 4 | $`27/80`$ |

Bias means twice the probability of a correct answer minus one. We need at least $`1/3`$ for every word and question. Run `python3 -B check.py` in this directory. The [program](check.py) uses only rational arithmetic and checks each upper bound on all 16 inputs and all flip strings. It integrates the independent fair tie coins exactly.

### Lower certificates

Use uniform input. For each coordinate keep the absolute difference $j$ between counts of its two replies. Its posterior bias is $`b(j)=(3^j-1)/(3^j+1)`$. At the next read of that coordinate the gap becomes $`j+1`$ with probability $`1/2+b(j)/4`$ and $`|j-1|`$ otherwise. At zero both moves give one. All other gaps stay fixed. This follows from the [product posterior](proof.md#from-an-adaptive-transcript-to-the-same-tolerances-for-every-question). The signs need not be discarded by the actual observer. They affect neither these transitions nor the optimal conditional bias for any parity.

At a leaf take the weighted mean of the products of biases on the tested sets. Recursively take the largest expected continuation value over all four choices of next coordinate. This is an upper bound for any randomized history-dependent observer by backward induction. Early stops can be padded and the extra data ignored. The weights are a prior on questions, independent of input and moves. For fixed schedules simply enumerate the four counts summing to the cap and use the product of the expected majority biases on each question. A random mixture obeys the same bound.

| Tested questions and relative weights | One fewer adaptive read | At the adaptive cap | Fixed at that same cap |
|---|---:|---:|---:|
| Both disjoint pairs equally | $`161/512`$ | $`11/32`$ | $`19/64`$ |
| Shared pairs and isolated singleton, weights $`2,2,1`$ | $`3/10`$ | $`27/80`$ | $`3/10`$ |
| One prescribed pair | $`1/4`$ | $`11/32`$ | $`11/32`$ |

The last row uses four as the cap. The omitted singleton constraints only weaken the lower tests. Every first-column bias is below $`1/3`$, as are the first two fixed-schedule bounds.

### Matching policies

Report coordinate majorities, resolving ties and unread coordinates with independent fair bits. No choice of address is revealed separately.

* **Blocks.** Choose a pair uniformly and read its first coordinate in rounds of two until the replies within a round agree or three rounds have elapsed. On agreement in the first round, read the partner three times and the other two coordinates once each. On agreement in the second round read all other coordinates once. On agreement in the third round read the partner once. After three disagreements read the first coordinate once more.
* **Common core.** Read the center twice. On agreement read all three others. On disagreement read the center once more and two other coordinates, omitting the isolated bit with probability $`13/15`$ and each leaf with probability $`1/15`$.
* **Fixed and early.** For each disjoint pair use three reads of one endpoint and one of its partner. For the shared case use three reads of the center and one of every other coordinate. When a single pair is given first use the four-read schedule for that pair and return its estimated parity. A known singleton takes just one read.

These exact costs illustrate the role of adaptation. The general theorem compares orders up to constants.

## Mechanical coverage

Run `python3 -B formal.py` here with the repository's sibling `math` checkout built. The [driver](formal.py) checks Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and each dependency revision against the sibling manifest. It runs Lean with warnings as errors.

In [Allocation.lean](Allocation.lean), `NoisyReport.allocation` takes a finite probability law on histories, biases in the unit interval, nonnegative absolute log odds with $`\exp(-\ell_i)\le 1-b_i`$, a bound $`c_i\ge\mathbb E[b_i\ell_i]`$, and $`\mathbb E\prod_{i\in S} b_i\ge 1-2\epsilon_S`$ with $`\epsilon_S\le 1/3`$. It proves the common tolerance constraint for that arbitrary question, including (2) and (3) of the hand argument. `NoisyReport.floor_cost` proves the $`1/9`$ lower bound given mean coordinate bias at least $`1/3`$. The axiom reports for both are `propext`, `Classical.choice` and `Quot.sound`.

Deriving the hypotheses from the experiment, including posterior factorization and the signed accounting in (1), uses a hand argument. The coding, asymptotics, optimal report comparison and the reasoning justifying the finite recursion also remain outside Lean. The replay and formalization are by the original investigator. Neither constitutes independent review.
