# One identified pair with a genuine exterior

**Yes, conditionally.** Given the proposed one-pair stability bound, polynomial positive size follows for **every** allowed source, even with arbitrary ANDs above the failed query. This is a candidate for [reuse](../../../../../../OBLIGATIONS.md). Both universal bounds remain open.

Use the [exact sprint model](../../../../SPRINT.md#opening-independent-review), with one total increasing bit, the entire binary cost $B$ including the guard, at most one NOT, arbitrary depth and sharing, free inputs, constants and wires. One consistent type per physical gate has at most $`w\ge1`$ primes. Count at most one missed prime column in the whole high producer. The parameter is $`N=B+w+1`$. There is no promise about prime widths, missed products, guard choice or sharing **after** identification. Measure covers of the replacement's own default matrices.

* [Proof, (1)–(10)](proof.md) gives $`S_0(f)\le C N^4+p(C N^4)^2`$ for a common nondecreasing polynomial majorant $`p\ge1`$ on binary size and individual rectangle counts after identifying one raw pair. It suffices to test pairs read once per member. No two-miss instance is submitted to the hypothesis.
* [Sharper cost, (11)](cost.md) gives the same polynomial implication even with a subexponential common cover bound. Except for directly cheap cases, the single instance tested has parameter $`N_*=\Theta(N^4)`$. Any exact redesign with binary cost $`B'`$ either gives $`S_0(f)\le C N^4+B'`$ or has an individual cover cost at least $`2^{c N_*}`$ for an absolute $`c\gt0`$.
* The reverse direction uses positive substitution. It covers disjoint pairs simultaneously with at most one rectangle per matrix. Thus polynomial positive size, polynomial stability for disjoint pairs and polynomial stability for one pair are equivalent on this class. No unrestricted simulation or size lower bound follows.

## What changed

The [previous selectors](https://github.com/amcnamara/research-complexity/blob/d4687ded166fb4ac22dbffe3cad2b37fc140ddb2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/modes.md) allow two modes at each leaf. Any sibling proof, including a constant one, can require the inside to use a specific mode. This can split the only failed column into two failures.

Instead compile the shared table circuit using a formal bit for the missing answer. Extract exactly those proofs using it at least once. Their remaining labels become a positive exterior computation on separate inputs. Filling all its holes with the same pair gives the exact union of exterior and pair supports. For a rejected pair on a low union, even the other occurrences of the product can be filled by that pair. This forces the answer of the compiler with the bit disabled. [The two guard tests in (6)](proof.md#moving-the-exterior-to-its-own-inputs) then recover the old prime on proof supports and the correct increasing extension on general words.

Attach the exterior computation to one child. Restore each required old prime by a fresh probe with its representative's outside labels forced in the probe guard. Probe products are syntactically present even though an OR of the probe inputs makes them redundant for evaluation. Retaining this syntax is allowed in the supplied one-NOT circuit. Both children now have all the required columns. The only possible failed product feeds the output through ORs alone. This is the step needed before the selectors. The diagonal substitution of the two data lists takes place **in the positive answer after extraction**.

## Adverse controls

[exterior.py](exterior.py) builds the marked circuit, recomputes actual support tables, and checks both the inherited choices and the profiles of the products. A profile gives prime rows, prime columns and missed product queries when both children use columns.

For the first two cases take two choices of two among four, with a probe per position on each side. The main guard rejects intersection of size at least two. An active probe rejects a choice with two positions outside its indicated position. The [original small source](https://github.com/amcnamara/research-complexity/blob/d4687ded166fb4ac22dbffe3cad2b37fc140ddb2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/modes.py) uses the NOT on both data sides. To make each test a total increasing circuit, OR in the private branch $`G\land F_+`$, where $`F_+`$ is the positive DNF of all accepted complete supports of the displayed high producer. At low guard this DNF agrees with that producer. At high guard the NOT disables all original branches. The private branch is always rejected on proofs and contributes no nonempty prime. The scripts omit it from the profile and include it in the low cofactor used for computing $`C_0`$.

| Original path at the product | Original profile | Tagged directly | Rebuilt before tagging | Rebuilt and tagged |
|---|---|---|---|---|
| Essential raw sibling $s$ | $`(1,1,1)`$ | $`(2,2,2)`$ | $`(1,1,1)`$ | $`(1,1,1)`$ |
| Bare path plus redundant $`V\land1`$ | $`(1,1,1)`$ | $`(2,2,2)`$ | $`(1,1,1)`$ | $`(1,1,1)`$ |

In the first case $s$ gates both the main path and the main guard term. At the two choices $`\{1,2\}`$ and $`\{1,3\}`$ with no probes the answer equals $s$, so constant folding cannot remove it. In the second case both representatives have empty raw exterior. The rebuilt instances each use 24 fresh probes. The miss counts in the table are also the **minimum** for those proof tables at width four before tagging and eight after. The tagging test records old support and the set of supply modes. This is sufficient for acceptance because mixed proofs are rejected and both pure modes project exactly. It omits selector interiors. The positive row choice for those gates is proved in [the lifting argument](proof.md#one-pair-and-arbitrary-replacement-guards).

### Two holes and the separate guard tests

The third control uses a product $V$ of two three-way choices and the main paths $`sV,tV,u(V\land V)`$. Again each side reads the NOT. Let $`D_{\rm eq}`$ test overlap of the two label sets. With extra raw bits $i,j$ the original guard is

```math
G=((s\lor t)D_{\rm eq})\lor si\lor tj.
```

The first two contexts agree on pair proofs and define the missed prime of unequal choices. The third gives the full column. Use the indicated column choice of width three. Other choices here can avoid the miss. The marked supports are $`\{s\},\{t\},\{u\}`$ and the nine unions of $`\{u\}`$ with one pair support. The last nine come from an ordinary sibling when just one copy uses the missing bit. Two uses can leave only $u$.

* On three equal choices against each of the ten supports involving $u$, testing $`G(x\cup y)`$ alone accepts where the specified prime rejects. The second term of (6) corrects all 30 cases.
* With representative $s$, take distinct choices on the two sides, add $i$ to the data and use exterior $t$. Then $`G(\{s\}\cup x)=1`$ while the actual union has low guard, $`C_0=0`$ and true answer. Always using the representative's guard on the entire data would lose that answer. Interchange $s,t$ and $i,j$ for the other representative.

The script checks all $`2^{22}`$ independent data and exterior words of this example with flags on and probes off. The other two cases check every original word on the diagonal, all support pairs and the rebuilt profiles. The remaining flag and probe cases follow by (9)–(10).

### Mixed tables and sharing

[templates.py](templates.py) generates 300 small DAGs per shape at fixed seed, filtering to exactly one miss at the specified gate under the chosen types. For each retained instance it independently cuts arbitrary subsets of product occurrences, enumerates all good fills of each compiled support and hole count, checks the disabled compiler on every accepted support avoiding the prime, tests (5) on every input and rebuilds the tables. A private positive completion works as above with the NOT at the final AND.

| Product children | Retained and rebuilt | Independent fillings checked | Accepted avoiding supports | Compiled support and count pairs with multiple holes |
|---|---:|---:|---:|---:|
| Separate | 84 | 4,591 | 483 | 15 |
| Same gate | 160 | 11,098 | 603 | 37 |
| One contains the other | 167 | 18,102 | 742 | 31 |

All 411 retained instances passed. The test counts supports with multiplicity across cases, collapsing proofs of identical support where the default predicate permits it. The code tests finite instances of the derivation. It does not decide the asymptotic bounds.

## Scope of verification

The [independent review](https://github.com/amcnamara/research-complexity/blob/487f76adf6a6fb9d90fecf3d851e7018315adca3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-pairs/review.md) confirmed **only** the [historical equivalence through (23)](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md) for simultaneous disjoint pairs on the original at-most-one-miss sources with arbitrary replacement guards and producers. It establishes neither universal bound. Its verdict does not cover the [local repair test](https://github.com/amcnamara/research-complexity/blob/120c207521b6591a0dfd3e54930f3770cd7effab/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md), the [earlier single-pair variant](https://github.com/amcnamara/research-complexity/blob/d4687ded166fb4ac22dbffe3cad2b37fc140ddb2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/modes.md), or this extension and its sharper price. This argument uses the review's edge-label count and the [old two-path existence estimate](https://github.com/amcnamara/research-complexity/blob/91f4257d4dbf29a4b5ed9284020b743333d289f8/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/price.md). It does not use the local repair hypothesis or an imported lower bound.

With Lean 4.19.0, trust zero and warnings as errors, [Exterior.lean](Exterior.lean) checks exact support after filling, simultaneous replacement, (4), (7) and the active case of (8). It represents proofs cut at product occurrences, assuming closure under legal fillings, the two compiler properties, guard monotonicity and the stated cofactor implications as applicable. [Columns.lean](Columns.lean) checks restoration of primes, row restriction, lifting through the attachment chain and local substitutions, given decomposition and the maps of families. The axiom checks for `Tree.exact_fill`, `proof_guard`, `restore` and `row_bound` use `propext` and `Quot.sound`. The other six use no axioms. The full compiler induction, realizations of the proof and context maps, transformation of the DAG, costs, graph existence and counting are hand proofs. No external result is being certified by these Lean files.

## Prior comparison

[Carme et al., Definition 2 and Theorem 2](https://arxiv.org/pdf/cs/0609015#page=7) use prime residual languages for bottom-up tree automata. The row rule follows the same containment principle. [Green, Karvounarakis and Tannen, Definition 5.1](https://www.cs.ucdavis.edu/~green/papers/pods07.pdf#page=5) evaluate derivation trees by products of leaf annotations and sum over trees. Keeping a flag for use of a formal input is elementary bookkeeping of that kind. The new issue is to make a guard that works both on exact supports and on the full cube, and to realize every required context after moving an exterior. The [mixed compiler, (6)–(9)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) supplies the starting rules.

[Kardeş, v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) saves a fixed number of NOTs from a logarithmic budget. [Theorem 6.3](https://arxiv.org/pdf/2612.00464v1#page=13) considers a class premise and an inversion bound. The [Cslib adjacent-budget transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) can produce a nonmonotone attached answer. These comparisons do not give the one-pair implication here.

I checked the shared program and semantic indexes, academic titles, references and citing records under `cs/0609015` and `10.1007/3-540-45007-6_13`, `10.1145/1265530.1265535` and `2612.00464`, and the linked primary statements. S2AG CS was partial at November 10, 2026 with citing years from 2020. Crossref mapping was from July 2026 and arXiv metadata through December 25. Some local vectors were stale. The residual and provenance records had no local reference list, the latter had no resolved arXiv match, and Kardeş had no S2AG identifier. Citing results were sampled. I did not rebuild Cslib. Priority is open.

## Replay and next decision

The Python imports in `sn-pairs` and `rep-dec25/tickets/cr-common-wire` are pinned at `640ea620da892d365c9f51e798d19d838450962f`. I also replayed the earlier selector and independent review controls at their revisions above. From the repository root run

```sh
t=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets
for f in sn-exterior/exterior sn-exterior/templates sn-pairs/modes sn-check-pairs/check
do
  python3 -B -Werror "$t/$f.py" || exit 1
done
for f in sn-exterior/Exterior sn-exterior/Columns sn-pairs/Modes sn-check-pairs/Reindex sn-check-pairs/Splice
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$t/$f.lean") || exit 1
done
node graph/github_math.cjs "$t"/sn-exterior/*.md
```

**Next decision.** Seek independent review of the full one-pair implication. The main adverse case is a marked computation with another occurrence of the same product answered by a passing column. The reviewer should test exact support and disabled-bit completeness separately. If confirmed, a distinct target for reuse is a polynomial size rewrite for a single read-once pair with subexponential covers, allowing arbitrary new guards. Even that weaker stability would settle polynomial removal on the one-miss class by (11). No such stability bound is proved here.
