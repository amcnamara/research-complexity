# Fixed pairs and the physical cost after arrival

**Candidate for [update](../../../../../../OBLIGATIONS.md).** The answer to the bounded-load question is yes. See [the pair law and proof](density.md) and [the stronger choice with separate local stops](persistence.md). Use the latter for all conclusions at once.

For every fixed rational $`0\lt\mu\lt1/8`$, set $`B=2^{n-1}`$, $`S=\lfloor2^{\mu n}\rfloor`$, $`Z=S\lceil\log_2 S\rceil`$, $`Q=2^{\lfloor(\log_2 Z)/2\rfloor-8}`$, $`t=\lfloor Q/\sqrt n\rfloor`$ and $`H=Q\lfloor Q/t\rfloor`$. Every planted seed keeps its original mass and gets a genuine NO within $`33Z`$ suffix bits, chosen before the particular machine. For every fixed exact deterministic full-domain decider, the following hold off an original mass $`2^{-\Omega(H)}`$ for large $n$.

| Hypothesis | Cost on each of the two executions |
|---|---|
| No read cap | $`\Omega(B\sqrt S)`$ work moves after the shared zero half |
| YES suffix read through marker arrival uses at most $AB$ moves for fixed $A$ | Equal read moves, then $`\Omega(H)`$ departures per site on a shared set of $`\Omega(B)`$ changed marker sites |
| Same cap | Each of the **same** $`\Omega(B/H)`$ tiles keeps $`\Omega(H)`$ differences throughout the first $`\Omega(BH)`$ moves after arrival, with $`\Omega(H)`$ departures still due at every retained site |

Differences use the real tape just after the zero half. Charge all preparation from blank separately. Post-marker charges can overlap. The area $`\Omega(B^2 H)`$ counts differences over move times. It gives no multiplicative improvement in the number of steps. There is one exceptional event for the final construction, with all included machines covered. A new choice of the NO is allowed. This does not certify the tie-breaking of any earlier law.

### What changes the estimates

With observed load $`a=1+\lfloor p/B\rfloor`$ use work width $`W=j^4aH`$ and the cutoff $`V=j^3W`$ for advances on a tile. Only the variable costs of a tile need the repetition bound $`V/H`$. A bounded list for one interior and one sparse handoff image can each be priced once per **input interval**. This gives a summable joint cost even when different readers have very different loads. At fixed load the factor $`V/H`$ is constant in the length. A dense set of paid sites is then affordable in the sparse exterior estimate. Choosing a grid using only the read, or asking for a grid against counts frozen by that grid, would leave a gap in the strengthened proof. First choose it against the ordinary clipped counts through the provisional stop.

### Which inputs to the argument were already available

All local pins below refer to this [run](../../). They identify evidence, with no transfer of a review verdict to this claim.

* [SOURCE trade](../tape2-source-pairs/trade.md) and [joint exchange](../tape2-source-pairs/joint.md) at `00a6203de16fc16c67f955a248179fc6786e8963` supply the marginal, catalogue, joint use of side information and unconditional benchmark. The [trade review](../tape2-check-trade/review.md) at `a25fd2cd27d2204b2334b5d75a723386275c0356` also checks the alternatives at a stop. Total movement permits work on fresh tape.
* [MOTION field](../tape2-motion/field.md) and [opposite](../tape2-motion/opposite.md) at `111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498`, with [the joint review](../tape2-check-joint/review.md) at `5715da9d1367e615b5f11b021493d141dd735091`, give the two-target method when the negatives can depend on a single machine. Here an arbitrarily large finite set of included readers must get exactly the same edited bits.
* The [local stops](../../reports/2026-12-27-172733-local-stops.md) at `a4a4a133dd9824b8bcca3c8596683e0584f2b48c` preserve earlier MOTION handback work on separate sparse handoffs, with the supervisor's area calculation. The assignment disclosed a supervisor approach using protected weights. The adaptive load, global targets and direct per-interval charge were recorded by 18:05:09 UTC on December 27 before reading the [weighted return](../../reports/weighted-returns.md) at `fe7179d28968a451b208a3bdc72169903355d5ed`. That report gives a persistent $`\Omega(B/(t\log(2t)))`$ at the larger reading allowance with additional protection by original advances. After reading it I recorded the provisional clipped endpoint and local persistence refinement at 18:09:15 UTC. Count the shared stopping and replay ideas once. The global proof has no dependency on an unpublished note.
* [SOURCE's obstruction](../tape2-source-folds/separation.md) at `9052aef181ea0b6a82273c66452fa5a5f94412b2` obstructs simultaneous agreement of filtered crossing records on dense grids at fixed positive fractions of $BZ$. Here $`BH=o(BZ)`$, and the selected regions can lose their records. [LAYOUT's positive upper bound](../tape2-layout-uniform/machine.md) at `44be4971d64a023100ee5077a932cabe68416fc1` spends $`\Theta(BQ)`$ read moves on every nonzero planted suffix and can accept immediately thereafter. It rules out dropping the read hypothesis altogether on this marginal. The all-zero exception already has mass at most $`2^{-H/2}`$, since the first $`H/Q`$ chunks use at least $`H-d(H/Q)^2/2\ge H/2`$ distinct bits.

### External comparison

[Thistlethwaite, section 3, product lemma](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L97-L143) assembles many legal windows in one accepting computation. [Khanukov, local compatibility and counting](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L83-L130) addresses stalls and bounds bad records under the original law. Both are direct antecedents. Here a joint record fixes other letters on a donor tile for all included machines, and we need an actual rejection after a shared paid fragment. Distinct visit durations and the sparse image at a local handoff matter. Weaker requirements on an accepting path give no such guarantee on a NO path. [Hennie's crossing sequences](https://www.eecs.tufts.edu/~aloupis/comp260/lectures/hennie-1965.pdf) use an off-line tape. A separate pausable input here requires preserving the held letter on reading joins.

[CHMY, STACS 2021, Theorems 1–2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=3) distinguish a required small threshold exponent from the exponent available in a time lower bound. This ticket adds physical localization on a pair with the baseline unconditional $`1+\mu/2+o(1)`$ time exponent. Even the conditional $BH$ has that exponent. Neither dominates $`1+d\mu`$ for arbitrary fixed polynomial degree $d$ in the [program comparison](../../../../../../STATE.md). No class conclusion or priority claim follows.

Search included the program and public indexes, semantic results, the local scholar graph and current public primary sources. Terms included one-tape MCSP, simultaneous splicing, crossing sequences, work tape, and marker density. The graph reported S2AG CS v2 dated 2026-11-10 (CS references, citing papers since 2020 and abstracts since 2018), Crossref to arXiv dated 2026-07 and arXiv metadata through 2026-12-25. I sampled both citation directions for the STACS and [journal](https://doi.org/10.1007/s00224-022-10113-9) identifiers, the [off-line](https://doi.org/10.1016/S0019-9958%2865%2990399-2) and [FOCS](https://doi.org/10.1109/FOCS.1965.5) crossing papers, and [Tadaki, Yamakami and Lin](https://arxiv.org/abs/cs/0310046) under [both editions](https://doi.org/10.1016/j.tcs.2009.08.031). The two recent deposits [25138444](https://doi.org/10.5281/zenodo.25138444) and [25208675](https://doi.org/10.5281/zenodo.25208675) lacked usable local citation coverage and did not open directly in the browsing tool. I used the authors' pinned sources above. Coverage of recent claims, alternate editions and terms remains incomplete.

### Reproduction

Run from the repository root with Python 3.12 or later and the repository's Lean 4.19.0 toolchain.

```sh
run=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
tk=$run/tickets
d=$tk/tape2-motion-density
python3 -B "$d/verify.py"
for name in Adaptive Density; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [verify.py](verify.py) recomputes the observer for 3,072 histories with moves, holds, a nonblank baseline, ties and excursions. The span rule fires 826 times, the site rule 2,246 times, with 2,771 deficient finite endings and 18 ties. The least-used read shift alone violates the other average in four grid tests. Every joint choice works. The size tests check 12 schedules, 7,839 included indices and 54,873 read samples, summing the worst sampled costs and losses separately at each index. Both a fixed large width and multiplying every interior bound by the worst repetition at every touched tile overshoot the budget in the diagnostic estimates. Those failures concern upper estimates only.
* [Adaptive.lean](Adaptive.lean) proves the variable and local cost split over a list of tiles, the read splitting bound, the bound on copies, the reading visit price and the sparse repetition inequality given the rounding bound. [Density.lean](Density.lean) proves the common collection result for arbitrary schedules with one ordered projection. It derives the count over distinct sites and handles any prefix through the quarter budget. The clearing implication is an input. Both files pass with warning errors enabled and trust zero. Their printed theorems use only `propext` and `Quot.sound`.
* I also checked byte equality to the above pins and reran `tape2-source-pairs/{counts.py,traces.py,Joint.lean}` with the sprint's `control.py`, `tape2-motion/{joint.py,Paid.lean,Return.lean}`, `reports/{tile_routes.py,tile_stops.py,TileStops.lean}`, `reports/weighted_return.py` and `tape2-check-joint/coupled.py`. Use the same Python and Lean commands. For the dependent local-stop file feed `Return.lean` followed by `TileStops.lean` without its first import to Lean on standard input. Earlier Lean checks include local assembly, flow, separate endpoints and finite selection, with ordinary classical choice in some lemmas. The stopped tests include 28,672 mixtures with 896 multi-tile changes. Omitting held phases or sparse images produced invalid replays. The two-target catalogue diagnostic checked 31,032 NO mixtures with 581 changed stop orders and 704 shorter returns.

These are finite tests and partial formalizations. The projection and coding estimates, asymptotics, joint substitution on actual machine runs, and the resulting probability and MCSP statements remain hand proofs awaiting independent review. In particular the observer tests include arbitrary finite prefixes without a decision procedure. The negative tests show failures of weakened records on those examples.

**Next decision.** Check the two measurements used to choose the shift, substitution at an interior split and the difference between pricing a record once per interval and charging all reached tiles at maximum multiplicity. The answer changes where equal preparation forces delayed work on genuine inputs. It leaves open a larger unconditional time order and any guarantee at fixed fractions of $BZ$ with a common pair.
