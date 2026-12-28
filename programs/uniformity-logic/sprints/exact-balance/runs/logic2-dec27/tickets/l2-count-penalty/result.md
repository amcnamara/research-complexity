# The penalty needed to isolate exact half

COUNT · [realization](../../../../../../OBLIGATIONS.md) · owner candidate · [prior comparisons](prior.md)

**The least sufficient integer penalty has order $`\Theta(n)`$ for the original compiler and $`\Theta(\sqrt n)`$ for the changed digit rule.** Both bounds hold pointwise for every sufficiently large positive even $n$, for the fixed complete instance and also for the easy waiting control. One constant-error report then recovers the entire normalized middle coefficient. Producing that report in polynomial unary time for the complete instance remains open.

## Statement and dependencies

Use the [fixed one-sided universal clock](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) with indexed tags, the [literal one-isolate compiler and product alphabet](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md), and separately the [six-direction replacement](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/canonical.md) in the same slots. For each version take **all** labelled simple undirected subcubic graphs on $[n]$. On the same graph $G$ count all singleton marks satisfying its fixed ordinary two-name sentence, obtaining $`b_G`$. Put

```math
 \delta_G=|n/2-b_G|,\qquad
 M_d=\frac{\#\{G:\delta_G=d\}}{n!},\qquad
 Z_n(h)=\frac{1}{n!}\sum_G 2^{-h\delta_G}.
```

Minimize integer $h$ subject to $`Z_n(h)-M_0\le1/8`$. Denote this minimum by $`h_*(n)`$. It exists since some graph has positive deficit and the positive-deficit sum decreases to zero. Let $q$ be the alphabet size, $`c=3+8(q+11)`$, $`\ell(x)=\lceil\log_2(x+1)\rceil`$, $`U=\lceil\sqrt n\rceil`$ and $`h_0=4+6U+32\ell(n)`$. The following integer schedules work for **every** positive even order.

| Compiler | Sufficient penalty | Necessary order | Normalized middle at $`n=2cw^2`$ |
| --- | --- | --- | --- |
| Original | $`h_0+\lceil\ell(q)n/(2c-1)\rceil`$ | $`\Omega(n)`$ | $`A_w H_{w-1}`$ |
| Changed | $`h_0+40000\ell(q)U`$ | $`\Omega(\sqrt n)`$ | $`H_{w-1}`$ |

Here $`H_t`$ counts indexed histories legally stopping after exactly $t$ transitions, and $`A_w`$ counts original digit, multiplier and carry decorations. At other positive even orders both middles vanish. We use the cited compiler checks and the two counting identities. Equivalence of balanced spectra alone would give no bound on nearby votes. The upper bounds work for fixed machines with the indicated tests. For the lower orders it suffices to have a tape and a cycle on a start-to-stop walk in the finite instruction graph ignoring guards. The limsup statement below uses unbounded accepting times.

## Proof and sharpness

Counting up to $`(n+1)^{3n}`$ padded neighbour lists and charging only one unit of loss for every unbalanced graph would give $`h=3+3n\ell(n)`$. The improvement comes from controlling the population at each loss separately.

1. [Graph accounting, (1)–(7)](penalty.md). The isolate guard and disjoint checked cells bound the number of uncovered vertices, corners and cells without a vote in terms of the loss. Retaining both checked second steps makes any completion of the partial joins commute at every voting cell. The conjugation count cancels against arbitrary indexing of the cells. Actual joins on damaged tips and junk cost $`O(d\log(n+1))`$ bits at loss $d$. This covers isolate failures, disconnected inputs and arbitrary seams. Bounding all remaining letters independently suffices for the linear schedule.
2. [Patch bounds, (8)–(12)](charts.md). A normal-coordinate square away from defects preserves short paths. The changed rule excludes short periods there by descent through two-by-two blocks. Patterns on an injective patch cost only linear bits in its side. An entropy cover on successive distance scales gives $`O_q(\sqrt{nd})`$ bits for letters, yielding the square-root schedule. For the original multiplier rule the available injectivity scale grows more slowly. Blocking the digits at that scale still gives a refined effective penalty (12).
3. [Actual graphs, (13)–(15)](examples.md). Omitting all heads on a cut square fails only at the corner. For the changed rule an uncut periodic component admits free tape words, with one failed site per dyadic tile. Four squares give eight cut components fitting every large even size up to a bounded path and the isolate. The counting argument divides out all possible presentations of a labelled graph, including equal components and torus translations. The resulting positive bounded losses already force the two orders in the table.

In the original case there is also a sharp uniform leading constant. Using the [digit entropy limit](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#an-explicit-lower-bound-without-the-transfer-matrix),

```math
 \limsup_{\substack{n\to\infty\\ 2\mid n}}\frac{h_*(n)}{n}
 =\frac{\gamma}{2c},
 \qquad \gamma=\lim_{w\to\infty} w^{-2}\log_2 A_w\in[1/5,2].
 \qquad (16)
```

Take the minimum of the original schedule and [(12)](charts.md#from-patches-to-the-whole-array) for the upper bound. At $`n=2cw^2+2`$ for accepting sides, a rigid accepted square plus one isolate and one isolated edge gives [exact unit-loss mass](penalty.md#what-loss-one-means) $`A_w H_{w-1}/2`$. This forces the reverse inequality. No pointwise convergence of the ratio or sharp constant for the changed rule is claimed.

## One paid scalar

For even $n$, (3) and the guard-failure case give $`b_G\le n/2`$ on all graphs. Thus with $`P_n(x)=\sum_G x^{b_G}`$,

```math
 Z_n(h)=\frac{P_n(2^h)}{n!\,2^{hn/2}},\qquad
 0\le Z_n(h)-M_0\le 1/15
 \qquad (17)
```

for either corresponding schedule by [(6)](penalty.md#labels-and-letter-cost). In particular this uses one positive weight, without interpolation.

Request a nonnegative binary integer $a$ in shortest form with $`|a/8-Z_n(h)|\le1/8`$. For every such report,

```math
 \left|a/8-M_0\right|\le 1/8+1/15\lt1/2,\qquad
 \left\lfloor\frac{a+4}{8}\right\rfloor=M_0 .
 \qquad (18)
```

Decide yes exactly when $`a\ge4`$. Conversely $`a=8M_0`$ always satisfies the contract. Equivalently an estimate of the raw numerator with absolute error at most one eighth of the denominator suffices for nearest-integer recovery after scaling. Converting such a general estimate to eighths can use recovery first. This error allowance concerns the normalized scalar. A constant-error fraction of **all graphs** is a different statistic.

* **Parameter and exact costs.** Count the unary input and write $h$ in binary. The table needs only polynomial time in $`\log(n+2)`$ after reading $n$ for fixed $q$. The optional refinement is polynomial in unary size by the small-block bound after (12). Writing the weight takes $h+1$ bits. The unreduced denominator and the raw numerator have $`O(nh+n\log(n+2))`$ bits, since at most $`(n+1)^{3n}`$ ordered lists of padded neighbours are needed. For the two machines this order is attained at all large even sizes even by the numerator, by (14)–(15) and $`P_n(2^h)\ge n! M_d 2^{h(n/2-d)}`$ at that bounded loss. Thus the direct representation uses quadratic or $`\Theta(n^{3/2})`$ bits respectively. No lower bound on reduced fractions follows. Enumerating sorted neighbour lists with canonical padding and reciprocal, simplicity and degree checks visits each graph once among the surviving lists. Evaluate the fixed formula at each singleton by quantifier loops and accumulate shifted ones. This costs $`2^{O(n\log(n+2))}`$ bit time and polynomial space, including exact scaling, integer division and output.
* **Report costs.** A fixed table gives $`H_{w-1}\le C^w`$ for a constant $C$, and $`A_w\le192^{w^2}`$. Thus the report takes $`O(n+1)`$ bits originally and $`O(\sqrt n+1)`$ after replacement. A full sequential read and (18) take linear time in report length. One direct upper bound to **produce** a valid report is $`2^{O(\sqrt n)}`$ bit time. Test the image by integer division and square root, enumerate indexed machine paths at side $w$, and for the original use [the transfer formula (2)](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#counting-the-free-fields). Its $`6^w`$ states, $`w-1`$ matrix-vector steps and $`O(w^2)`$-bit counts fit the bound. Return $`8M_0`$. This avoids computing the positive-loss sum exactly.
* **Consequence.** Under the [reviewed clock reduction](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) and compiler premises, polynomial unary production of these reports for the fixed complete instance implies $`\mathrm E=\mathrm{NE}`$. The changed version additionally returns the indexed count, giving the [single-size recovery of unary path counts](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/canonical.md#one-paid-evaluation) under its path conventions. For the original version (18) gives the product. [Removing the old digit factor efficiently](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/normalization.md) remains a separate question.

**Control.** On the blank-preserving stationary toggle with an optional stop at state zero, $`H_{w-1}=1`$ exactly for odd $w$ and is otherwise zero. The changed report follows by arithmetic. The original report at odd sides recovers $`A_w`$, while deciding support needs only the square and parity tests. The penalty lower bounds concern absolute suppression of **all** positive losses in this sum. They imply no general decision-time lower bound and no necessity of this error target for other tests.

## Verification and scope

Run from the repository root with Lean 4.19.0 pinned by the checkout.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-penalty
for f in deficits charts examples
do
    python3 -B "$here/$f.py"
done
for f in Penalty Charts
do
    (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin) < "$here/$f.lean"
done
node graph/github_math.cjs "$here"/*.md
```

[Penalty.lean](Penalty.lean) and [Charts.lean](Charts.lean) check the local arithmetic, conjugation, report rounding and normal-coordinate implication using only `propext`, `Classical.choice` and `Quot.sound` among reported axioms. [deficits.py](deficits.py) also tests (17) on all 12,134 subcubic labelled graphs of orders two, four and six, below one cell, with only guard and isolate effects. [charts.py](charts.py) tests the cover and [examples.py](examples.py) tests the near-balanced families. The graph replays use reduced alphabets and pinned local readers. The compiler lift, pattern and entropy estimates, enumeration, and all-size constructions are hand arguments. The [source audit](prior.md) separates known ingredients from the combined claim. Independent review and priority remain open.

The first missing algorithmic step is a polynomial unary evaluation meeting (17)–(18) with the same graph shared by every marking. The penalty calculation alone does not supply it. The most useful independent tests are the preservation of the second steps under completion, the finite period and cover arguments with identified coordinates, and the losses and presentation factors of the uncut torus.
