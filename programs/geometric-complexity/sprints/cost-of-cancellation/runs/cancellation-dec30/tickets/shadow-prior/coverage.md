# Sources and checks for the shadow comparison

Search date 30 December 2026 UTC. The [finding](result.md) concerns the inequality budget in [the assigned file](../negative-winners/polarity.md) at `4cb5ab3928c775cc0931806366a393e3fc04393d`. The [later face sum](../negative-winners/ties.md) was read at `6879ef46cbdd8272a5f5318c6a24e85335d4124b`. The search distinguishes an explicit earlier claim, an implication of earlier proofs and a numerical obstruction to improving those tests.

## Two sources missed by the arXiv title search

1. [Petkov, *Exact Nonnegative Rank of Regular n-Gon Slack Matrices for 25 ≤ n ≤ 32*](https://hexagonmath.org/2612.02365v1), 15 December 2026, **Hexagon** `hexagon:2612.02365v1`. The [PDF](https://hexagonmath.org/pdf/2612.02365v1) has SHA-256 `69163019a7a250a59b51c52c72056e794ddb70be0e060e70fc60607a6767005d`. Keep pp. 4–5 and 12–13 for the positive weights and two factorizations in reversed order. The [arXiv number with the same digits](https://arxiv.org/abs/2612.02365v1) belongs to another work. This Hexagon entry was absent from the versioned reading index. Its reference 16 led to the next source.
2. [Holden submission, public revision](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/55163265143e2f2b180268b2693ea7d582065806/references/holden-nr01-2026-09-13/README.md) `55163265143e2f2b180268b2693ea7d582065806`. The [manifest](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/55163265143e2f2b180268b2693ea7d582065806/references/holden-nr01-2026-09-13/submitted/MANIFEST.sha256) matches the [ZIP](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/55163265143e2f2b180268b2693ea7d582065806/references/holden-nr01-2026-09-13/submitted/prior_round/NR01_rank_balance_partial.zip), SHA-256 `21d7db99b3032aa06a712316798b388093dad763115a813e7f988fe7b6af1c94`. The [earlier report located inside it](polygon.md#where-to-find-the-bound) has SHA-256 `3cf0080296245720f82025178eda8586f8af82e469ef113a2707e7444768224b`. Read pp. 2–6, in particular (12)–(16). The later submission identifies the earlier archive, whose authorship and first circulation date were not established separately. For the artifact index retain the [public manuscript](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/55163265143e2f2b180268b2693ea7d582065806/references/holden-nr01-2026-09-13/report.tex) and the path to the earlier text `NR01_rank_balance_partial/report/nr01_rank_balance.tex`. No third-party code was executed.

These are public reading and artifact leads. The shared paper queue handles arXiv pages and citation records. Neither external text was added to a shared manifest from this ticket.

## Other claims that change quantifiers

| Primary reading | What it can test |
|---|---|
| [Amenta and Ziegler, preprint §5.1, Theorem 5.2 and Corollary 5.3](https://www.mi.fu-berlin.de/math/groups/discgeom/ziegler/Preprintfiles/051a-PREPRINT.pdf#page=23) ([1999 chapter](https://doi.org/10.1090/conm/223/03132)) | The fixed lift dimension order in the number of facets allows dimension-dependent constants. Their recurrence adding two dimensions and an even number of facets is a lower construction. At four added facets it multiplies shadow size by at least four. |
| [Gärtner et al., v1, Fact 7 and Lemma 12](https://arxiv.org/pdf/1308.2495v1#page=8) | A deformed cube with $`2d`$ inequalities can keep all $`2^d`$ vertices in a planar shadow. This witnesses rate $`1/2`$. |
| [Sanyal and Ziegler, v1, Theorem 4.1](https://arxiv.org/pdf/0710.2162v1#page=13) and [Rörig and Sanyal, v1, Theorem 3.5 and Corollary 3.6](https://arxiv.org/pdf/0908.0845v1#page=11) | Product types matter. The even-polygon construction preserves low skeleta. Strict preservation of every vertex of a product of $t$ odd polygons needs output dimension at least $`t+1`$. That obstruction leaves arbitrary lifts and partial survival open. |
| [Fiorini, Rothvoß and Tiwary, v2, Theorems 2–3](https://arxiv.org/pdf/1107.0371v2), [Padrol, v2, Corollary 20](https://arxiv.org/pdf/1602.06894v2#page=15), [Kwan, Sauermann and Zhao, v3, Theorems 1.1–1.2](https://arxiv.org/pdf/2006.08836v3#page=2) | Generic or random targets can require order at least the square root of the vertex count. Regular polygons have logarithmic-size lifts. [Padrol and Pfeifle, v2, Theorem 26](https://arxiv.org/pdf/1404.2443v2#page=2) give an existence bound for sections, in the opposite direction. |
| [Black and Criado, v1, Theorem 1.1](https://arxiv.org/pdf/2406.06936v1#page=2) ([2026 publication](https://doi.org/10.1007/s00454-026-00880-4)) | Expected size for a uniformly random shadow uses geometric parameters. The assigned projection can be adversarial and have ties. |
| [Conforti, Di Summa and Faenza, v1, Lemma 5 proof](https://arxiv.org/pdf/1711.00891v1#page=4) | With $m$ extra dimensions, the proof bounds output facets by counting lift faces of codimension at most $`m+1`$. This is a single lift count. |
| [Dewez and Glineur, 2020, Theorems 2–3](https://www.esann.org/sites/default/files/proceedings/2020/ES2020-157.pdf#page=3) | Supporting corners constrain a nested polytope, without imposing the pair of complementary dimensions. |
| [Baeckelant, Vandaele and Gillis, v4, §6](https://arxiv.org/pdf/2605.14058v4#page=15), [Engel, Kalinowski and Schymura, v1, p. 11](https://arxiv.org/pdf/2610.11950v1#page=11), [Zhu, v1, Theorem 1.2](https://arxiv.org/pdf/2611.01674v1#page=3) | The reported polygon benchmarks and finite support or refined covering bounds do not give a general exponent for real lifts. [Bhardwaj, v2, Corollary 4.1](https://arxiv.org/pdf/2610.04498v2) concerns semidefinite lift size. |

**Edition check.** [Gillis and Glineur, arXiv v1, Theorem 5 and Corollary 3](https://arxiv.org/pdf/1009.0880v1#page=13) become Theorem 5 and Corollary 4 in the 2012 journal version. The journal Remark 1 refers to the transpose treatment in the February 2011 thesis. See [the comparison](limits.md#where-earlier-bounds-stop). The pages quoted for [Dewez et al.](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf) refer to the author-hosted article with provisional pagination, [journal volume 303, November 2021, pp. 22–38](https://doi.org/10.1016/j.dam.2020.09.028). [Dewez, thesis of 20 January 2022](https://research.dial.uclouvain.be/entities/publication/a1824df2-616b-4079-bf4b-6e6178f44d7c) also treats the earlier plane-section conjecture in [§2.8](https://research.dial.uclouvain.be/server/api/core/bitstreams/09b94877-7daa-4f0c-bec5-ba6ac2b5c15b/content#page=68). Its three-dimensional setting does not resolve the growing-dimension problem.

## Coverage of discovery

Searched the program, cumulative and public indexes, including semantic paper search, for shadow projections, polar lifts, factor ranks, rank balance, extensions of polygons, face counts and the golden ratio. Checked current author copies, publisher records, the Hexagon catalog and the cited repository. Searched the offline arXiv metadata and abstracts, release 316 with updates through 29 December 2026. The S2AG CS snapshot of 10 November 2026 covers CS-to-CS edges with citing year at least 2020. Crossref to arXiv is the July 2026 snapshot.

Selected incoming and outgoing **edge counts**, before assessment, from both directions of the offline citation search follow. Matched both arXiv and journal identifiers when available.

| Seed | S2AG incoming | S2AG outgoing |
|---|---:|---:|
| Dewez et al., `10.1016/j.dam.2020.09.028` | 5 | 18 |
| Goucha et al., `1610.09868` and `10.1137/16m1105608` | 3 | 0 |
| Vandaele et al., `1505.08031` and `10.1016/j.laa.2016.12.023` | 6 | 0 |
| Fiorini et al., `1111.0444` and `10.1016/j.disc.2012.09.015` | 20 | 0 |
| Gouveia et al., `1111.3164` and `10.1287/moor.1120.0575` | 29 | 0 |
| Black and Criado, `2406.06936` | 1 | 34 |
| Black and Criado, separate `10.1007/s00454-026-00880-4` | 0 | 22 |

The older Gillis–Glineur and Amenta–Ziegler journal seeds lacked matched S2AG endpoints here. Crossref had one edge each way for the former and seven incoming and eight outgoing for the Fiorini et al. slack paper. Counts omit many real references. Checked primary bibliographies, including the references in the archived report and Petkov, and screened incoming titles for stronger or superseding results. No claim of exhaustive priority follows.

At 07:10 UTC the shared queue still had pending page requests for `1009.0880`, `1111.0444`, `1111.3164`, `1308.2495`, `1404.2443`, `1505.08031`, `1602.06894`, `0710.2162`, `0804.4150`, `0908.0845`, `0908.4177`, `2002.09788`, `2006.08836`, `2406.06936`, `2501.03025`, `2605.14058`, `2610.11950` and `2611.01674`. Citation refreshes including the main geometric, polygon and conic-lift sources were also pending. Two limited drains reached earlier entries. Direct readings above use the linked versions regardless of indexing. No full-text comparison of every journal revision or independent replay of computer-assisted polygon exclusions was made.

## Verification boundary

[Counts](counts.py) uses integer arithmetic and the cyclic $h$-vector. It checks fourteen budget pairs and six examples with 2,922 pairs of first and last flag dimensions. [Ranks](Ranks.lean) checks the restricted rank-nullity identity and the dimension inequality with its equality condition given the two factor dimensions and slack rank. Both declarations print only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0. The geometry, prior-work interpretation, asymptotics, flag test proof and conditional wall consequence remain hand arguments.

Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/shadow-prior
python3 -B "$d/counts.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "../$d/Ranks.lean"
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
