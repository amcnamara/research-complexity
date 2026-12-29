# A common list with arbitrary forbidden pairs of names

**BARRIER · uniform · candidate.** The canonical transfer survives the proposed two-field clauses. The [old list](../bit-name-exclusions/adverse.md#failure-if-two-membership-tests-can-be-joined) at `08640bbcb545680505fe123c19ff1e2015314e63` fails because two successive references reach a common small set. A different deterministic polynomial list gives at least three quarters clean copies at each qualifying core. A projection argument forces $`\Omega_\epsilon(Mk^2\log m)`$ copies for **any** list with this universal majority guarantee on the same product split.

## Claim

Use [the exact printed domain, schedule and measure](clock.md). Fix $`0\lt\epsilon\lt1`$, an integer $`d\gt1/\epsilon`$ and integers $`a\ge0,\ w\ge1`$. For sufficiently large powers of two $n$, put $`m=n^d`$, $k=m-n$ and $M=m^a$. Consider any set $E$ of distinct promised locality-three prints with

```math
|E|/B_m\le 2^{-\gamma m-m^\epsilon}.
```

For a promised core $X$ of dimension $n$ consider the fibre $`E_X=\{Y:X\otimes Y\in E\}`$. Here the first $n$ positions hold the core and the last $k$ hold a ternary background, with three ordered distinct names per record. Both background maps send zero to zero, the only mutual edge is that loop, and the first three background successor functions vanish identically. Use **all** such backgrounds and their legal prints.

* At this core allow at most $M$ terms. Each conjoins any number of Boolean predicates on at most $w$ affine binary forms apiece over the printed names and truth bits together. In the same conjunction allow arbitrary exclusions per name field and any number of clauses $`(a_s\in A)\lor(a_t\in B')`$ on distinct name fields $s,t$, even within a record. Sets of legal absolute background labels may be arbitrary and different in every occurrence. Equivalently the conjunction can specify an arbitrary allowed relation on every pair of fields.
* For each $`Y\in E_X`$ require a term it satisfies and a choice of at most $n$ complete background records. Every background in the slice agreeing on these records and satisfying that term must belong to $`E_X`$. The records can depend on the particular error. The proof needs such witnesses just at listed errors, with the implication still required on the full slice.

There is a uniform polynomial printer of one common list for these fixed parameters. At every such core **at least three quarters** of its indices avoid $`E_X`$. The error set and the terms can be chosen after seeing the list, with terms depending on the core including the readout. The printer needs none of these data. The clean indices can differ at different cores.

## Argument

1. The [layered printer](layers.md) grows catalogs of affine subspaces by a small power of $m$ at a time. Each position reads lower levels, with zero successor tables at the anchors. This forces the unique loop and bounds closure of every chosen set. All seeds remain distinguishable through actual truth entries. For the independence order $G$, number of catalogs $T$, degree bound $`D_0`$, accepted coefficient count $A$ and inner parameters there, the exact list length is $`J=A2^{Ge}(Q-1)I_t`$. All $`J(m+1+2m(2+3(\log_2 m+1)+8))`$ bits are charged.
2. A literal is one slot with one proposed value. Within a term regard forbidden pairs as edges between literals. [Two moment estimates](incidence.md) control large families of conflicts. First count unambiguous occurrences of desired labels, allowing adjacent levels for two consecutive arrows. Then count actual hits using selectors and the inner sample. This handles common targets, repeated positions and distinctness within a row.
3. For sparse conflicts [sum the unary load over degree thresholds](completion.md#cost-of-all-bans-induced-by-a-witness). This bounds the price of avoiding every neighbor of the listed print, so closing the pinned set cannot trigger further exclusions. Fix the exceptional positions and retain legal choices of individual bits at a few more positions to solve the affine equations.
4. On the remaining block [the expectation proof](base.md) bounds the number of mutual tails on average under a uniform legal print with sparse conflicts. The change in the log probability of avoiding conflicts under prescribed outputs needs control near the positive fixed weight. Opposite records reading one another require a separate bound. Banning every reciprocal pair defeats the earlier guards. [Four-position guards](guards.md) still eliminate every nonzero tail on a constant fraction of bases.
5. [Counting completions](completion.md#distinct-completions) now turns one remaining hit at an accepting region into an error fraction at least $`2^{-\gamma m-O_{a,w,d}(n\log m)}`$, over budget. The [joint rank partition](partition.md) bounds the exceptional selectors, surviving affine regions and inner error. Together with the conflict exceptions these cost at most $`1/(4M)`$ per term. Summing over terms proves the claim.

The [all-input clock](clock.md#cost-of-one-uniform-list) includes the full supplied circuit, normalization, catalog rejections, field enumeration, each distinct widened product, each call and the tally. Under the cited candidate canonical comparison, one polynomial-clock computation meeting the error and fibre hypotheses eventually at all normalized side cores gives a **uniform separator of the canonical End-of-Line pair**. One fixed starting dimension suffices. There is no length-dependent advice. An exact separator gives the converse with empty errors. No such computation is constructed here. [Uniform necessity](../../../../../../OBLIGATIONS.md) remains open because general polynomial time has not supplied either error premise.

## Limits and next decision

The [projection test](adverse.md#list-length-from-all-projections) uses the whole conjunction of all two-field projections within each of $M$ selected groups. The first two slots in each record already suffice for the count. With $`q=k(k-1)`$ and $`f=\lceil qm^\epsilon/k\rceil`$, length at most

```math
q\ln(q/(2f))/(-\ln(1-1/(2M)))
```

allows at least half the indices to be marked. [Two further tests](adverse.md#arbitrary-length-with-small-supports) have no length bound. They exclude sufficiently small per-copy alphabets and sufficiently small sets reached in two steps, even when those sets change with the copy. The markings meet the budget including the union over cores. They concern lists and permitted sets of errors. They do not establish errors of a given computation.

**Next decision.** Does this transfer survive disjunctions of three arbitrary name tests? [Long enough clauses](adverse.md#a-boundary-for-the-new-list) detect the bounded depth of this printer. At width three the first tests are a chain of three references and concentrations around a shared two-literal restriction. A positive argument would need to account for the binary conflicts induced by keeping one literal fixed.

## Exposure

I authored the unary result, its two-field adverse example and the earlier variable-name construction. At starting revision `64aa18a5274c98b0ebb67e3c53c43a0711f74849` I recorded, before comparisons, the prediction that grouped projections and random forbidden pairs could detect concentration even with moving anchors. The rival was a deeper list able to spread its projections while maintaining the loop. I then recorded the degree split, shrinking layers, likelihood comparison, longer guards and connected moment tests before their respective trials. The projection and small-support predictions hold in their stated ranges. The deeper construction establishes the positive side under the specified hypotheses.

## Comparisons and priority

* [Haeupler, Saha and Srinivasan, v5, Theorem 2.1](https://arxiv.org/pdf/1001.1231v5#page=6), [journal record](https://doi.org/10.1145/2049697.2049702), state the conditional local lemma estimate for tests given avoidance. This accounts for fixed-slot marginal control. [Janson on Suen's correlation inequality](https://onlinelibrary.wiley.com/doi/10.1002/%28SICI%291098-2418%28199810/12%2913%3A3/4%3C467%3A%3AAID-RSA15%3E3.0.CO%3B2-W) is related to the no-event bound. We derive the special logarithmic estimate directly. The additional comparison is between two avoidance probabilities, before and after prescribing a pair of words in the mutual-edge test.
* [Liu, Wang, Yin, Zhang and Zhou, v3, Condition 1.1 and Theorems 1.2–1.4](https://arxiv.org/pdf/2608.08616v3#page=3) give counting and sampling results under $`4e p(D+1)^2\le1`$, using maximum violation probability $p$ and dependency degree $D$. A small **sum** of adjacent probabilities and separate control when one record is prescribed permit uneven probabilities here. The maximum-based hypothesis need not follow. For instance, one record pair could forbid a matching of $`\lfloor U/2\rfloor`$ values of two specified slots, while individual conflicts join one of those records to order $U$ other records using different literals. Degrees per literal stay bounded, but the maximum event probability is of order $1/U$ and the dependency degree of order $U$. Moreover the unique loop involves all records.
* [Graf and Haxell, v2, Theorem 4](https://arxiv.org/pdf/1811.02687v2#page=3), [journal record](https://doi.org/10.1017/S0963548320000127), address the choice of an independent transversal or a domination obstruction. Choosing compatible values per field resembles such a transversal. We need a lower bound on the number of prints carrying just one mutual edge, and a majority estimate for an explicit list chosen before the constraints.
* [Sarkar, Colbourn, De Bonis and Vaccaro, Section 3 and Theorem 1](https://arxiv.org/pdf/1605.02131v1#page=3), [journal record](https://doi.org/10.1007/s00224-017-9782-9), study arrays with a required amount of tuple coverage in each set of columns. Our adverse test colors the given copies, then upper bounds the total mass left in each group's simultaneous projections. Within-record pair alphabets exclude the diagonal. The full comparison count charges the remaining legal completions.
* [Skorski, Theorem 1](https://arxiv.org/pdf/2209.01587v1#page=2), [conference record](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2022.15), concerns moments of sums under limited independence. Placements here can share both catalog entries and record choices. We give the signed expansion and connected-component count separately. [Alon, Goldreich, Håstad and Peralta, Construction 1 and Proposition 1](https://johanhastad.se/almostindep.pdf#page=7), with the [field representation addendum](https://www.csc.kth.se/~johanh/almostindepadd.pdf#page=1), supply the small-bias principle used in the inner list. [Forbes and Guruswami, Definition 2.4](https://arxiv.org/pdf/1411.7455#page=5) is a related rank-preservation framework. The record-wise restrictions and distinct encoding here build on the pinned parent.
* [Pudlák, Definition 8 and Lemma 5.5](https://arxiv.org/pdf/1601.01487v2#page=26), [journal record](https://doi.org/10.1017/bsl.2017.32), provide the pair framework. The costed normalization and promised mass are internal candidate inputs pinned in [the interface](clock.md).

I searched programs, local history and papers by wording and semantic matches on independent transversals, the local lemma, conflict graphs and projections. Academic title searches also covered Suen, covering arrays and limited independence. I checked sample references and citing papers via both preprint and publication identifiers for the comparisons above where resolved, including [the construction](https://doi.org/10.1002/rsa.3240030308) and [addendum](https://doi.org/10.1002/rsa.3240040109) DOIs. The rank-condenser [conference DOI](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.800) lacked a resolved local record. I used current web and primary statements, with Janson at bibliographic level only and Liu et al. at the preprint. The local history shard was flagged stale. The academic snapshot covers S2AG CS v2 dated 2026-11-10 with CS citations from 2020, arXiv metadata through 2026-12-25 and Crossref to arXiv from July 2026 with selected updates. Several records have empty reference lists. Edition equivalence, coverage of constrained covering arrays, moment methods for dependent tests and counts for random local maps remain incomplete. **Priority is open.**

## Author checks and replay

* [guards.py](guards.py) checks 112 nonreciprocal and 144 reciprocal likelihood averages. The maximum reciprocal discrepancy is about $0.03647$. It tests 6,720 four-link configurations under reciprocal bans, keeps all 1,024 zero extensions, removes 1,533 nonzero base tails and checks 192 repeated-blocker sums.
* [placement.py](placement.py) checks 73,728 signed incidence bounds with overlapping translated binary lines, including 83 successfully placed two-link paths, 132 placements in one record and 967 negative lower bounds. The two-step endpoint lies outside the anchors on 9,660 tested starts. [projections.py](projections.py) counts full conjunctions in 64 groups of two records, exhausts 256 colorings and checks the path and matching counts on 65,536 first-name assignments. These tests use small component examples, outside the eventual scale conditions.
* [Quartets.lean](Quartets.lean) checks the guard equations given coverage and the repeated-blocker inequality. [Incidence.lean](Incidence.lean) checks the sum over thresholds and the bound on the neighbors of any copied subset given per-threshold bounds. Lean 4.19.0 at trust zero reports no axioms for `cross` and only `propext`, `Classical.choice` and `Quot.sound` for the other five statements. The asymptotic probability estimates, sampling, rank argument, full completion count, clocks and inherited premises are hand arguments. There is no independent review here.

Replay from the repository root using the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-paired-exclusions
T="$PWD/$D"
for f in guards placement projections; do
  python3 -B "$D/$f.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Quartets Incidence; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean")
done
node graph/github_math.cjs "$D/"*.md
node --test graph/test_markdown_math.cjs
```
