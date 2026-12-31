# What the checks establish

[Audit of the two implications](audit.md) · [Published score and gate table](../../../../TRANSFER.md#1-the-two-algorithmic-implications) · [Published controls](../../../../SPRINT.md#what-could-break-the-lower-bound)

## Replay

Run from the repository root with Git history and the toolchain in `lean/lean-toolchain`. The Python checks use only the standard library. They compare individual integer records. They neither take a graph instance as input nor search for an optimum.

```sh
set -e
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-transfer
python3 -B "$d/replay.py"
for f in Audit Score; do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j2 --trust=0 -DwarningAsError=true "$d/$f.lean"
done
node graph/github_math.cjs "$d/audit.md" "$d/checks.md"
```

Expected [replay.py](replay.py) output with the original bytes at `c691460ccd4b460f8770211cf61912e67aab2ca0` is

```text
TRANSFER lines 1-31 1aca8da72d047167975a8767363aff4b9fefaf2eb3f017755205e201ec156363
signed rows 19683 maximum ties 321
widths 10 largest magnitude width after doubling 65794
aggregate scores 84048 zero scores with y=1 376
residues 8 directions 512 matching fixtures 3 changed exact values 2
```

**Adverse inputs.** The signed rows vary the two representatives independently, including shifts of either sign and exact ties. At unary length one the widths run from one to 65,537 bits. Both signs reach the magnitude bound of $b+257$ bits after 257 repeated additions of a value to itself. Keeping only residues before a maximum fails. In the reverse direction the aggregate records cover $`1\le k\le m\le16`$, all selected counts $`0\le t\le m`$, both flags $y$, and all missing-pair counts $`0\le u\le\binom{t}{2}`$. For example $`k=t=2`$, $y=1$ and $u=1$ tie the zero baseline. A zero score need not imply an empty selection. No finite test establishes a polynomial-time generator.

**Formal coverage.** Lean 4.19.0 checked [Audit.lean](Audit.lean) and [Score.lean](Score.lean). The former proves `parity` and `width` on arbitrary topological traces of the respective wire relations. The latter proves `coefficients` from the binary count recurrence and `lastBit` from the published score, nonnegative penalties, a zero baseline, an attained upper bound and a residue observation. The count recurrence adds precisely the new unordered pairs upon prepending a bit. The graph interpretation that zero missing pairs means all selected vertices are adjacent is external to Lean. The printed axiom sets are `propext`, `Classical.choice`, `Quot.sound` for `parity`, `width` and `lastBit`, and `propext`, `Quot.sound` for `coefficients`. No external manuscript, complexity-class theorem, generator or running time is formalized.

## Why the controls matter

* **Invisible terms.** For every integer $z$, $`\max(0,z,2z)=2\max(0,z)`$. In three coordinates the formal choices over a single term have all eight residues. The value shift is always even. Thus exact positive support and the list of formal terms are both stronger observations than §1 needs.
* **One comparison.** In dimension ten, the nine noninitial signs in the sprint example give 512 distinct normal residues at the very same last maximum. On either side of each tie the tested scalar output behaves as prescribed. This checks why the gate and width budgets count one physical node once. These directions are not claimed to be correlation walls.
* **Matching.** Use the **same** family $`K_{r,r}`$ in both comparisons. [V3 Corollary 1.3 and §7.1](https://arxiv.org/pdf/2612.21167v1#page=4) give polynomial signed size for the tropical permanent. With the §1 identities this implies polynomial parity size, conditional on that external result. [Hertrich and Stargalla, v2, 19 October 2026, Theorem 1.1](https://arxiv.org/pdf/2607.11540v2#page=3) require exponentially many **addition** gates for the exact Birkhoff support on real prices, even allowing positive scalar multiplication. Their [gate definition](https://arxiv.org/pdf/2607.11540v2#page=9) admits zero. Exact integer equality here would extend by homogeneity and continuity, but equality modulo two gives no such exact equality. In the three fixed two-by-two records, an even shift actually changes two exact values. The negative tie checks the perfect matching convention.

The forward transfer is compatible with all three controls. The correlation-specific step of the converse is the published binary-valued maximum on the prescribed prices. Neither direction supplies a lower bound. The remaining size claim requires excluding every polynomial on arbitrarily large lengths, allowing every circuit redesign and every permitted even discrepancy. A polynomial bound for all lengths would falsify that exclusion. A bound for exact support, a fixed exponent or a charge per direction cannot settle it. Removing uniform generation from the converse leaves the advice step in the [audit](audit.md#3-check-of-the-published-converse) unpaid. Reopen that inference only with a justified polynomial-time source of the needed graphs or a separate argument eliminating advice.

## Sources and open priority

The §1 argument and controls were published in `235c0a28b5758bd3e0cb4f40f2bb7885599692ee`. The [earlier uniform-cost comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/uniform-cost/audit.md) at `868118f8a6ce808287a378525e9f873058f1e909` already separates binary evaluation, uniform descriptions, advice and removal of additive biases for exact support. V3 Remark 7.1, p. 38, separately discusses nonuniform size. The two clocks and the splitting identities in the [audit](audit.md#2-signed-wires-and-physical-gates) have precedents. No other compiler is invoked.

[Karp’s completeness result](https://www.cs.umd.edu/%7Egasarch/BLOGPAPERS/Karp.pdf#page=14) supplies the hard language. [Lucas, 2014, §2.3](https://doi.org/10.3389/fphy.2014.00005), [equation (13) in the preprint](https://arxiv.org/pdf/1302.5843#page=7), already uses a quadratic cardinality penalty and an edge-count term. Its target count is fixed and the edge term is a deficit from that target. The printed §1 score has an additional reward bit, a variable cardinality target and the actual nonedge count. The comparison does not attribute this exact parity statement to Lucas or establish its priority.

The source check on 31 December 2026 used the following public PDF copies. The digests pin the bytes inspected, irrespective of later server changes.

| Source | SHA-256 |
|---|---|
| [V3, arXiv v1](https://arxiv.org/pdf/2612.21167v1) | `116f1c68ca6de6eda2532bdc9cc17e15bf9c8f8e0a6aa1e45e7ad525bfa5b47c` |
| [Mohamed, Zenodo v3](https://zenodo.org/api/records/25629908/files/price-of-subtraction.pdf/content) | `08a09e29e72bb53a174858a2c4f961184f45d5ff348bffe5359d6b2b53fa21e6` |

**Discovery limits.** Project searches included `Kolman`, `uniform signed circuit` and `parity optimization`, with the cited documents checked at published revisions. The legacy local index reported staleness. Semantic paper search included `virtual extended formulations` and `parity of optimum tropical circuit`. Offline academic searches included `tropical circuits parity` and `parity optimum`. Reference and citation lookups covered arXiv 2612.21167 and 2607.11540 with their arXiv DOIs, 2411.03006 and 1302.5843 with journal DOIs, and Zenodo 25506430 and 25629908. The arXiv data were release 316 with changes through 29 December, S2AG CS v2 was dated 10 November and Crossref-to-arXiv July 2026. Selected updates went through 30 December. Seven OpenAlex citing records on the V3 seed included the pointer to Mohamed. The direct Zenodo seeds had no local citation graph. The scans were selective, with partial provider coverage and no comprehensive search of later editions. Public preprints are identified separately from established background. The priority of the specific one-bit combination remains open.
