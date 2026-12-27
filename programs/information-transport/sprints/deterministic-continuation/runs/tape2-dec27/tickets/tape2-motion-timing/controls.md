# Why the edit cannot be required in the middle

**MOTION · counterexamples for [update](../../../../../../OBLIGATIONS.md).** The answer to the two-sided timing question is **no**. In fact neither one-sided conclusion can prescribe its direction in advance for all machines. The future-only assertion fails even with a plain sequential copy. Both controls allow arbitrarily expensive exact decision on the full domain. They operate on both verdicts and are independent of how the NO is selected.

## What is being ruled out

Use the [exact model and source](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/edits.md#exact-statement). Write $`N=2^n`$, $B=N/2$, $`F=0^B`$, $`S=\lfloor N^\mu\rfloor`$ with rational $`0\lt\mu\lt1/8`$, $`Z=S\lceil\log_2 S\rceil`$, $`Q=2^{\lfloor(\log_2 Z)/2\rfloor-8}`$, $`t=\lfloor Q/\sqrt n\rfloor`$ and $`H=Q\lfloor Q/t\rfloor`$. In particular $`H=\Theta_\mu(n\sqrt S)=o(B)`$. The exact decision is MCSP in increasing binary address order, binary AND and OR and unary NOT at unit price, free inputs, fan-out and output, either convention for constants.

Use a deterministic finite control and alphabet, one two-way work tape initially blank and a pausable forward input with permanent marker. One transition writes only at the work head and can move each head one step at most. No length, advice, position signal, clock, feedback or reset is supplied. Pay all preparation through advancing off $F$, before inspecting the suffix. Let $P$ be subsequent work moves through arrival at the marker. Compare the tape at that arrival against the actual tape just after $F$. Write $D$ for the set of sites where these symbols differ.

For a transition $v$ beginning in the marker phase and changing a work symbol at $x$, let $`c^-_e(v)`$ count marker-phase crossings of edge $e$ strictly **before** that transition. Let $`c^+_e(v)`$ count crossings strictly **after** it through halt. Neither count includes $v$, even on a moving edit. Edge $e$ joins $`e-1`$ to $e$. The two tests concern
```math
p(v)=\min(c^-_x(v),c^-_{x+1}(v)),\qquad
f(v)=\min(c^+_x(v),c^+_{x+1}(v)).
```
A stationary change or a restoration is a real edit. Rewriting a symbol with itself is free of edits but costs a step.

## A direction with no future traffic

Copy the whole word from left to right into $`[0,N)`$, one work move per input advance. Use two distinct nonblank data letters, mark the first cell and land on the blank at $N$ at marker arrival. Here the two reading costs are exactly $B$ and $B$, and $`D=[B,N)`$.

At the marker, transfer all symbols to the negative half-line **starting at the right end**. The following description uses coordinates only to verify a uniform procedure.

1. Step left. At the rightmost remaining letter $x$, retain its bit and whether it carries the first tag in control. Replace it by a retired symbol and step left. This is its unique later edit.
2. Continue left past all remaining letters and all previously deposited bits. At the first blank on the left, deposit the bit. Tag the very first deposit as the right end of the new copy. The deposit for $x$ is at $`x-N`$.
3. Unless the first tag was just removed, scan right to the **first retired symbol**, at $x$. Reverse there without changing it. The next letter to transfer is immediately to its left.

After the final deposit, the whole original word is in increasing order on $`[-N,0)`$. Do all further work strictly on the negative half-line with its marked right end. An ordinary fixed exact decision on a stored word suffices. It can measure the length there and handle malformed words. The empty input can be decided separately. This is one answer on all inputs and needs no complexity bound on that last phase.

The invariant at retirement is that all positions strictly to the right of $x$ in the old copy are retired and all those strictly to the left are still live. The next returning scan ends at $x$. Every still later transfer ends its returning scan further left. Consequently
```math
c^+_{x+1}(v)=0
```
at **every** retirement. Negative sites are at distance at least $`B+1`$ from $D$. Thus no post-marker edit within distance $B$ of any marker difference has even one subsequent crossing on both its sides. This holds for **every** word of the given length, on both decisions. In particular a single constant-size block of the requested kind is impossible.

There is ample earlier traffic. Every transfer of a letter $`y\gt x`$ passes both incident edges of $x$ on its way left before the edit of $x$. Hence $`p(v)\ge N-1-x`$ and it is of order $B$ or more at a linear number of sites of $D$. The transfers cost $`\Theta(N^2)`$ moves before final decision. This example respects a large total movement bound and many heavily crossed edits while defeating the requested timing.

## A direction with little past traffic

The reverse requirement also fails. Use any fixed computable power of two $`k=k(B)`$ dividing $B$, with $`k\to\infty`$ and $`k=o(H)`$. For example take the largest power of two at most $n$, capped by $B$. For every nonzero suffix following $F$ the machine below has
```math
P=4B,\qquad |D|=B,\qquad
\mathop{\mathrm{dist}}(x,D)\lt k\ \Longrightarrow\ p(v)\le 2k+O(1)
```
for **every** later edit $v$ at $x$. Thus arbitrarily large fixed block lengths and arbitrarily small fixed positive crossing coefficients are covered by the same machine.

### Operating without a length signal

Adapt the [power-boundary preparation](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/spacing.md). At each power $T$ of two in the initial run of zeros **hold** zero number $T$ before advancing it. Prepare slots for the next $T$ letters. Recognize the first case directly and each subsequent case by the marked last slot of the previous array and the absence of any one so far. Count the old slots, double the count, compute $k(T)$ and build the next finite array with counters on the same tape. All previous input was zero so it is recoverable from the count. Erase temporary work. Position the work head at the first slot and only now advance off that zero, staying there. All walks and computation count, including arbitrarily costly preparation at $T=B$.

Partition the new array into $`T/k(T)`$ batches. At $T=B$ each batch has the following four consecutive runs of $k$ cells each.

| Data | Guard | Scratch | Guard |
|---|---|---|---|
| $k$ unset fields | $k$ fixed cells | $k$ unused fields | $k$ fixed cells |

Use permanent tags for roles, ends of runs and arrays, and sites just preceding the next data cell or the final sentinel. Tags may coexist. Write even zero bits distinctly from unset. Move right once along the array. Advance each letter on the transition landing on the next data cell or on the sentinel. The sole override is a new all-zero power boundary. A nonzero $B$-bit suffix prevents that override even if its first one comes last. The marker then finds the work head at the sentinel, $P=4B$, and $D$ consists of all the data cells. All scratch sites and the right extension beyond the sentinel have distance at least $k$ from them.

An input ending between power boundaries is recoverable from the template size, consumed slots and current pointer. An all-zero boundary represents its new prefix exactly even on immediate marker arrival. A first one before any preparation, or input still available past a full array, can use ordinary copying and unrestricted exact fallback, holding any unconsumed letter. Thus every word is handled without a promise.

### An early transfer followed by unrestricted use

On a filled array at the marker visit batches in reverse order. In each batch transfer the rightmost untransferred data bit to the leftmost unfilled scratch site, marking its source as processed. Reverse the walk and repeat until the first data site is processed. One excursion in each direction suffices per bit. A final walk takes the head left to the next batch. The scratch copy reverses the order within each batch, which is readable from the tags. All flags can use a fixed product alphabet. Across any edge in this stage there are at most $`2k+O(1)`$ traversals, since only one batch's excursions use it. A data edit may be stationary before turning. The entire transfer costs $`O(Bk)`$ moves.

Use only scratch or the far right extension for all later writes. The head can pass across the guards and data to the next scratch site on a virtual tape, using only the fixed tags. The length and original bits are recoverable from these scratch runs. For instance traverse the runs in array order, reading each from right to left, and reconstruct the preceding zeros by counting slots. Arbitrary exact decision can therefore finish with no more edits near $D$.

To make the later traffic explicit, first make a complete traversal of the array in each direction per scratch site, marking the next unmarked scratch flag in array order on each rightward sweep. A final sweep detecting no such flag ends the loop. This uses $`\Theta(B^2)`$ moves. All interior data sites then have at least $B$ later crossings on each incident edge after their real edit. The bound on $p(v)$ remains true at every nearby edited site. These sweeps show directly why motion alone cannot force the missing side of the timing test.

## Quantifiers and cost

The first control suffices to refute the requested conjunction with no exceptions and any coupling. For the second, every genuine NO has a nonzero suffix since the all-zero table is YES at large lengths. The all-zero planted suffix has original mass at most $`2^{-H/2}`$. As in the parent, the first $`H/Q`$ chunks alone use at least $`H-d(H/Q)^2/2\ge H/2`$ distinct fair seed bits with $`d=\lceil4/\mu\rceil`$. Thus the failure of the past requirement holds on both verdicts on overwhelming original mass, for **every** selection of negatives. A linear cap with $A=4$ suffices to contradict an assertion quantified over all fixed positive caps.

More generally any prescribed computable radius $`r(n)=o(H)`$ in whole sites can be defeated in the past test by choosing $k$ to be the next power of two above $`\max(r(n),n)`$, capped by $B$. This does not require knowledge of $H$ by the machine. Past and future obstructions use different machines. Neither rules out allowing the direction to depend on the actual common local history. Neither saves time on the full decision problem.
