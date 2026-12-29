# A common polynomial list for every fixed name arity

**BARRIER · uniform · candidate.** Fix any integer $`h\ge3`$ before printing. The transfer of [the binary result](../bit-paired-exclusions/evidence.md) at `5f6cba3b3760eef17c89f1a0002e2fb7c4fa29a7` survives arbitrary constraints on at most $h$ name fields. The printer is deterministic and has no length-dependent advice. At least three quarters of the list are clean at every qualifying core. The degree can be polynomial in $h$. It cannot be a constant independent of $h$ in this model.

## Claim

Keep [the full canonical descriptions, source convention and promised measure](clock.md). Fix $`0\lt\epsilon\lt1`$, an integer $`d\gt1/\epsilon`$, integers $`a\ge0,\ w\ge1`$ and the arity bound $h$. For every sufficiently large power of two $n$, take $`m=n^d,\ k=m-n,\ M=m^a`$. Use the same ordered split, core first. Let $E$ be any subset of the **distinct promised** locality-three prints at dimension $m$ with

```math
|E|/B_m\le 2^{-\gamma m-m^\epsilon}.
```

For a promised core $X$ of dimension $n$ use the error fibre $`E_X=\{Y:X\otimes Y\in E\}`$. The background slice consists of **all** prints on the last $k$ positions with three distinct ordered internal names per record, both maps zero at zero, the zero loop as their only mutual edge, and the first three background successor functions identically zero.

* At this core allow at most $M$ terms. Each is a conjunction of arbitrarily many Boolean predicates, each on at most $w$ affine binary forms on joint printed name and truth bits, and arbitrarily many relations, each on at most $h$ distinct name fields. Any slots can be used, including several from one record. Each relation is any set of allowed tuples of absolute labels. A relation involving core constants specializes to a relation on the remaining fields. The bound $h$ counts fields in a relation, while the locality of each map remains three.
* For each $`Y\in E_X`$ require some term satisfied by $Y$ and at most $n$ complete background records such that **every** background in this slice matching those records and satisfying the term belongs to $`E_X`$. The records can depend on the particular error. It suffices to require such witnesses at the listed errors if the implication still holds on the full slice.

One common list for the fixed parameters and dimension works for all such $E$ and cores. The terms and errors can depend on the list, and the terms can depend on the full core including the readout. Neither is supplied to the printer. The clean indices need not coincide across cores.

## Number of copies and consequence

The [printer](printer.md#one-explicit-enumeration) gives exactly $`J=A_*2^{Ge}(Q-1)I_t`$ distinct legal copies of each core. The count and a [necessary length for any such majority guarantee](adverse.md#lower-bound-for-all-lists) give

```math
\Omega_{\epsilon,h}(M k^h\log m)\ \le\ J\ \le\ m^{O_{a,w,d}((h+1)^8)} .
```

The upper exponent comes from an explicit construction and is loose. The lower bound holds even for lists with repeated indices and arbitrary length-specific choices, under the universal quantification over error sets. Consequently no polynomial bound in $m$ works at arity tending to infinity, however slowly. [Two more tests](adverse.md) work at any list length when too few distinct names occur per print or too small an image remains after $h$ steps. Both permit a different small set on each copy.

The [all-input clock](clock.md#cost-of-one-uniform-list) charges the full supplied circuit, widened core, every printed name and truth slot, rejected seed tuples, field preparation, all $`J(m+1+2m(2+3(\log_2 m+1)+8))`$ bits, all calls and the majority. Under the inherited canonical comparison, one polynomial-clock computation meeting the frequency and certificate hypotheses eventually at each normalized side core gives a **uniform separator of the canonical End-of-Line pair**. The single cutoff in the dimension schedule handles all short inputs as well. An exact separator gives the reverse implication via empty errors. No computation satisfying the premises is constructed. [The uniform obligation](../../../../../../OBLIGATIONS.md) remains open because running time alone has not yielded those premises. Marking a list need not describe the errors of an actual computation.

## Proof route

1. **Variable distances.** A prescribed shortcut and a longer path can meet at one name. The [new layers](printer.md#choosing-names) allow slots from the same record to skip different numbers of levels. All choices still force a unique loop and bounded closure of pinned positions.
2. **A large fan.** Describe a violation by a set of literals, each prescribing one value at one field. The [lower moment calculation](avoidance.md) puts acyclic patterns at levels given by the longest paths ending there. A large family with small links is avoided by very few prints. Thus we can [replace a large fan by a prohibition at its shared center](load.md#reducing-a-large-fan), charging the exceptions.
3. **Partial agreements.** For each remaining forbidden pattern delete all literals agreeing with the listed witness. [An upper moment](load.md#a-weighted-upper-moment) pays for the remaining restrictions, even with repeated positions and targets. It groups labels sharing one catalog entry. A tree pays one denominator for each new arrow. For cyclic components or components touching anchors an incident edge can pay for every unrestricted cluster. Every remaining literal disagrees with the witness, so copying any prescribed positions disables all restrictions touching them.
4. **Sparse completions.** A second [reduction of large links](completion.md#making-the-proper-links-small) now has no probabilistic cost. The [direct sparse calculation](sparse.md) at `3ba4423192eebc1b89eacf52c4786b4f7709a0a6` uses a sum of squared link weights. A [finite conditional expansion](expansion.md) removes that assumption. Adding each nonredundant neighboring event costs a small factor. Reordering connected families bounds their total weight through any given row, label or cycle. In particular the cost of changing the record laws to prescribe both outputs remains controlled near the positive fixed weight. This improvement permits linear increments in the exponents for successive arities and hence the polynomial dependence of the degree on $h$.
5. **Unique loops.** [Modify only unread positions](guards.md) of a typical allowed print. Deleting them gives a bijection of mutual tails. A bounded number of even guard cycles longer than $h$ can test and eliminate the nonzero tails. Any restriction sees just a forest of guard slots. This permits counting choices after the tails are known.
6. **Pinned records and predicates.** A hit at an accepting region of the [joint rank partition](partition.md) would give [too many distinct completions](completion.md#counting-the-products) at a single core, exceeding the error budget. The family exceptions, selector exceptions, late region mass and inner bias each cost at most $`1/(16M)`$ per term. Summing over terms proves the claim.

## Exposure and next decision

I authored the binary construction, its guard comparison and the obstruction at its full depth. Before comparisons at `fe6549f287ad62933f6d20f74ed0894ca33f11bf` I predicted that depth exceeding the chosen arity could handle directed chains. My main adverse test was a fan concentrated on a shared subtuple. I recorded the shortcut, cluster count, stripping rule, unread-position edit and projection tests before their respective trials. The first complete argument had degree growing exponentially in $h$. I then recorded the prediction that a finite expansion along overlapping events could remove the repeated doubling and tested the first-violation identity.

**Next decision.** Can one obtain an exponent linear in $h$ at fixed other parameters? The lower bound still permits that. The present price comes mainly from sampling many catalogs at high independence and paying the worst placement probability for each factor. A useful first test is a family mixing a long path with many shorter paths meeting at the same endpoint, measuring the moment against the actual number of distinct target levels.

## Related work and coverage

* [Alweiss, Lovett, Wu and Zhang, v3, proof of Lemma 2.4](https://arxiv.org/pdf/1908.08483v3#page=6), [conference](https://doi.org/10.1145/3357713.3384234) and [journal record](https://doi.org/10.4007/annals.2021.194.3.5), already pass to a maximal overrepresented center and a spread link. [Spiro, v2, Definition 1 and Theorem 1.3](https://arxiv.org/pdf/2106.11882v2#page=2), [journal record](https://doi.org/10.1017/S0963548323000202), relates spread at several scales to containment in a random set. The sample here chooses one label per physical slot, with legal disjointness, a forced loop, shared entries and a polynomial list. The center step needs an avoidance estimate at that law.
* [Schudy and Sviridenko, v3, Section 1 and Theorem 1.2](https://arxiv.org/pdf/1104.4997v3#page=3), [conference record](https://doi.org/10.1137/1.9781611973099.37), use maximal expected derivatives for multilinear polynomials of independent variables. Our normalized link weights have a related role. [Skorski, Theorem 1](https://arxiv.org/pdf/2209.01587v1#page=2), [conference record](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2022.15), gives sharper concentration for sums under limited independence. Here placements can share entries, roles and labels. We count the connected histories, cluster assignments and repeated arrows explicitly.
* [Haeupler, Saha and Srinivasan, v5, Theorem 2.1](https://arxiv.org/pdf/1001.1231v5#page=6), [journal record](https://doi.org/10.1145/2049697.2049702), give the conditional local lemma estimate. [Mousset, Noever, Panagiotou and Samotij, v2, Theorem 11](https://arxiv.org/pdf/1711.06216v2#page=5), [journal record](https://doi.org/10.1214/19-AOP1371), approximate the log of the no-edge probability in binomial subsets by connected cumulants with a controlled error. Our slots in one row use distinct labels and the row laws change when prescribing both output words. A union of prescriptions can be inconsistent. We use a finite conditional expansion with the same histories under those changes, and bound the occurrences through a prescribed cycle.
* [Marcus, Turner, Bunin and Derrida, v2, equations (14)–(16)](https://arxiv.org/pdf/2603.01008v2#page=12), [journal record](https://doi.org/10.1088/1742-5468/ae727c), relate the first moment of the fixed-point count in sparse Boolean networks to the mean output as a function of input weight. Here mutual tails require two coupled words under conditioned wiring. We need a lower count with **exactly one** mutual edge after all prohibitions. The proof uses the comparison of both output tilts followed by editing unread records.
* [Sarkar, Colbourn, De Bonis and Vaccaro, Section 3 and Theorem 1](https://arxiv.org/pdf/1605.02131v1#page=3), [journal record](https://doi.org/10.1007/s00224-017-9782-9), address partial coverage of tuples by arrays. Our adverse estimate colors the indices of a given list and charges the mass allowed by the resulting projections. [Pudlák, Definition 8 and Lemma 5.5](https://arxiv.org/pdf/1601.01487v2#page=26), [journal record](https://doi.org/10.1017/bsl.2017.32), supply the pair framework. [Alon, Goldreich, Håstad and Peralta, Construction 1 and Proposition 1](https://johanhastad.se/almostindep.pdf#page=7), with the [field addendum](https://www.csc.kth.se/~johanh/almostindepadd.pdf#page=1), underlie the inner sample. The local normalization and promised measure are the separate pinned candidate inputs in [the clock](clock.md).

I used semantic and lexical discovery in the program, local and papers indexes and academic title searches on spread hypergraphs, sunflowers, polynomial concentration, nonexistence in binomial sets and random Boolean networks. I checked sample references and citations under preprint and publication identifiers where available, including the [inner construction DOI](https://doi.org/10.1002/rsa.3240030308) and [addendum DOI](https://doi.org/10.1002/rsa.3240040109). The local shard was flagged stale. S2AG CS v2 dated 2026-11-10 covers CS citing papers from 2020. The arXiv metadata window reached 2026-12-25 and Crossref to arXiv used the July 2026 snapshot with selected updates. The sunflower journal DOI, polynomial concentration conference DOI and no-edge journal DOI did not resolve to local S2AG records. Several other reference lists were empty. I checked current web records and primary statements, with the locators above referring to the specified versions. Edition equivalence, general expansions for nonmonotone events and the larger literature on constrained random networks remain incompletely covered. **Priority is open.**

## Author checks and replay

* [unread.py](unread.py) checks 79 acyclic configurations, two with longer cycles only and 175 with a reciprocal pair. The longer-cycle discrepancy can already exceed $0.009$. It checks 542,157 guard slot selections, the projection of 174 mutual tails and elimination of 84 nonzero tails.
* [expand.py](expand.py) checks 1,248 first-violation identities in exact arithmetic under original and tilted row laws, including the coefficient error bounds. There are 138 stops for a contained prohibition and 642 for incompatible prescriptions. [fans.py](fans.py) tests the two arity reductions, the squared link estimate and every coordinate mixture for 62,005 passing pairs by checking the union of their literals.
* [clusters.py](clusters.py) tests 543 acyclic graphs on four vertices, 46,629 partially prescribed menus and 7,046 incident-edge assignments in multigraph cases. [projections.py](projections.py) counts allowed words in 66 groups, checks 200,256 function and chain-length pairs, counts six-label assignments avoiding two prescribed triples and checks 3,168 parameter cases. These small examples test separate steps outside the eventual parameter regime.
* [Unread.lean](Unread.lean) proves the projection equivalence, cyclic recurrence and exclusion given a cover. [Expansion.lean](Expansion.lean) proves the coefficient error bound given the first-violation identity. [Links.lean](Links.lean) proves the weighted link and Cauchy estimates used for the direct, larger degree. Lean 4.19.0 at trust zero reports no axioms for `deleteEquiv` and `oddCycle`, and just `propext`, `Classical.choice` and `Quot.sound` for the other five results. The full constructions, probability arguments, asymptotic bounds, cost accounting and inherited comparisons remain hand arguments. These are author checks. Independent verification is pending.

Replay from the repository root with the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-fixed-arity-names
T="$PWD/$D"
for f in unread expand fans clusters projections; do
  python3 -B "$D/$f.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in Unread Expansion Links; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean")
done
node graph/github_math.cjs "$D/"*.md
node --test graph/test_markdown_math.cjs
```
