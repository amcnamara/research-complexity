# Minimal exact triples with a linear real price and exponential support

[Construction and proof](minimal.md) · [Single-clause deletion test](repair.md) · [Surplus obligation](../../../../../../OBLIGATIONS.md)

**Candidate decision · yes.** For every sufficiently large $n$ there is a deletion-minimal unsatisfiable CNF on $`N=12795n`$ actual inputs. Each clause has three distinct variables and every variable occurs exactly four times, the least possible cap. One rational list equals one on the entire cube and has linear absolute mass and peak one. Every real list needs exponentially many distinct masks, whatever its degree, coefficient precision or joint tests on the auxiliary inputs.

| Resource on the same formula | Bound |
|---|---|
| Number of clauses | $`17060n=4N/3`$ |
| Minimum absolute real mass | $`\Theta(N)`$, at least $`4N/3`$ |
| Minimum support over any field | $`2^{\Theta(N)}`$ |
| Minimum integer mass | $`2^{\Theta(N)}`$ |
| Minimum degree including the violation | $`\Theta(N)`$ |
| Explicit rational upper | $`O(n2^n)`$ entries, $`O(N)`$ bits per coefficient, $`O(N)`$ bits per mask |
| Explicit integer competitor | At most $`2^N`$ positive unit entries from full assignments |

A mask is a clause violation with arbitrary extra tests of either polarity. Merge identical masks and remove contradictions and zeros. The identity is pointwise, with no proof extensions or error. The support and mass minima are separate. Large support with small rational mass still requires a large explicit binary proof.

## Two ways to address redundancy

[The main argument](minimal.md) at `d56ba56c2e9cb65f9845a699173c9dc08f791c95` builds a new formula from the sparse functional board $S$. Every starting assignment has one filling by signed coordinates and constants. This takes any competing mask back to a single legal mask or zero. **Private witnesses use other fillings.** They isolate all clauses, including the checks on the new inputs. This separation of the two operations preserves unrestricted support and also forces the linear lower bound on real mass.

Two switches and clause splitting yield an intermediate minimal formula with only three variables that may occur often. Keep the first occurrence of each sign on its representative, propagate falsity down a directed chain of further copies and repair a broken link by turning off the whole suffix. Paying for the first failed link once across all uses of the three frequent variables keeps the real mass linear even though the chains can be long.

[The deletion test](repair.md) at `2dd7b1acb77da1bb462e3b4e14439f2bba0220d0` uses the original sparse formula with hole reports $`S^+`$. **Any one omitted source indicator** can be represented by the remaining sources at constant real mass, but every such exact repair has exponential support. A report can be stale even on a truthful input after ignoring a row. The remedy keeps direct vacancy masks on at most three affected holes and charges arbitrary errors on all other reports. Literal deletion down to a minimal subformula necessarily removes all tree and within-row clauses. It therefore loses the two specific real constructions that depend on those sources. This leaves the optimal price of such unguarded cores open.

## Keeping the merged peak at one

Here is a refinement of [equations (1)–(2)](minimal.md) for the displayed bounds. Start from the merged sparse vector of [the price calculation](../ge-surplus-short/prices.md) at `836dd4cdfa208ee1641b7ca123adbd87dbaae9e5`, whose peak is $`1/n`$. Fix all three inputs $`a,b,h`$ at the outset by partitioning into their eight words. Include their tests in every term. At $`00,10,01`$ on $`a,b`$ use the stated switch partitions, splitting only the still unknown bits.

* At $`a=b=1,h=0`$, expand $`\sum_i s_i`$ on $`g_i`$. The two values give selection and equality failures respectively.
* At $`a=b=h=1`$, expand each old term on its source guard $`g_i`$. Guard one gives its main failure and guard zero an equality failure.

No two of the resulting nonzero masks coincide. In each selector case, the index is identified by its unique tested guard among the $`g_i`$. For fixed index the two jump directions and the two signs on $`y_1`$ are disjoint when consistent. Further choices form partitions. In the last case old masks are distinct and retain all their original tests. After this step every local refinement is a disjoint partition retaining **exactly** the preceding tests on preceding inputs. The three special inputs were already tested. In the copy construction all extra tests are on fresh copies or enforcer bits. Its global first-failure terms are mutually disjoint and disjoint from the all-success branch containing the old list. The deficit replacements also use fresh bits. Thus there is no merging across different parent masks or within the descendants of one mask. All coefficients have magnitude at most one, and unit terms occur. This bound is simultaneous with the linear mass. It does not determine the minimum possible peak.

## Antecedents and priority

* [Potechin and Zhang, ICALP 2024, Definitions 5–9, Remark 10 and §4 questions 1 and 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) supply the surplus and coefficient-size comparisons. Their monomial convention permits both signs. Pointwise multiplication by a violation gives the masks used here, with Boolean and complement corrections free. [Tripodo, Hexagon v1, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6) gives the underlying functional excess identity. The sparse specialization and support result used here are in [the preceding ticket](../ge-surplus-short/verification.md) at `836dd4cdfa208ee1641b7ca123adbd87dbaae9e5`.
* The lower bound imports the graph degree theorem for functional clauses without onto, [Mikša and Nordström, JACM 2024, Theorem 5.8](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38), [preprint Theorem 4.9](https://arxiv.org/pdf/1505.01358v1#page=20), their Theorem 2.3 on the small cube and [Braulov, Filmus and Smal v1, Lemma 3.1(a)](https://arxiv.org/pdf/2612.37676v1#page=10). The last step takes a succinct vanishing polynomial in formal complementary variables to a sparse certificate over the same field. A result just for unweighted partitions would leave arbitrary real support unresolved.
* [UNARY's switches](../ge-unary-minimal/guard.md) at `6a9daa7b5e29d9ffd791c66f6cf7daa9588540e0` and [splitting and deficit gadget](../ge-unary-minimal/regular.md) at `ee30ee3b520b1e54ab72b234a6e374dee33a4244` already address minimal exact triples with four occurrences for a different proof gap. The printed unary-versus-binary family admits small support. [SYNTH's sign representatives](../ge-synth-attribution/minimal.md) at `2398d4a18a80be5c471b122defcf22e5ba9155eb` preserve arbitrary-width terms with logarithmic overhead per term. Together with the sparse board, these earlier project ingredients already imply the requested polynomial order. The present one-way chains and shared prefix partition give the optimal **linear** order, the unit peak variant and an explicit size count. The single-deletion support test is separate.
* The six-clause enforcer is [Berman, Karpinski and Scott, 2003, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3). [Zhang, Peitl and Szeider, SAT 2024, §1 and Theorems 7 and 15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol305-sat2024/LIPIcs.SAT.2024.31/LIPIcs.SAT.2024.31.pdf) address minimum formula size with bounded occurrences and the use of enforcers. Here minimality means that deleting **any one clause** admits a satisfying assignment. The parameter being bounded is proof cost on a growing family.

**Status.** I wrote the sparse parent and knew the regularity leads. My first checkpoint predicted a positive result by guarded private tests and identified malformed selector inputs as a possible failure. Later checkpoints record the sharper linear target, the deletion prediction and the conditional peak refinement. No independent review is claimed. Existence is nonuniform because of the starting graph. The two batches of permutations there can be sampled repeatedly until simple, with bounded expected trials, and the expansion estimate holds with probability tending to one conditional on simplicity. No deterministic efficient graph construction or recognition guarantee is needed. The transformations after choosing the graph are explicit.

I searched program and historical records, the semantic and academic indexes and current primary sources under minimal unsatisfiability, bounded occurrences, enforcers, coefficient size, functional graph pigeonhole, Hitting and polynomial calculus. Historical vectors were stale for part of the search. The local S2AG CS subset is dated 10 November 2026, Crossref links July 2026 and arXiv metadata through 25 December. The SAT 2024 preprint had 24 references and four citations under its arXiv key. Its conference DOI lacked a resolved S2AG key. The graph preprint and journal DOI returned the same 23 S2AG and 25 OpenAlex citations with overlap and no outgoing references. The December Hitting preprint lacked an S2AG key. These searches are incomplete. Priority remains open for the quantitative transfers and the deletion comparison.

## Checks and reproduction

* [Minimality](minimal.py) builds binary matrices of private assignments. It checks the unique designated failure at each stage and an identity matrix at the final stage. It also checks all final clause images, input multiplicities and lengths. The two cyclic tests on three and four holes give respectively $`51180`$ and $`68240`$ final clauses. The local controls enumerate $`65535`$ chain words and $`32`$ link settings.
* [Upper costs](peak.py) uses the rational vector from the earlier board code. It sums the squared cleared error over the whole seed and switch cubes by mask intersection, then checks disjoint refinements, their sources and costs by grouping their descendants. It gives support $`797392`$, mass $`14427293/20`$, peak one and degree $`1014`$ at three holes. The corresponding figures at four holes are $`1184046`$, $`963023`$, one and $`1344`$. It does not expand a truth table on the final cube.
* [Deletion](repair.py) checks all $`266`$ single-source images and availability of the remaining labels, covering every clause type. It verifies whole-cube squared error for all $`21`$ distinct whole-identity constructions, for each omitted indicator at three holes and one of each type at four. It also checks the stale-report failures. These small cyclic boards test the algebra and the assignment maps. No asymptotic expansion property is assumed for them.
* [Chain.lean](Chain.lean) verifies first-failure partition and concatenation, private suffix logic and incidence arithmetic. [Repair.lean](Repair.lean) verifies mixed signed differences, the reciprocal, numerator and the boundary arithmetic given the neighbor estimates. All ten declarations report only subsets of `propext`, `Classical.choice` and `Quot.sound`. The global constructions, induction on private witnesses, graph choice, support transfer, external proof-system theorems and asymptotic costs remain hand arguments.

From the repository root, use Python 3, the Lean 4.19.0 repository pin and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The first comparisons ensure that the two imported Python files still match the cited revisions.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-minimal
(
  set -e
  git diff --exit-code 6a9daa7b5e29d9ffd791c66f6cf7daa9588540e0 -- "$(dirname "$d")/ge-unary-minimal/guard.py"
  git diff --exit-code 836dd4cdfa208ee1641b7ca123adbd87dbaae9e5 -- "$(dirname "$d")/ge-surplus-short/prices.py"
  for f in minimal peak repair
  do
    python3 -B "$d/$f.py"
  done
  (
    cd lean
    export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
    for f in Chain Repair
    do
      ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
    done
  )
  node graph/github_math.cjs "$d/"*.md
  node --test graph/test_markdown_math.cjs
)
```

## Next decision

Give the claim for minimal formulas with exactly four occurrences per input a fresh independent test. In particular check the signed chains when the untriggered sign changes arbitrarily, and whether a filled deficit clause can ever project to an unpriced mask. For a distinct follow-up, decide if any **literal subformula** minimal core of the sparse boards retains polynomial real mass. Its support lower bound is automatic and all the functionality and gate clauses are unavailable.
