# Which joint rank comparisons survive erasure averaging?

**MINIMALITY · decoder · candidate · partial resolution.** For the binary model I obtain several sufficient hypotheses for the erasure average and an exact boundary for the claim on every fixed pattern. The sign of the erasure average with unrestricted parameters remains open here. No averaged counterexample emerged.

## The two laws

Take $N\ge K\ge1$ and $L\ge3$. The transmitter uses one list of $N$ independent uniform rows of $K$ bits each. Receiver $j$ sees each position with probability $p_j$, independently across receivers and transmissions and independently of all values. Write $T$ for the probability that every receiver spans. Write $R$ for the probability with exactly the same counts and intersection law, drawing the all-receiver rows once and all other occurrences independently. In particular a row seen by all but one of the receivers is redrawn separately for its recipients. This is the comparison in [Tsimbalo, Tassi and Piechocki, v3, Theorem 3.1, (17)](https://arxiv.org/pdf/1709.05477v3#page=5).

The success criterion is exact simultaneous full rank. The shared experiment uses $NK$ independent fair bits for the rows. Given counts $m_j$ and common count $\mu$, the comparison law uses $K(\mu+\sum_j(m_j-\mu))$ such bits. Both have $N$ transmission positions, the same observations of positions and no feedback. Auxiliary marks used in a proof do not enter either communication model.

## What is proved

Any one row of the table suffices for $T\ge R$. In statements conditional on counts, the sets of positions are independently uniform of the specified sizes. Such a statement implies the erasure comparison for all probabilities by averaging. The common count remains random unless the masks themselves are fixed.

| Sufficient condition | Scope and evidence |
|---|---|
| $K=1$, $L\le5$ or $N\le K+1$ | [Sharp boundary for all fixed patterns](five.md). Exactly these regimes guarantee the inequality at every fixed binary pattern. The proof also works with arbitrary many receivers if each row reaches at most two or misses at most two. |
| At most five receivers can miss | Drop deterministic full-set receivers, then apply [the fixed-pattern result](five.md#checks-and-a-consequence-for-the-averaged-problem). |
| At most two distinct values of $p_j$ strictly between zero and one | [Two channel types](channels.md), with arbitrary group sizes and perfect channels. Even two arbitrary independent mask laws suffice for the weak comparison. |
| $K\le3$ | [Counting on hyperplanes](promotion.md) for all counts. [A direct plane argument](ordered.md) also works over any finite field. |
| $N-K\le3$ | [Two counts and coloop coordinates](responses.md) for all counts. More generally, delete one minimum, discard all remaining $N,N-1$ and require at most two values left. |
| $N\le12$ | [Computer-assisted comparison](finite.md) for all counts and all numbers of receivers, using the preceding hand proofs and 142015 exact profiles. |
| $N\ge 2^{32}L^2(K+L)^2$ | [Uniform polynomial budget](uniform.md) for all counts, with a smaller implicit threshold in (1) there. This includes probabilities approaching zero or one with $N$. |
| $N(\min_j p_j)^2\ge32(K+4\log_2 L+26)$ | [Large-budget estimate](tails.md) with no upper cutoff on the probabilities. For interior channels the [leading difference and error](asymptotic.md) identify a gain from pairs missing the same direction. |

If any $p_j=0$, both probabilities vanish. If $N=K$ or at most one receiver can miss, the common rows decide both events. In the two-channel and large-budget theorems all other cases are strict. In particular the equal-channel case is settled with the actual common-row redraw.

## Why these distinctions matter

The [parent obstruction](../sb-volume/decoder.md#the-fixed-pattern-product-inequality-fails) at `ac8651399a47642063aac504e54cbd8fb1a58969` requests the six different pairs of four binary rows in dimension two. Its actual probability is zero and the redraw gives $729/262144$. Average instead over all 43746 patterns with the very same six counts and common count zero. The [true conditional mean](fibers.md) is $24489/466624$, now strictly larger than the redraw. The [source audit](prior.md) locates the failed conditional correlation argument and distinguishes it from the still-open general average. The source already states the unrestricted comparison. No independent priority conclusion follows.

For five receivers the outside rows at a pivot, after splitting two-recipient rows, can each be missed by only one further receiver. This gives a [direct sum of domain subspaces](five.md#removing-a-receiver), reducing the comparison to pairs of rank tests and a common image. With six users the disjointness can fail. The six-pair pattern extends to every larger dimension, count of receivers and number of positions in the negative range of the fixed-pattern theorem.

For the average the useful intermediate experiment shares every position of one **minimum-count center** and redraws other occurrences privately. Its probability $S$ satisfies $S\ge R$ on each mask tuple by [a change of measure at the center](center.md). The inequality $T\ge S$ need only hold after averaging. Random independent marks break count ties while preserving independence and identical conditional laws within each group. [Two groups](channels.md) are enough for the covariance and power estimates. This is stronger than comparing with the product of single-user probabilities.

A different [row-by-row argument](uniform.md#how-a-single-shared-row-can-lose) identifies an odd minimal dependence as necessary for a negative increment. Under random masks of fixed sizes, meetings of all its receivers cost more powers of the inverse transmission count than a favorable two-receiver meeting. Keeping the success probabilities of disjoint receivers in the comparison gives a polynomial threshold uniform in the channel probabilities.

## Remaining decision

The first uncovered range can have $K\ge4$, $N\ge13$, $N-K\ge4$, at least six imperfect receivers and at least three distinct interior probabilities. Both sufficient budget estimates must fail. These conditions describe what is left by the results, without asserting a counterexample there.

One precise sufficient target is (1) in [the one-row comparison](responses.md#one-fresh-row) on a spanning prefix, for arbitrary lists of counts. A weaker target for the original problem uses only products of the responses mixed by the independently truncated binomial laws in [the random tie argument](channels.md#choose-a-center-without-destroying-identical-laws). The stronger coefficient order and even the reciprocal test **fail** at $K=5,N=71$ on a realizable prefix. [That example](obstruction.md) has a positive product comparison for every count list by two successive scalar comparisons. Test the product itself or sum signed increments over masks. A failure of a local sufficient test alone would not decide (17).

For the [decoder obligation](../../../../../../OBLIGATIONS.md), the result identifies when random requests remove a fixed shared-reader obstruction for this linear reliability statistic. It gives no construction of a deterministic common decoder optimized across first-message partitions. The fixed-pattern obstruction remains available on that side. No transfer to arbitrary decoders, bit-optimality conclusion or complexity class consequence is claimed. A separate review should check the direct-sum proof and the two-channel argument first. Further investigation of (17) should focus on the unrestricted product or the averaged losses.

## Evidence and replay

These are hand proofs except for the stated finite ranges and the following local formal lemmas. No independent CHECK is claimed. Run the Python scripts with `python3 -B` from this directory. No external data or random seeds are required.

| Checks | What is replayed |
|---|---|
| [counts.py](counts.py), [channels.py](channels.py) | Exact counts and common-count inversion, unequal erasures, endpoints, direct ordered matrices and the three-law comparison with random ties. The smaller grid has 4675 positive and 2663 equal conditional differences. |
| [patterns.py](patterns.py), [five.py](five.py) | Fixed-mask tables, the five-receiver boundary, the six-receiver failures and the two-projection test. |
| [order.py](order.py), [response.py](response.py), [promotion.py](promotion.py) | Plane formula, reversal of scalar order, direct response spectra, grouped counts and zero padding. |
| [obstruction.py](obstruction.py), [finite.py](finite.py) | Exact failures of stronger tests, the finite sufficient inequalities and the unpruned control via `python3 -B finite.py 9 --unpruned`. |
| [tails.py](tails.py), [uniform.py](uniform.py) | Pair covariance, rank jumps, loss terms, hypergeometric estimates, first-position gains and constants. |

[Flag.lean](Flag.lean) and [Five.lean](Five.lean) cover simultaneous enlargement on a flag and the separate complements. [Center.lean](Center.lean), [Ordered.lean](Ordered.lean), [Powers.lean](Powers.lean) and [Spectrum.lean](Spectrum.lean) cover the finite covariance, product, mixed power and reciprocal Fourier steps. [Tails.lean](Tails.lean) treats overcounting, an extension inequality and the tilted probability identities. [Loss.lean](Loss.lean) extracts the minimal inconsistent family. The Lean checks use the pinned project toolchain with `--trust=0 -DwarningAsError=true`. The printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The full probability arguments, enumeration and passage to the erasure theorem have no end-to-end formalization.

For Lean replay set `ticket` to the absolute path of this directory and run from the checkout root with the project's adjacent math dependencies built.

```sh
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in "$ticket"/*.lean
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file" || exit 1
  done
)
```
