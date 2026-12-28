# Verification boundaries

From the repository root run the following with assertions enabled.

```sh
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-split-pairs/control.py
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-split-pairs/padding.py
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-split-pairs/formal.py
```

## Numerical score

The [prospective record](prediction.md) is frozen at `bd059b14ed0722ca46c1c78295c822a57d8b362e`, SHA-256 `0e8d558979b6dbf93cb15d398cf57744a9e157b5dea000ce60ea7d4efb1b0d4d`. The first checkpoint and publication submission preceded testing.

[The price test](control.py) uses rational logarithm bounds from [the published score routine](https://github.com/amcnamara/research-complexity/blob/15b4630b3f43ce363f7a0a2f74e4962d93e08242/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/control.py). As in [the previous root check](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/verification.md#price-bracket-and-the-prediction), at $`y=0.149549612556387`$ both visible score differences have negative signs at the lower count and positive at the upper count. Their opposite monotonicities in $y$ on the stated branch bracket the simultaneous root. The independent root uses one sign comparison per end. The prices $v$ and $i$ lie above $`4.0996537743368`$ and $`4.1724557697703`$ respectively, each by less than $`10^{-13}`$. Both formulas in [equation (6)](converse.md) increase in each price. Squaring only positive quantities for the direct formula gives

```math
\begin{aligned}
4.1360547720535&\lt c_{\rm joint}\lt4.1360547720537,\\[0pt]
4.1442357096038&\lt c_{\rm dir}\lt4.1442357096041,\\[0pt]
0.0081809375501&\lt c_{\rm dir}-c_{\rm joint}\lt0.0081809375506.
\end{aligned}
```

Both intervals fall inside their respective forecasts. The strict direction survives separately. The rival equality fails. The signs certify the constants assuming the price derivation. They do not test optimality by simulation.

## Disclosure and conditional coverage

* The [range check](control.py) computes the alphabet size by taking the highest power of two at most $`n^{n/8}`$. It checks the two sum identities in (4), individual floors and packing inequalities at every multiple of eight through $512$. The small tables in [the coding proof](labels.md) give its results. The all-size conclusions also require the analytic estimates (2) and (5).
* An independent prefix enumeration at $8$ and $16$ vertices visits $35$ and $19305$ different direct records. It constructs the group and residue indices without using (4), verifies joint injectivity and checks every early value's endpoint set. These are the required early alphabets even where the given cap is too small. At $32$ the longest-run class has $2027025$ members with a late cap of $1048576$. Ranks on both sides of the first group boundary round-trip. A single first value per endpoint set would fail there.
* After direct first disclosure the uniform residual matching at $`q=6,12`$ has $15$ and $10395$ possibilities respectively. The enumeration verifies constant completion counts after the next $`q/6`$ pairs. For each prefix size compare the direct selection and the best $`q/6`$ marks for that matching, obtained by sorting edges by number of prefix endpoints. It checks the exact incident mean, the prefix success criterion and (11) with no excess marks. The maximum over prefix sizes of the mean score $`s-2r`$ is $`1/6`$ for both selection rules at both sizes. This is a coverage statistic. It gives no finite read optimum.
* [The informative padding check](padding.py) uses $`\delta=1/1024`$ in [equation (21)](timing.md#linear-extra-information-can-strictly-improve-the-price). At $`n=2048,4096,8192,16384`$ the extra designated vertex counts are $`1,3,6,12`$. Their subset descriptions need $`11,33,67,135`$ bits against $`50,101,202,404`$ whole bits available. The code checks two patterns of second endpoints and verifies that including the extra members does not change coverage success.

## Formal checks

[The runner](formal.py) requires Lean 4.19.0 and the sibling `math` checkout with built packages. It verifies all package revisions against the manifest and the Mathlib pin `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The runner follows [the earlier pinned build](https://github.com/amcnamara/research-complexity/blob/193ea2470b0ab15b91404410618a68988a428335/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partial-pairs/formal.py). [SplitPairs.lean](SplitPairs.lean) passes with warnings as errors.

* `positions` proves the two positions for a rank in a class are in range and recover it. `required` proves the integer lower bound per class. `packing` proves sufficiency of the aggregate range test with the rounding allowance in (3).
* `residual` derives the polynomial bound (12) from its three input inequalities. `combine` adds the early quarter in (13). `prices` checks the square and strict inequality in (6) assuming the visible price is lower.

The axiom reports for `positions` and `required` contain `propext` and `Quot.sound`. The others also use `Classical.choice`. The matching counts, relative entropy argument, conditional coupling, noisy-read estimates, asymptotics and timing controls are hand proofs. The checks were made by the author and supply no independent verdict.
