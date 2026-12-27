# A reader reply can be worth exponentially more after a one-bit request

[REDESIGN](../../../../../../OBLIGATIONS.md) · sb-dec27 / sb-order · Candidate, 27 December 2026. The observer receives a table of bits. The reader knows two addresses. The parity of the whole table tells the observer which address to ask for.

## Decision

**Retain a necessity bound for access to individual bits.** Let the table have $`h=2^{d+s}`$ entries, with $s$ even and at least two. The supplier knows $t$ pairs of addresses, the observer knows the selected row, and the reader knows that row and its pair. Both models allow any $`2td`$ supplier bits and $s$ reader bits. The two separate cuts cost zero and one.

| Exact protocol | Least total observer bits |
|---|---|
| Any fixed reader hint | $`1+2^{s/2}`$ |
| Any requests, even based on all but one entry, with all replies before full inspection | $`1+2^{s/2}`$ |
| At most $r$ reader bits after full inspection, $r$ even and $`0\le r\le s`$ | $`1+2^{(s-r)/2}`$ |
| Full table before the first request | Two, one for parity and one for the answer |

The optima cover arbitrary deterministic implementations within the charged binary tree, including variable stopping and private adaptive choices of probe order. The reader alone needs the answer. Counts include every observer bit and no uncharged timing. With two observer bits, on uniform legal inputs the expected number of reader bits that follow full inspection exceeds $`s-4`$. This also limits strategies that would use the late channel only on rare inputs.

**Reject a direct transfer to unrestricted redesign.** A reversible one-XOR change to the input representation leaves all full-access costs unchanged and can eliminate the entire deadline penalty. Even keeping the raw input, a machine that can read addresses directly evades the phase bound. The [complete bit schedules](layout.md) quantify the loss down to a free-clock adaptive scan. No unrestricted decision lower bound follows.

| Evidence | Scope |
|---|---|
| [Address pairs, ordinary messages and tabulation](order.md) | Full parameter range for the stated grid, arbitrary supplier and reader partitions, exact cost (1), original one-address control |
| [Private probe order](probes.md) | Exact rule (3) including retrospective grouping at the last reader bit and the charge for private cut locations |
| [Average late traffic](average.md) | One common input law, pointwise exactness and fixed caps, deficit in (7) asymptotically tight up to vanishing additive loss along the indicated sequence |
| [Affine input changes](encoding.md) | Complete dichotomy for invertible binary affine presentations. One common observer relabeling preserves both full cut matrices |
| [Physical bit orders](layout.md) | With $`t=h`$, fixed phase order costs $`\Theta(h)`$ bits, every single permutation needs $`2\log_2 h-O(\log\log h)`$, adaptive order suffices with $`O(\log\log h)`$ |

**Matched legality.** The [reviewed rectangle mass calculation](../sb-check/review.md#the-table-family) at `0d5193e125c12d110d43b73d3ddba2d9802d3a28` applies to the alphabet of $`h^2`$ ordered pairs for any $t$. Under uniform words and rows, a complete rectangle mentioning $l$ distinct rows has mass at most $`l/(th^{2l})\le1/(th^2)`$ for $`l\ge1`$. Thus $`th^2`$ is exact even fractionally. This is a use of that count only. Its review does not cover this ticket. The [other two-demand result](../../results/sb-reuse.json) at `3c6677b0129c11e276b6dc2465962d993dc068f9` lets the reader choose a demand after the report. Here the table determines which address matters. The [public coin study](../../results/sb-chain.json) at `eae10f8adb525e4a6c5db91cc6b6092ec32c4153` concerns one address and allows error.

## Closest statements and limits on priority

* **Indexed membership and elimination.** See [the detailed match](order.md#control-and-prior-overlap) with Miltersen, Nisan, Safra and Wigderson, [STOC 1995](https://doi.org/10.1145/225058.225093) and [JCSS 1998](https://doi.org/10.1006/jcss.1998.1577). In the [author PDF](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=13), Lemma 13 assumes $`m\ge20(a\ln 2+\ln 5)/\epsilon`$ for $m$ copies and first message length $a$. Even the stronger [Sen and Venkatesh, v1, September 2003, Lemma 4](https://arxiv.org/pdf/cs/0309033v1#page=17) pays an additive error of $`\sqrt{a\ln 2/(2m)}`$. At $`m=2,a=s\ge2`$ this exceeds one half. The [CSLib Frontier deterministic lemma](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/Communication/Asymmetric/RoundElim.lean#L157) assumes $`2^a\le m`$. Also a lower bound on that full lift would need a restriction argument for a selector determined by parity with no preceding addresses given to the observer. The index idea and response tabulation are established tools.
* **Rounds versus observations.** [Fischer, Oshman, Rosen and Roth, v1, August 2025, Theorem 3](https://arxiv.org/pdf/2508.19158v1#page=9) give a randomized total communication lower bound for iterating arbitrary pointers even with unlimited interaction. Here two directions are priced separately and the intermediate selector comes from the data. [Alman, Wang and Yu, v2, November 2017, Section 1.2 and Theorem 1.1](https://arxiv.org/pdf/1704.06185v2#page=2), [STOC 2018](https://doi.org/10.1145/3188745.3188862), require answers as successive items arrive. Our deadline applies only to reader bits, with a single output at the end. [Briët et al., v1](https://arxiv.org/abs/1812.09290) concern promise equality and list recovery. Neither is the answer relation here.
* **Local and layout controls.** The [opening transfer](../../../../../../TRANSFER.md) at `e3855738b24139821134c4b77542ee2ee8f9bb3c` prices ordinary tabulation. The [earlier interactive study](https://github.com/amcnamara/research-complexity/blob/14126a207e7070c77ace1bae8d25975706d4d154/metrics/information-dec20/i20-timing-interact.md) prices two directions for simulation of a symmetric channel. See [the bit comparison](layout.md#every-fixed-permutation) for the split multiplexer precedent and [the encoding test](encoding.md#what-a-cost-statistic-misses) for linear changes of variables. These past techniques are not claimed as discoveries.

**Search limits.** Started at `b71b0da5f41f7dc8f8febcfb7a2cc50924c8c0c3`. Searched the program and historical indexes, public semantic index, pinned library declarations and [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) under round elimination, asymmetric communication, pointer chasing, reader feedback, tabulation, interactive information cost, multiplexer width and linear transformations. Program and focused paper vector matches were available, while some local and DOI vectors were stale. Used the S2AG CS snapshot dated 10 November 2026, arXiv release 316 with updates through 25 December 2026, and July 2026 Crossref links. Checked references and citations by conference and preprint identifiers where available, including both versions of Sen–Venkatesh, Alman–Wang–Yu, Briët et al. and Fischer et al. The MNSW conference record had 69 incoming S2AG matches and no indexed journal match by DOI. Crossref identified both editions. Consulted primary PDFs directly and used the authors' manuscript numbering. Many older outgoing links are absent because the S2AG subset requires citing years from 2020 on. No claim of complete edition coverage or priority. None of these papers is a premise for the new bounds.

## Replay and verification boundary

From the repository root with Python 3, Node and the pinned Lean installation, use the following commands. The example sets the compiled package path from a sibling Mathlib checkout. The pin is `c44e0c8ee63ca166450922a373c7409c5d26b00b` for Mathlib and Lean 4.19.0 as in `lean/lean-toolchain`.

```sh
dir="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-order"
python3 -B "$dir/check.py"
python3 -B "$dir/encoding.py"
python3 -B "$dir/layout.py"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
(
  export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$dir" "$dir/Price.lean"
)
```

* [Finite replay](check.py) checks all 65,535 nonempty pair sets on four entries. One, two or three observer bits allow a fixed hint cell of size at most one, two or four, respectively. At two bits no four-cell hint partition covers 16 pairs. With only one observer bit, any reader messages after it can be simulated locally, so the adaptive optimum is exactly two. Across 57 profiles and 55,141 balanced choices, the alternative inequality $`4N/|X|+4/A\ge2`$ is tight only with $`A=4`$ and constant answers. This independently checks the local counts used at the no-late endpoint. At eight entries all 635,376 four-pair sets require at least six answer patterns. Every supplier and fixed hint with $`d=1,s=2`$ leaves such a set by (2). The check also replays small constructions. The [recoding](encoding.py) and [adaptive scan](layout.py) have their own finite tests. These runs take seconds on the development machine.
* [Lean](Price.lean) checks `LastProbe.mixed_impossible` and `LastProbe.no_late_saturation`, including the exceptional full projection, the numerical slack and the weighted averages. Both print only `propext`, `Classical.choice` and `Quot.sound`. Inputs are the rectangle weights, inverse-area and description inequalities in `Cuts`, with $`u=w/A`$ and the stated center alternatives or cost caps. The translation from protocols to those hypotheses, the final singleton contradiction, constructions, entropy argument and layout results are hand proofs. No independent review yet.

**Next decision.** Check (3) independently, especially the partition by the last reader bit and the payment for overlapping private prefixes. Keep the exact claim to its stated even grid. For any broader use first require a reason why a cheap implementation cannot expose a selector early through a different raw encoding or direct address reads. The first unresolved case for a representation-based extension is a nonlinear selector that can require all probes but is unbalanced after some partial histories. Do not infer the parity converse from worst-case query depth alone.
