# Search and verification record

**Question.** Which earlier results give [the finite comparison](comparison.md) or a lower bound uniform in every sufficiently small positive perturbation? The assigned bytes are [the 07:53 report](https://github.com/amcnamara/research-complexity/blob/ff6899888e36814958d2dd2fe5b50cc579904cb4/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-075327-hamming.md). The comparison is against that version. The results below have no independent CHECK status from this search.

## Internal evidence

On 30 December 2026 I searched the program, historical, papers and public collections by terms and vectors, then checked the linked files and repeated the search against published work. Terms included Hamming distance, nonnegative rank, support, perturbation, separation complexity, positive summand, signed slack, shared factorization and their variants. The local history also contains unrelated Hamming and parity problems. I used the original evidence where available.

* The [finite probe report](../../reports/2026-12-30-073827-paired-probes.md) at `eccffdfb6` and [variation argument](../dense-mixtures/variation.md) at `c6ba03cbc` supply the earlier optimizer and supported-map context. The [cyclic argument](../../reports/2026-12-30-073827-cyclic-correlation.md) and [small subgroup proof](../tree-complement-prior/symmetry.md) already use the alternating stabilizer method.
* The [earlier parity shifts](https://github.com/amcnamara/research-complexity/blob/fc9bf87576c14670cd93f5d9fbb7410968206995/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-shift/parity.md) concern every positive subtraction up to one on odd versus even strings. [Affine-word costs](https://github.com/amcnamara/research-complexity/blob/4d94636c023e267f8c3f582a5a15621a51f85395/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/transfer.md) already include the unit parity payment and a common square residual. In this run [partial pairs](../../reports/2026-12-30-080827-partial-pairs.md) at `9516802e9` pays full distance while keeping signed coefficients only across classes.
* [Hamming width](../hamming-width/completion.md) at `23f6e5444` already proves a two-sided completion and a simultaneous Boolean vector comparison for (3). The [edit consequence](completions.md) here uses only a one-sided feasibility system and also interpolates the sign-table rows. [Binary packing](../../reports/2026-12-30-082327-binary-packing.md) at `3d09dd076` bounds approximate rank after projecting out affine bits. The [rate argument](codes.md) charges total positions. [One common payment](../hamming-width/rank.md) at `9c6aaa587` uses and strengthens the earlier [separate-support comparison](parity.md) at `1dbc1111d`. The stronger argument covers arbitrary adaptive real masks on a single list of supports. These internal calculations document overlap. External priority remains open.

## Literature and versions

I checked primary statements at the locators in the notes, including the 2020 journal copy of Hrubeš, the 2023 journal copy of Hrubeš and Talebanfard, the 2024 conference text of *Hard Submatrices*, the 1977 published coding bound, and the December v1 texts of Pelleriti and Pokutta, Bergamo, and Polishchuk and Ryan. The last three are preprints. The coding argument proves the finite-field input directly. The subgroup citation is the stated version of Dixon–Mortimer in Dawar and Wilsenach. I did not check the book independently.

The [local academic graph](https://github.com/amcnamara/research-complexity/blob/ff6899888e36814958d2dd2fe5b50cc579904cb4/graph/knowledge/README.md#academic-graph) included arXiv release 316 and updates through 29 December, the 10 November S2AG CS v2 snapshot and July Crossref links. I searched titles and abstracts and looked up both endpoints of the citation table using arXiv and DOI matches, with a separate search of citing DOI to cited arXiv links. Four overlapping batches yielded 630 distinct incoming and 214 outgoing seed-neighbor pairs with paper metadata in the CS table. The counts include unrelated hits. I screened nearby titles and followed the primary leads. The CS table restricts citing years to 2020 onward. Some earlier seeds have only incoming matches. December papers lack contemporary citation coverage.

| Search area | Identifiers used to follow editions and references |
|---|---|
| Perturbation and separation | [Hrubeš](https://doi.org/10.1007/s00037-020-00196-6), [CCC](https://doi.org/10.4230/LIPIcs.CCC.2024.13) and [2025 journal record](https://doi.org/10.1007/s00037-025-00269-4), [2105.11996](https://doi.org/10.1007/s00454-022-00419-3), [1010.3566](https://doi.org/10.1137/110825455), [1902.02868](https://doi.org/10.1137/19M1279472), [ITCS](https://doi.org/10.4230/LIPIcs.ITCS.2022.69), 2611.01055 |
| Ranks and lifts | [1204.0957](https://doi.org/10.1287/moor.2014.0694), [1404.3240](https://doi.org/10.1007/s10107-015-0937-7), [1408.0807](https://doi.org/10.1016/j.dam.2019.03.016), 1911.01541, 2610.15909, 2612.35578, [common information](https://doi.org/10.1007/s00453-016-0132-0) |
| Label symmetry and invariant subspaces | [0911.3712](https://doi.org/10.1137/110839813), [0912.3446](https://doi.org/10.1287/moor.2014.0659), 1401.1125, 2002.06451, [2107.10986 conference](https://doi.org/10.4230/LIPIcs.ITCS.2022.52) and [journal record](https://doi.org/10.1145/3836760), [2107.08085](https://doi.org/10.4310/PAMQ.2023.v19.n4.a10), 2612.00906 |
| Code bounds | [Plotkin](https://doi.org/10.1109/TIT.1960.1057584), [Delsarte](https://doi.org/10.1016/0097-3165(78)90015-8), [McEliece et al.](https://doi.org/10.1109/TIT.1977.1055688), 1904.05813, 2303.16619 |

I also searched the web for corrections, alternative editions and recent papers on strict nonnegative rank, positive shifts, signed perturbations, Hamming matrices, invariant support, rank under relabeling and virtual lifts. [Sergeev, v1](https://arxiv.org/abs/2607.27014) addresses covering rank. The [Shitov publisher abstract](https://doi.org/10.1016/j.aam.2025.102916) concerns a rank-two question over Puiseux series. I did not inspect that full paper. The ECCC page for report 2019/034 returned a temporary outage. I used the author's journal PDF. I did not compare all publisher proofs line by line with the listed arXiv or conference versions. The shared citation queue reported throttling, so I left pending requests and retries alone. Index gaps, missing late citations and unindexed releases leave priority open.

## Verification boundary

The three local Lean files contain finite auxiliary proofs. Run from the checkout root with the existing toolchain and dependencies.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/hamming-prior
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Support Parity Completions
  do
    "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Codes](codes.md#exact-margin), [parity](parity.md#sharpness-and-scope) and [completions](completions.md#counting-the-edits) specify the statements checked. The exact mixed-moment variant, the assembled width and edit estimates, [the limiting certificate calculation](limits.md) and the use of the cited papers remain mathematical arguments on paper.
