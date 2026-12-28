# One deadline and a constant gap for the word census

Supervisor · [Decision](../../../../../OBLIGATIONS.md) · [Previous mixed estimate](census.md) · [Timing checks](OneDeadline.lean) · [Finite controls](one_deadline.py)

**Candidate reduction.** At the first strict improvement over the short-history prefix bound, it suffices to distinguish acceptance fractions of at most one third from those of at least two thirds at one specified deadline per word length. The time exponent has to be common to every machine description. The length after which answers are reliable may depend on the description. The reduction gives neither such an estimator nor a lower bound.

## Statements

Use the [one-sided CLOCK syntax](../tickets/l2-clock/proof.md#one-binary-language) and [DECIDE's word census](../tickets/l2-decide-census/uniform.md). All tape heads start at position zero. A joint read, write and move costs one tick. No head may move left from zero. For a valid finite table $e$ write $`A_e(r,a)`$ for the number of binary words of length $r$ on which at least one path accepts from time zero through tick $`2^a`$, inclusive. Count a word once. Set

```math
R=r+1,\qquad m=\lceil\log_2 R\rceil,\qquad N=2^m,\qquad
H_0(r)=16N,\qquad p_e(r)=2^{-r}A_e(r,m+4).
```

Consider the following three existence statements. Each uses **one** deterministic procedure in time $`2^{O(r+1)}`$ including table access, construction, subcalls and binary output. The exponent is independent of the table. This matters because even the crude bound $`(s+1)^{16N}`$ on indexed histories for $s$ rows is single exponential at fixed $s$ with an exponent that grows with the row count. Read unary numbers before the description with separators and permit a bounded scan with an arbitrary early answer on outsize fields. The guarantees hold for each fixed valid $e$. There is no advice or supplied error rate.

1. **All linear deadlines.** Given $r,a,e$, estimate $`A_e(r,a)`$ with additive error $`o(2^r)`$ uniformly on every fixed compact subinterval of $`0\lt 2^a/R\lt\infty`$. No interval is given as input.
2. **One deadline.** Given $r,e$, estimate $`2^r p_e(r)`$ with additive error $`o(2^r)`$.
3. **One bit.** Given $r,e$, eventually return zero whenever $`p_e(r)\le1/3`$ and one whenever $`p_e(r)\ge2/3`$. Either bit is allowed in the gap. The same table can have lengths in and out of the gap.

**Claim.** These are equivalent. The forward implications use $`16\le H_0(r)/R\lt32`$ and comparison of the estimate with half. The two reverse implications below are separate from the graph construction. All tables here are finite descriptions of predicates on the original input population or on a specified new population. No branch search is provided for the deterministic procedure.

## Exact comparison of deadlines

For a fixed positive integer $K$ and a source table, there is an effective new table on the **same words** with the following property. For each accepting time $t$, put $`u=\lceil t/K\rceil`$, including zero. Corresponding acceptance occurs at

```math
8R+8\min(u,R)+16\max(0,u-R)
=\max(8R+8u,16u).
\qquad (1)
```

Every accepting path of the new table arises from a legal source path in this sense. There is no requirement to preserve multiplicity.

**Setup.** Use one work tape for each original tape. Group $K$ consecutive symbols into one symbol, identifying an unmarked all-blank block with the physical blank. Tag each origin block. Keep the within-block head offsets in the finite control. The first physical tape holds the external word. Scan all $r$ letters and the first blank at four ticks each. Mark the start of that tape, buffer the partial block and emit each completed block to the first work tape. At the blank fill any final partial block with blanks. For empty input tag the blank origin. The other work tapes get tagged blank origins. On an extra tape mark the bottom and advance one cell per scanned item, ending at distance $R$.

From the first blank take four ticks per position on the return, including the marked origin. This is another $4R$ ticks. Bring the first work head back to its tagged origin in parallel, staying there on arrival. It advanced at most $R$ positions. One can keep it on the last written block at the blank, so at most $r$ return moves suffice. In the empty case the blank itself is marked. A source initial success enters the accepting halt on the final preparation tick.

**Group cost.** From a block and offset, $K$ original transitions can touch only the current block and its two neighbours on each tape. A finite relation on these triples, offsets and source state specifies every legal update by $K$ steps without an earlier halt, or a first accepting stop during these steps. A dead end short of a group with no acceptance supplies no continuation. Forbid moves beyond the left boundary using the origin tags. Missing left blocks have a separate absent value. This finite relation is effective for fixed $K,e$, with no efficiency assertion in those parameters.

An eight-tick group is sufficient with simultaneous single-cell moves.

| Tick | Joint action |
|---|---|
| 1–3 | Read the current blocks, visit their left neighbours, return to the current blocks and advance right. On an origin tape replace both left excursion moves by stays. |
| 4 | Read the right blocks, choose a legal update of the recorded triples, write their right parts and return to the original central blocks. |
| 5–6 | Write the centres and then the left blocks and return to centre. At a missing left block stay and preserve the new centre. |
| 7–8 | Move to each new head block and retain its new offset. End the group with a stay. |

Charge eight ticks while the extra head is above bottom and move it back one cell per such group. At bottom add eight stays to each group. Only the last billed transition of a successful group can accept. An update that stops internally still pays for the group. The finite control, alphabet and simultaneous transitions translate to explicit CLOCK rows by listing the permitted symbol tuples. Thus (1) holds. Since $`R\le N`$, this bill is at most $16N$ exactly when $`u\le N`$, equivalently $`t\le NK`$. Charging sixteen ticks throughout after setup would reject a success at $NK$. Even one extra halt tick would lose it.

**From 2 to 1.** Write $z=a-m$. For $`z\ge0`$ apply (1) with $`K=2^z`$. Then $`NK=2^a`$. For $`z\lt0`$ stretch each transition directly to $`16\cdot2^{-z}`$ ticks, checking the actual row on its transition and adding no final tick. Initial acceptance remains immediate. In either case the target query at $`H_0(r)`$ has precisely the requested word count. Every fixed compact range of ratios gives finitely many integers $z$, hence finitely many fixed target tables for each fixed $e$. This proves the uniform limit on that range.

Bound scans of the description and of $a$ and the duration of the compilation by $r+1$ steps each, returning zero on overflow. Arithmetic on the input lengths can be performed outside the compilation in polynomial time. For fixed $e,z$ the compiler uses just these two constants, independent of $r$. Eventually every relevant compilation fits, even when its cost grows very fast with the constants. The call uses the original $r$, so the common time exponent is preserved.

## Recovering accuracy from the gap bit

**From 3 to 2.** Fix a grid denominator $`q\ge2`$ and a threshold index $`1\le i\lt q`$. Use $`M=2q^2`$ samples and seed length $`L=2r+M-1`$. On all $L$-bit words split the seed into independent uniform strings $x,y$ of lengths $r$ and $r+M-1$. Form the $r$-bit words

```math
w_j=x\mathbin{\oplus}(y_j,\ldots,y_{j+r-1}),\qquad 0\le j\lt M.
\qquad (2)
```

They are pairwise independent and uniform. For $`i'\lt j`$ the difference of the two windows consists of the $r$ bits $`y_{i'+a}\mathbin{\oplus}y_{j+a}`$, $`0\le a\lt r`$. Specify the earlier bits freely up to position $j-1$. Then each prescribed difference determines a fresh later bit in order. Unused suffix bits are free. The difference is uniform, and conditional on $y$ the first sample is uniform via $x$. The empty word gives the singleton sample space.

A fixed table for $e,q,i$ accepts the seed when at least $`iM/q`$ of the sampled words have an accepting path by $`H_0(r)`$. This is an existential predicate. Choose that many distinct **indices** and require a legal successful path at each, allowing equal words at different indices. No assertion that a path is absent is needed.

The seed test takes at most $`B(L+1)`$ ticks on every branch for an effective constant $B$ depending on the three fixed parameters.

* Reject lengths outside the indicated form. On the others, a unary tally for $r$ follows by subtracting a constant and halving. A fixed number of scans suffices to copy the windows and form (2), with $M$ fixed in the table.
* To prepare $`H_0(r)`$ marks, successively double a unary candidate starting at one until it covers $R$. Compare from the origins, scanning at most the candidate length plus one and resetting both heads each time. The sum of these lengths is linear in $R$. Copy the final tally sixteen times.
* The original table is fixed. Each chosen run uses separate work tapes and an explicit tally bound. Test the initial state and the state reached on the final transition. These copies and their initialization have a linear upper bound obtained from the fixed scan and step routines. The tests can be serialized since $M$ is constant.

Apply (1) to the seed test with group size at least $B$, now with $L$ as the external length. The normalized deadline $`H_0(L)`$ therefore includes every legal success. There are no additional accepted seeds. The resulting query is a single fixed table per $e,q,i$ regardless of $r$.

For a uniform seed the fraction of successes in the sample has mean $`p=p_e(r)`$ and variance at most $`1/(4M)`$. Chebyshev bounds the chance of deviating by at least $1/q$ by $`q^2/(4M)=1/8`$. The fractions below refer to whole finite populations. The deterministic procedure draws no random samples.

* When $`p\le(i-1)/q`$, at most $1/8$ of seeds pass, and the bit must eventually be zero.
* When $`p\ge(i+1)/q`$, at least $7/8$ pass, and the bit must eventually be one.

Let $d$ be the greatest index returning one, or zero if none does. Even if the replies within the gap are inconsistent, eventually the interval

```math
I_q=\left[\frac{\max(0,d-1)}{q},\frac{\min(q,d+2)}{q}\right]
\qquad (3)
```

contains $p$. Use the positive reply at $d$ for the lower endpoint and the zero at $d+1$ for the upper endpoint whenever those indices exist. At the extremes the omitted bound is automatic. The width is at most $3/q$.

**No modulus is needed.** In increasing order try all $`q\ge2`$ with $`2q^2\le r+1`$, so $`L\le3r`$. Start with $[0,1]$. Intersect with each new interval, stopping before an empty intersection. Stop also on a compilation exceeding $r+1$ steps. The raw input scan has the same cap as before. Return the floor of $`2^r`$ times the left endpoint of the final nonempty interval.

For any fixed $Q$, eventually every compilation through $Q$ succeeds and all these intervals contain the truth simultaneously. Later replies can be arbitrary. The returned point before rounding stays in $`I_Q`$, so the fractional error is at most $`3/Q+2^{-r}`$. Send $Q$ to infinity in the proof alone. There are polynomially many calls, each on length at most $3r$ with a common exponential time constant. Exact rational endpoint comparisons and the final output fit the same resource. A direct seed made of $M$ independent words would have length $Mr$. Its exponential time guarantee would lose the common exponent for growing grids.

## Relation to the decision test and verification

Under the exact graph image, [mixed totals](census.md) and [DECIDE's two conversions](../tickets/l2-decide-census/uniform.md) would identify statement 3 with a batch mean error $`o(2^{h/(4d)}/\sqrt h)`$ at every large horizon $`X=2^h`$, where $d$ here denotes the timer exponent. The mixed time bounds agree after ignoring infeasible bins by a bounded scan. This composition remains conditional on those hand arguments. The [independently reviewed power saving](../tickets/l2-check-prefix/review.md) is stronger. Vanishing relative error here need not detect a single changed word. No polynomial unary decider follows from this comparison alone.

Block compression is classical. Compare [Krötzsch, Theorem 5.12, slides 21–22](https://iccl.inf.tu-dresden.de/w/images/e/ef/CT2018-Lecture-05-print.pdf#page=6) for the deterministic language version. Equation (1) uses a paid start as in [DECIDE's delay argument](../tickets/l2-decide-census/isolate.md) to handle inclusive deadlines exactly. Pairwise independent sampling has a long history, including [Chor and Goldreich](https://www.sciencedirect.com/science/article/pii/0885064X89900150). The sliding-window calculation and the unknown onset argument above specify the resources used here. Priority and independent review are open.

[Lean](OneDeadline.lean) checks the two billing comparisons and an interval width inequality in grid units with Lean 4.19.0, trust zero and warnings treated as errors. The [arithmetic replay](one_deadline.py) checked 104,956 timings with 5,892 exact last and 5,892 first late cases, 175 window pairs over 43,524 difference seeds, and 16,894 grid cases. Of these, 520 obeyed the promises and 3,332 later conflicting refinements were discarded across those cases. The table realizations, tail quantifiers and time bounds are hand proofs.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports
python3 -B "$d/one_deadline.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin) < "$d/OneDeadline.lean"
```
