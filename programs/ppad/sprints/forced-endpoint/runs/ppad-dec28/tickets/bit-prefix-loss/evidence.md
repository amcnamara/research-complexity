# Verification and comparisons for physical prefixes

[Main claim](loss.md) · [Printed family](blocks.md) · [Proof register](../../../../../../OBLIGATIONS.md)

## Adding a promised row

Here is a finite reason for doing the deletion argument on the target domain. Both maxima in (1) of [the proof](loss.md) can **decrease** when the row set grows. Even the maximum over frontiers fails to inherit the monotonicity of a single column price.

Use the [two-local red template](blocks.md) with two input bits $x,y$ and a two-bit witness. Require the witness to be $xy$ in that order and require $`x\lor y`$. There is one extra edge except at input $00$, and the root is always one. Compare the three rows $D=(01,10,11)$ with all four rows $D'=(00,01,10,11)$. The same sibling-containing group of three nodes at one depth is

```math
T=(11001,11010,11011).
```

Write $A,B,C$ for these columns in that order. Their supports are the singleton rows $01,10,11$ respectively.

| Rows | Joint price | Loss of $A$ | Loss of $B$ | Loss of $C$ | $`\Delta_2`$ | $`\Lambda_2`$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $D$ | 3 | 1 | 1 | 1 | 1 | 1 |
| $D'$ | 4 | 1 | 1 | 0 | 0 | 0 |

On $D$, the three columns are $`\neg x,\neg y,x\land y`$. Each is distinct and unavailable for free. Each sublist therefore costs exactly its length.

On $D'$, form $`C=x\land y`$, its negation, then $`A=y\land\neg C`$ and $`B=x\land\neg C`$. Computing just $A,B$ still costs four gates. Neither can be the first gate. Of the four nonfree first-gate choices $`\neg x,\neg y,x\land y,x\lor y`$, only $`\neg x`$ permits producing $A$ next. With that choice $B$ cannot be third. It cannot be produced from the free inputs and $`\neg x`$ alone in one gate. A binary gate using $A$ has support contained in or containing that of $A$, and $B$ is not its complement. The same reasoning applies in the other order. For $A,C$ exactly three gates are needed, since $C$ first cannot yield $A$ second. Symmetry gives the same price for $B,C$.

These costs also certify the maxima. The head with tag zero is fixed. The only common event above the witness bits on the tag-one branch is $`x\lor y`$, including the two identical phase tests. At the first witness split the only possibilities are $A$ and the free input $x$. Deeper columns are zero or $A,B,C$ since a full witness fixes the row. On any two consecutive levels a group of at least three distinct nonfree columns must therefore consist of $A,B,C$. Free or repeated columns allow loss zero. This covers both frontier conventions.

[losses.py](losses.py) checks the table on serialized printouts, deriving the free columns from **all** printed positions. It lists pools of available truth columns, retaining every old wire and adding one new NOT, AND or OR result at unit cost. In a minimum DAG any duplicate column on the chosen rows can be redirected to the earlier wire with no change on those rows. Hence every optimum occurs among these pools and the first pool size containing each demand gives its cost after subtracting the initial size. All minima are taken independently. For an upper check on the maxima the script even permits comparable nodes on adjacent levels.

There are 13 reachable pools on three rows and 1,515 on four. With the condition changed to $`x\oplus y`$ on four rows, the phase pair $110,111$ costs four jointly with both losses zero. Its within-phase alternative $1100,1101$ costs four jointly with both losses two. These are finite checks of the circuit model. No asymptotic hardness is inferred.

## Starting information and sources

I wrote [the earlier deletion argument](../bit-reconvergence/sharing.md) at `d717ca7da893cf804135af4d939a81f3362919b0`. The assignment suggested testing disconnected paths. Before opening the comparison material for this question I recorded a prediction of equivalence to $`\mathrm{NP}\subseteq\mathrm{P}/\mathrm{poly}`$ at some fixed locality. The proposed test was one component per accepting witness, a common existential language in the other direction and deletion descent inside the selected block. The competing explanations were inconsistent auxiliary traces and wiring that disclosed the answer. This is a continuation with prior exposure.

At the starting revision `2dd5348487fa91a2161634b92deb1e03788e7914`, the [optional statistic](../bit-optional-statistic/maps.md) already gave the pair maps, guard and charged layout, and [the mixed control](../bit-model/mixed.md) already gave disconnected pairs for satisfying assignments across colours. [Multiplicity](../bit-multiplicity/proof.md) gave the exact-count certificate comparison, and [width](../bit-width/width.md) used unary affine supports. The deductions here combine these ideas with physical witness positions, reoptimized joint costs and the difference between a known extra path and an optional one. The old [gate pools](../bit-reconvergence/prices.py) identified complementary columns under free negation. This replay charges NOT and measures actual joint outputs.

* [Valiant and Vazirani, Theoretical Computer Science 47 (1986), Theorem 1.1](https://ics.uci.edu/~vazirani/ValVaz.pdf#page=3) allow arbitrary multi-solution answers in the randomized reduction. [Ben Daniel, 8 October 2026, v1, p. 5 and Lemma 9.1 on p. 15](https://arxiv.org/pdf/2610.11432v1#page=15) states the nonuniform circuit implication used here. Its polynomial advice is fixed across a length. This is the only isolation implication used. There is no randomness in the measured circuits.
* [Liao, Sotiraki and Zampetakis, 8 December 2026, v1, Theorem 3.11 and Lemma 3.12](https://arxiv.org/pdf/2612.13413v1#page=11) enforce local consistency by fixed points for exact search. [Lee, Zenodo v1.0.0, 16 December 2026, Theorem 4.1](https://zenodo.org/api/records/25293698/files/Main.pdf/content#page=10) gives unary tractability and a locality-two search reduction. Part (1a) already encodes the unary compositions by binary constraints. A fixed prefix adds pins. The cubic count in [the proof](loss.md#locality-one) uses signed equalities directly. Exact search and the existence of an endpoint under a prescribed prefix on the same rows have different guarantees.

The programs search used endpoint prefixes, simultaneous circuits and deletion. Semantic searches of papers and local history included mutual edges, isolated verifier fixed points, circuits, unique witnesses and Valiant–Vazirani. The local shard reported staleness. I checked the published sources directly. The academic graph covered S2AG CS v2 of 10 November 2026, arXiv 316 with selected changes through 25 December, and Crossref to arXiv of July 2026. Title searches included low-depth total search, unique solutions, Boolean network fixed points, another solution for End of Line and affine witness isolation. Both reference and citing directions were queried, sampling up to three hits per source. The 1985 conference DOI `10.1145/22145.22196` returned citing papers. The journal DOI `10.1016/0304-3975(86)90135-0` did not resolve there. The graph resolved references for `arXiv:2610.11432` but no citing papers. It lacked a resolved corpus ID for `arXiv:2612.13413` and Zenodo `10.5281/zenodo.25293697` and `10.5281/zenodo.25293698`. I checked the primary statements above and searched externally for additional editions and related endpoint work. Citation coverage, especially late preprints and non-arXiv editions, remains incomplete. Priority is open.

## Replay and coverage

Run from the repository root.

```sh
set -e
T="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-prefix-loss"
for file in Witness Level
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$file.lean")
done
python3 -B -Werror "$T/blocks.py"
python3 -B -Werror "$T/losses.py"
node graph/github_math.cjs "$T/"*.md
node --test graph/test_markdown_math.cjs
```

[Witness.lean](Witness.lean) has [separate coverage notes](blocks.md#checks-and-limits). In [Level.lean](Level.lean) both `trim` and `descend` report `propext` and `Quot.sound` with Lean 4.19.0. The hypotheses abstract valid levels, the leaf budget, cost of recovering an entire parent level and one cheap deletion for each admissible size. The [prior queue proof](../bit-reconvergence/Frontier.lean) treats the adjacent-level recurrence under its own laws. The applications of these laws to circuit minima, the printed-size calculations, the class implications and the unary gate count are hand arguments. No independent review is claimed.
