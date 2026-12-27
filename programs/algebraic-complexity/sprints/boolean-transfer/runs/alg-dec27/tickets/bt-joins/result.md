# Cubic cost of passing from perfect matchings to odd factors

FACE · `alg-dec27/bt-joins` · candidate for `face` · 27 December 2026 UTC

**Decision.** Averaging matching rows and factoring the remaining nonnegative matrix separately costs $`\Theta(n^3)`$ extra terms. This holds for every fixed positive fraction of the original matching product and shift, uniformly even as the original shift goes to zero. Changing the row distributions alone cannot make this transfer subcubic.

## Statement and proof map

Let $n$ be even. In the complete graph, write $`N=\binom n2`$ and $`c_U(X)=|X\cap\delta(U)|`$. Columns are all odd vertex sets $U$. For $`0\lt t\le1`$, let $J_t$ have entries $`c_U(X)-t`$ on graphs with all degrees odd, and let $P_t$ restrict these rows to perfect matchings. A row can freely choose any law $`\mu_X`$ on perfect matchings before seeing the column. Reuse an arbitrary nonnegative factorization of $P_t$ by averaging its row vectors, then multiply by $`0\lt\alpha\le1`$. To get $`J_{\alpha t}`$ the extra terms have to sum to

```math
R_\alpha(X,U)=c_U(X)-\alpha\,\mathbb E_{\mu_X} c_U(M).
```

The minimum of $`\mathrm{rank}_+(R_\alpha)`$ over laws making this matrix nonnegative is $`\Theta_\alpha(n^3)`$ for fixed $\alpha$. Factors can use unrestricted nonnegative reals. The cost counts terms, with exact equality required at every entry. No constraint on the complexity of choosing or sampling the laws is needed.

* [Exact shift and the oriented matrix](transport.md). Shortcut a path decomposition and pay the triangle slacks plus deleted edges. At $\alpha=1$ three tight triples per outside pair leave a matching on a single star. Its positive residual entries force the center to oppose at least two leaves. Three disjoint packing arguments then bound the area of every positive rectangle. The supervisor supplied the shortcut, tight triple and packing tests.
* [Constant attenuation and a metric consequence](attenuation.md). For $\alpha\lt1$ the shortcut law already has full positive support. To test values instead, make many copies of a star. Whole-component cuts bound the expected number of broken copies under the same law. Group cuts then give a positive test using four bits that no assignment to just two bits can force in expectation. Localizing biased characters in each nonnegative term and counting its contribution by its mean gives a cubic lower bound. This part also yields a cubic lower bound for lifts containing the odd cut vectors and imposing $`d_{ab}+d_{ac}\ge\alpha d_{bc}`$ for all triples.

Let $F_t$ have entries $`|x\setminus y|-t`$ on all accepted and rejected graphs for the even-component predicate. The [FACE boundary identity at the published revision](https://github.com/amcnamara/research-complexity/blob/4972d335b667ca01f595f6931a4209353dbaefba/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-face/boundary.md#the-oriented-matrix-reduces-to-the-extreme-inputs) supplies the last $2N$ terms in

```math
\mathrm{rank}_+(P_t)\le\mathrm{rank}_+(J_t)
\le\mathrm{rank}_+(F_t)
\le\mathrm{rank}_+(P_t)+n\binom{n-1}{2}+3N .
```

This closes the missing polynomial upper transfer at the **same** shift. It also works after minimizing over shifts. The lower bounds price the separate remainder only. They give no lower bound on the difference between unrestricted ranks, on the ordinary Hamming matrix, or on general Boolean circuits. The obligation for arbitrary separators stays open.

## Prior work and limits of the comparison

* [Walter and Weltge, v1, p. 4](https://arxiv.org/pdf/1805.10325v1#page=4) (25 May 2018, [journal version](https://doi.org/10.1016/j.orl.2019.05.004)) describe minimal $T$-joins by edge-disjoint paths and identify the perfect matching face. Their [Appendix A, Lemma 11](https://arxiv.org/pdf/1805.10325v1#page=9) uses a union of flow formulations with a bound exponential in $`|T|`$. We set $T$ to all vertices, take the matching product as given, and count only the extra terms needed after averaging. Their exact face and radial cone results do not price that residual.
* [Chan, Lee, Raghavendra and Steurer, v3, Lemma 3.3](https://arxiv.org/pdf/1309.0563v3#page=14) (8 February 2016, [journal version](https://doi.org/10.1145/2811255)) give the bounded-degree consequence of Chang's lemma. The attenuation proof includes its elementary bounded-density variant allowing zeros. The placement count keeps the factor mean to avoid a loss in logarithms. The graph-specific step is getting the test gap against every choice of the matching laws.
* [Improved compact formulations for metric and cut polyhedra](https://doi.org/10.1016/j.endm.2016.03.017) and [Nguyen, Minoux and Nguyen, Networks 69 (2017)](https://doi.org/10.1002/net.21723) address sparse graphs. Their $O(nm)$ size with $m$ edges allows cubic size on complete graphs. Our companion bound applies even to intermediate projections required to contain the odd cut points and satisfying the relaxed triangle inequalities. This comparison uses the published abstracts.
* [SYNTH, `bt-odd/gates.md` at the supplied revision](https://github.com/amcnamara/research-complexity/blob/4c551c01c9524ce76cbc5f4282ee0b53c2d0d74f/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-odd/gates.md) reports exponential peak width for individual weak-parity prefix terms on each row class at every positive shift. The character count is specific to those terms. Their sum has ordinary real rank at most $N+1$. That comparison neither bounds its unrestricted nonnegative rank nor prices row averaging. The present proof uses no prefix order or gate-width premise.

**Priority is open.** Searches covered the published program index and historical records, the Lean index, the local academic graph and public sources on joins, metric formulations, cut slacks and LP factorization. The local snapshots reported S2AG CS v2 on 10 November 2026, arXiv 316 through 25 December 2026 and Crossref to arXiv in July 2026. Semantic search fell back to lexical retrieval where vectors were stale. A broad academic query hit the temporary storage limit. Narrow title and identifier queries worked. Reference and citation checks on the two arXiv and journal identifier pairs and the metric DOIs had partial coverage, including empty reference sets and a missing journal match for Walter and Weltge. The comparison uses the cited preprint locators. Full edition and priority checks remain outstanding.

## Verification and remaining decision

From the checkout root, run

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-joins
python3 -B "$d/replay.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Local.lean")
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Finite replay](replay.py) used exact integers and rationals. The shortcut identity passed on all 1,032 odd graphs on four and six vertices against all odd shores (32,832 entries). The oriented boundary identity passed on all 943 accepted and rejected pairs on four vertices. For a representative star at each of $`n=6,8,10`$, the triple tests left exactly three matchings each among 1,065 total candidates. All 2,016 surviving residual entries passed. All 36 two-bit restrictions passed. All 945 matchings on two stars and a special pair passed the whole-component expectation test and 7,560 split bounds. With 12, 24 and 48 stars, the respective laws in the replay gave $`r_3-3r_1=24,23,45/2`$ at $`\alpha=1,1/2,1/4`$.

[Lean 4.19.0](Local.lean) checked the Boolean step, path telescope, forced-pair arithmetic, two local restriction tables and scaled gap arithmetic with warnings as errors. `#print axioms` gave none for `step`, `star_pins` and `metric_pins`, and only `propext` and `Quot.sound` for `shortcut`, `forced_pair` and `gap`. The graph constructions, probabilistic bounds, counting argument and lift implication remain hand proofs. No independent review is claimed.

A distinct next test would allow the product and correction to share factors. A subcubic claim for that model needs to specify how the original terms can change. If the multiplier can vanish with $n$, the quantitative bound here is only $`\Omega(\alpha^{10}n^3)`$ for $`n\ge C/\alpha`$ with an absolute $C$. The optimal dependence on $\alpha$ remains open.
