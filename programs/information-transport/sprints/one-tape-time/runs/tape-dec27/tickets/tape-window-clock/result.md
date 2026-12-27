# What the time labels buy in positive assembly

**WINDOW · windows obligation · candidate.** For the untimed experiment the universal time and tape extent both have dependence $J$, up to polynomial factors in $s$ at $`\log_2 M=\lfloor\sqrt N\rfloor`$. With bins on **donor steps alone**, time has dependence $`\min\{J,\sqrt{ML}\}`$. These bounds hold for the control rule alone, the cell rule alone and their conjunction.

Here $Y$ is a nonempty catalogue of words of length $N$, $`M=|Y|`$, $`s=1+\log_2 N+\log_2 M`$, and $`J=\min\{r^2,M\}`$ for $`1\le r\le M`$. Larger caps truncate to $M$. One fixed deterministic table has $O(s)$ contiguous preparation bits depending on the catalogue and parameters. Only finding that string is free. Charge every step of a binary semi-infinite work tape with one unit-speed head, a pausable one-way input with persistent end marker and a single final answer.

Require one legal accepting replay from the common start. Each step must be supplied by an actual occurrence matching both public ports, observed bits and action. Occurrences may be reused. Links outside consecutive steps or consecutive cell visits on one path require the stipulated port or cell witness, respectively. Interleave up to $r$ distinct supplied references arbitrarily per batch, with independent choices of witnesses. Ordinary donors are unlimited. [Full definitions and lower proof](records.md) specify the two roles. Positive closure requires recovery of an entire supplied history and persists through every finite iteration.

## Bounds and transition

Let $T$ be maximum time and $H$ the number of work cells through the farthest reached, counting from zero. The step width $L$ is a positive integer fixed before preparation. It labels step $t$ by $`\lfloor t/L\rfloor`$. In this experiment the reference cut is still chosen by port or cursor without a time restriction.

| Clock on steps | Necessary $`T+1`$ | Sufficient $T$ |
|---|---|---|
| None | $`\Omega(J/(N+1))`$ | $`O(Ns^4J)`$ |
| Width $L$ | $`\Omega(\min\{J/(N+1),\sqrt{ML/(N+1)}\})`$ | $`O(Ns^4\min\{J,\sqrt{ML}\})`$ |

The constructions work on every catalogue. At the stated sparse scale the necessary bounds apply for each fixed table and $O(s)$ preparation budget outside at most a $`2^{-N+O(\sqrt N)}`$ fraction of catalogues. Then $`N=\Theta(s^2)`$, giving the polynomial match. Without labels, $`H=\Omega(J/(N+1))`$ and the upper uses $`H=O(s^3J)`$. With step bins, either $`H=\Omega(J/(N+1))`$ or $`H(1+T/L)=\Omega(M/(N+1))`$. In the branch using the clock, $`H=O(s+\sqrt{ML})`$.

The transition is at $`ML=J^2`$ to this precision. In particular, if $`r\le M^{1/4}`$, even matching **exact donor step times** leaves the full untimed dependence on $J$. A count of binned records alone would miss this.

## Two covers and two implementations

The supervisor predicted the loss of the time factor from the support count and proposed separate physical slots. The extra step for finite resolution is to use **different covers**. After replacing a word under a common preparation, its binned steps may all be supplied by retained words, while its reference cuts are justified by the plain step records of just $r$ others. For each such plain occurrence the cut right after it has the correct port, transferred bit and cursor. By [the counting argument](records.md), either at least half the columns have a private binned step, or the remaining columns force the disjunct matrix price on plain records. The two alternatives charge $M$ and $J$ respectively.

[The machine proof](slots.md) reads one bit per batch. The old residue identifies the previous live prefix at its length. Bind it to the new bit as a pair and hold the pair unchanged during all tests at this cursor.

* Without time labels, put every trial and value in a distinct spatial interval in order. Pay all steps moving the interval and counters there and all the way home. In a separating row, no reference matches an active scan at that location. Consecutive steps must follow one real scan. For the cell proof, a unique opening write at a particular physical bit anchors an entire sequence of visits carrying the successive pair digits. The reference bit is zero throughout the cursor plateau, including on the final marker. The list cannot slide between scans.
* With step bins, a whole-catalogue trial can instead select a displacement and one active slot in time. Wait at least $L$ actual steps between possible activations. Any supporting occurrence for the active step then agrees in both slot and displacement, even without either link restriction. The useful range has $`L\le M`$. Arbitrarily large widths require no stored counter when using the serial construction.

Either argument supplies a witness to the entire pair. Prefix induction and determinism give exact history closure.

## Separating the clocks

[The 41-step example](examples.md) admits `000` from the three one-hot words using one reference and exact step times when reference cuts are untimed. Giving **only** the reference cuts exact times excludes every outsider under either link rule, even with no donor times. A 51-step example admits `000` at step width 19 but has closure at 20 with the same start. Integer grids need not be nested. The estimates above use spacing that works at every offset.

[The independent-clock comparison](cuts.md) lets $K$ be the finest width on a required control or cell witness, using infinity for an absent clock. It proves a lower bound up to polynomial factors in $s$ with dependence

```math
\min\{J,\sqrt{JK},\sqrt{ML}\}.
```

The earlier [timed traversal](../tape-window-nested/route.md) at `512365693fc151b81bc54b54c7fb029b0f5923b8` lifts to finite cut widths with a factor $`O(\sqrt K)`$ on movement. Choosing the cheapest construction gives the displayed dependence up to polynomials in $s$ and an additional $`r^\epsilon`$ for each fixed $`\epsilon\gt0`$. Even a donor starting in a different trial must complete a scan or visit chain for its own unchanged pair. If both steps and relevant cuts have width $L$, the comparison scale is $`\min\{J,\sqrt{JL}\}`$. Removing the subpower overhead for this stronger convention at all intermediate caps remains open under the original preparation budget.
## Visible negative gap

The construction accepts every word of the required length. The residue separates live prefixes, and supplies no test that a continuation remains live. For an outsider $z$ chosen **before** preparation, protect $`Y\cup\{z\}`$ and reject equality with the stored final residue of $z$ in a fixed last sweep. The cursor argument still holds. One shared preparation correct for all outsiders would determine $Y$ by its acceptance set. For universal exact decisions even unlimited running time would then require $`a+1\ge\log_2\binom{2^N}{M}\ge M(N-h)`$ bits in the counting bound for preparations of length at most $a$. See [the outside test](../tape-window-local/outside.md) at `5b7b19e46e9be16c1ae653e65e457b0e142a6154`.

[The December comparison](../tape-window/comparison.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e` uses $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$ for fixed $`0\lt\mu\lt1`$ and $`h=O((S+1)\log(n+S+2))`$ for circuit descriptions. For polynomial caps in $s$, even the untimed positive experiment can be realized in $`N\,\mathrm{poly}(S)`$ time. [Guess and verify](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md#L55-L65) may guess a circuit per word and check it in $`O(NS^2\,\mathrm{poly}(n))`$ time. Here a deterministic prepared machine shares its prefix configurations but lacks soundness on outsiders and uniform initialization from blank. A [free transition table](../tape-window-prefix/prefix.md) at `fe4311c77ac8d2d051f729d66e88a174732f4759` could encode the missing live test. The universal counting bounds do not apply automatically to one named circuit catalogue. The broader windows obligation remains open.

## Sources and verification

I checked the timestamps on boundary crossings in [Thistlethwaite v1, §§3–4](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L97-L175) and on ports and marks in [Khanukov v1.0.2, §§2–4](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L58-L128). Their substitutions use these events to synchronize ownership. The independent choices of occurrences, bins and witness cuts are the experiment here. The [earlier support argument](../tape-window-switch/lower.md) and [walk](../tape-window-switch/saturation.md) at `b662246dc2d4147d957cd72e06741aca34567fe9` provide the replacement method and whole-catalogue test family. The disjunct row price is the classical bound reported in [Shangguan and Ge, p. 2](https://arxiv.org/pdf/1501.03566v2#page=2). The walk uses the external eigenvalue estimate in [Hoory, Linial and Wigderson, Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69).

I searched the local program and historical records, academic graph and public sources for untimed splicing, crossing records, disjunct matrices and timed selectors. Historical vectors were stale. With S2AG CS dated 10 November 2026, Crossref links from July 2026 and arXiv metadata through 25 December, the graph returned 15 citing S2AG items for the [journal disjunct paper](https://doi.org/10.1109/TIT.2016.2614726) and zero for its preprint lookup, which also exposed a conflicting title. It returned 487 for the [expander survey](https://doi.org/10.1090/S0273-0979-06-01126-8). These lookups lacked outgoing reference coverage and the two December deposit DOIs did not resolve locally. Priority for the clock comparisons remains open.

[Verification details](checks.md) distinguish the five Lean lemmas, binary occurrence checks and local motion tests from the hand proofs. This is a candidate without independent review.

**Next decision.** For any proposed use on the circuit catalogue, identify a reason in the composition rule that forces soundness on an unseen continuation or forbids arbitrary witness cuts. Separately, test whether a timed separating traversal with $O(s)$ preparation can remove the subpower loss. The conversion in [the cut comparison](cuts.md) would carry such an improvement to the remaining clock widths.
