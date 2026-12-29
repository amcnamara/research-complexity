# Three rejecting pairs on the same extensions

**Candidate for [alternative](../../../../../../OBLIGATIONS.md).** After complete redesign, exact parity with $`\ln H=O(n^{3/5})`$ forces all three rejecting pairs on the **same base, pool, extension size and rare sample event** for all but $`O(n^{3/5})`$ sizes of the rejecting parity in the test interval. Keeping even one pair absent throughout that event on one family costs $`\ln H=\Omega(n^{29/40})`$ for exact completion. Yet two small printed boards can pass the occurrence test for every sample of the specified advice form and fail every omitted even layer. A square fitted to their signed count detects the failure. **The general exact lower bound $`\ln H=\Omega(n^{3/5})`$ remains open.**

## What can change before the test

Use the [joint observation and cost model](groups.md#the-observations) with at most $n$ marked addresses among $`4^n`$. Prepare both valid right-charge questions before receiving the two bits. Charge both prints, setup, supplies with full addresses, inspection and decoder probes. All valid supplies must work. Allow physical sharing and cancellations. The cap $H$ on each board counts every actual full face on both halves. The probes for inspection and for the empty setup with all four continuations are $`q_0,Q=2^{o(n)}`$.

Choose the two sign functions, weights and decoder first. On a common top cube of $n$ addresses the decoder freezes and the integer scores have absolute margin at least one and membership coefficient norm at most $H$. This holds with probability $`1-o(1)`$ over the cube. A projection or XOR up to complements already requires $`H^2\ge3^n`$. Orient the remaining table to accept the exceptional pair $`(+,+)`$ on even inputs, interchanging parities if needed. Write $f,g$ for these oriented scores. On odd inputs each of $`f,g,fg`$ is positive precisely on its own rejecting pair $`(+,-),(-,+),(-,-)`$, respectively.

Fix any base $X$ and disjoint pool $V$ in that cube with $`q=|V|=\Theta(n)`$. Test $`X\cup Y`$ with $`Y\subseteq V`$, $`j=|Y|\le m=\Theta(n^{29/40})`$. In the [original repair window](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/layers.md#finding-many-negative-odd-answers-together), $X$ is the union of the fixed marks and one chosen set of size $a$ outside $V$. An extreme signed sample at that base keeps both old odd answers negative on **every** extension. Here the choice of $X,V$ can depend on all redesigned scores and any base observation. For each size use uniform $j$-subsets of the pool, or arrange $m$ groups of $`b=\lfloor q/m\rfloor`$ addresses and mark one uniform address in each of $j$ uniformly chosen groups. The grouping can also depend on the scores.

## Exact necessities

1. In [the grouped test](groups.md#squared-tests-of-arbitrary-coefficients) mix the sizes by $`\mathrm{Bin}(m,1/2)`$. Take **any** polynomial $p$ in the marks of group degree at most

```math
 t=\left\lfloor\frac{m}{2}-\frac{\ln(4H^2)}{2\ln(2b-1)}\right\rfloor
   =m/2-O(n^{3/5}/\ln n).
```

For each $`F=f,g,fg`$ its positive rejecting cell carries between $`3/8`$ and $`5/8`$ of the total $`p^2|F|`$ mass. The proof scales the centered functions of one group by $`1/(2b-1)`$. Parity multiplication between two such scalings has the same norm whether a monomial requires one address or none. Tensoring charges degree twice and leaves the coefficients of $p$ unrestricted. Thus each cell determines all polynomials through degree $t$ on that family. Using all partitions gives at least $`\sum_{i\le t}\binom qi`$ points per cell on the full truncated family.

2. [Joint truncation and size averaging](counts.md) give each cell probability at least $`\exp(-O(n^{19/40}/\ln^2 n))`$ in a common central band. For any one nonnegative weight $W$ of membership coefficient norm $K$ and mean at least one throughout an interval, the three means of $`WF`$ exceed half the mean of $W$ together on all but $`O(1+\ln(KH^2)/\ln n)`$ rejecting sizes there. The exceptional sizes can depend on $W$.

3. For [the additional signed sample](tails.md) take $`l=\lceil10^7 n\ln n/m\rceil`$. The sample $T$ is a sum of signed active tagged subsets divided by the square root of their count, with polynomial advice, $`\exp(O(l))`$ active words and at most $`8l`$ probes per word. A single table meets the high moment estimates for every base and permitted layer. On **each** full or grouped family, for each such sample satisfying the stated bounds, all but $`O(n^{3/5})`$ rejecting sizes $`\lceil m/4\rceil\le j\le m`$ satisfy

```math
 \Pr_j\{\text{specified rejecting pair},\ |T|\gt n^{1/5}\}
 \ge \exp(-O(n^{3/5}))
```

for all three choices at once. The three inputs necessarily differ. Approximate $T$ across all sizes by a single polynomial at that base and use its normalized even power of order $`\Theta(n^{3/5}/\ln n)`$. The log coefficient price is $`O(n^{3/5}\ln n)`$. Taking a larger power gives the [conditional repair bound](tails.md#if-a-required-pattern-is-absent) above. The weights are analytic tests. Their [table costs](tails.md#price-and-use-of-the-diagnostic) are separate from board printing and they supply no extra answers.

## Testing inexact boards separately

On the [earlier positive-multiplier boards](earlier.md), two explicit weights make the combined signed mean negative on every odd size for **all** sign tables. They violate the grouped mass test even with a multiplier on one side only. With the additional simultaneous advice choice proved there, two rejecting pairs disappear on every odd extension of one base.

The [parent](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/result.md#exactly-where-parity-fails) already passes three-pattern tests on linear interior layers. On its selected repair base two cells are empty. It fails even the constant interpolation test, the density bound, the first two mean tests and their rare-region versions. Its stronger repair price $`\Omega(m\ln n)`$ for each log norm uses those fixed odd answers.

For the new [two controls](boards.md) take $`k=\lfloor n^{11/20}\rfloor`$ and $`R=km/n=\Theta(n^{11/40})`$. Both use a [first signed count](sample.md) with this $k$ and the smaller sample above. These are nonuniform polynomial prints. Fix all advice before the placement. Each supplies a fixed valid exterior face, has zero setup and decoder probes, $`q_0=O(k)`$, and counts exactly $`6U_i+5`$ faces for $`U_i`$ active units, even at a tie. Both have $`\ln H=\Theta(k)`$, reject every odd input, and accept exactly a prescribed set of at most $`\lfloor k/\lceil\log_2 n\rceil\rfloor`$ even sizes. A central choice makes error under uniform subinputs of every top cube tend to zero. Every input of each omitted even size is wrong.

The [comparison](comparison.md) gives the following distinctions.

* On every tested odd layer in both full and grouped families, both controls have positive means above one and constant probability per cell even after any nonnegative normalized weight with log coefficient price at most $`cR\ln n`$ or degree at most $`cR`$ for a small absolute $c$. Interpolation follows through a small constant times $R$. Ordinary candidate cubes have smaller budgets as detailed there.
* For $`e=1`$ both signs are negative above the rare cutoff. The conditional repair cost applies to each score if that absence is retained. For $`e=0`$ the three occurrences above the cutoff hold on **every** tested odd layer for every successful second sample of the specified advice format. More generally the first signs accommodate a list of at most $`2^{n^C}`$ laws per layer with [bounded second moment of the density](sample.md#many-further-laws-with-limited-descriptions), fixed before those signs. Selection from the list may be adaptive. Advice length can grow with the fixed integer $`C\ge12`$. There is no simultaneous guarantee for unbounded descriptions. At cutoff $`n^{1/10}`$ both controls pass for every sample satisfying the analytic bounds.
* For both controls a [single fitted square](comparison.md#a-weight-fitted-to-the-first-count-detects-both-controls) of log price $`O(R\ln n)`$ reverses the first signed mean on every tested odd layer. After positive scaling the mean with the square tends to $`-7/4`$. The first cell carries less than $`3/8`$ of its required mass. This matches the order of the least log price for reversing a mean. Full interpolation through nearly $`m/2`$ is unproved for the controls.

Exactness identifies the sign of parity times each score on **all** inputs and gives positive scores on **every** accepting layer for the root count. The omitted layers break both steps. This explains how even common rare occurrences can survive. Sharing physical verification gates preserves the common restriction and the actual unsigned counts. Free choices of the two answers on rejecting inputs can change the weight that detects a failure. No conclusion follows here for free mixed descriptions outside the sparse model or for a general PPAD separator.

**Next decision.** On the space of group degree at most $t$, test the three quadratic forms in $p$ obtained by subtracting $`3/8`$ of the total $`p^2|F|`$ mass from the mass in its own rejecting cell. Can every putative cheap exact pair be forced to have a negative direction on one family? The controls exhibit such a direction only for their own weights. The missing implication is uniform over redesigned signs and representatives. A sharper adverse example would have to pass these forms well beyond the small degree range proved here.

## Exposure and prior work

I authored [the minimum-score result](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/result.md), the [layer-gap argument](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/result.md), [the positive correction examples](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/result.md) and the preceding count and geometry studies. Before comparison I predicted all three pairs on each single truncated family by alternation if one were missing, and suspected that suitable inexact signs could still pass. The present proofs have that prior exposure. Independent review is pending.

* Aspnes, Beigel, Furst and Rudich, [authors’ text, Lemma 2.1, Theorem 2.2 and Lemma 2.3](https://cs.yale.edu/homes/aspnes/papers/stoc91voting.pdf#page=10), [conference](https://doi.org/10.1145/103418.103461), [journal](https://doi.org/10.1007/BF01215346), give the square and dimension argument for parity disagreement. It already yields (1) of [the density proof](counts.md#many-compatible-ordinary-cubes) after truncation. Here both scores must survive the same restriction. The grouped calculation controls even the full absolute mass against every low-degree square with many possible marks per group.
* Sherstov, [journal preprint, Theorem 4.3](https://arxiv.org/pdf/0906.4291#page=17), [publication](https://doi.org/10.1137/080733644), computes the singular values of a pattern matrix. Our operator is multiplication on a single product probability space between two degree scalings. Its bound follows from the two one-group norm calculations.
* O'Donnell, [Theorem 9.21](https://arxiv.org/pdf/2105.10386#page=262), [book](https://doi.org/10.1017/CBO9781139814782), gives the Boolean moment inequality. [Claim 4 of the limited-independence notes](https://www.cs.columbia.edu/~rocco/Teaching/S24/Scribe/2024-02-27-scribe-notes.pdf#page=4) gives the finite-field evaluation construction. The sample arguments here control all low-degree weights by projection and separately obtain high relative moments for the smaller subsets.
* Kontogiannis, Panageas, Pollatos and Yan, [v3, Section 4, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23), provide the signed geometric correspondence. I use the earlier [geometric conventions](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#geometry-and-signs), [seam construction](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/boards.md#geometry-and-verification) and [layer formula](https://github.com/amcnamara/research-complexity/blob/9a44d91305e806ec5456a282fb242d6babaf2faf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-counts/layers.md#what-any-subexponential-exception-must-do).

Priority remains open. The search covered program and historical records, semantic matches, [the academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and external texts on parity agreement, polynomial thresholds, restrictions, pattern matrices, moment bounds and signed counts. I checked references and citations by the linked preprint and publication identifiers where available, including `10.48550/arXiv.2609.23879`. Local arXiv metadata reach 25 December 2026, Crossref links to arXiv July 2026 and S2AG CS 10 November 2026 with citing years from 2020. Some historical vectors were stale, several reference lists were empty and the voting-polynomial journal identifier lacked a local match. The cited author text and preprints were used for theorem locators. Equivalence of other editions is unchecked.

## Verification

* [earlier_check.py](earlier_check.py) checks 36,096 score and weight cases and 6,975 increments for the earlier examples.
* [groups_check.py](groups_check.py) checks 2,303 operator cases, 344 grouped tests, 11,151 size pairs and 2,304 parity cases. [sample_check.py](sample_check.py) checks 2,340 thinning cases, 1,101 support and covariance calculations, 136 grouped cases and 240 projection diagonals.
* [tails_check.py](tails_check.py) checks 2,736 relative sign coefficients, 648 Taylor estimates, 7,180 support aggregations and 880 tilted moments. [boards_check.py](boards_check.py) checks 29,160 word and size cases, 66,792 threshold and tie cases, the four limiting means, 81 full boards and 6,561 ordered pairs with the pinned enumerator. Testing the scale exposed a parity issue with even tag counts. The proof and tests use $`2N'+1`$ and double the subtraction.
* [Local.lean](Local.lean), [Tails.lean](Tails.lean), [Boards.lean](Boards.lean) and [Earlier.lean](Earlier.lean) cover 25 finite lemmas in Lean 4.19.0, including the one-group and tensor inequalities, projections, weighted mass estimates, integer signs and the cutoff. Reported axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. The asymptotics, simultaneous probabilistic choices, full operator argument and physical constructions are hand proofs. No large successful advice string or complete circuit serialization was computed.

Replay from the repository root using the pinned sibling math checkout.

```sh
set -eo pipefail
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns
for f in groups_check sample_check tails_check boards_check earlier_check
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
work="$PWD/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for f in Local Tails Boards Earlier
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$f.lean"
done
```
