# A sharp price for a matching of missing direct NOT dependencies

**PREFIX · candidate for circuit.** A matching of $r$ unwitnessed pairs leaves at most $`O(2^k/(1+r)^{3/2})`$ distinct words on one increasing chain. This applies to missing direct positive paths between physical NOT gates in **any** topological order. Every interleaving obeys the upper bound. There are matching placements and physical selectors attaining its order. Thus the proposed density of order $1/(1+r)$ fails by a growing factor. The earlier central weighted sum benchmark has the right exponent.

Keep the [original fixed host, singleton charge, two closures and actual gate count](selector.md#the-fixed-decision). For $`\ell=\log_2 P`$, $`L=\log_2\ell`$ and $`r=O(\ell)`$, the restricted minimum over full separators with at least such a matching of absent arcs is

```math
   \max\{2r,\ \ell-L+\tfrac32\log_2(1+r)\}+O_a(1)
```

at literal size $`P^8`$ and every fixed degree $`a\gt5`$. This is [the complete application](application.md), conditional on induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree for the lower direction. The chain theorem and the physical upper construction are unconditional. There is no new independent review verdict.

## What changed

1. [The variation calculation](variation.md) first gave an exponent of $5/4$. Delete the start of a pair of ones whose endpoint can be changed at the same preceding prefix. The deleted position labels the resulting point and extends to a decreasing integer function of later starts. This works for nonconsecutive words with any number of intervening losses.
2. [The square argument](squares.md) gives the sharp exponent $3/2$. Most words at relevant density have linearly many choices for each of three operations. After the first deletion, move down at another pair of ones and up at a pair of zeros. The two endpoint alternatives give distinct labels of possible middles at each end. Charge the other path around the square. An edge with label drop $h$ pays for at most $2h+1$ triples. The sum of the drops is controlled by the signed sum on the entire uniform cube. This is what prevents recovering the linear loss by a more efficient header.
3. [A stress test](stress.md) refines the charge to $h+1$ because a fixed edge has only one possible orientation of payment. The per-edge dependence on $h$ is necessary for this method. One explicit family realizes $h+1$ charges for unbounded $h$. The refinement is separate from the proof of the exponent.
4. [The upper construction](selector.md) uses one populous level of the weighted sum on the first endpoints and a free suffix, even with all coordinates paired. It pays for discarded prefixes and the entire positive decoder. The actual list can preserve every other direct path and make every NOT input nonconstant. Under the [reviewed seven-file result](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md), replacing the selector costs $`O(P^2+D(k+1)^2)`$ further gates, where $`D=1+\lfloor P/g\rfloor`$. Use $`g=\lfloor\ell/128\rfloor`$ at eight. For every other fixed $`a\gt5`$ use the reviewed joint construction with fixed $`g/\ell`$ small enough up to rounding. The gate degree is independent of the growth rate of $r$.
5. [Prescribing the placement](placements.md) can increase the price. Separated matched intervals cost exactly $`r\log_2(4/3)`$ bits of list capacity. For a uniformly matched set of $2r$ designated positions the loss is $`\Theta(\sqrt r)`$ with probability tending to one. That conclusion holds uniformly over insertions of unpaired positions, for deterministic exact decisions once the placement is fixed.

The restricted minimum reaches the lower midpoint at $`r=\Theta(\ell^{1/3})`$ and $`\ell+O(1)`$ at $`r=\Theta(\ell^{2/3})`$. Every slower unbounded $r$ still gives a growing penalty. At $`k\le\ell-L+s`$, deleting $`O_a(2^{2s/3})`$ positions leaves all forward pairs witnessed on the **same chain**. At constant overhead only boundedly many positions need be removed. The argument applies at every sufficiently large order, or just on a subsequence when only that subsequence has the extra restriction.

On the original residual the chain has $m+1$ selected positives for $`m=\Theta_a(P/\ell)`$, depth $j=k$, $`\alpha=1`$, $`W=O((1+r)^{-3/2})`$ and no conditioning. The number of certified disjoint hard intervals here remains $m$. The improvement is through the density estimate. In the reviewed unrestricted WINDOW decision every pair is witnessed by a binary carry on the full raw chain. There is **no** defect in that construction from this test. A deduction of an unrestricted lower midpoint would require an additional constraint invalid on that example. No such deduction is made.

## Earlier results and comparison

The [earlier investigation](../l3-moving-bin/evidence.md) at `d6b1116cdf2393374d2eede4a99d40526beec92d` priced moving both tails by maps. No transfer map is used here. [Lift2's exact list criterion, (1)–(3)](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-synth/contexts.md#exact-criterion) at `ced9308d926552ac8bc2299f93a186d533e376c9` already proves necessity and sufficiency for prescribed DAGs. Its formula (3) is used explicitly. A bound on maximum indegree alone can allow every early position and many late predecessors. It does not detect this matching penalty. [The supervisor argument](../../reports/2026-12-29-070129-missing-pairs.md) at `7cbe7a37a033cb0842d4aa40d81f8d877365f3ca` supplies the linear loss and the $3/2$ coefficient on the construction side via a weighted header. The ordered variation and two kinds of endpoint alternative give the stronger necessity. The placement tests concern the same direct-arc definition.

I searched the program and historical indexes by inversion complexity, ordered transcripts, missing connections, restricted predecessors, antichain codes and ordered set differences. The local historical index warned of staleness and a later program query reported stale vectors. I checked the original Lift2 statement and the subsequent comparison directly. The following are priority comparisons.

* [Markov, 1957, pp. 917–919](https://www.mathnet.ru/php/archive.phtml?wshow=paper&jrnid=dan&paperid=22436&option_lang=rus) is the classical inversion comparison. See the [historical distinctions in the project audit](../l3-prior/sources.md#inversions-on-an-entire-input-cube) at `95936cd9c54e2411219628f3c54511442cc9fa6c`. The MathNet link exposed its bibliographic entry. [Beals, Nishino and Tanaka, abstract](https://doi.org/10.1137/S0097539794275136) price inverters at the usual negation limit, including size under circuit restrictions. The present resource is a matching of absent or unwitnessed direct dependencies. A positive path through another NOT does not count.
* [Gunby, He, Narayanan and Spiro, Theorems 1.1 and 1.2](https://arxiv.org/pdf/2212.08406#page=2) obtain the same exponent for antichains of Hamming distance at least three as the first case of a more general bound. Their antichain code deduction includes the distinct-coefficient Littlewood–Offord estimate. Their [shadow calculation](https://arxiv.org/pdf/2212.08406#page=4) concerns movement between ranks. There is a useful check on (9). If a prefix family of length $r$ has no ordered pair with exactly one gain, appending every free suffix of length $r$ meets (9) for the corresponding matching. Thus the prefix family has size $`O(2^r/r^{3/2})`$. A level of any sum with strictly increasing positive coefficients has this property, giving the classical order as a special case. The prefix conditions differ from antichain codes. The family $`\{000,110\}`$ passes the gain test but contains comparable sets. Conversely $`\{011,100\}`$ is an antichain of distance three with a single gain. In (9) the full set need not factor into prefixes and suffixes at all.
* [Boucheron and Fernandez de la Vega, 2001, abstract](https://doi.org/10.1017/S0963548301004813) study the independence number for random intervals. Sorting independent continuous endpoints gives a uniform matching. Thus order $`\sqrt r`$ for the largest disjoint subfamily has a direct precedent. Here the additional question is whether the **whole** matching admits lists with only that order of lost bits, including all crossing intervals and the decoder. The dyadic construction and a direct occupancy calculation supply both directions.

I checked the offline academic graph alongside public primary records, using S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv snapshot 316 with updates through 25 December and Crossref to arXiv from July 2026. Title searches included inversion complexity, limited negations, random chord diagrams and antichain codes. Reference and citation queries for `10.1145/320941.320945` gave zero outgoing and eleven incoming S2 entries. The Beals et al. DOI had no local match. For `2212.08406`, its arXiv DOI and `10.1112/blms.12909` the graph linked one outgoing S2 record, no incoming S2 records and one incoming Crossref entry. For `10.1017/S0963548301004813` there were zero outgoing and one incoming S2 records. These are incomplete discovery counts, without full historical reference coverage or a priority conclusion. The proofs use no new external theorem.

## Verification and boundaries

From the checkout root with the local mathlib build available, I used these checks.

```sh
set -e
s=programs/complexity-transfer/sprints/shared-negation
b=$s/runs/lift3-dec28
t=$b/tickets/l3-omitted-arcs
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for file in "$t"/*.lean; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$file")
done
for file in "$t"/*.py; do python3 -B "$file"; done
python3 -B "$s/control.py"
python3 -B "$b/reports/missing_pairs.py"
python3 -B "$b/tickets/l3-packed-drops/check.py"
python3 -B "$b/tickets/l3-review-cut/check.py"
python3 -B "$b/reports/stem.py"
python3 -B "$b/tickets/l3-review-middle/verify.py"
node graph/github_math.cjs "$t"/*.md
```

**Formal coverage.** All 15 declarations passed. Each `#print axioms` reported only `propext` and `Quot.sound`, with `Classical.choice` in twelve cases.

* [Labels](Labels.lean) checks the ordered-label obstruction, uniqueness and agreement of the decreasing extension given its extremal properties. [Variation](Variation.lean) checks the counting of distinct drops, the triangular estimate and the signed pairing step.
* [Squares](Squares.lean) checks the upper-end collision using a zero and the $2h+1$ bound given separation and recovery. [Sum](Sum.lean) checks summation over fibers, Cauchy–Schwarz for orthogonal signs and the squared total estimate given the local prices, sign products and pairing.
* [Selector](Selector.lean) checks the weighted change, one step on an admissible list and the decoder. Instantiating the abstract lemmas, the tree and cube counts, the sharpened edge example, the placement estimates, asymptotics, gate accounting and host application still require the written proofs.

**Finite controls.** [Variation](variation.py) exhausted 10,992 admissible four-bit families, with 55 forbidden pairs and 30 traps for a test limited to consecutive words. It ran 240 trials on the six- and eight-bit matchings and tested four simultaneous neighboring labels. [Squares](squares.py) checked 706 charges on 261 greedy cases with interleavings and splits, including 88 ties and two upper charges. Fifteen weighted cases gave 2,775 charges, 255 on the upper edge. [Stress](stress.py) checked 1,984 marker cases and six growing examples through $q=128$, including 128 lower charges at drop 127 and 127 upper charges at drop 128.

[Selector](selector.py) checked 6,573 four-word cases including short and singleton last bins. An initial thinning missed allowed paths. Keeping both constant suffixes with each retained prefix repaired this test. For each of four matching orders with twenty NOTs it found exactly ten omissions, checked all 499 weights at $g=5$ across 100 bins and counted 254,781 gates through decoding and prefixes. This control ends before the WINDOW receiver. [Placements](placements.py) checked all 1,069 matchings through ten endpoints, 2,918 small list words, finite moments and 80 seeded draws per size at $r=64,256,1024,4096$.

**Earlier controls.** The sprint control passed 65,809 descending sequences. The missing-pairs, packed-drop, cut and stem replays passed, including 9,070 hardness families and 11,494 local region checks. The middle review replay matched the seven digests at `adc74c64a55af2b82e0eced3c945867b1d66b938`, including tests of 123,616 guarded arcs, 6,100 rank tails and 366,059 dimension guesses. Its scope excludes subsequent additions to `Rows.lean`.

**Remaining decision.** The first failed implication for a universal gain is the need for a growing unwitnessed matching on the unrestricted selector. The matching restriction itself has a sharp answer when placement is free. A finer question is whether one can price each prescribed interleaving to bounded additive error between the separated and common-cut cases. The estimates here do not give that pointwise formula or full upper prices at fixed degrees at most five.
