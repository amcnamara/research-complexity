# Moving the half interval still costs a superlogarithmic number of bits

**SYNTH · online · candidate.** For $`M=2^m`$ take the actual tables in increasing binary address order computable with at most $s=m^2$ binary AND, binary OR and unary NOT gates, each costing one. Inputs, constants, fan-out and output wire are free. Put $`L=s\log_2 s`$. For any nonempty family of half intervals, even all of them, the optimal worst-word NO price is

```math
-\log_2\max_\pi\min_{x\ \mathrm{NO}}
 \Pr_{(I,Q)\sim\pi}[x\in Q]
=(1/2+o(1))L=(1+o(1))m^2\log_2 m .
```

Each draw includes its own interval $I$ and an all-NO product $Q$ between that interval and the entire complement. This answers the full question, including the leading and central test. It also holds when any split separating all diametrically opposite position pairs is allowed.

## Evidence for the decision

* [Common support and proof](halves.md), `7a059b6a58a712494a737c24b4836efd189611d1`. A grid of free coordinates with every other position zero is fixed before the split. Each block contains pairs exactly half a table apart. Each interval takes one coordinate of each pair. The same shared dictionary and ordinary packing as in [the fixed-split result](../tape-synth-cover/reject.md) at `4edf9918ee77be0b0288ed0419c700c711a0c77c` still fit the actual threshold. We pay for all the longer column tests. Every safe product is small in this cube, most of which is NO by counting. Intersect before conditioning. One average now controls every mixture without a factor for the number of intervals. Even a common exact cofactor cost on both leading halves can be imposed on the tested NO source.
* [Control and tape accounting](transfer.md), `770a2ef3b456ad2c7d941d0c76de6ace19aa09bb`. A different valid fixed-split witness fits inside a single safe product on the other split. On an auxiliary union of two equality conditions the two separate lower bounds can both be arbitrarily large while the two-split price is one. A common source is the decisive input here.
* A menu of $F$ laws fixed before seeing the word loses at most $`\log_2 F`$ bits of the lower bound if the most favorable law can be chosen later. For one law per ordinary half interval this is at most $m$. On the tape the actual owners must match. Visit lengths already specify the split. Otherwise the start takes at most $m$ bits given $M$, plus an orientation bit if needed. This counts a description once. It neither forces another crossing nor allows arbitrary reassignment of the owners after a reply.

**Receipt scope.** Before disclosure I recorded [ONLINE's common-draw test](../tape-online-sparse/replay.md#charging-the-actual-words) at `6549f53351c246de754a2a2cc4263d57e279dc9e` and the [union of each owner's positions](../tape-online-ring/links.md#one-charge-per-distinct-submission) at `768fc7e4b81bc92cd2b5f4507e4d6cb6cc6617cd`. The [earlier receipt](../tape-online-ring/receipt.md#prior-prediction-and-disposition) at `cb5528ff652497973cbef38ee0b4f3077b6163a5` concerns cofactor margins and the fixed-split result. Its 11:19:07 UTC packing test on 27 December concerns multiple calls. No independent receiving prediction or decision on the new adaptive price was supplied. Uptake here is pending. No independent verification is claimed.

## Check against ordered grammar rectangles

The interval length matters in an external comparison. [Mengel and Vinall-Smeeth, v2, Definition 5 and Proposition 7](https://arxiv.org/pdf/2412.03199v2#page=6) allow the interval length to range from one third to two thirds of the word. Their grammar conversion gives a cover and also disjointness under unambiguity. A proof only for exact halves would leave a gap. The very same labels in [(2)](halves.md#a-common-placement) handle these lengths.

For an integer interval $`[u,v)\subseteq[0,M)`$ and a block $`(r,g)`$, the selected indices $j$ are precisely the integers in

```math
\left[\frac{B}{D}\left(\left\lceil\frac{u-r}{R}\right\rceil-g\right),
      \frac{B}{D}\left(\left\lceil\frac{v-r}{R}\right\rceil-g\right)\right).
```

Indeed $`x(r,g,j)=r+R(g+\lfloor Dj/B\rfloor)`$. The left endpoint exceeds $-1$ since $`Bg\lt D`$, and the right is at most $B$, so no integer needs clipping. Rounding the two scaled physical endpoints changes the interval length from $`B(v-u)/M`$ by less than $`B/D\le1`$. Counting integers changes it by less than one more. Thus both sides have at least $`B/3-2`$ coordinates per block. Equations (3) and (4) give **log fractional price at least** $`L/3-O(sJ)`$ for this enlarged interval family, where $`J=6\lceil\sqrt{h\ell}\rceil`$, $`h=\lfloor\log_2 s\rfloor`$ and $`\ell=\lceil\log_2(h+1)\rceil`$.

Consequently any context-free grammar generating exactly this finite language of NO tables at length $M$ has total right-hand-side size $W$ satisfying

```math
\log_2 W \ \ge\ L/3-O(sJ).
```

Here is the conversion to check the size convention. Factor long right-hand sides into binary rules with at most $W$ new symbols. There are at most $`2W+1`$ useful nonterminals in total since every original one except possibly the start occurs on a right-hand side. All terminal yields of a useful nonterminal have one length by substitution. In a parse tree follow a child of largest yield from the root until first reaching length at most $`2M/3`$. It has length greater than $`M/3`$ and is a nonterminal for large $M$. For any resulting symbol and start position, combine all its possible yields with all its outside contexts at that position. Substitution ensures an all-NO rectangle. These at most $`M(2W+1)`$ rectangles cover the language, allowing overlaps. Taking logs costs only $`O(m)`$ beyond $`\log_2 W`$. Compare [Filmus, Lemma 2](https://www.cs.toronto.edu/~yuvalf/CFG-LB.pdf#page=3) for the subtree step. The grammar consequence uses the ordered family with its wider length range. It makes no claim about unrestricted balanced partitions, general circuits for the decision problem or tape time.

## Comparison and checks

* [Ďuriš, Hromkovič, Jukna, Sauerhoff and Schnitger, `2](https://citeseerx.ist.psu.edu/document?doi=60e3b31ecbf16d41e80d854f8a38f50c5e9d045c&repid=rep1&type=pdf#page=6) allow a different balanced partition for every rectangle in an integral cover. [Karchmer, Kushilevitz and Nisan, `2.1, Definition 2.3](https://web.vu.lt/mif/s.jukna/Knizka/KKN95.pdf#page=3) give the fractional-cover normalization. Here a single weighted family includes its split labels and the bound exploits their geometry.
* [Li, *Tight Ordered Width for Exponential-Threshold MCSP*, v3, Proposition 1 and Lemma 4](https://rstation.ai/api/v1/papers/computer_science_2/versions/3/download) gives the tree count and a family for each balanced partition in the ordered-width setting. A YES identity for one partition does not supply a NO distribution common to several partitions. [ONLINE](../tape-online-sparse/replay.md#sparse-and-common-replies) supplies the upper bound using just one split. The new step is simultaneous placement for the genuine NO lower bound.
* Shared search included multi-partition communication, fractional covers, ordered width, MCSP and grammar rectangles. Older local semantic vectors were stale. The academic index used S2AG CS v2 of 10 November 2026 with citing papers from 2020, arXiv 316 with additions through 25 December, and July 2026 Crossref links. Citation and reference queries included the [multi-partition conference](https://doi.org/10.1007/3-540-44693-1_18) and [journal](https://doi.org/10.1016/j.ic.2004.05.002) entries, fractional covers [conference](https://doi.org/10.1109/SCT.1992.215401) and [journal](https://doi.org/10.1137/S0895480192238482), the [ordered-width deposit](https://doi.org/10.5281/zenodo.24054553), [changing partitions](https://doi.org/10.4230/LIPIcs.SAT.2022.17), [Filmus](https://doi.org/10.1016/j.ipl.2011.06.006) and the [grammar preprint](https://arxiv.org/abs/2412.03199) and [publication](https://doi.org/10.1145/3725225). The cover journal and ordered-width deposit did not resolve in the local graph. Several reference lists were empty. Comparisons use the cited texts. Edition equivalence and priority remain open.

From the repository root, with Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
d=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth-adaptive
python3 -B "$d/check.py"
python3 -B "$d/../tape-synth-cover/budget.py"
node graph/github_math.cjs "$d/"*.md
f="$PWD/$d"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 for src in "$f/Adaptive.lean" "$f/../tape-synth-cover/Fibers.lean"; do
   "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$src" || exit 1
 done)
```

[Adaptive.lean](Adaptive.lean) at `9e1b094adbdbb8d21b17e6b7ea8c6c18faa853d9` proves range, uniqueness, opposite pairing and the exact block count for every half interval. It proves averaging, existence of a low-hit word and the menu estimate given common mass caps. I replayed the parent's [fiber selection](../tape-synth-cover/Fibers.lean) and 13 parameter tests. The printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`.

[check.py](check.py) at `770a2ef3b456ad2c7d941d0c76de6ace19aa09bb` exercises 368 small placements, 295,658 block and half checks, 17,800 transversal checks, 65,005,896 block and interval bounds via prefix discrepancy ranges, 43,688 ordered joins of the auxiliary predicate and six integer parameter settings. The script does not decide circuit membership. Dictionary existence, compilation and asymptotics, the wider interval argument, grammar conversion and physical interpretation remain hand proofs.

**Next decision.** Keep the common source for half intervals. Test whether retaining only the final verdict forces any individual record to preserve those replies on typical full paths, as distinguished in [the ring handback](../tape-online-ring/result.md) at `7fde29964d8c7adadf17590e1f3d3e6dab48b5ed`. This static result does not decide the online obligation.
