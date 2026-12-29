# Private wiring raises the two-way cost

**Candidate for the lift obligation.** Yes. Give Alice all successor records and Bob all predecessor records. At locality cap two, even with public arities and truth tables, for every sufficiently large vertex length $m$ the forced first bit requires $`\Omega(m\log\log m)`$ bits of deterministic exact communication. This counts both directions, allows arbitrary local computation, and holds even with correctness required only when there is a unique other endpoint. All mixed answers remain free.

With the [fixed format and complete construction](wiring.md) the printed length is $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$. For the full promise we obtain

```math
 \Omega\!\left(N\frac{\log\log N}{\log N}\right)
 \ \le\ D_2(m)\ \le\ N/2+1.
```

The new family itself has cost $`\Theta(m\log\log m)`$. The [earlier unary result](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/decision.md) gave $`\Theta(m)`$ with interaction and $`\Theta(m\log m)`$ in one direction. The new conclusion uses a transcript argument even for protocols with unrestricted interaction.

## Evidence and the failed tests

* **Prior exposure and prediction.** I worked on the unary result, including the permutation example and the signed ceilings. Before new comparisons I predicted that replying with an address would defeat single-probe counts, that signed and rank arguments would stop at linear logarithmic cost, and that recursive restrictions on a full product might recover a stronger bound. The first two predictions held. In the [product tests](prefix.md#two-controls-before-imposing-a-partial-domain), even two private permutations permit a short exchange. Every rectangle lying wholly in the prefix promise costs at most one symbol, one position and a reply. The successful lower test uses a partial domain.
* **Communication.** After the Switch comparison I predicted a bound of $`\Omega(n\log p)`$ from repeated halving. The [lemma](prefix.md) proves it for the parity of a unique equality boundary with $p$ suitably small relative to the symbol size $n$. The lower bound concerns worst cost on promised pairs. Early stopping on other cells gives no exception.
* **Embedding.** One publicly named control bit per subset of clock times lets a private name encode many mask values. At $`p=\Theta(\log m)`$ stages the public control bank still fits alongside $`n=\Theta(m)`$ bits per symbol. In [the graph](wiring.md) two opposite tests of equality make both edges of a segment present together or absent together. This excludes additional endpoints from the intermediate vertices. The full product always has a valid source. On the lower-bound pairs the only other endpoint supplies the parity.
* **Prices.** On the same family the [logarithms of minimum field completion rank and supported signed mass](prices.md) are both $`\Theta(m)`$. An ordinary signed degree formula need not give Boolean values off promise over the reals. Neither the signed decomposition nor many distinct columns certifies the two-way lower bound.

**First missing implication.** This is a result for a specified partition of explicit records. A central separator can inspect the entire family and compare decoded words in polynomial time. The lift obligation would need a reason that an unrestricted separator on the full problem induces a protocol of cost $`o(m\log\log m)`$ at this cut, or a different bounded resource contradicted by the construction. Simply handing one party the other description costs $`\Theta(N)`$. No such transfer or time separation follows. The first separate quantitative question is whether unrestricted locality-two descriptions require $`\Omega(N)`$ communication. Increasing the stages in this construction alone hits the $`2^{2p+1}`$ control cost and its midpoint protocol.

**Next decision.** Check the bound independently on the stated domain, including the whole printed length, the uniqueness condition and free mixed answers. This is a candidate proof, with no independent review credit.

## Primary comparisons

* [Grigni and Sipser, journal version, sections 4–6](https://www.cs.emory.edu/~mic/papers/2b.pdf#page=6) study a game that returns an agreement level next to a disagreement. See also the [1995 journal record](https://doi.org/10.1006/jcss.1995.1033) and [1991 conference record](https://doi.org/10.1109/SCT.1991.160272). The [restriction in their proof](https://www.cs.emory.edu/~mic/papers/2b.pdf#page=9) already supplies the essential argument for parity after the adjustment detailed in [the comparison](prefix.md#checks-and-scope). I located this author copy after deriving the deterministic marking proof. Treat the asymptotic boundary argument as an adaptation. The journal copy is the source checked in detail.
* [Loff and Mukhopadhyay, STACS 2019, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.50/LIPIcs.STACS.2019.50.pdf#page=4) give the Switch formulation. Its required output is a position. [Theorem 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.50/LIPIcs.STACS.2019.50.pdf#page=9) prices queries returning zero. A left-to-right scan of the prefix promise incurs one such query at most. Neither theorem statement by itself gives the claimed graph bound.
* [Babichenko and Rubinstein, v2, Definition 4.3](https://arxiv.org/pdf/1608.06580v2#page=12) already pose a common-first-bit problem. In [Definition 4.5 and Corollaries 4.6–4.7](https://arxiv.org/pdf/1608.06580v2#page=14), an indexed encoding jointly determines bits at every vertex. Here each side locally constructs its entire map with two named inputs per output. [Liao, Sotiraki and Zampetakis, v1, Definition 3.7](https://arxiv.org/pdf/2612.13413v1#page=10) concerns exact search. [Lee, 16 December 2026, Theorem 4.1](https://zenodo.org/records/25293698/files/Main.pdf#page=10), checked in the local full-text index, concerns central search at locality two. These comparisons supply no premise to the proof.
* The program, historical and public searches covered communication, interactive permutation tests, rank, Switch and equality. The local history index had staleness warnings. Offline title and two-way citation searches used S2AG CS dated 10 November 2026, Crossref links from July 2026 and arXiv updates through 25 December 2026. For the STACS DOI and the Grigni–Sipser journal DOI the CS slice returned 19 and 6 incoming entries respectively, with no outgoing ones. The conference DOI had no edges. A duplicate title had one incoming edge. The theorem locators refer to the STACS paper and the journal author copy. Edition numbering may differ. The [earlier comparison](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/decision.md#comparisons-and-priority) records alternate identifiers for the endpoint papers. Citation coverage is incomplete. Priority remains open, particularly for the private-name realization.

## Verification boundary

[Formal verification of the communication theorem](formal.md) covers arbitrary finite deterministic binary trees. [Graph checks](prices.md#direct-checks-of-the-graph) cover the clock, conditional uniqueness of controls and payload algebra. [Edges](Edges.lean) further proves the complete segment description, every endpoint change and uniqueness on a prefix in the time-and-payload model, after fixing the controls. The hand proof supplies the actual subset records and their canonical values, locality and printing, the first-bit assignment, composition and scaling. [Prefix tests](prefix.py) and [wiring tests](check.py) exhaust small cases as specified in the respective notes. No experiment supplies an asymptotic premise.

For the additional Lean check run the following from the repository root. The output of `#print axioms` on `segments` uses `propext` and `Quot.sound`. The reports on `changes` and `unique` also use `Classical.choice`.

```sh
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring"
(cd lean && PATH="$HOME/.elan/bin:$PATH" python3 - "$work" <<'PY'
import os, subprocess, sys, tempfile
work = sys.argv[1]
args = ["lean", "-t", "0", "-j", "2", "-DwarningAsError=true", "--root=" + work]
with tempfile.TemporaryDirectory() as out:
    subprocess.run(args + ["-o", out + "/Slots.olean", work + "/Slots.lean"], check=True)
    subprocess.run(args + [work + "/Edges.lean"], check=True, env=dict(os.environ, LEAN_PATH=out))
PY
)
```
