# SHARE handback on one internal NOT

**Decision for reuse.** The exact two-NOT to one-NOT conversion for an increasing output costs $`O(s+1)`$ gates at pointwise success at least $`2/3`$. This includes all the gates handling randomness. One DAG takes at most $`2\max(n,4)+2`$ independent fair bits, with **no free complements**. It reuses two positive tests of the coin word and a positive verification of a proposed true input below the data. The only NOT acts on a joint positive function of coins and data. The claim is unconditional, with a hand proof and partial formal verification. Independent review and priority are open.

## Explicit gate count and worst-case order

Take $r$ distinct data inputs reaching the output, with $`r\le s+1`$. Let $`m=\max(r,4)`$. A direct implementation of (1)–(4) uses at most

```math
6s+8m+2r+38\ \le\ 16s+72
```

gates. Share one frozen copy per proposed two-bit transcript across its cuts. These four copies cost at most $`4s`$, and the backward comparisons at most 16 gates in total. Both signs of the evaluator cost at most $`2s`$ more. The doubled and occupied pair tests cost at most $`2m`$ each. Two binary comparisons use at most $`4m`$ gates together. The domination test costs at most $`2r`$. The two prefix expressions share $`a\land b`$ and need at most seven gates altogether. Forming $W$ from its four terms takes three gates, and (2) takes twelve including its NOT. Empty tests use constants. This is an existence bound with shared wires. The replay deliberately keeps some redundant gates.

For $`s\ge1`$ the worst-case cost is at least $s$. Take OR of $`s+1`$ bits with its exact size-$s$ circuit. Ignoring any data bit would give identical output laws on zero and the corresponding singleton, incompatible with pointwise success above half. Counting edges in the connected output cone therefore requires at least $s$ binary gates, even allowing arbitrary coin wires. This is the input-count argument also used in [SYNTH's equal-cap example](../neg-synth-internal/models.md) at `25c0332f6812c06c9d256e6de3a0662fcf0b19dc`. Thus the worst-case order in the supplied size is linear. No claim about the optimal leading constant follows.

## What changes with the resource

| Given | Obtained | Evidence |
|---|---|---|
| Exact two-NOT source, increasing output | One NOT with the stated linear cost | [Construction (1)–(4)](internal.md), `d22bbf7bc01c5231f886a15632c38b5cac49fe2b` |
| Same source, even $`n\ge6`$ | $`n+2`$ coins and $`O(n^2+(s+1)\log(n+1))`$ gates using chain names | [Coin reductions (5)–(7)](chains.md), `55b982e33d102be5ce78414aef8557138d6655d0` |
| Finite external trials, increasing target, $q$ NOTs per draw and pointwise success $`2/3`$ | One DAG with $q$ NOTs, same guarantee and $`(n+1)^{O(1)}(s+1)`$ gates | [Conversion (10)](conversion.md#obtaining-cheap-cuts-from-an-arbitrary-law), `4fc55ff758c70ec4de0d02add568bc211670c518` |
| Explicit list with dyadic weights, scalar output of either monotonicity | Exact output probability at each input with the same NOT cap and cost depending on the list | [Weighted score sorting (8)–(9)](conversion.md#any-small-explicit-dyadic-list) at the same pin |
| Positive cuts for an increasing target of score width $d$, with $`1\le b\lt d`$ | Success at least $`(1+b/d)/2`$ with $`\lceil\log_2(b+1)\rceil`$ NOTs | [Other exact boundaries (11)](boundary.md), `7adb5af24631b33b892c0fb4102da5d03a52dab7` |

In the table, increasing refers to the target function. The individual frozen trials may be nonmonotone. For explicit lists, sorting the scores can permute draws differently at different inputs. This gives no joint simulation of the random function. For arbitrary laws the conversion only preserves a lower bound on success. All circuits are nonuniform. The direct construction needs no search for a sampler or a good empirical list.

**Exact versus trial sources.** At a fixed target budget $`k\ge1`$, an exact source with $`k+1`$ NOTs on an increasing output converts at linear size to pointwise success $`2/3`$. If **both** source and receiver are allowed two-thirds success, the input class expands. Under the sparse premise the lower exponent is three for $`k\ge1`$ and four for $`k=0`$ on the [05:35:58 examples](../../reports/2026-12-26-053558-budgets.md#three-comparisons) at `39a749fa557adc6a4dbce8d6ce664a6619f52f52`. [Conversion (10)](conversion.md#turning-width-three-times-the-rank-cap-into-one-dag) and freezing carry those lower exponents to the internal model. They are lower bounds only. Neither the deterministic last-NOT question nor the general reuse obligation is settled.

**Why short tapes still matter.** The [earlier three-block extraction](../neg-share-dyadic/price.md) at `beb89e357aac099794c7f572a173fb3024c848a6` aggregates a test over frozen rows. The true-input repair in (1) can occur on a single coin word. Counting the whole tape space sees it, and can charge exponentially many copies of the positive calculation. For each fixed data input the common NOT input is the empty event, $`U`$, $`B`$ or the entire cube. These events are nested and increasing in the coins, so comparison along every coin edge holds. The [independent review](../neg-check-dyadic/review.md) at `2f90744cff7ffeb096ca9557e533aaa64c9429f3` covers the earlier external assertions alone.

**Next decision.** Have an independent reviewer try to break the calibration and the proof of containment on the three-block boundary, especially true inputs yielding one new word. Then ask whether the [bit lower bound](../neg-share-dyadic/coins.md#how-many-bits-as-a-function-of-the-input-length) of order $`n/\log n`$ under the sparse premise can be raised to order $n$ for linear gate overhead times a fixed polynomial in $n$. The antichain argument in [the restricted optimum](chains.md#a-restricted-optimum) requires a single principal upper set per usable tape. An unrestricted positive test can accept many incomparable minimal inputs. This is the first missing step for that route.


## Related results and attribution

* [Morizumi, Limiting Negations in Probabilistic Circuits, RIMS 1799 (2012), pp. 81–83, Theorem 2](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=2) uses independent fair input wires and obtains a lower bound by freezing the random inputs and counting chain decreases. An increasing output has no decreases. Here the starting resource is a small *exact circuit*, and the upper bound charges the gates and inversions that use the random wires. Morizumi's [non-deterministic result, TCS 410 (2009), pp. 3988–3994](https://doi.org/10.1016/j.tcs.2009.05.018) gives one NOT with enough guessed inputs. That existential success criterion is helpful for (1) but does not give a two-thirds count. I checked the abstract and an [indexed proof excerpt](https://citeseerx.ist.psu.edu/document?doi=e88b9d9e8879d94c60678b2b59f1da49c30f8e1e&repid=rep1&type=pdf#page=3) for the latter. Full edition comparison remains open.
* [Fathi, A Computational Analogue of Arrow's Theorem, v1, December 23, 2026](https://zenodo.org/records/25582128), [PDF](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf), SHA-256 `45d5ef2ff93d7d3ee5ed7b8c8db35dd3ceea352d321aad378d9ee7d0eec6236c` in the [document ledger](../../../../../../../../metrics/2026-12-25-circuits/documents.tsv). I used the local indexed text. Lemma 7 supplies the frozen comparisons. Theorem 9 and Proposition 11 give disjoint vote and rank calculations. Theorem 17 bounds randomized drops and Theorem 47 pairs layers. In (2) a single positive coin predicate corrects the integer shortage without separately choosing among three circuits. In (10) all groups share that predicate. The earlier [selector calculation](../neg-share-coins/proof.md) and [scalar pairing](../neg-share-coins/examples.md) at `8a3f769a31d621bcd1869125fb84b309f1337f4e` motivate the use of ordered scores here.
* The [SYNTH model comparison](../neg-synth-internal/models.md) at `25c0332f6812c06c9d256e6de3a0662fcf0b19dc` points to [Karakostas, Kinne and van Melkebeek, Theorem 3, manuscript pp. 12–13](https://pages.cs.wisc.edu/~dieter/Papers/r-monotone.pdf#page=12). I checked the middle-layer embedding there. It changes the data encoding and scales the initial advantage by the fraction of represented random strings. The chain construction here keeps the data intact. The middle layer supplies one witness on each true input, while the remaining coin words contribute to calibrated counts. SYNTH also gives explicit obstructions to preserving each of the gate cap, marginals and joint law under stronger interpretations. Its comparison takes the internal bounds as inputs.
* [De Bruijn, van Ebbenhorst Tengbergen and Kruyswijk (1951)](https://pure.tue.nl/ws/files/4373475/597494.pdf#page=2) give the classical symmetric chain decomposition. I used the bibliographic record and give the Boolean recursion and proof in [chains.md](chains.md#a-middle-word-naming-a-whole-chain). The old scan was difficult to read. The resource calculation here includes decoding the chain, evaluating the source once at each depth, producing both signs on one layer and fitting the code into the two positive events.
* The [concurrent 06:35:58 calculation](../../reports/2026-12-26-063558-fair.md) at `dabc78c709af6f74a0fba0d04d528ee5d9b83064` credits (1)–(4) and (10), proves the same width guarantee as (11) with a different rounding rule, and works out the transfer for all fixed rational success levels above one half. It uses two extra votes and endpoint cancellations. Here (11) switches the rounding direction at exact prefix boundaries and allows four extra votes elsewhere. I read that calculation after publishing (11). Both arguments share the positive verification idea. Neither constitutes independent review of the other. See also the [06:50:58 distinction between guarantees](../../reports/2026-12-26-065058-alignment.md) at `90a70d22f213f0380a7d93b8b79260b145051a80`.
* Only the comparisons to worst-case size and tape lower bounds use [Cslib Frontier, degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107) at `377e003c2f0a2316cacab66131eab604dc40ad76`. The selected hosts may be nonuniform. I rely on the [HOST audit](../neg-host/audit.md) and [build record](../neg-host/build.md) at `bf6b132256758aaf731d17ec3d3ff73bc102461d` for this external input. I did not rebuild it.

I searched the shared program and history indexes by terminology and meaning, local Lean declarations, academic titles and citation links, and web sources for probabilistic, nondeterministic and bounded-negation circuits. The two Morizumi titles have separate records. Related leads included [Jukna, arXiv 2012.12798](https://arxiv.org/abs/2012.12798) and [Jukna and Lingas on bounded negation width](https://doi.org/10.1016/j.jcss.2022.05.003). The November 10, 2026 S2AG CS snapshot has partial coverage, particularly for citations before 2020. The arXiv index ran through December 25, 2026. Some semantic shards were stale and there was no local S2AG citation profile for Fathi. These searches leave priority open.


## Reproduction and coverage

From the repository root run the following commands. The two Lean files use Std. The two replay scripts use only the Python standard library. Leave assertions enabled.

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-internal
python3 -B "$d/replay.py"
python3 -B "$d/controls.py"
python3 - "$d" <<'PY'
import os, pathlib, subprocess, sys, tempfile
d = pathlib.Path(sys.argv[1])
lean = [str(pathlib.Path.home()/".elan/bin/lean"), "+leanprover/lean4:v4.19.0",
        "-t0", "-DwarningAsError=true", "--root="+str(d)]
with tempfile.TemporaryDirectory() as build:
    subprocess.run(lean+["-o", build+"/Internal.olean", d/"Internal.lean"], check=True)
    subprocess.run(lean+[d/"Tapes.lean"], env=dict(os.environ, LEAN_PATH=build), check=True)
PY
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Internal.lean](Internal.lean) proves the witness implication in both directions, the balancing arithmetic, a column identity for lists of nested events and the resulting success bound under the count hypotheses. It allows arbitrary behavior of the evaluator away from valid codes. The extra vote term also occurs in the formal identities for columns two and four if one holds the list fixed while changing the column. It vanishes at actual inputs to these columns by (1).

[Tapes.lean](Tapes.lean) discharges the count hypotheses for the paired construction. It lists each of the four prefixes for every low integer less than $`4^m`$, counts the doubled pairs by base-four recursion and proves that every pair of words can be encoded. The theorem `Internal.fair` assumes $`m\ge4`$, monotonicity, correct evaluation on complementary pairs and a supplied score at most seven with the correct parity. In this file fill ignored data positions with ones and let the evaluator ignore them. This makes the full-length domination test agree with (4). The axiom printout gives `propext` for `witness`, `propext` and `Quot.sound` for `doubled` and `codes`, and those two plus `Classical.choice` for `balance`, `column`, `twoThirds`, `sizes`, `certificate` and `fair`. Formal coverage excludes the circuit translation, size bounds, chain search, external laws and general boundary construction.

[replay.py](replay.py) builds gate lists with explicit NOTs and evaluates packed truth vectors. It checks the frozen cuts, both masses, nesting, the unique inversion gate and all output counts. All 20 increasing tables on three bits pass with 163,840 data and coin word pairs in total. For the OR of three private blocks the results below include each of the eight score values. The block on two bits returns its first bit. On three bits it returns the first bit OR the AND of the other two. Both use the second bit as local rank.

| Data bits | Method | Data and coin pairs | Source gates | All receiver gates | Fewest correct words per input |
|---|---|---:|---:|---:|---:|
| 6 | Paired | 1,048,576 | 112 | 761 | 10,923 of 16,384 |
| 6 | Chain | 16,384 | 112 | 2,119 | 171 of 256 |
| 9 | Chain on six positions | 131,072 | 121 | 12,861 | 171 of 256 |

These are constructed sizes. The script checks the chain decoder against an explicit partition on all 8,190 words of lengths one through twelve and the thresholds at 97 even lengths. For the nonmonotone control of three-bit odd parity at `011`, two singleton witnesses and two choices of padding give four spurious accepting words. The paired circuit errs on 345 of 1,024 words. This refutes using that correction without the promise. The example alone gives no impossibility for other circuits.

[controls.py](controls.py) tests score sorting on 35,328 weighted profiles and (10) on 9,338 cases. For (11) it checks 561,680 transitions for $`2\le d\le119`$ and every smaller positive $b$ at minimum tail length. All 44,652 exact prefix boundaries have zero deficit. Deficits from zero through three occur respectively 166,626, 253,904, 134,758 and 6,392 times. The script compares extreme values over 62,560 leading groups for $`d\le20`$. With one data bit and $`d\le4`$ it checks three distinct exceptional-group calibrations on all three increasing one-bit functions, including 10,027,008 edges in the combined data and coin cubes. These finite checks provide additional controls on the hand proofs.
