# What the correction transfers

**Candidate on the barrier obligation.** In the [parent comparison](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md) a single profile at $`k=\lfloor a/8\rfloor`$ hides enough choices for a logarithmic movement separation. At $`k=\lfloor3a/4\rfloor`$ the [single-column calculation](correction.md#what-the-marginal-counts-force) bounds the log of **every** profile size by
```math
w\sum_{t=0}^{a-k}\binom at=o(m).
```
Fix one reference table. For each of the $w$ other column positions beyond digits and zero, one coefficient bit per mask recovers the XOR with the reference. This counts the whole table, regardless of how much the reference costs to evaluate. The parent's comparison with the full count of prepared machines no longer gives a separation at linear cost.

I wrote the parent argument. The assignment suggested the parity twist and asked for a direct streaming correction. This is an extension by the same researcher. The signed two-column formula, changed-row procedure and cut argument are deductions here. The algebra works on named **base** counts. All constructions preserve the full observation requirements, address signs, exact verdict and malformed-input convention.

* [Gates](correction.md#gate-transfer) can feed a corrected pivot to the old circuit because the address wires can also feed the correction. The additive cost is $`O(m)`$ in either direction.
* [One head](correction.md#a-one-head-evaluator) can recover **all** entries on any row with some difference in linear movement. It uses the same permutation for all inputs, including those in which both copies select an unchanged row. If the number of such rows is $`O(m/w)`$, storing them directly gives linear cost on the whole decision.
* [General replay](replay.md#upper-bound) uses $`O((T+m)\log m)`$ movement from a source of cost $T$ with any fixed layout. The [lower bound](replay.md#an-elementary-cut-bound) rules out making the compact replay step linear in general. The local query, starting state and surrounding preparation have to follow the stated interface. In particular a bit computed from the table and the query together cannot be passed in the starting state. Even the source word in original field order with only five ones gives the obstruction. Both tables in that example have linear streaming implementations.

**First missing implication.** To settle the unrestricted question in the positive direction one still needs a linear way to use a linear source on unchanged rows while serving changed rows in the very same layout. Executing an independent monitor of the input position alongside the source would require an accounting for its movements. A post-input replay with only public positions in a local window loses a logarithm. The cut argument uses the permanent marker at every exterior visit. During the stream the exterior can see fresh input. Also, a first pass might leave query-dependent marks outside the window or end at a query-dependent location.

**Next decision.** Test a conversion that uses one of the two arriving row copies while the other is available for verification, charging input timing and travel on one tape. Such a conversion may exploit the source's behavior on malformed pairs. For a negative result one would have to beat the direct reader as well as all other layouts on a different pair. The present obstruction resolves the stated intermediate test. The existence of a profile with both linear and superlinear movement at this higher order remains open here.

## Primary comparisons

**Pattern counts.** Ghorbani, Kamali, Khosrovshahi and Krotov, [v2, 11 January 2020, Lemma 2, p. 5](https://arxiv.org/pdf/1810.02296v2#page=5), [Electronic Journal of Combinatorics 27 (2020), P1.29](https://doi.org/10.37236/8367), identify families having even inclusion counts through $t$ with supports of binary polynomials of degree at most $`v-t-1`$ on $v$ digits. For a product of $j$ distinct columns take the rows where the products disagree. For every set of at most $`k-j`$ digits the number of such rows containing that set is even, by the two counts with those digits and the product columns set to one. Thus $`v=a,t=k-j`$ gives precisely the modulo-two degree bound used here. This implication is known. The integer inversion also retains the sign, which distinguishes which table has the one and enables the reconstruction on changed rows. No novelty is claimed for the inversion formula or for the underlying degree estimate.

**Head movement.** Pighizzini, [8 May 2009, crossing sequences, p. 4](https://arxiv.org/pdf/0905.1271#page=4), [Theorem 3, p. 8](https://arxiv.org/pdf/0905.1271#page=8), [Journal of Automata, Languages and Combinatorics 14 (2009), 107–124](https://pighizzini.di.unimi.it/pubbl/), records states at crossings of a tape boundary. The theorem relates crossing sequence length, acceptance time and regularity for one-tape off-line machines. Here the measured resource is movement across a freely prepared work tape, which can vary with the entire data string at each length. There is a separate input, already exhausted at the interface being bounded. Short histories of entry states index **all possible return answers of a fixed exterior**, including returns after writings on earlier visits. Two tables of these answers and the central tape contents bound the number of strings fast on half the indices. The regularity theorem does not directly supply this claim.

**Coverage and priority.** I searched the shared program, historical and library indexes and the local academic graph, and checked primary texts via the web. Terms included digit marginals, Walsh degree, trades, one-head access, sparse replay, indexing with preparation and crossing sequences. The local history had stale vectors. The S2AG CS v2 snapshot is dated 2026-11-10, with CS-to-CS links from citing years 2020 onward and abstracts since 2018. The arXiv collection is release 316 through 2026-12-25 and the Crossref links are from July 2026.

Checking references and citations by preprint and journal identifiers gave three S2AG citing records for the trades paper and twelve for the machine paper, with no outgoing references returned. The Crossref pass gave zero and two citing records respectively and no outgoing references. I checked the statements in the preprints. The journal DOI for Pighizzini (`10.25596/jalc-2009-107`) did not open in the web tool. The author's publication list gives the journal details. Older theory papers, alternate editions and citations outside the indexed subjects have limited coverage. Priority for the implementation and compact replay results is unresolved.

## Reproduction and scope

[Correction.lean](Correction.lean) uses Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Its `Matches` hypothesis requires just the sums over faces with named digits zero and named columns one. The proof verifies integer inversion, the exact omitted coefficients, the parity factor, residue decoding modulo three, the XOR bit modulo two and extraction of a requested entry on a changed row, including a repeated column. For `inversion`, `correction`, `signed_read`, `signed_residue`, `gate_bit` and `recover_row`, each `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound`. The term count, cost bounds, interface lower bound and its embedding are hand arguments.

[check.py](check.py) with Python 3.14.0 performed the following checks with assertions enabled.

* For $`a=3,w=2`$, group all $`61{,}008`$ admissible ordered tables by order-two weights and intersections. For each of $`31{,}009`$ groups compare each other member with the first, giving $`29{,}999`$ comparisons. Evaluate the exact coefficients even above the cutoff. Both singleton and pair bounds were attained. Recovery included a shared one with either sign of the changing entry.
* Recover every row by regional halving for $`2\le a\le11`$. For $`a=4,5,6`$, check the example through order $`a-1`$ for three choices of the free string, a distinguishing count at $a$ and the verdict for each index. Also check pairs at the assigned order, including a variant with two changing columns and a shared bit depending on a digit. In all, $`99{,}560`$ patterns were checked with their doubled versions. Arbitrary independent complements permute the tested patterns.
* On the latter pairs in both directions check the gate toggle and the new input permutation against direct decisions, with original, reversed and seeded shuffled source layouts. The $`616{,}704`$ word and layout tests include every signed address pair, both parities, broken copies and zero or multiple hits. Of $`112{,}128`$ replays, $`56{,}064`$ had mismatched row copies. All were rejected in that case. Truncating or extending every accepted stream gave $`112{,}128`$ additional rejections.

These are functional tests. They use direct indexing to check the virtual source word, and do not simulate every work-head transition or certify an asymptotic optimum. The lower bound selects the hard string by counting. There is no independent review in this return.

Run from the checkout root with the pinned sibling environment.

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-correction
python3 -B "$D/check.py"
F="$PWD/$D/Correction.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```
