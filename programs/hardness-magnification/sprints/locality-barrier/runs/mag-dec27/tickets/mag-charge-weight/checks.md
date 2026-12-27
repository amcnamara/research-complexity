# Result, comparisons and replay

**Candidate for the [cost obligation](../../../../../../OBLIGATIONS.md), 27 December 2026.** Starting revision `5e54b69c36885afff1821865a14394a0f1c3ed76`. The [balanced face argument](balanced.md) first reached main at `7b2cbf9854271d1232fcd9d66137f87698d3d3b1`. The [joint count](cost.md) gives $`3(N-u)-4d-O(N\sqrt{\log n/n})`$ as a lower bound on the ordinary ancestors of the observed signals at the exact square threshold. This still holds with one extra arbitrary Boolean answer. Here $d$ is listed width and $u$ counts the omitted rows, including a polynomial orbit correction. The [limitations](limits.md) include the actual loss on a prescribed face, failure with one unrestricted nonlinear exterior bit, and decision redesigns defeating the required observations.

The argument uses the supervisor's proposed common-weight test and the previously published capped cut. We choose a balanced suffix literal and one simultaneous filling in every block, so only a single exterior weight is used. The guard and threshold version suggested by the supervisor is checked [separately](balanced.md#the-proposed-guard-and-fill). The prior [parity result](../mag-charge-semantic/cost.md) at `6a77fd1c472b5dbd5d38664a2181e9cd90818d19` pays one bit per block. The [supervisor's affine test](../../reports/2026-12-27-052444-hour-02.md) at `3c3260fe06387f49de0f6ae22f7dce9b87dd99a2` and [ORACLE's multiple affine selectors](../mag-oracle-two/branches.md) at `99bd581b7e04babdd915afc102d954994301ec46` treat a different hypothesis.

In particular the branch with exactly half of the $`N-B`$ exterior entries set to one contains no affine flat of codimension below $`(N-B)/2`$. Fix a point of the flat. Any other point identical on its support must be that point by equality of weights. Projection of the direction space to this support is therefore injective. Thus the presence of a large affine flat inside this branch cannot be taken for granted. Conversely our argument does not handle arbitrary affine tests that distinguish balanced exteriors. We prove separation **on one layer**, without claiming it at every attainable setting.

## Unrestricted comparison

The strongest matched comparison identified here for the single decision bit remains [Thistlethwaite v3, Theorem 1.1 and Corollary 1.3](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=2), an external preprint. For every rational $`0\lt\lambda\lt 2+(\log_2 7-2)/14`$, in particular $`72/35`$, the lower bound is $`\lambda N`$ eventually. Its range parameter two permits $`\lceil n^{5/3}\rceil\le n^2\le 2^{n-\lfloor n/2\rfloor}`$ for large $n$. Definitions 2.1 and 2.2(a) give arbitrary binary outer gates and the same paid De Morgan inner convention. The [SYNTH accounting](../mag-synth/split.md) at `cd8a26494e2f0c0b040cb7f696c710a3acbfb021` absorbs unary signs and constants into the binary operations and the final predicate, and separately gives at least $`n-O(\log n)`$ charged NOTs for the ordinary decision circuit.

No bound here forces a small minimum decision DAG to expose the required messages. A distinct next test is whether any near-minimum circuit can be normalized to do so at additive cost $`o(N)`$. The guard in (12) uses a linear overhead and does not settle this. Even a universal linear estimate would leave the [size premise](../../../../../../STATE.md#sufficient-endpoint) open. For one fixed exponent the premise requires, for every positive integer $c$, some $n$ with exact decision size above $`2^n c(n+1)^c`$.

## Verification

Run from the repository root with the pinned Lean 4.19.0 and the shared mathlib build.

```sh
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge-weight
python3 -B "$dir/controls.py"
for f in Layer Guard
do
  (cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin) < "$dir/$f.lean" || exit 1
done
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

**Formal coverage.** Both files compiled. Each printed declaration used only `propext`, `Classical.choice` and `Quot.sound`.

* [Layer.lean](Layer.lean) proves `orbit` given the repeated seed, balancing, transported update and cardinality premises. `fill` constructs a common filling by trimming or extending the literal outside the free set. It proves at most as many changes of each sign as there are free positions. `middle_count` checks the largest-layer estimate. `joint` proves the product of central binomial coefficients is at most $`2^k`$ whenever $k$ joint bits suffice at fixed outside rows and the observed vector identifies all the indicated near-literal patterns. In application the bits are the cut values and the extra answers. Include exceptional blocks with empty free sets, whose sole possible pattern under the proximity hypothesis is the literal.
* [Guard.lean](Guard.lean), `raw_taps`, proves the one-missing-position bound when the possible unchanged sets are empty or an opposite-side pair and only observed raw coordinates can separate those choices.
* The MCSP circuit constructions and prefix action, interpretation of the path cuts, one-batch topology lemma, implementation of the redesign, estimates for the counterexamples and asymptotic substitution are hand arguments. See [earlier verification boundaries](../mag-charge-semantic/checks.md) for the capped induction. These checks do not constitute an independent review of the full result.

**Finite checks.** The [standard-library controls](controls.py) passed. They test the combinatorics on small dimensions and use no MCSP decision procedure.

* Even block sizes through twelve gave 3,367 capped faces and 35,186 middle-layer points. The four-block product test covered 14,641 products and 83,521 tables. The separate guard test checked 7,360 threshold fillings and 6,912 subsets of equal-weight copies.
* The rank example distinguished all local words at each of 50 fixed exterior weights and checked the joint image on 1,118,480 points. A toy catalog of 32-bit tables with all units, zero, the literal and all ones produced 18 images on a 65,536-point face, within the upper bound of 1,121 from (11).
* The redesign test checked every guard value, masked input and added gate count on 17,408 inputs. For groups of even size four through fourteen, all 251 pairs of missing raw slots gave collisions with the same internal wires. All 54 single omissions still separated this particular test family.

## Attribution and search coverage

[Zhang v1, Theorem 4.6 and its proof on page 12](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12) controls loss on a face of prescribed total dimension. It supplies the graph method used by the capped argument. It does not impose these per-block caps. The chunk witnesses also follow its Section 5.2. I checked the source model and path-cut argument. The latest-version metadata returned [Zhang's 20 December deposit](https://zenodo.org/records/25438060) and [Thistlethwaite's 6 December version](https://zenodo.org/records/25138478). The inspected PDF SHA-256 values were respectively `16a6d92edea237a47eb31c4714e008c741de3417b4556b814847c7fe3c560f24` and `b750bd3f97bd62556e0c58eca111cee9682891c34298b4001b394d56e41cf60a`. These preprints have not been independently audited here.

I compared the shared program and historical index under symmetric exterior weights, constant-weight sparse injection and subcube loss. The local history shard reported stale vectors. The academic lookup used the partial S2AG CS snapshot of 10 November 2026, Crossref-to-arXiv links through July 2026 and arXiv metadata through 25 December. Neither the Zhang record and concept DOI nor the Thistlethwaite v3 DOI resolved to an S2AG citation neighborhood. The web and index searches leave priority open.
