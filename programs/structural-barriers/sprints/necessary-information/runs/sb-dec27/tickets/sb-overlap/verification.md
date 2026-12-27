# Replay and scope of the checks

[Converse](converse.md) · [Order coupling](control.md)

From the repository root run the following.

```sh
ticket=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-overlap
python3 -B "$ticket/check.py"
python3 -B "$ticket/adaptive.py"
python3 -B "$ticket/formal.py"
python3 -B "$ticket/../sb-groups/check.py"
```

## Finite controls

[The first script](check.py) tests all eight physical error states, the single even column, the neighborhood identity for all mode and reconstruction locations at five thresholds, and the coupling in [the control](control.md). The constants $14/9$, $128/81$ and $46/27$ are computed from the block and signed masses by exact rational arithmetic.

[The second script](adaptive.py) exercises the distinction between (6) and (7). Use two groups and threshold one. Read $a$ twice in the first group. On replies $01$ skip the second group. Otherwise read one of its two bits twice, choosing $a$ or $b$ according to the second reply in the first group. Return for $b$ in the first group. The two-bit report combines replies from the two groups, using a fixed bit on the skipped branch. The script specifies the full decoding table. This deliberately small tree tests conditioning only and has no claimed accuracy.

There are 64 physical words, 16 possible pilot reply vectors and four pairs of subsequent flip flags. The second flag can serve either chosen bit since the choice precedes its use. It is unused on a skip. Enumerate all 4,096 cases, computing the actual report frequencies first. Independently enumerate the reference law for each possible report with input probabilities from the decoder and the product backward channel. For each reveal, accumulate integer joint weights before and after adding its true pair.

* In every history of positive actual probability the actual law ignoring the report equals the pilot posterior (6). Given the report, the reference law agrees with (7) exactly.
* Conditioning the actual pilot posterior on the report changes it in 2,432 of the 2,688 positive contexts counted with report and reveal rank. This detects the error of using (6) under the conditioning of (7).
* With natural logs, full divergence was $1.544695824$ nats. The initial exposure and the two successive reveals gave $0.380780381$, $0.562772929$ and $0.601142514$ nats. The script compares the unrounded chain rule to tolerance $`10^{-12}`$. The probability comparisons above use integers.

I replayed the [parent script](../sb-groups/check.py) at unchanged bytes from `ea7ba118a95a69a54b148fec1d39ac8b47ea1e11`. Its finite upper test for this triple at $`n=4096`$, $`\eta=1/20`$ uses $`516+817=1333`$ report bits of a $1618$ bit cap. It omits $1760$ positions, uses at most $115808$ reads, and bounds each error by $`210599/642208\lt1/3`$. The covering lists are certified by counting. See the [finite budget](../sb-groups/verification.md#a-finite-budget-under-the-original-contract).

## Formal coverage

The [driver](formal.py) checks the checkout and built sibling `../math` toolchains and pinned package revisions, following the [parent driver](../sb-groups/formal.py). I ran [Overlap.lean](Overlap.lean) with warnings as errors under Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Each of the five `#print axioms` calls reported only `propext`, `Classical.choice` and `Quot.sound`.

* `Overlap.neighbor` proves (9) after multiplication by $`p_0`$. The argument $t$ is the exceptional location relative to the mode, $`o\oplus J`$. The common factor $z$ includes the reciprocal of the normalizer. `signedDifference` sums the identity over a finite index. Even with unbounded pilot lengths one can collect the expectation into the finitely many triples of $w$, first label and $t$ by summing the marginal weights divided by their normalizers.
* `rootTerm` and `binaryBound` prove the square-root difference bound by binary relative entropy in (10) for positive probabilities below one. The two neighbor probabilities are interior by (6) and (7).
* `orderFloor` deduces a lower bound on the wrong-order probability $F$ from the signed difference equality. Let $A,B$ be the neighbor probabilities under $`\widetilde P`$ and $U,V$ their associated signed masses at the mode. The lemma assumes that $A,B$ are within `err` of $`p_1`$, that $U$ is at most $3F$ plus `drift`, and that $V$ is at least $1/9$ minus `drift`. It gives

```math
F\ge\frac1{27}-\frac{2\,\mathrm{err}/p_1+2\,\mathrm{drift}}{3}.
```

In (10)–(11), $`\mathrm{err}=O(\sqrt{\gamma p_1})`$ and $`\mathrm{drift}=O(\sqrt\gamma+\delta)`$. The maps from the probability model into these hypotheses are by hand. The chain rule under adaptive exposure, posterior loss estimates, hitting times, budget conversion, limiting argument and parent construction are also hand proofs. The author performed these checks. Independent review is pending.
