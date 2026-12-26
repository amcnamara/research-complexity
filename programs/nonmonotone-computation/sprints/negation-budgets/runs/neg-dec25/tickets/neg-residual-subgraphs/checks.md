# Checks for the adaptive subgraph argument

[Elementary cutoff](subgraphs.md) · [Call count and leading constant](sharp.md)

**Status.** Candidate for `reuse`. The elementary proof uses no external matching lower bound. The leading constant also uses Brégman's permanent bound. Independent review of the adaptive claims is pending. None of these inequalities lower-bounds ordinary matching circuits or the number of NOTs needed by arbitrary implementations.

## Controls that distinguish the models

**A variable mask need not have one useful replacement.** Use $`H_*`$ and $`z=1`$. At each position output $`y_e=x_e\land x_{00}`$. A permutation through $`(0,0)`$ yields one, so replacing the call by zero can lose a positive. On a complete board missing row zero the reply vanishes, so replacing the call by $z$ can add a false positive. At $`w=3n`$ and $`n\ge6`$ this board is above threshold. The [fixed-mask proof](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#lower-bound-by-replacing-calls) exploits a classification which these two inputs obstruct. The example alone gives no general lower bound. The call-label proofs cover the adaptive case.

**One witness versus all witnesses.** In [(6)](sharp.md#revealing-part-of-a-permutation), retaining only $`\exists P\subseteq\pi`$ with $`|D(P)|\ge s`$ and $`D(P)\cap\pi=\varnothing`$ is false as a route to exponentially small probability. Here is an asymptotic control with $`k=1`$ and even $n$. Put $`r=\lfloor(\log_2 n)/2\rfloor`$. Divide the rows into disjoint consecutive blocks of $r$ rows with fewer than $r$ left over. For any one edge whose row is in a full block, assign the entire block times the left half of the columns. Assign the empty set on the remaining rows and on the empty matching. This assignment is upward. Take $`s=w=rn/2`$.

A block avoids the left half with probability $`(n/2)_r/(n)_r=(1+o(1))2^{-r}`$ by the falling factorial products since $`r^2/n=o(1)`$. The expected number of avoiding blocks diverges. The indicators have nonpositive pairwise covariance because conditioning on one success only reduces the fraction of available right-half columns at each exposure of a second block. The variance is at most the mean. Hence the probability some block avoids tends to one. Avoiding **every** block is impossible since the leftover rows cannot fill the left half. The actual call on a permutation requires $`y=\pi`$ to return one. Every certified zero must be outside $`\pi`$, regardless of which witness led to the large count. This is precisely where the proof obtains the stronger quantifier.

**Separate completions can be incompatible.** On two rows and one column the two one-row trees can each record a pair. No common matching covers both rows. The general proof only asks for a large *fraction* of the cells. It needs the depth slack, an identical distribution of completions for every tree, and the exclusion of the auxiliary dummy column from the legal questions.

## Reproduction

Run `python3 -B` on [replay.py](replay.py) with assertions enabled. The tests use only the standard library. Lean checks use the repository's Lean 4.19.0 pin and [Mathlib 4.19.0](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b). Starting at the repository root, set `mathlib_project` to the absolute path of a Lake project with that built dependency and elan on PATH.

```sh
ticket="$PWD/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs"
python3 -B "$ticket/replay.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
(cd "$mathlib_project" && for file in Hole Avoid Reveal; do
  lake env lean -t0 -DwarningAsError=true "$ticket/$file.lean" || exit
done)
```

### Finite tests

The replay passed on Python 3.14.0. All thresholds and small sample sizes here are for testing component implications. The asymptotic lower bound is not being asserted at these lengths.

| Test | Result |
|---|---|
| Threshold endpoints and masks | All boards on sides two through four, 329,776 low-threshold board cases and 263,712 board and mask-menu cases. Both possible illegal replies tested in the first regime. |
| Avoidance | All 66,064 forbidden sets on those sides. Checked the exponential estimate numerically, Brégman's inequality by integer powers, and the transposition recurrence by full permutation counts. |
| Partner queries | 725,760 adaptive walks and 469,080 transfers of the unmatched row. Sides seven, eight and nine, two questions, respectively zero, one and two pairs pinned. All completions and a family of adaptive queries starting at each name. |
| Partially exposed permutations | For $`(n,k)=(6,1),(7,2)`$ expose $`k+1`$ rows. The assignment uses ten forbidden cells off the witness when the chosen rows meet the first two rows. Count by full permutations and again by revealed pairs, with the selection rule given only the reveal. 187,200 pairs and 7,800 fibers. Four permutations met both conditions in (6), 672 more met only the existential weakening. A separate three-block example at side six gave 432 existential successes among 720 permutations and zero universal successes. |
| Circuit labels | Side five, maximum partial size three. Three sequential calls share replies inside data and query arguments. On all 120 permutations track actual node values and represented sets under (2) and (7). For each label construction the replay uses closure tolerances $`1/8,1/40,5^{-30}`$. All 288 closed nodes pass the implications outside the union of charged errors. There were 898 insertions and 385 permutation cases outside that union at the output across six runs. The small threshold of four in (7) is deliberate. |
| Restricted paths | For all 18 call labels compare direct failures at every pair of shores with ambient attempts weighted by the number of restrictions containing their names. Enumerate all ties and replies, using cutoff two. All 1,800 counts by restriction aggregate to the predicted totals by row count, column count and attempted length. There were 324 failures with multiplicity. |
| Parameter margins | At $`n=2^b`$ for $`b=65536,131072,262144`$ use $`t=b,2^{b/32},2^{b/16}\lfloor\sqrt b\rfloor/16`$ and a tree cutoff sufficient for $`G_*\le n^3\exp(2t)`$. All nine checks of depth, path cost, reveal size, residual cells and binomial ratios passed. A separate threshold at the lower endpoint of (1) checks the integer avoidance slack. |

## What Lean proves

All three files passed with trust zero and warnings as errors. Each printed theorem used only a subset of `propext`, `Classical.choice` and `Quot.sound`. The arguments below explain how the finite statements apply.

**[Hole.lean](Hole.lean).** Identify the row names and the columns augmented by one dummy with two copies of the same $k$-element type. There is a bijection between completions and permutations with the prescribed row pairs. Extend the tree arbitrarily after a failed walk. Only a row question can reach the dummy.

`Hole.transfer` and `Hole.twice` give a counting proof of (3). If a path encounters the unmatched row, move the hole to a row outside both the pinned set $S$ and all rows touched by the path. The new walk still touches the old hole row. Before its first query at this row, every earlier reply stays the same. In particular no real column could have returned the old hole row. Recording the old hole with the new permutation is injective by swapping back. Thus if $B$ is the number of failed completions out of $M$, `Hole.failure` gives

```math
B(k-|S|-d)\le Md .
```

This implies (3) for $`|S|\le d`$. Summing over the wire indices gives the expected fraction used in (7). `Hole.many` verifies the half-fraction conclusion. `Hole.call` also subtracts up to $c$ unusable indices and invokes an abstract closure premise whenever more than $a$ usable indices remain. The mapping of a successful tree traversal to the upward family, the bound $`c=2(k-1)n`$ and this closure premise are inputs to that last theorem.

**[Avoid.lean](Avoid.lean).** This is an alternative proof of the closure premise for (2), with ample slack from (1). Use the original side $n$ and a conditional cylinder $`\Omega`$ extending $Q$. Suppose $L$ consists only of cells free of $Q$. Let $`A_j`$ count members with at most $`2j`$ hits in $L$. Given one of these and a cell in $L$, transpose two columns to force that cell. At most two new hits arise. Record the hit and the old column. This inverts the map, giving `Avoid.step`,

```math
A_j|L|\le A_{j+1}\,2(j+1)n .
```

For $`|L|\ge2n(r+1)`$, this gives $`(r+1)A_j\le(j+1)A_{j+1}`$. Pairing stages from opposite ends uses $`4(j+1)(r-j)\le(r+1)^2`$ and yields $`2^r A_0\le A_r`$. This is `Avoid.telescope` and `Avoid.avoidance`. `Avoid.conditional` checks preservation of pinned pairs and the strict closure fraction whenever every hit implies representation and the denominator is smaller than $`2^r`$. Take $`r=\lceil15k\ln n\rceil`$. Then $`2^r\gt n^{10k}`$ and the **first** inequality of (4) gives $`|L|\gt32kn\ln n-2kn\ge 2n(r+1)`$ eventually. The weaker displayed endpoint $`20kn\ln n`$ alone would not justify this second proof. The implication from a hit to representation is the hand argument adjoining one cell to $Q$.

**[Reveal.lean](Reveal.lean).** This verifies a finite counting version of (6). The view of a permutation on a row set is a partial function with the other values hidden. A completely arbitrary function of this view assigns the forbidden cells. Pad the chosen witness to $k$ rows. Let $f$ cells of the assignment remain free, let $`j=\ell-k`$ and put

```math
M=\binom{n-k}j,\qquad L=\binom{n-k-2}j .
```

Every free cell survives at least $L$ of the $M$ additional samples, because it rules out at most two further rows. `Reveal.half` and `Reveal.many` prove that at least $`M/2`$ samples leave at least $v$ cells whenever $`v\lt f`$ and $`M(f+v)\le2fL`$. For $`v=\lfloor v_*\rfloor`$ from the [reveal proof](sharp.md#revealing-part-of-a-permutation) these hold eventually. Indeed $`f\ge s-2kn`$ when all free cells are used, $`L/M\ge1-2j/(n-k)`$ by the union bound, and $`v\le (1-4\ell/(n-k))f`$.

Let $E$ be the exceptional set of (6) in $`\Omega`$, the full permutation space. Assume that in each fiber of a reveal, avoiding any fixed set of at least $v$ free cells has conditional probability at most $`A/B`$. This is `Reveal.Cap`. `Reveal.perBlock` proves the upper count in each fiber. If there is any exceptional completion giving a large set, choose one witness there. Every other exceptional completion must avoid its cells because that witness is visible in the shared reveal. `Reveal.bound` combines both counts to give

```math
B |E|\binom{n-k}j\le 2 A |\Omega| \binom n\ell .
```

Use the largest actual avoiding fraction as the rational cap. Brégman's estimate and the sampling ratio in (6) give the desired exponential bound. The scalar choice of parameters, fixed-set estimate and asymptotics are hand inputs. The Lean files do not compose into a formal proof of the entire DAG lower bound.

## Prior comparisons and review boundaries

* [Unchanged data](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair/interface.md#necessary-for-a-fixed-interface) supplies the adverse majority continuation. Its wire substitution works only when the original board is used. [The Hall review](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) checked `separator.md` at `9cfcb06b00ddaf331d80cb61cdf6ba888d435c12`. The file is identical at [the pin used here](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md), SHA-256 `213ed977f10bdf4cd9564be4902db66a1389db24a2a33b1452b62175ffe08e32`. The review includes the conditional extension count and the simultaneous path estimate. The variable cutoff, call labels, one common completion for many cell indices, transfer from a nonempty output mass and all call bounds here need separate review.
* [The supervisor's fixed-mask proof](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md) supplies the upper bounds including the constant-one construction and the fixed-set permanent calculation. The underlying [Brégman inequality as stated by Radhakrishnan, 1997, p. 161](https://doi.org/10.1006/jcta.1996.2727) is the only external counting theorem used in (5). The [later local-oracle analysis](https://github.com/amcnamara/research-complexity/blob/5855da740b7cc5701a59faf2398b93a0bc6822f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-060558-oracles.md#consequences-for-the-output-label) applies the elementary call estimate with a smaller closure tolerance. That analysis is downstream. The present proof does not depend on it.
* [Krajíček, section 3](https://arxiv.org/pdf/1611.08680#page=10) and [Krajíček and Oliveira, section 2 and Theorem 2](https://arxiv.org/pdf/1704.06241#page=4) study monotone circuits with local oracles. Oracle sources have prescribed behavior on rectangles and locality measures their combined extent. The clique result also controls how many rectangles cover one positive test. Here every call evaluates the **same specified function** on an adaptively formed tuple, with no locality or overlap hypothesis. The error is charged per call after bounding (6) on permutation inputs.
* The [signed-call bound](https://github.com/amcnamara/research-complexity/blob/4ea374e7852e83c010466d04f5c8ce75a1f64b42/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/barrier.md) uses a target-independent template accessing both signs across supplied circuit descriptions. Here the target is fixed matching and even a repair designed for the particular adverse continuation faces the bound. [The original Hall comparisons](https://github.com/amcnamara/research-complexity/blob/8573f4c6de70e0f2b3ce4a57ec84b4ec621f494a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/checks.md#relation-to-earlier-results) credit prior closure, matching decision trees, and the difference from exact matching lower bounds.

The comparison used the project index, semantic text search, the academic graph and public searches for adaptive positive reductions, matching subgraph queries, monotone circuits with local oracles and permutation avoidance. Reference and citation checks included arXiv 1704.06241, DOI 10.4086/cjtcs.2018.001 and DOI 10.1006/jcta.1996.2727. The S2AG CS v2 snapshot was dated 10 November 2026, the Crossref supplement July 2026 and arXiv changes through 25 December. The local references for these records were incomplete, some vectors stale, and the covered citation years limited. Priority remains open.

**Independent test to request.** First try to falsify (6) by choosing a different successful witness for each permutation and exposing only the shared pairs. Then challenge the induction for (7) with repeated cells reading earlier replies and check the unconditional extension law used in (8). In particular no step can assume uniformity after conditioning on a successful restriction. For a further change of model the first equality to revisit is $`y=\pi`$ on a successful permutation call. It can fail as soon as query data may introduce edges outside the input.
