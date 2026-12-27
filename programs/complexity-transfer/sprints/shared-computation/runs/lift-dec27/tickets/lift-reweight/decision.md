# Reweighting a support with bounded projections

**Decision for the comparison obligation.** In the degree range $`0\lt \tau\le1`$ the answer is **no** for every fixed $`0\lt \delta\lt 1`$ and $`C\gt 1`$. There is a support on which **no** row law, even one discarding most of the rows, repairs the squared norm estimate. For each degree in the stated range a single positive polynomial works against every law at once.

There is a quantifier caveat. If $`\tau`$ has no upper bound, the literal answer is **yes** for the elementary reason that every squared norm ratio is at most $`2^N`$. Taking $`\tau=1+1/\epsilon`$ suffices even with the floor, and allows more than the dimension in the degree parameter. It supplies no small-degree input for the two-rail test.

## Strongest statement and first use

Fix $`\delta`$ as above and $`K=\lfloor\delta N\rfloor`$. For suitable positive constants $`a,c,\lambda,W,b_0`$ depending only on $`\delta`$ and each integer $`b_0\le b\le N/W`$, [threshold.md](threshold.md) constructs a uniform set $E$ of at most $`2^{K+O_\delta(b)}N^2`$ words with projection ratios between $`1-2^{-cb}`$ and $`1+2^{-cb}`$ for **every** pattern through order $K$. Simultaneously for each integer $`ab\le d\le N`$ a multilinear polynomial of degree at most $d$ has

```math
     \mathbb E_u P_d^2=1,\qquad \min_{x\in E} P_d(x)^2\ge2^{\lambda d}.
```

Take $u$ uniform on all words, $b$ a sufficiently large constant for the prescribed cap and $`0\lt \epsilon\lt \lambda`$. Every fixed positive degree fraction within the cube fails eventually on the same examples. Averaging the minimum under any candidate law proves the failure. The starting degree is of order $`1+\log(1/\theta)`$ for relative error $`\theta`$ with the logarithm within a sufficiently small linear range. The other direction follows from projected Parseval and the fourth norm estimate in that file. The constants at the transition need not match.

The [first proof](support.md) multiplies smooth random list densities across scales and trims words without a winning square score at any one scale. The [refinement](threshold.md) bounds the discarded mass **inside every prescription** by replacing just one factor of the product. A finite record of phases and cosine powers removes the initial dependence on ambient dimension. Polynomial majorants replace the sum of squares by a single positive polynomial. [Distance to exact laws](distance.md) shows more. For every exact $k$-wise uniform law with $`C_1 b\le k\le N`$, even a Hamming neighborhood of radius $`c_1\sqrt{kN}`$ around $E$ has probability at most $`2^{-c_2 k}`$, for suitable positive constants. This bounds ordinary acceptance after adaptive erasures on such inputs.

## What happens in the two-rail model?

* [Degrees and partition inequality](degrees.md) gives the minimax formulation and the homogeneous conversion. For small fixed positive erasure rates the row squared norm constant times the survival probability cannot be exponentially small through half the dimension, even after reweighting. For a suitable sparse example the full first error term is already too large at higher degrees. This holds for uniform fixed counts and independent stars. The disjunction accepting exactly when a member of $E$ is offered has exponentially rare acceptance even for a small linear budget of stars chosen after seeing the word.
* [Signed rectangle comparison](transport.md) gives a stronger obstruction at small fixed positive projection and erasure rates. For this disjunction and arbitrary row law the absolute signed rejection integral is at most a polynomial times the best legal rectangle constant on rejected columns, for every mask-independent diagonal Walsh kernel. Equation (3) there allows further mask dependence. A single adaptive tree reading $`q\le N/4`$ mask bits to select the whole low-degree weight array costs at most another $`2^{3q/2}`$. The last section of [threshold.md](threshold.md) combines this with two-sided inverse polynomial projection errors.
* The disjunction has exponential size. The general formula problem stays open. A proof using arbitrary masks beyond those restrictions or a matrix with off-diagonal terms would need a new argument. Nothing here converts the obstruction to a gate upper bound or discards the earlier positive comparison under additional symmetry. No gate or reuse claim is inferred.

## Verification and attribution

From the repository root run `bash programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-reweight/verify.sh`. [The script](verify.sh) uses Lean 4.19.0, with compiled mathlib available in the adjacent `math` checkout or at `MATH_PROJECT`. The four Lean files check fifteen local results with axioms contained in `propext`, `Classical.choice` and `Quot.sound`. The asymptotic results, concentration and transfer are hand arguments.

| Evidence | Local verification | Published revision |
|---|---|---|
| [Support](support.md) and [degrees](degrees.md) | [Witness.lean](Witness.lean), [finite.py](finite.py) with 128 projection ratios, 111 prefix probabilities, 29 homogeneous examples and 64 list pairs | `7e59495f38cdb5880e4c004eee12364c4c988241` |
| [Signed comparison](transport.md) | [Append.lean](Append.lean), [masks.py](masks.py) with 1536 changes and three exact legal rectangle constants | `e0dd0d2a50ffd83ee5681f9682abaf00e8201d11` |
| [Two-sided threshold](threshold.md) | [Trim.lean](Trim.lean), [phases.py](phases.py) with 5184 list-pattern pairs and 35 projected variances | `63f54ea7ed8404d89f1183a21d1f8b0f51225bcc` |
| [Robust separation](distance.md) | [Neighborhood.lean](Neighborhood.lean) checks the event bound under agreement of moments | `75e86111f450792688e5e3325551b92cc8b1da52` |

The supervisor supplied the simultaneous dual test. SYNTH supplies these constructions and transfers, building on the earlier SYNTH and MERGE comparisons. [Sources and limits](sources.md) distinguish the previously known mixture and event duality principles, sublinear-order counterexamples and different coupling statements. Candidate status only. Priority and independent review remain open.
