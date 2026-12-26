# One-pair stability and the cost of repairing a proof table

**Candidate for [reuse](../../../../../../OBLIGATIONS.md).** I obtained two structural results. Both concern one total increasing bit, binary AND and OR gates, at most one paid NOT, the whole guard included in $B$, and arbitrary depth, fan-out and nonuniform redesign. The source has consistent prime width $`w\ge1`$ and at most one missed query. Let $`N=B+w+1`$. The [universal comparison](../../../../SPRINT.md) remains open.

| Source condition | Consequence under redesign | Evidence |
|---|---|---|
| At the missed AND, at most $N$ tests of size $`O(N^2)`$ on selected prime columns cover all accepted pairs. Each separates individual positives of size at least $r$ from the down-sets of rejecting unions of size at most $`r+2`$. | Positive size $`O(N^5)`$. One simultaneous wiring change handles any disjoint pairs with at most one rectangle per new matrix. | [Repair, (1)–(2)](repair.md) · [Growing family](examples.md) |
| Every representative of the missed prime reaches the output without an AND above the hole. | On this class, polynomial removal is equivalent to polynomial stability under **one** identified pair, even testing just a pair read once per member. Any redesigned guard is allowed. | [Two selectors, (3)–(5)](modes.md) |
| No restriction on the missed prime's contexts | Single-pair stability on sources with up to **two** misses would imply removal for all sources with one. | [Where the extra miss arises](modes.md#proof-matrices-before-identification) |

The first result is an upper bound with a local hypothesis. The second is an obstacle to a general stability proof, with both sides of its equivalence still undecided. The two hypotheses need not hold together.

## What the tests changed

The initial prediction concerned substituting proofs that dominate selected supports. It suffices to consider inclusion of *probe patterns*, and a different witness may supply each active bit. In the [block example](examples.md) each child has $`\binom{2k}{k}^t`$ prime rows at width $`2kt`$. No product of its two lists of prime columns fits the main query. The whole-list gap is $`2t`$, yet it is two per block, and the old raw deletion depth is $`2t+1`$. The signed point test is obtained from the guard on exact patterns. The positive implementation tests different blocks in parallel. Checking only the individual negative patterns can give a false positive on their unions.

The one-pair result began as two copies that could duplicate the failing product. Supplying a choice at each leaf instead keeps **one physical product**. Mixed proofs are high. A context with a sibling can require either one of the two modes separately, while an OR-only context accepts the union of the two pure copies. The tied output has a mandatory input. Setting it to one preserves the default proof language even on a new circuit, which makes the historical all-pairs obstruction applicable.

**Exact count for these inherited choices.** In the notation of [the column argument](modes.md#proof-matrices-before-identification), every proposed lift of an old prime is itself prime. For a separate lift, any nonempty column contained in it must use that same mode. Projecting a proper subcolumn gives a proper old subcolumn. For a combined lift of a prime with only bare representatives, every proper nonempty subcolumn again projects to a proper old one, since the prime has no separate representatives. A decomposition in either case would project to a forbidden old decomposition. Conversely the generating argument already shows that there are no other primes.

Any product cover of a lifted query would project to an old product cover. Each child factor projects to an actual old prime. The image of each product is the full product of those projections, since left and right choices are independent. Every old accepted pair has a lift in the query. Thus a missed prime with a non-bare representative gives exactly two misses and one with only bare representatives gives exactly one. A column AND with a leaf child cannot have an old miss, since the singleton child gives an ordinary slice on the other side. Switching such leaves to rows is harmless. With $h$ old misses and $j$ of them having only bare representatives the total is $`2h-j`$ for these choices. This count makes no assertion of optimality under further redesign.

[The duplicate-context check](controls.py) adds an alternative $`V\land1`$ alongside the OR-only occurrence of $V$ in [the width-four control](modes.py). The original prime is unchanged and has a bare representative. The new sibling has empty raw support but supplies a mode after (3). We can collapse a lifted subproof to its old labels and the set of modes it uses, since the complete language depends only on those data. The resulting counts at the product are two prime rows, two prime columns and two forced misses at cap eight. This tests why the condition says **every** representative. The extra branch is intentionally redundant.

## Evidence, attribution and limits

* [The mixed tables](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) supply the shared induction. [The earlier price bound (14)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/price.md) allows a central-binomial repair cost. The new test can avoid it at growing width. The [fixed-guard counterexample (25)](https://github.com/amcnamara/research-complexity/blob/8f4115a3c7de6f23e9b4f8620d0d51b7949c5822/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/onepair.md) already shows a one-pair failure when the guard is prescribed. The [all-pairs obstruction (22)](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md) supplies the extraction argument under arbitrary redesign. The new step is how to obtain that output with just one tied pair while controlling the pre-identification misses.
* [Carme et al., Definition 2 and Theorem 2](https://arxiv.org/pdf/cs/0609015#page=7) use prime residuals for bottom-up tree automata. [Jukna, Theorem 2](https://arxiv.org/pdf/2012.10976#page=7) concerns an implicant condition for erasing negative literals. [Kardeş, v1, November 30, 2026, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) builds on pseudo-complements to handle clipped weight intervals. The repair here applies the recursion to a partial separation in the space of child column bits. It uses neither a monotone extension given in advance nor an external lower bound. Kardeş ``5–6 concern fixed savings and a separate class threshold. The [Cslib adjacent transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) allows a nonmonotone attached function. Neither supplies a deletion result for these increasing outputs.
* I searched the shared program and semantic indexes, academic titles, citations and references under the residual automata and hazard-free preprint and DOI identifiers, and public sources on pseudo-complements and negation budgets. S2AG CS coverage was partial at November 10, 2026 with citing years from 2020, Crossref mapping from July 2026 and arXiv metadata through December 25. Some local vectors were stale. The residual record returned no local reference list, and Kardeş had no resolved S2AG citation ID. I checked the linked primary statements and Cslib documentation, without rebuilding those external sources. Priority is open.
* The [Lean checks for the repair](ProbeRepair.lean) and [for the selectors](Modes.lean) cover specific logical implications. Their axiom reports and unformalized steps are in the linked proofs. The code checks finite examples. The asymptotic bounds and circuit translations are hand proofs awaiting independent review. Nothing here establishes a size separation or universal polynomial deletion.

## Replay and next decision

The imported compiler and choice helpers and historical controls are pinned together at `f0d4d6c2b8ad999d2e83b84c49b2ff2e6ad4a73b`, the starting checkout. From the repository root run

```sh
here=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs
old=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25
for file in "$here"/{checks,modes,controls}.py "$old"/tickets/cr-one-product/{pairs,onepair}.py "$old"/reports/guard_checks.py
do
  python3 -B -Werror "$file" || exit 1
done
for file in "$here"/{ProbeRepair,Modes}.lean
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$file") || exit 1
done
node graph/github_math.cjs "$here"/*.md
```

**Recommendation for reuse.** Review the single-pair reduction first. Test a prime reached both with and without exterior proofs and require the review to track the actual lifted columns. The next mathematical gap is to avoid duplicating a missed column with a genuine exterior, or to supply a bounded-gap test for that second query. A proof which merely prices the supplied guard cannot settle this. No successor has been started.
