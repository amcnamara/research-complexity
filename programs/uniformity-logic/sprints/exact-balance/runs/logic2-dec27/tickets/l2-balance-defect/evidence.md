# Evidence and replay

[Gap claim](result.md) · [sparse table](grid.md) · [copies](copies.md) · [scan proof](scans.md)

## What the evidence establishes

This is an owner counterexample for the proposed additive tolerance in [the sole-isolate version](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data). The argument combines signed edge distributions, actual scanned configurations, uniform naming and extra copies inside a single size budget. It is a hand proof with component checks. The claimed implication to **rejection of the size** uses the [original compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md), its [check](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md), [CLOCK](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) and the [ledger review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). Those checks predate this precision question. No linked independent verdict on the counterexample is claimed.

The [earlier local lower bound](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md) obtains exact feasibility at a small constant times the guess parameter on a rejecting subsequence. Directly observing the relevant patches exhausts the available small marginals at a larger multiplier. Here sparsity alone would still allow many widely separated data reads. The [correction count](copies.md#named-multiplicity) specifically pays for those observations, leaving the exact parent test unchanged. The [split estimate](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md) and [axis weighting](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/reweight.md) concern the step from zero to support constraints. The [arithmetic controls](result.md#arithmetic-controls-at-the-identical-compiler) and explicit three-name conditioning test the limits of that step.

The earlier [square-root slack construction](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/result.md) permits a size through a bound and a tolerance in *true* counts. The [sublinear minority check](https://github.com/amcnamara/research-complexity/blob/99dcd500cdd93afb29bfef609abd23738844d0ed/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md) treats a threshold $`o(n)`$ for each sign. Neither changes the fixed-size full-graph gap of four for the squared expression at our even rejected sizes.

## Published comparisons

* [Abramsky and Brandenburger, v7, Theorems 5.5 and 5.9](https://arxiv.org/pdf/1102.0264v7#page=18) give signed realizations of compatible probability models. The use of a signed extension is familiar. Here the explicit inclusion-exclusion bound on the weights and an independent positivity proof for larger named observations are necessary.
* [Thapper and Živný, v2, section 7, Lemma 7.4](https://arxiv.org/pdf/1606.02577v2#page=35) project uniform distributions to obtain compatible laws for an unsatisfiable system on a torus over a finite Abelian group. Here the graph has two copies of the grid vertices with three increasing matchings. A retained majority component and parity reversal give the precise marginals needed for those matchings.
* [Håstad, FOCS 2017, Lemma 3.2](https://ieee-focs.org/FOCS-2017-Papers/3464a097.pdf#page=3) extends an individual locally consistent partial grid assignment by moving violations along paths. A path bijection also preserves the counts of completions here. Individual extension alone would leave simultaneous restriction probabilities to prove.

I compared the program and historical indexes by both terms and meaning, including row orders on balls, signed global extensions, local probabilities and parity. The academic search included Tseitin grids, Sherali–Adams refutations and signed measures in contextuality. For the signed extension I checked both citation directions for [the preprint](https://arxiv.org/abs/1102.0264) and [the publication](https://doi.org/10.1088/1367-2630/13/11/113036), with 155 incoming academic-graph and ten incoming Crossref matches per alias. For the torus comparison the [preprint](https://arxiv.org/abs/1606.02577) and [journal identifier](https://doi.org/10.1137/16M1079245) had 24 and one respectively per alias. The local outgoing lists were empty for those two pairs. The [conference DOI](https://doi.org/10.1109/FOCS.2017.18) lacked an academic-graph match. The [journal DOI](https://doi.org/10.1145/3425606) gave 22 citing records there, no outgoing ones there and one outgoing Crossref reference. I used the conference statement. A separate preprint was unresolved.

The local sources cover the November 10, 2026 S2AG computer science snapshot with citing years from 2020 and abstracts from 2018, July 2026 Crossref links and arXiv release 316 through December 25. Aliases can overlap. Search and historical coverage, edition resolution and citation coverage are incomplete. **Priority is open.** None of these primary statements alone supplies the same-size nonnegative extension for the physical named balls.

## Checks and limits

| File | Tested result |
| --- | --- |
| [stream.py](stream.py) | Verifies the digest of the companion CLOCK parser, round-trips 127 rows in 3,486 bits and compares all missing instructions with parity failures in 770 prescribed traces. Checks an even-first accepting trace plus the initial-accept and stuck controls. |
| [marginals.py](marginals.py) | Tests grids of sides two through five. At side five, 65 edges give 45,826 tables through three edges, 135,265 one-edge deletions and 50 checked stars. The full signed variation is $`310608/8`$ against the cap 357,891. Every small atom is recovered. |
| [test_copies.py](test_copies.py) | At illustrative arm length 14 and radius 230, 27 copy choices give 189 equalities of entire named induced balls with 38,151 names in their original union. Includes a shortened corner, overlaps, opposite tips, wrap and cut tips. Separately enumerates 10,201 two-centre deletion cases. |
| [bands.py](bands.py) | Checks 440,640 field windows on padded streams, nine exponent comparisons using the exact table prefix and illustrative remaining constants, and 15 distinct square controls plus 30 adjacent misses. Giant powers are compared by integer exponent bounds. |

The graph and field tests use reduced parameters. They do not produce a complete history of the full outer machine or enumerate the large witness laws. I also reran the [parent cut controls](../l2-realize-free/cuts.py) on 18,585 partial frames, 443,358 arc cases and 1,552 abstract laws.

[Copies.lean](Copies.lean) checks `liftCount` assuming injection and survival, `repair` assuming the two classes of contributions, and `score` assuming the scalar inputs. [Marginal.lean](Marginal.lean) checks `addCoord`, `invert`, `cancels` and `recover` for the signed extension from restriction-consistent expectations. [Band.lean](Band.lean) checks `fieldCount` and `budget` under the spacing and scan bounds. The first seven report exactly `propext`, `Classical.choice` and `Quot.sound`. The last two use only `propext` and `Quot.sound`. The graph injection, machine behavior, grid geometry and asymptotic estimates require the hand arguments. No automated proof covers their composition.

Replay with Lean 4.19.0 build `6caaee842e94` and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect
for src in stream marginals test_copies bands; do
  python3 -B "$D/$src.py" || exit
done
python3 -B "$D/../l2-realize-free/cuts.py"
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for src in Copies Marginal Band; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true -R "../$D" "../$D/$src.lean" || exit
  done
)
```
