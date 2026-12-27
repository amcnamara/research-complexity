# Both directions of inspection and the logarithmic endpoint

CLOCK · handback for [clock](../../../../../../OBLIGATIONS.md) · candidate

**Finding.** [The forward proof](slow.md) gives a positive answer at $`s(t)=L(t)B(L(t))`$ and each fixed further iterate, where $`L(t)=\lceil\log_2(t+2)\rceil`$ and $`B(j)=\lceil\log_2(j+1)\rceil`$. The reverse direction can also use multiplier one. The all-word spectrum construction also works at every rational multiple of $L$ strictly above one. At one it fails for a particular sparse source, although the bounded inspection problems there have polynomial procedures per description.

## Questions and reductions

Write $`s(u)=W(L(u))`$. Initially $`W(j)=j f(j)`$ for the factors in [the construction](slow.md). Treat $W$ as fixed throughout a comparison. The words are arbitrary bit strings and the automata use simultaneous stays or rightward unit moves with two endmarkers. Charge all configurations. A repeated configuration on one word counts as rejection.

| Description | Counted set |
|---|---|
| Blank nondeterministic multitape machine $M$, integer $`c\ge1`$ | Times $t$ of runs accepting with at most $`c s(t)`$ cells visited per tape |
| Deterministic one-way two-head automaton $A$, integer $`c\ge1`$ | Lengths $m$ admitting an accepted word whose peak distance is at most $`c s(m)`$ |
| Automaton with the unit promise | Raw accepted lengths, given that **every** word of length $m$ has peak distance at most $s(m)$ |

Include the unit versions of the first two rows as well. Exact inspection asks if the given unary bound belongs to the set. Inclusive inspection asks if some member is at most the bound. Require one deterministic algorithm, polynomial per description. A promise algorithm need only work on promised descriptions.

All these existence assertions are equivalent for **inclusive** inspection and separately for **exact** inspection. The forward compiler takes the first row to the third, hence also to the second at unit multiplier. A unit checked algorithm works under the promise by restriction. Below the second row maps back to the first with unit multiplier. Thus a promise algorithm can also handle checked descriptions by composing the two compilers. Every map takes the entire old set $S$ onto the entire new set $`g(S)`$ for one strictly increasing $g$. So the query for $n$ becomes the query for $g(n)$, preserving either equality or the inclusive cutoff. Complement once for absence in either case. In the [enabled path test](../../../../../../TWO-HEADS.md) the corresponding vertex bound is $`2(1+g(n))`$, since both flag values and all comparison words are realizable. There is no correction by searching for the least witness.

Both compilers fix their target descriptions before receiving the bound. Unary query writing and arithmetic are polynomial for that fixed description. A polynomial for the inspector on the compiled description therefore suffices, even if its degree cannot be obtained effectively. No equivalence between inclusive and exact answers on a slice is inferred. For example, the sets $`\{1\}`$ and $`\{1,2\}`$ agree at every inclusive bound.

## From a checked word to an exact blank time

**Word consistency.** Use the interval argument of [SYNTAX](../logic-syntax/windows.md) at `d82e3f1942a550a52b7d4d6df2f439d3c0711b50`. Given binary $`N=m+1`$ on a tape, compute $`j=L(m)`$ and the original allowance $`c W(j)`$. Simulate the automaton, retaining its state, both named positions and the closed interval between them. Use the prescribed endmarkers and nondeterministically supply each fresh internal bit once. Preserve every overlap, including at an exchange of the leader. Both interval endpoints are nondecreasing, so every discarded symbol stays discarded. Along a finite branch the choices extend to one word by arbitrary completion of unseen positions. Conversely each valid word supplies such a branch.

Check the **original** allowance on entry to every configuration, even a halt. Clip moves at the right marker. Stop the simulation after $`|Q|(m+2)^2`$ transitions for state set $Q$, since a fixed word cannot first accept after repeating a configuration. With the leading head running across six zero bits to the right marker and the rear head at the left marker, the peak seven exceeds $`s(6)=6`$ at the requested profile. Using $`s(7)=12`$ or the much later blank acceptance time would change this result.

Use at most $`c W(j)+1`$ interval symbols, shifting within prefixes at the tape origins. A fixed number of counters for positions, steps and arithmetic uses $`O_{A,c,W}(j)`$ cells per tape, including initialization. Bit lengths and their fixed iterates can be computed by elementary scans. Bounded copies and integer operations cost a fixed polynomial in the prefix length per step. Since $`j\le W(j)\le j^2`$, we can compute integers $`K,q\ge1`$ bounding every branch by $`K W(j)`$ visited cells per tape and $`K(m+2)^q`$ transitions including setup. The witnesses for these bounds come from the explicit simulation, so neither depends on any inspector.

**Exact return clock.** Use [the binary sweeps](../logic-clock-square/transfer.md#exact-return-from-checked-lengths) at `3352be8b3eb7c38c18ca76192e0b9983cd5e2000`, with

```math
d=\max\{3,K,q+\lceil\log_2(K+1)\rceil\},\qquad
T(m)=2j+3+(2j+2)(2^{dj}+m+1).
```

On two blank tapes simultaneously, write a left marker, guess the same positive numeral $N$ low bit first with last bit one, and write a right marker. Move right on the left marker and each digit, move left on the right marker and over each digit, then stay once at the left marker. Setup takes $`2j+3`$ transitions. Tag the first digit. A branch that guesses forever never accepts.

One tape supplies the simulation. Each digit cell on the timer tape has a separate initially zero field of $d$ bits. Sweep right from the left marker, increment the fields as base-$`2^d`$ digits in a full scan, turn at the right marker and return across all digits. The first-digit tag identifies the last move. Each sweep takes $`2j+2`$ transitions, including when carry clears early. First overflow is on sweep $`2^{dj}`$. In parallel run one simulation step per tick on disjoint tapes, remembering a success and idling after halt. There is slack because $`2^{dj}\gt K(m+2)^q`$. After the overflow return, sweep the original binary numeral down by one per traversal, remembering whether any result bit is nonzero. Enter the terminal state on the last left move of the $N$-th subtraction. Accept only then, with the saved success. There is no earlier accepting state.

The duration is strictly increasing including within one bit length. It is polynomial per description since $`2^j\le2(m+1)`$. The stronger space accounting is

```math
L(T(m))\ge dj,\qquad
s(T(m))\ge dj f(j)\ge\max\{K W(j),j+2\}.
```

Here $f$ is positive and nondecreasing and $`j+2\le3j`$ includes the two marker cells. We may use a large fixed alphabet on each timer cell. The product control does not move a halted simulation head. Thus every accepting branch qualifies at its **actual** time with multiplier one. All and only the checked word lengths contribute times $T(m)$. The same argument also sharpens the returned multiplier for the earlier square profile by taking $f(j)=j$.

## How slowly can the second factor grow?

The explicit halving scans already cover $`f=B^{\circ a}`$ for any fixed $`a\ge1`$. More generally, the same schedule works under the following sufficient conditions.

* $f$ is integer-valued, $f(1)=1$, $f(2)=2$, and successive differences are zero or one.
* A specified deterministic procedure computes $f(j)$ from unary $j$ within a fixed multiple of $j$ cells per tape and $`2^{O(j)}`$ time. Supply effective bounds for compiling the procedure.

The first condition ensures $`2\le f(j+1)\le j+1`$. Replace the explicit planning passes by equal-width rows of a deterministic computation on the $j$ selected $U$ locations. With fixed packing, each such location holds enough consecutive work cells per tape for the linear bounds at $j$ and $`j+1`$, including scratch space. Initialize one unary mark per $U$, one origin per track and a deterministic start state. Simulate by the same neighboring-cell checks as in a history, buffering the pending last work cell between successive $U$ blocks. Intervening payloads must be empty and all row types and end flags stay aligned. The delay costs fixed storage independently of the number of intervening blocks.

Compute $`y=f(j+1)`$ and $`e=y-f(j)`$. A deterministic final sweep writes the first $`y-1`$ tally marks on the $U$ locations, using an additional track, and its halting state reports $e$. Repeated scans to place the marks cost polynomial time in $j$. Require the halting computation and prescribe growth immediately after it. Wrong output marks, extra steps and early halts fail the same local checks. Its exact row count $`R_j`$, including initialization and final output, is fixed by $j$ and can be obtained by replay in $`2^{O(j)}`$ time. Throughout, the previous timer already covers the old width. Choose the block width **after** fixing this planner. The formula for $G$ still holds with this new $`R_j`$. For $`j\le L(t)`$ the cost and row counts are polynomial in $`t+1`$. Computing the checked cap in the return direction fits the same time and space budgets.

For a single unbounded example slower than every fixed iterate of $B$, put $f(1)=1$, $f(2)=2$ and $`f(j)=1+f(B(j))`$ for $`j\ge3`$. The arguments decrease above two. The difference at two is one, and induction on successive pairs of arguments gives the difference condition. The function counts iterations to reach two, plus two, on inputs at least two. It is unbounded because any fixed iterate of $B$ is unbounded. Repeated conversion to bit length and tallying uses linear space and polynomial time on unary input. For any fixed $a$, once $`x=B^{\circ a}(j)`$ exceeds two, $`f(j)=a+f(x)\le a+1+B(x)`$. This proves $`f(j)=o(B^{\circ a}(j))`$. No uniformity over unspecified growth functions is assumed.

## Arbitrarily close constant multiples

For a rational $`\alpha\gt1`$ one can also take $`W(j)=\lfloor\alpha j\rfloor`$. This gives exactly the integer distance test at $`\alpha L(m)`$. Use the following change to the forward proof.

1. Write $`R=\lceil\alpha\rceil`$. The positive increments $`W(j+1)-W(j)`$ are periodic in $j$ with period the denominator of $`\alpha`$, and at most $R$. They can be hardwired in finitely many states. At each level copy the old blocks, dropping the end flag, and append exactly the increment in new blocks, the last an end-flagged $U$ and the others of type $V$. Start with $`W(1)`$ specified blocks ending in the only $U$. Thus $j$ time digits persist. Require the first time bit at the first $U$ even when some $V$ blocks precede it. No planning rows are needed.
2. Use every block as a timer digit. Take $`p\ge1`$ so that $`b=b_0+p\le\alpha p`$, with $`D=2^p`$. Use a synchronous $`D^R`$-bit header, $`D^R`$ fixed lap states and $`D^{W(j)+R}`$ timer rows at level $j$. For every attempted entry, including $j=1$ with $W(0)=0$, the paid prefix gives

```math
L(m)\ge p(W(j-1)+R)\ge pW(j),\qquad
\lfloor\alpha L(m)\rfloor\ge bW(j).
```

The second inequality uses integrality of $`bW(j)`$. The same prefix reasoning covers all cuts and rejections. Replace the header and timer counts in $G$ and omit the plan sum. This remains strictly increasing and polynomial per description since $`W(j)\le Rj`$. In reverse use $`d\ge KR`$ in addition to the previous requirements. Then $`W(L(T(m)))\ge dj\ge K W(j)`$ and the marker cells fit as before. Here the multiplier is **outside** $W$, so a source tape has $`c\lfloor\alpha j\rfloor`$ cells.

For an alternative rounding that converges pointwise to the unit cap, take $`W_r(j)=j+\lfloor(j-1)/r\rfloor`$ for each fixed integer $`r\ge1`$ and $`W_r(0)=0`$. Append a $V$ exactly when $r$ divides the positive old level, followed every time by a new $U$. Here use $`p\ge rb_0`$, three high timer digits and the $`D^3`$ header as in the main proof. [Width.lean](Width.lean), `slot_budget`, `earned` and `lag_linear`, verifies

```math
bj\le p(W_r(j-1)+3)\le L(m),\qquad bW_r(j)\le W_r(L(m)).
```

The time bound is still polynomial per fixed $r$. In reverse $`j\le W_r(j)\le2j`$ allows $`d\ge2K`$. The block width or state space can increase as the coefficient decreases. This is a family of different machines.

**What breaks at one.** Apply [SYNTAX, first visits](../logic-syntax/gap.md) at `a3ef78dd12b500630796057d67db81d1af000d20` with its [independent confirmation](../logic-check-gap/review.md) at `bbeb707ca686dd597bea6bf2c2c7142055cbbc5b`. Under the all-word unit logarithmic cap, indeed with bounded additive allowance, any such automaton has a constant maximum distance. Its language is regular. An ordinary finite automaton can retain the bounded interval, orientation and state, consuming a new bit only when extending the leader's position. Between new reads it can resolve finitely many internal moves or a loop, handling the right marker separately. If the heads halt early, ignore the suffix. Replacing both letters by one unary letter gives a regular set of lengths. Its membership is eventually periodic by iteration of the deterministic unary transition.

Consider one blank machine guessing $`h\ge1`$ zero digits between two markers, tagging the first digit. Use the return clock's setup and its first stage alone with one bit per digit, accepting on the last return move after overflow. Its possible times are exactly

```math
t_h=2h+3+(2h+2)2^h.
```

Only $`h+2`$ cells are visited, and $`t_h\ge 2^{h+2}`$ ensures eligibility even at $c=1$ and $s=L$. The gaps between successive times grow without bound. Any strictly increasing integer map preserves at least those gaps. More explicitly, beyond any proposed threshold choose $h$ also larger than the proposed positive period. The image of $`t_h`$ belongs to the set but adding that period falls strictly between this image and the next one. This contradicts eventual periodicity. The example rules out the all-word spectrum assertion even without effectiveness or a polynomial upper bound on the map.

This obstruction uses rejected words. The [subsequent fixed-machine rate claim](../logic-syntax-rate/rate.md) at `b179de537c4073bfe6e6aa9bafc5f2aa13f987d5` would extend the same argument to $`L+o(L)`$ upon verification. Only the earlier confirmed unit statement is needed here. The endpoint does not separate the bounded decision questions. For $`W(j)=O(j)`$ the named intervals have only polynomially many contents per fixed description. The same holds for bounded configurations of the blank machine. For each candidate time $t$, impose its own fixed width for the entire path of exactly $t$ transitions, using a time layer for each step. This is polynomial per description. Taking the union through a unary bound preserves the cost.

## Other transfer limits

The [SYNTAX delay construction](../logic-syntax/comparison.md#delaying-a-growth-step-for-any-larger-coefficient) at `67d8475a9213b4ebd6daa32dff8320f42f3defee` already implements an all-input cap at every fixed larger rational coefficient for global emptiness. Delaying rows of width linear in **source time** is exponential there. Here the timed levels are indexed by bit length, leaving only the restricted space for actual histories. This is why the same type of delay can now preserve a polynomial unary bound.

For the requested factor there is also a conditional unrestricted upper bound. Adapt [ORACLE, clock for the upper bound](../logic-oracle-space/sharpness.md#the-clock-for-the-upper-bound) at `2c96d3a6b69a3be3cf40ce19b642078fae0b7091` to ordinary blank machines. For a large fixed offset $H$, use the least $`k_i\ge1`$ with $`k_i B(k_i)\ge i+H`$ after $i$ source steps. Delay for $`2^{k_i}`$ or more ticks initially and once per rise, using the binary overflow sweep, with polynomial preparation per step. Simulated heads stay still during the timer. Announce acceptance only after the timer, with a fixed announcement transition even for $i=0$. If the duration is $F(i)$, then

```math
F(i)\ge 2^{k_i},\qquad s(F(i))\ge k_i B(k_i)\ge i+H.
```

This covers the $`i+1`$ possible source cells including the origin. It also covers the timer's $`k_i+O(1)`$ cells and arithmetic using logarithmic space on separate tapes, by taking $H$ sufficiently large. Indeed $`k_i=O((i+H)/\log_2(i+H))`$, as one sees by trying $`\lceil 3(i+H)/\log_2(i+H)\rceil`$ for sufficiently large $H$. The schedule is independent of the simulated choices. It is strictly increasing and reproducible by counting all transitions on dummy steps. The sum of delays with full sweeps is at most a polynomial factor times $`2^{k_n}`$. Thus the bound $`G(F(n))`$ including unary writing gives a conditional unrestricted inspector in time $`2^{O_M((n+1)/\log_2(n+2))}`$ from a polynomial-per-description inspector at the requested cap. This cost can exceed every polynomial. The special-oracle lower bound in that source is inapplicable to ordinary two heads. No unrestricted polynomial transfer or class separation is established.

## Evidence and status

[Return.lean](Return.lean) checks strict increase, the return reserve, both tape allowances for $`W(j)=jf(j)`$, and exact and inclusive answers given image equality. [Endpoint.lean](Endpoint.lean) checks eligibility, growing gaps and the obstruction to every eventual period after any strictly increasing reindexing. Run `~/.elan/bin/lean -t0 -DwarningAsError=true` from `lean/` on each repository path prefixed with `../`. Lean 4.19.0 printed only `propext` and `Quot.sound` for the endpoint lemmas, `strict` and `fits`. The dependencies of `answers` and some lemmas in [Width.lean](Width.lean) also include `Classical.choice`. These are arithmetic and stream lemmas. The compilers, return simulation, regularity deduction and asymptotic implications are hand arguments.

Run `python3 -B return_tests.py` here. [The tests](return_tests.py) reuse [the finite-word controls](../../../../../../heads.py) at `799d9e9d8cf77f11fb5fb9f94508e085781276d3` and [the timer](../logic-clock-square/sweeps.py) at `3352be8b3eb7c38c18ca76192e0b9983cd5e2000`. Across eight profiles, 20,440 word checks agreed with 360 interval comparisons. They include conflicting rereads, crossings, a stall and acceptance on an over-budget terminal move. There were 70 timer branches with supplied signals over 759,610 transitions, 8,160 arithmetic space checks and 8,192 comparisons on abstract length sets through seven. Large composed lengths were evaluated as integers. [The forward controls](controls.py) also checked 12,288 cases for the rounded linear profile and 128 sparse times.

[Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051v1#page=5) describe checking adjacent configurations. [Ibarra and Tran, section 7.1, Theorems 14 and 16](https://doi.org/10.1016/j.tcs.2012.04.006) address finite synchronization and checking a supplied constant in the one-way model. [Dawar and Kopczyński, p. 5](https://lmcs.episciences.org/4050/pdf#page=5) use simultaneous time and space on binary representations in spectrum questions. These precedents motivate the model and resource accounting. The comparison here concerns the full set of eligible times, a fixed binary verifier on every input, physical row growth and the cost of unary reindexing.

I checked the published program records, the academic index, title and citation searches, and public papers under multihead synchronization, head separation, valid computations and simultaneous time-space spectra. The local index includes S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv 316 with updates through 25 December and July 2026 Crossref–arXiv links. Some reference lists were empty. Priority remains open. The separate unit-gap review covers its own stated theorem only. A fresh review should try a forged change flag with a correct high time bit and verify that neither an old terminal marker nor a new malformed one can authorize an extra insertion.
