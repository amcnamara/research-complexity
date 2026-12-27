# Review of the common set of interval positions

**Confirmed under the stated assumptions.** One set of at most $`|P|A^r`$ positions works for all labels and tests, with exact seed ranks, the required one-step rank inequality, original position–outcome support, the restricted mass cap and error at most $`(2+5r)\eta`$ per test. I found no failed premise in the assigned implication.

## Scope and exposure

This checks only the [interval claim in tape-update-choice](https://github.com/amcnamara/research-complexity/blob/6fca8b3ca759e71b0876dac3f0b02825c6762d67/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-choice/intervals.md#statement) at `6fca8b3ca759e71b0876dac3f0b02825c6762d67` on `origin/main`. The SHA-256 of `intervals.md` is `6acbca69a8c3032d8e49752e8268dc8f0feb9fd0dc3b7a01fbf01a6cd66b34b2`. The default pin records the parent directory and result. Its other claims, applications and code receive no verdict.

* On 27 December 2026 UTC the claim began at 10:48:22. I froze my adverse test and prior exposure at 10:48:41 and pinned at 10:49:05. The linked review preserves both original entries. I completed the deferred reading after the freeze.
* This was a reused reviewer. Earlier checks included alternating blocks, suffix movement, order, a source deadline, shifted inner product, affine lines, a one-bit shuffle, adaptive replies, address edits and a limited-choice grid. I knew the deterministic crossing, interval return and bounded-cutwidth arguments from the address check, earlier sprint material and an index comparison about randomized addresses. I had no recollection of reviewing this measure statement or its proof.
* My frozen test tried to force excessive expansion with tiny atoms carrying distinct outcomes, nested concentration and repeated returns. It also challenged exact threshold ties, empty sets, singletons, overlapping seeds, mass, ranks and error accumulation. Before opening the pinned proof I recorded the single-seed hull construction, maximum-rank union and samples taken from each **source** piece toward the next hull. The directional count and five-site control below came after reading the proof. The [separate derivation](proof.md) gives the details.

## Checking the published argument

1. **Sweep and tails.** If a marked span met three blocks it would contain the first site of the middle one and reach beyond its end. That span would have been available when choosing the middle endpoint. Hence, for a source in any block, mass greater than $`2\eta`$ in either entire omitted tail would itself mark a forbidden span to the nearest position in that tail. Every nonsingleton block lies inside a chosen span, even if the witness source lies outside the block.
2. **Pieces.** Project onto positions by summing every outcome. In the greedy partition each adjacent pair has combined mass strictly above $`\eta^2`$ by maximality or a heavy singleton. Pairing pieces disjointly gives the stated $`2+\lceil2/\eta^2\rceil`$ bound, including ties and zero runs.
3. **Strict decrease.** At any internal cut of a nonsingleton piece $J$ the witness has more than $`2\eta`$ mass in $I$ across the cut. Far-side equality makes the weighted sum of the entry laws' full $I$ masses at least that large. Labels with $`\mu_{zj}(I)\le\eta`$ contribute at most $`\eta`$. The others must have total coefficient above $`\eta`$ since every law has mass at most one. If each stayed above threshold on $J$, whole-line domination would give witness mass greater than $`\eta^2`$ there. Restricting to $J$ cannot activate a new pair on either side. This proves the decrease separately at every required cut.
4. **Common choices.** For a destination piece and endpoint label, a nonzero restriction gives one conditional law. A list of $m$ draws fails at least one test with probability at most $`2|\mathcal F|\exp(-2m\eta^2)\le1/2`$. Choose the lists one law at a time. No simultaneous probability guarantee over laws is needed. Each retained block costs at most $`(2+\lceil2/\eta^2\rceil)2Wm`$ additional seed positions. There are at most $`(2t+1)|P|`$ such blocks. Apply induction to the disjoint pieces with their own horizons, using monotonicity of $`A(t)`$ and retaining the original kernels.
5. **Reassembly.** For a different destination piece use the crossing at its nearer endpoint. Every used sample has positive original source mass at the very same outcome by nonnegative mixture equality. Scaling each empirical law by its restricted mass and coefficient preserves the destination mass exactly. Disjointness bounds the sum of the sampling errors by $`\eta`$. A positive-rank source has its neighboring blocks retained. Distance to the nearest seed block increases by at most one, so each sampled position has rank at least $`h_x-1`$. Only the source piece incurs a recursive error. The other costs are $`\eta+4\eta`$. At cap zero the two adjacent tails cost at most $`2\eta`$ together. Empty seeds, zero horizon, zero restrictions and singleton pieces pose no exception.

## A control for the role of returns

The independent test counts each entry law only on the side it enters. This is bounded by the assigned count and lets both inequalities in the [decrease argument](proof.md#splitting-a-layer-and-losing-an-entry) use the same far-side identity. The distinction matters if one deletes near-side domination.

Take sites $`0,\ldots,4`$, one used outcome, $`\eta=1/8`$, and two labels with laws

```math
R_x=\tfrac12\delta_4+\begin{cases}
\tfrac12\delta_{x-1}&x\ge2,\\[0pt]
0&x\lt2,
\end{cases}
\qquad L_x=\delta_x .
```

For a rightward crossing from $R$ use coefficient one on $`R_{b+1}`$. For a leftward crossing from $R$ use coefficient $`1/2`$ on $`L_b`$ when $`x=b+1\ge2`$, and zero otherwise. For $L$ use zero. These identities hold on the entered sides. At $`2\mid3`$, reproducing the mass at site four from $`R_0`$ forces coefficient one on $`R_3`$, which puts positive mass at site two where $`R_0`$ has none. **This control violates the assigned domination premise.**

The span from zero to four witnessed by $`R_0`$ gives a greedy piece $`K=[0,3]`$ of witness mass zero. At $`2\mid3`$ all four pairs remain active on $K$ in the published count. In the directional count the entry $`R_3`$ disappears because its remaining mass lies to the left. Thus the unmodified counting step can fail under the weaker premise. The separate proof still works there.

## Verification and replay

The general proof is by hand. [Drop.lean](Drop.lean) checks three statements over arbitrary real finite mixtures. `drop` proves the strict decrease in the number of active pairs given the two weighted mass inequalities, monotonicity and budgets. Set weights on the unused direction to zero. `assembly` proves the error recurrence given conditional errors and disjoint mass budgets. `genuine` proves the positive-atom implication for one mixture. Each reports only `propext`, `Classical.choice` and `Quot.sound`. The interval geometry, crossing instantiations, list existence, cardinality induction and rank construction remain outside Lean.

[audit.py](audit.py) replays the sweep and the independent hull construction on ten finite instances satisfying both crossing hypotheses. These include exact ties at $`\eta^2,\eta,2\eta`$, a killed nearest-neighbor walk that refreshes its label on movement, and disjoint outcomes from a local walk and a law with heavy endpoints and tiny interior atoms. The walk masses satisfy the checked first-step equations. The script verifies every crossing on individual atoms and tests all atom indicators, the constant one and a fractional test. It uses high-precision decimal logarithms to determine list lengths away from rounding boundaries. Mass, support and error checks use exact fractions. Cumulative rounding supplies lists for these examples only. Each is checked directly.

Counting recursive returns, 145 positive-rank source and label checks passed for the sweep and 569 for the hull construction. On the walk restricted to 13 sites, the two constructions kept 13 and 11 respectively. Neither is claimed minimal. The five-site control runs separately. I corrected my initial expected directional counts at the first two cuts of the full line to three each, since $`R_0`$ and $`R_1`$ have no return atom. The critical cut and its comparison are unchanged.

Run from the repository root with Python 3, the pinned Lean 4.19.0 toolchain and built dependencies from the sibling math checkout (revision `91b68df91670a08e2adc8891dca1a78130329f1c`, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`).

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-interval
python3 -B "$d/audit.py"
node graph/github_math.cjs "$d/proof.md" "$d/review.md"
libs="$(python3 -B - <<'PY'
from pathlib import Path
import json,subprocess
math=Path('../math').resolve()
libs=[]
for pkg in json.loads((math/'lake-manifest.json').read_text())['packages']:
    p=math/'.lake/packages'/pkg['name']
    assert subprocess.check_output(['git','-C',str(p),'rev-parse','HEAD'],text=True).strip()==pkg['rev']
    if pkg["name"]=="mathlib": assert pkg["rev"]=="c44e0c8ee63ca166450922a373c7409c5d26b00b"
    libs.append(str(p/'.lake/build/lib/lean'))
print(':'.join(libs))
PY
)"
export LEAN_PATH="$libs"
here="$PWD/$d"
cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "$here/Drop.lean"
```

## What the comparison establishes

* [Hoeffding, 1963, Theorem 2, equation (2.6)](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf) gives the bounded independent upper tail. Applying it also to complements and taking a union bound yields the list length used here. [Lipton and Young, STOC 1994, Section 3.1, Theorem 2 and proof](https://www.cs.ucr.edu/~neal/publication/Lipton94Simple.pdf#page=3) use a small uniform multiset against finitely many payoff columns. I also checked the [arXiv version](https://arxiv.org/pdf/cs/0205035). Their sampling argument applies to each fixed conditional law by using tests and their complements and centering at their own expectations. [Althöfer, 1994](https://www.sciencedirect.com/science/article/pii/0024379594903573) is a related sparse convex approximation source. Only its abstract was available to this check. These comparisons explain the local sampling step. Iterating that step alone may branch by a fresh factor at every rank.
* [Kearns, Mansour and Ng, Machine Learning 49 (2002), Theorem 1](https://www.cis.upenn.edu/~mkearns/papers/sparsesampling-journal.pdf#page=5) obtain discounted policy value guarantees from a generative model. Their running time bound has the effective horizon in the exponent. The present claim concerns the existence of one ranked set of positions with prescribed local test errors. Its size has the cut count in the exponent. I used the journal theorem, without assuming identical numbering for the 1999 conference version.
* [Chang, ITCS 2024, Proposition 18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.26/LIPIcs.ITCS.2024.26.pdf#page=13) ([preprint, Proposition 4](https://arxiv.org/pdf/2311.06726#page=14)) classifies growth of bounded-degree neighborhoods in minor-closed graph classes. Bounding literal reachability this way would require a degree bound absent here. Even identical uniform laws over all positions satisfy both crossings, with one label and arbitrarily many neighbors.

I searched the program, historical and public indexes for interval crossings, random walks, finite tests and common support. The program search returned the pinned note. The historical vectors were stale, with lexical fallback. Offline title and citation searches used the S2AG CS snapshot of 10 November 2026 (citing years from 2020), July 2026 Crossref links and arXiv updates through 25 December 2026. I checked incoming and outgoing leads under the published identifiers and the available arXiv identifiers, including `cs/0205035` and `2311.06726`. The offline graph missed the Hoeffding and ITCS identifiers and had sparse older references. Targeted web searches included sparse convex approximations and finite-horizon Markov sampling. I found no direct implication of the full ranked interval statement in the sources inspected. **Priority remains open.** No external result is needed beyond the elementary argument given in the proof.

## Decision for the update question

Accept the stated interval lemma. For fixed $W$ the bound is polynomial in the horizon, inverse tolerance and logarithm of twice the test count per seed, since $`r=2W`$ suffices. It counts positions. The test family is fixed before choosing the support. The result gives no uniform total variation guarantee for a small fixed test list, no bound on finding or representing the laws, and no charge for performing an actual tape update. An application would still have to justify its particular crossing identities and continuation tests and connect the resulting support to physical transition cost. The update obligation remains open. Reassess the check if the statement or its pinned evidence changes.
