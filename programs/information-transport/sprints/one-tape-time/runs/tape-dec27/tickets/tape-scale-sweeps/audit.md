# Evidence, controls and remaining decision

**SCALE, candidate.** The [column lemma](columns.md) and [sweep construction](sweeps.md) exhibit actual data movement within the numerical gap of [the previous comparison](../tape-scale-queries/scale.md). The [pin argument](pins.md) and [monitors](monitors.md) test reuse of this query family under global exactness. The [scale obligation](../../../../../../OBLIGATIONS.md) remains open. No independent review of this extension is claimed.

| What a proof uses | What happens |
| --- | --- |
| Original donor law, actual erased writes and work-head visits | All but at most one packet per call contribute. Every donor gives actual positives. The proposed bill is $`o(N^{2\mu})`$ for each degree chosen first. |
| Also global soundness | The zero-prefix version meets it at $`\delta\le\min(1/3,4\sigma)`$. The obstruction is still absence of completeness on other easy inputs. |
| Exactness and the common projection (6) on the slice | A sparse translate of the donors forces $`\Omega(NS)`$ movement even for arbitrary call order and count, with small total log catalogue for other calls. |
| Projection condition only on observed paths | Negative certificates suffice on the translate at the proposed sweep count. A second easy law with a longer common prefix gives a polynomial-state monitor for arbitrary counts at the designated length. |
| Exactness without a projection hypothesis | None of the tests forces a cheap certificate or controls which calls the machine submits. |

The control reads and stores a suffix before using it, and every call traverses a positive fraction of the tape. It uses a single answer at the end. No printed decision at intermediate cuts or resetting head is assumed. The [alternating-block example](../../../../../../BASELINE.md) warns against charging a fresh tape for every revisit. Here the same stored layout is explicitly reused.

### Comparison with the original tests

Merely concatenating raw groups into a query could leave each local projection possible on a YES word while most whole queries are negative. In fact if the query reveals $`t`$ independent raw bits in fixed positions, its positive probability is at most $`|B_M|2^{-t}`$. When $`t\gt\log|B_M|`$, those positions alone certify most rejections with the corresponding probability bound. The weighted columns avoid this objection on the original donors. Their joint dependence across groups is essential.

In the [sprint's nondeterministic test](../../../../SPRINT.md) a guessed circuit can depend on the unread suffix. The lower bounds here use a common deterministic configuration at the cut, possibly after moving the cut deeper into a fixed prefix. With a guessed starting configuration one would have to account for that dependence. The conclusions stay on the threshold-dependent scale and do not contradict a guessed witness followed by verification. The examples do not give a separation against all fixed simulator degrees at a common source exponent.

The [two-stage comparison](../tape-synth-compose/compose.md) at `9f94bafd7342056dfe2da92682148f35587c3982` addresses a separate issue. Its toggle and flag test expose two independently positioned work heads. The consumer here is a unit-cost oracle. We neither import an additive one-head simulation from those stages nor turn a proposed upper allowance into a time lower bound on an implemented consumer.

### Related arguments and priority

* [Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, Theorem 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=11) treat bounded-error computation with an arbitrary oracle and $`N^{o(1)}`$-length calls. Here $`M=N^{\alpha+o(1)}`$ with $`\alpha\gt0`$. The [journal edition](https://doi.org/10.1007/s00224-022-10113-9) has separate numbering. No short-query lower bound is being applied to these words.
* [Li, materializers v4, Theorem 3.1 and Corollary 3.3](https://rstation.ai/api/v1/papers/p_vs_np_2/versions/4/download) require global exactness and one materialized output. Compare [ordered width v3, Propositions 1 and 2](https://rstation.ai/api/v1/papers/computer_science_2/versions/3/download) for counting and packing. We use the binary-order [packing derivation](../tape-scale-stream/cut.md) at `f8d6801feb03ac658231f08659784d708477d615`. The full positive word sequence in the control has $`2^{Jb}`$ possibilities on the donors. Small individual catalogues do not make this a small-image materializer.
* [Thistlethwaite's source and matrix calculation](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L215-L243) and [Khanukov's adaptive splicing](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L59-L124) are prior ingredients. The [row argument](../tape-scale-stream/travel.md) uses the asymptotic rank assertion of [Ballet et al., v2, Corollary 8.10](https://arxiv.org/pdf/1906.07456v2#page=31) only at sufficiently large degrees. This is an external mathematical premise.
* [Tamo and Barg, Proposition 3.2](https://www.terpconnect.umd.edu/~abarg/626/72-LRC%20Codes14.pdf#page=4) gives the annihilator on cosets. Vandermonde inversion, interpolation, binary dot-product encodings and prefix trees are standard. Within this run [the earlier source comparison](../tape-source-repeat/test.md) at `c0b3ebfed79a7bca3b6089cbff31e94aba31f723` already exploits contiguous additive cosets and a shared Lagrange denominator. It tests neighboring polynomials at random points on a different row source. Here a deterministic sweep writes a moment for **every** coset, the moment as a function of the coset has low degree, and extra mask positions let one recover a bit at bounded circuit cost per column.
* [The previous query ticket](../tape-scale-queries/queries.md) at `69e938735126c4e58ee2eac0151020e14805ebc2` supplies the packet theorem and the [certificate criterion](../tape-scale-queries/polarity.md). The bounded-count statement in [monitors.md](monitors.md) is a direct application of that criterion. The extra steps here are the choice of a common sparse translate, charging a shared input restriction once in (8), and fixing a common short region for a list of partial query patterns. A different method of paying for shared positions might yield other consequences.

Searched the program and historical indexes on cosets, polynomial donors, one-tape splicing and oracle queries, the local academic titles for locally recoverable codes and one-tape MCSP, and current web sources for the cited arguments. Historical vectors were stale. The local snapshot reported S2AG CS v2 from 10 November 2026, Crossref to arXiv from July 2026, and arXiv updates through 25 December 2026. For arXiv 1311.3284 and DOI 10.1109/TIT.2014.2321280 the same search returned 321 S2AG citing records and two Crossref records with no local outgoing references. The CHMY journal identifier had nine citing records and 41 references, with no direct match on the STACS DOI. These counts are discovery coverage, with overlaps and omissions. Priority of the combined argument is unresolved.

### Verification

* [Columns.lean](Columns.lean) checks bijectivity on single and multiple blocks, factorization using interpolation, and the formal degree argument for summed translates. Assumptions include group enumeration, the permutations under translation and the degree and fibers of the inner polynomial.
* [Inverse.lean](Inverse.lean) checks the explicit weights at their own node and at all other nodes, and identity (5) for arbitrary received rows. Assumptions are characteristic two, a sparse polynomial with nonzero linear coefficient and distinct nodes in a common fiber.
* [Pins.lean](Pins.lean) checks existence of one offset given the injectivity and finite cardinality inequalities, the sum of the pin costs and agreement under copying. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The ten printed declarations use only `propext`, `Classical.choice` and `Quot.sound`, with choice absent from `pinned_replay`. The earlier [finite counting lemma](../tape-scale-stream/Packets.lean) is used in the mathematical argument, without a formal integration of the machine proofs.
* [replay.py](replay.py) checks 5,424 monomial positions by interpolation at width four. At width eight it checks the explicit inverse on every pair within each group, recovers rows by 737,280 mask reads and checks 1,474,440 append positions across 120 cases of slab width and shift. It tests the rational powers through degree 256. These are small algebra and position checks. The finite sizes test these identities separately from the asymptotic choices of parameters. The script does not simulate the entire machine or decide any circuit membership question.
* The machine implementation and timings, source and gate estimates, entropy statements, use of global soundness, packet splicing, monitors and asymptotics remain mathematical arguments.

Run from the repository root.

```sh
dir=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-sweeps
python3 -B "$dir/replay.py"
(
  root="$PWD/$dir"
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Columns Inverse Pins
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j 2 "$root/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** Require any proposed obstruction to say which unforced data condition prevents both the original positive sweeps and a switch to other words on the edited inputs. A concrete successor test is whether the same small set of raw coordinates can certify replies after the machine changes its group partition as a function of the observed prefix. The current proof needs the prescribed projection or a separately justified small monitor.
