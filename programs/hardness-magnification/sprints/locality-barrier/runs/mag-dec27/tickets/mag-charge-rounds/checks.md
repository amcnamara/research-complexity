# How many rounds buy the sequential price?

**Cost obligation.** The pair result has an independent internal confirmation. The shared-gate extension is a candidate. At $`s=n^2`$ for exact MCSP, let $`N=2^n`$, $`B=2^m=\Theta(n^4\log n)`$, $`L=N/B`$, $`t=\lfloor s/32\rfloor`$, $`T=Lt`$ and $`H=T\log_2(B/t)=\Theta(T\log n)`$. Count inner AND, OR, NOT and constant gates. The required local lists of total width $`o(N)`$ identify the exact projection of each block or absence, even on rejected combinations of live blocks. Also require the exact decision on every input. All logs below are binary.

**No for logarithmically many rounds.** With fixed pairs, a fixed schedule and free processing between rounds, the optimal number of arbitrary answer bits is

```math
Q_{\min}(R)=\Theta\left(\frac{H}{\log(2R)}+T\log\log n\right).
```

| Choices | Answer cost |
|---|---|
| Frozen, or any bounded number of rounds | $`\Theta(H)`$ |
| $`R=\lceil\log n\rceil`$ | $`\Theta(H/\log\log n)`$, a factor $`\Theta(\log n/(\log\log n)^2)`$ above the target |
| $`\log(2R)=\Omega(\log n/\log\log n)`$, including fully sequential | $`\Theta(T\log\log n)`$ |

[Independent CHECK](../mag-check-rounds/review.md) at `4ec50e942742db4109ee5660df239b61acb4be54` confirms both directions for $`1\le R\le B/2`$ at `d63c99bdb3e4552b416356b2bfd91a5a9acaab00`. Both reviewed files are unchanged. That review records the earlier exposure, first adverse tests and the boundary between formal lemmas and hand verification.

The target price is attainable exactly when $`\log(2R)=\Omega(\log n/\log\log n)`$. A polynomial in $`\log n`$ rounds still falls short. Rounds of order $`2^{c\log n/\log\log n}`$ suffice for any fixed $`c>0`$.

* [Lower bound](lower.md) at `cadf3cfb1727fdee46ad6fb5d6550804ae837d87`. It holds for every fixed schedule, unequal round sizes, a fixed direct sample of $`o(B)`$ positions per block, arbitrary global advice and all dependence on completed rounds. The supervisor suggested the largest round in each block, affine balancing and conditioning a powered walk on hitting that round. The reciprocal count makes the test simultaneous across blocks with different selected rounds. The sequential floor uses [the earlier pairs](../mag-charge-hybrid/pairs.md) and [causal control](../mag-charge-hybrid/causal.md) at `b0ed86a7d3fdcd82a107fbb1d27df9f3ef436c2c`.
* [Upper bound](upper.md) at `d63c99bdb3e4552b416356b2bfd91a5a9acaab00`. It chooses the schedule and matching, uses zero direct positions and works for every catalog of log size $`O(s\log n)`$ per block. It makes every choice of the batch before any of its readings. Only after decoding a batch does it replay the pairs individually. The catalog fractions evaluated during replay influence later rounds. This controls correlated errors. Subdividing a batch while ignoring extra feedback also permits schedules with more rounds, up to one per pair if counting globally.
* All advice can be supplied in one layer, locally in each block. With a separately charged final decision via the [projection tree](../mag-merge/decision.md) at `17cd902514466798689f3623a3d6b2ea475cf952` the construction has arity $`O(B)`$, $`O(QB)`$ total pins and $`O(n/\log n)`$ queries on a path. If the full answer string is required up front, free processing of the local lists gives exact decision as well. Supplied selectors need at most $2N$ ordinary gates for multiplexing and one language can use two additional shared constants. Producing the selectors, updating the catalog and computing the local lists are **free operations of this model**.

## What transfers to shared gates

[The depth bound](depth.md) at `80f15854f2bacfde8ec9b41ae1cc6e14b3bd9555` uses the [stage sampler](stages.md) with the coefficient correction at `39bb034f44276743ca8ae05f72187a644db86f7a`. For at most $`(3-\delta)N`$ ordinary binary AND and OR gates, let $D$ be the ordinary binary depth of list ancestry left after detaching the $Q$ arbitrary gates and any $k$ further signals, with minimum value one. The candidate gives

```math
Q+k=\Omega_\delta\left(\frac{H}{\log(2D)}+T\log\log n\right).
```

This allows arbitrary sharing and nesting, counting each physical gate once. It uses predictable invisible changes on a subfamily of inputs, without requiring the DAG to implement pair readings. [The earlier independent check](../mag-check-hybrid/review.md) at `ee8ef6af1c1f0be8549f3c17504d317511ec4816` covers the unconditional second term for this gate budget at `0345c16cba57bc4415808b39d9eb3345cea0df74`. The new depth term additionally uses [the earlier bounded local tests](../mag-charge-hybrid/reuse.md#2-obtain-many-local-tests-before-placing-changes) at `27b391b1956cf738475488de742bf515d22cbd65`. Those tests and their use here remain hand arguments outside that verdict.

**Placement boundary.** The supervisor's [stable windows](../../reports/2026-12-27-095444-windows.md) at `428ca324f68f4d44e68199ddfced89a57c578af2` retain fixed disjoint groups of size at most three with a mark in each. They allow up to $Cd$ lost marks after $d$ changes in the window, using biased flips and fiber masses. This handles [ORACLE's signed updates (22)](../mag-oracle-feedback/causal.md#application-to-irreversible-control-with-either-sign) at `7ef99f30dbdfa9b52f3d367f36f02d613dd74d17` across consecutive layers with arbitrary input placement. Here the stage lemma needs only a global linear count along each history, with no quotas in fixed groups. It requires the flags on the sampled cube to work jointly, allowing one variable per conflict pair. In particular it carries no allowance for losing marks inside a stage. **Fixed groups with no losses and unrestricted joint toggles are the common case** in the overlapping stage range, using an empty conflict matching here. The placement arguments use different hypotheses beyond this case.

**Other controls.** [ORACLE's half-batches](../mag-oracle-feedback/batches.md) at `4e1cade36a4e8ab1e806943441a6ab06f343114c` adapt the walk and replay to equal batches where any half may be read. For powers of two $`R\le n^{1/4}`$ the candidate there gives $`\Theta(H/\log(2R))`$. The partner floor uses the requirement of one read per fixed pair. [SYNTH's decision control](../mag-synth-sparse/audit.md) at `d10a96494fd89fefdad6cb2ee4ee389505e36704` uses at most $`(4+o(1))L`$ arbitrary queries of arity at most $B$ for membership alone. The lower bounds here rely on recovery of a product of projections.

**Remaining decision.** The [cost obligation](../../../../../../OBLIGATIONS.md) for full redesign stays open. The immediate test is whether small answer cost and exact recovery can coexist with long chains of mutually influencing mergers after every small cut. At $`Q=O(T\log\log n)`$, finding even a linear subfamily of the separated mergers of height $`2^{o(\log n/\log\log n)}`$ after $`k=O(T\log\log n)`$ detachments would contradict the stage bound. Test height on paths that can actually carry a change under the common controls. A purely topological long chain may include constantly forced gates. No gate implementation at the free price or general depth reduction has been established. The ticket makes no class separation claim.

## Prior work and priority

**Walk estimates.** The grid gap is [Hoory, Linial and Wigderson, Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69). [Alon, Feige, Wigderson and Zuckerman, Section 4, Lemma 3](https://www.math.tau.ac.il/~nogaa/PDFS/derand5.pdf#page=11) already give the step factor $`a-2\epsilon`$ for changing sets of equal density $`a\ge6\epsilon`$, with $`\epsilon`$ bounding the nonconstant operator norm. Compare [Ta-Shma and Zadicario, Theorems 1 and 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol317-approx-random2024/LIPIcs.APPROX-RANDOM.2024.31/LIPIcs.APPROX-RANDOM.2024.31.pdf#page=1). These imply the needed unweighted lower and weighted upper estimates directly. For the latter retain each point independently in each layer with probability its weight. If the realized densities are $`p_j`$, the adjacent factor in Theorem 1 is bounded by $`\sqrt{(p_j+\epsilon)(p_{j+1}+\epsilon)}`$. Include the two end factors and average over the independent layers to obtain $`\prod_j(\mathbb E p_j+\epsilon)`$. For one layer the estimate is immediate. The direct norm argument in [lower.md](lower.md#conditional-walks) is included for the constants. [Impagliazzo and Kabanets, Theorem 3.5](https://www.ias.edu/sites/default/files/math/Impagliazzo_Kabanets_Constr.pdf#page=11) states a useful fixed-set upper bound. The issue here is fitting the powers, allocations and data in small inner witnesses while charging histories outside.

**Learning and advice.** Compare [Littlestone, p. 290](https://ai.stanford.edu/~pabbeel/depth_qual/littlestone1988.pdf#page=6) on updating a finite consistent class and [Böckenhauer et al., extended abstract, Definitions 2 and 3](https://citeseerx.ist.psu.edu/document?doi=e56ff36f96e6eeb467e0957920e6ec2ce657188a&repid=rep1&type=pdf#page=4) on string guessing with and without past letters, also [journal record](https://doi.org/10.1016/j.tcs.2014.06.006). The timing in [Adversarially Batched Online Learning](https://arxiv.org/abs/2611.17500) also freezes policies between updates. Our task uses exact recovery from one selected endpoint per pair and global advice. Past **unread** letters must first be reconstructed. Replay charges low probabilities to shrinking sets and high probabilities to the time spent unmarked. The finite checks distinguish this from summing stale marginal costs.

**Circuit comparison.** [Zhang v1, Theorem 4.6](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12) bounds subcube image size in a fixed small binary graph with a bound on the number of outputs. A face selected after fixing answers would need additional justification to work for all strings. Here the sampling law is common to all strings. [Thistlethwaite v3, Theorem 1.1, Corollary 1.3 and Definitions 2.1–2.2](https://zenodo.org/records/25138478/files/unrestricted_gap_mcsp_beyond_2N_v3.pdf#page=2) give a direct decision comparison, including $`72N/35`$ outer binary gates at $`k=2`$, $`s=n^2`$ for sufficiently large $n$. This is a different output requirement and gate model. The latest Zenodo records on 27 December 2026 still point to those versions. The respective PDF SHA-256 values checked are `16a6d92edea237a47eb31c4714e008c741de3417b4556b814847c7fe3c560f24` and `b750bd3f97bd62556e0c58eca111cee9682891c34298b4001b394d56e41cf60a`. These are statement and method comparisons, without an audit of either preprint.

History and program searches used rounds, projection recovery, sharing, sampling and batched advice. Some history vectors were stale. Academic searches covered batch learning, feedback, string guessing, expander hitting and confinement. Citation and reference samples included the string guessing journal record, the batching preprint, the expander survey, the changing-set literature, Littlestone and both Zenodo identifiers. The local S2AG computer science snapshot of 10 November 2026 is partial, with Crossref-to-arXiv links through July and arXiv metadata through 25 December. Neither Zenodo record had a usable S2AG neighborhood. Literature priority is open.

## Reproduction and verification limits

From the repository root with Lean 4.19.0 and the adjacent matching Mathlib build, run

```sh
set -e
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-charge-rounds
python3 -B "$dir/replay.py"
python3 -B "$dir/sampling.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for name in Replay History Levels
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin) < "$dir/$name.lean"
done
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
```

[Replay.lean](Replay.lean) proves the residence bound for an intermittently high position, its double count over all active positions, and the reciprocal fiber estimate for a finite cube with arbitrary pointwise rational weights satisfying the size bound. [History.lean](History.lean) proves the compensated product step for a finite path space given the history inequalities. [Levels.lean](Levels.lean) proves simultaneous invisibility once each merger is a function of its own bits and strictly earlier mergers with the indicated center-edge invariance. At trust zero the four counting and product declarations report `propext`, `Classical.choice` and `Quot.sound`. The edge lemma reports only `propext` and the level induction adds `Quot.sound`. The asymptotics, circuit synthesis, spectral estimates, good-order existence, local gate tests and derivation of the level hypotheses are hand arguments.

[Replay checks](replay.py) use 24 synthetic schedules. Of 7,296 word and mask tests, 384 masks failed their initial prescription. A separate decoder recovered all 6,912 valid cases with a sealed read of each batch. Across all prefix tests there were 520 deferred marks at actual endpoints and 72 wrong preferences on single disagreements. The finite lists are completed explicitly for coverage. This checks the interface without claiming their asymptotic size. A catalog of eight words with disjoint nonzero patterns illustrates 36 bits of frozen marginal cost for three bits of joint information.

[Sampling checks](sampling.py) use exact transition counts in 300 varying-set examples, 6,012 averages without replacement and 72 two-block allocations including both hypothetical answer bits. They check 2,804 toggles including empty ones. In 20 of 222 fibers the number of flagged variables differed between fillings of the same fiber. The tests also exhibit failure of unpowered conditioning, of the coefficient $`4\kappa`$ at full marked density in the first version of the stage estimate, and of simultaneous invisibility if another raw can bypass its own merger. The corrected factor $`\exp(5\kappa)`$ is sufficient with slack in (11). This correction only concerns [stages.md](stages.md). None of these finite controls substitutes for the general proof.
