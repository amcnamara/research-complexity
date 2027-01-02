# Evidence, replay and prior work

## Scope and exposure

The parent is `cc-adversary-canonical` at `3b39d10be21ed8f3940d6f9fa442eee835282831`. I checked the SHA-256 digests of all 38 paths in the immutable review pin from `git show`. The reviewed argument is [criterion.md](../cc-adversary-canonical/criterion.md), equations (32)–(34). The [parent summary](../cc-adversary-canonical/result.md) and published result identify its scope. Hash verification does not confer a verdict on the other files.

The pre-disclosure record identifies the earlier reviews, including accuracy. For precision, that earlier work included [the repeated-row argument](../cc-reflect-suffix/threshold.md) and [its check](../cc-check-accuracy/review.md). They use residual rows, a determinant bound and a reserve to repair approximate readings. The present test selects **distinct** augmented rows and asks for a norm guarantee only on omitted ones. The new Lean verification sums deletions including singular ones. The prior work means this reviewer had related mathematical exposure. The [earlier cone calculation](../../../../../../../../metrics/information-dec20/i20-synth-cones.md) also used a ball approximation to factor a rotation kernel. It was a search comparison after freezing.

Additional internal sources at the same revision, outside the ticket pin, are listed below. The first four paths start at the [sprint](../../../../SPRINT.md), with `T` denoting `runs/clique-cut-jan02/tickets`. Only the sprint controls are an additional replay input.

| Source | SHA-256 |
|---|---|
| `MODEL.md` | `8a44bb0aca026336d09dd6d348f00e4dceab0cfcbfefc7059cd048aaa67ac79b` |
| `controls.py` | `71e81bcc8b4de483c528f7b664a16407b8a3d83b49c49332a93586c166c31530` |
| `T/cc-reflect-suffix/threshold.md` | `89e2db71dbb54fb68cc5b3f7b309a8fbbaaec2a8a026ba5cc7bdd913c4bc1db3` |
| `T/cc-check-accuracy/review.md` | `8085ee65b8ed87ad406d953ae540e935fb3166b2a470abff6d571cb920730ae3` |
| `metrics/information-dec20/i20-synth-cones.md` at repository root | `6b22dcea3142f1e905e27679ca0418a13d0da262894d7b1534ddc0b67ad58788` |

## Reproduction

The pinned Python test returned 64 observation representations with maximum squared norm $5/11$, 136 exchanges, a full-rank adverse choice of 30 rows with squared lower bound $17/10$, and 128 tree sizes. The sprint controls passed, including 87,380 ordered reflection pairs. All five axiom reports from `Criterion.lean` passed. They concern a scalar exchange bound, accumulated loss, radii, signed readout and error restoration.

The independent checks are [selection](selection.md#coverage), [ball](ball.md#coverage) and [factorization](columns.md). Their Python tests have no dependency on the parent. The 13 new printed Lean declarations at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. The parent reports use the same standard axioms. The reduction to coordinates, assembly of the signed test, affine Hamming identity, compactness argument and final addition of costs remain hand proofs. These are the commands from the repository root. The parent and controls are read at the pin.

```sh
set -e
R=3b39d10be21ed8f3940d6f9fa442eee835282831
S=programs/geometric-complexity/sprints/clique-cut-separator
T="$S/runs/clique-cut-jan02/tickets"
P="$T/cc-adversary-canonical"
D="$T/cc-check-rows"
for f in "$S/controls.py" "$P/criterion.py" "$P/Criterion.lean"
do
  git show "$R:$f" | cmp - "$f"
done
for f in "$S/controls.py" "$P/criterion.py" "$D/selection.py" "$D/ball.py" "$D/shifts.py"
do
  python3 -B "$f"
done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in "$P/Criterion.lean" "$D/Selection.lean" "$D/Ball.lean" "$D/Columns.lean"
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f"
  done
)
```

## What the sources establish

1. **Selection.** [Mikhalev and Oseledets, v4, Theorem 4.2 and proof](https://arxiv.org/pdf/1502.07838v4#page=5) give exactly the outside-row estimate $`t/(m+1-t)`$ for squared norms from a dominant rectangular submatrix. The proof also sums deletions. They credit [de Hoog and Mattheij](https://doi.org/10.1016/j.laa.2006.08.034) for an earlier result. I did not establish first priority. [Bhaskara, Mahabadi and Vakilian, v1, Theorem 3.6](https://arxiv.org/pdf/2310.00175v1#page=7) treat distinct rows via exchanges. The theorem's all-row bound includes a maximum with one. The smaller bound in this review is for outside rows. The [earlier Theorem 1.1 preprint, v3](https://arxiv.org/pdf/1312.6214v3#page=3) gives a linear-size volumetric ellipsoid. Its PDF credits Hazan, Karnin and Meka. The [JMLR edition](https://www.jmlr.org/papers/volume17/hazan16a/hazan16a.pdf#page=1) lists Hazan and Karnin. This author difference matters when following the parent's preprint citation.
2. **Coefficient ball.** [Ben-Tal and Nemirovski, Theorem 1.1 and Section 2](https://www2.isye.gatech.edu/~nemirovs/Mor-LorentzAppr_2001.pdf#page=3) give a linear-size lifted approximation at constant relative error and organize the coordinates in pairs. The two numerical counts in this check are derived explicitly with their respective rows and cap.
3. **Exact rank.** [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) give the one-product allowance for a polyhedral pair. [Hrubeš, Lemmas 3.3–3.4 and Theorem 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=12) relates the optimized Hamming decrease to separation and uses compactness in the cube. [Hrubeš and Talebanfard](https://arxiv.org/pdf/2105.11996#page=1) study the size of polytopes realizing a prescribed subset of the binary cube. The extra issue here is a single observation list on a small subset of the required rows for a possibly partial promise, with the fixed positive shift also preserved. The review proves the needed factorization directly.

## Search coverage

I searched program evidence, historical records and papers semantically and by title for volumetric spanners, determinant row selection, rectangular maximum volume, signed Hamming shifts, slack matrices and polyhedral cone approximations. I sampled references and citing papers under arXiv 1502.07838, 2310.00175, 1312.6214, 1204.0957 and 2105.11996, their corresponding publication identifiers where found, and the de Hoog–Mattheij, cone and Hrubeš DOIs. The historical index reported staleness. The academic graph uses S2AG CS v2 from 10 November 2026 with subject restrictions and citing years from 2020, Crossref to arXiv July 2026, arXiv metadata through 29 December 2026 and partial provider updates. Several S2AG reference lists were empty. The de Hoog–Mattheij and [NeurIPS 2023](https://doi.org/10.52202/075280-0043) DOIs did not resolve to citation seeds. I used the linked theorem versions and did not reconcile all publication numbering. These data leave priority for the combined criterion and the improved count open.
