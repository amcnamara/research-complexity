# More space when fewer than a block of histories return

DECIDE · [Decision](../../../../../../OBLIGATIONS.md) · [Signed counts and records (4)–(10)](records.md) · candidate

**Pooled obstruction.** Suppose on every sufficiently large qualifying input the sum over all slots of the numbers of returning histories with a label in $X$ is strictly less than $N$. Under this extra condition no routine can have $`H\subseteq\bigcup_t V_t`$ with

```math
 \text{time }O(N^{3/2}),\qquad
 \text{work cells }O(N^s),\qquad
 \text{binary choices }O(N^b),\qquad
 0\le s\lt5/8,\qquad 0\le b\lt1 .
 \qquad (11)
```

As in (4), the bounds apply to each branch of each slot on qualifying inputs. Only one high is needed. In particular this covers **arbitrary unsorted deterministic** entries at this time and space, and entries with one returning history per slot. An arbitrary number of histories may name the same value under single-valuedness alone, so the hypothesis in (11) matters. We count actual terminal histories, with no multiplicity for unused choices after termination. The other [obstruction](records.md#parallel-boolean-answers-without-path-uniqueness) allows unrestricted multiplicity at smaller resource bounds.

## One descent selects an omission

Use exactly the capped deterministic trials and self-input of (5)–(7). Make the fixed codes for legal choices injective at each step, failing on unused codes, and demand that all unused trailing choice bits be zero for a trial to count. A nonpadding returning history then has one code including its slot. Cap all trials before invoking any promise.

On the complete binary tree of $n$-bit labels, count each such successful trial in all intervals on its path. At a node of size $2h$, let $c$ be the count in its left half. Go left if $`c\lt h`$, right otherwise. When the current count is less than $2h$, the selected child has count less than $h$, by subtracting $c$ on a right move. If fewer than $N$ trials count at the root, the selected leaf has count zero. This gives a missing label without sorting or assuming distinct entries.

The source at $`r_i=N+i`$ knows the candidate path $i$. It needs to check that path using a single sign, without computing all the counts. At its $n$ nodes put

```math
 x_j=\sigma_j(2h_j-1-2c_j),\qquad
 \sigma_j=\begin{cases}1&\text{left},\\-1&\text{right}.\end{cases}
 \qquad (12)
```

Here $`h_j`$ is the size of one child and $`c_j`$ the left count for that node of the proposed path. All $`x_j`$ are odd. A correct turn has $`x_j\gt0`$. Even with arbitrarily large counts, at most one path has all turns correct, by the first difference. For this calculation $h_j$ is unrelated to the record length in (5).

## A single signed test

Use the elementary product method of [Beigel, Reingold and Spielman as given by Fortnow and Reingold, Section 4, Lemma 4.1](https://lance.fortnow.com/papers/files/pptt.pdf#page=4), with the following explicit polynomial and charges. Set

```math
 P(x)=\prod_{q=0}^n(x+2^q)^{2(n+1)},\qquad
 M=\prod_j P(x_j),\qquad
 M_j=P(-x_j)\prod_{k\ne j}P(x_k),\qquad
 S_i=M-\sum_j M_j .
 \qquad (13)
```

All products before subtraction are nonnegative. If any $`x_j\lt0`$ then $`P(-x_j)\ge P(x_j)`$ factor by factor, hence $`M_j\ge M`$ and $`S_i\le0`$. This includes zero factors. There is **no bound** on the trial counts in this implication.

If the root count is less than $N$, every turn of the chosen path has $`1\le x_j\lt 2N`$. Choose $`q\le n`$ with $`2^q\le x_j\lt2^{q+1}`$. At that factor $`3|x_j-2^q|\le x_j+2^q`$, and at all others $`|x_j-2^q|\le x_j+2^q`$. Therefore

```math
 M\gt0,\qquad 9^{n+1}M_j\le M,\qquad
 9^{n+1}\sum_j M_j\le n M\lt 9^{n+1}M .
 \qquad (14)
```

Thus $`S_i\gt0`$ on this path. No division by a possibly vanishing quantity was used.

## What a counted seed computes

There are exponentially many terms after full expansion. One seed of (5) describes **one term with multiplicity**, as follows.

1. Choose the unreflected product or one of the $n$ possible reflections by a fixed-width index. Give the former positive sign and the latter negative. Unused codes contribute zero. Each product has $`D=2n(n+1)^2`$ linear factors with repetitions kept distinct.
2. Each factor has the form $`a-2\tau c_j`$ with $`\tau=\sigma_j`$ or $`-\sigma_j`$ after reflection and $`a=2^q+\tau(2h_j-1)`$. Its own fixed-width field has a selector, an $`n+2`$ bit integer, a bit for two copies, a slot number with exactly $`\lceil 3n/5\rceil`$ bits and the capped choice string. On the constant side require the integer less than $`|a|`$ and all copy, slot and choice fields zero. Contribute the sign of $a$. There are precisely $`|a|`$ such encodings since $`|a|\le2N`$.
3. On the trial side require the integer zero, allow both copy bits, and count the prescribed trial exactly when it returns in the left interval of node $j$, including the zero-tail check. Contribute $`-\tau`$. This gives exactly $`-2\tau c_j`$ in the sum. Run a deterministic capped trial even on an ignored field for fixed record lengths. All other field choices have value zero.
4. Multiply the selected signs, using zero for any failed condition. Only signs, counters and the fixed input intervals need to be handled by the controller. Independent fields and distributivity give $`\sum_u z_i(u)=S_i`$. Large counts and their products are never evaluated on the tapes.

Choose rational slack in (11) as in (6), and use $`B=2^{\lceil bn\rceil}`$ bits per trial after this enlargement. Check that the suffix beyond the reported choice cursor is zero by a scan. The number of calls is $D$, including all reflected terms through the selection in step 1. With $h$ again the record length,

```math
 a_{\rm seed}=O(D(B+n+1)),\qquad
 h=O\big(D N^{3/8+2\epsilon}(N^s+n+1)(n+1)^{O(1)}\big),\qquad
 a_{\rm seed}+h=o(N)
 \qquad (15)
```

for $`s+2\epsilon\lt5/8`$. All commands and sign tests fit (7) by sequential scans, even allowing a separate scan per factor. Exactly one record per seed is valid. The integer support and weight calculation precedes any use of the promise.

By (5) and the wrong-turn implication, the resulting fixed source has at most one high on every large block. Thus the asserted guarantees apply there. The capped trials now count exactly the nonpadding histories, so by hypothesis fewer than $N$. Equations (12)–(14) yield a high at the missing leaf. This contradicts coverage. In this argument as in (8), **all other labels are arbitrarily close to high from below**. Simply outputting all labels satisfies (1) on these examples, so the contradiction concerns generation of the stated covers.

## What changes at the source clock

There is also a short proof with **no space or multiplicity restriction** for a proper union of returned labels. On qualifying inputs require that the union omit at least one label and that each high have some returning witness using uniform time $`o(N^{9/8})`$ and $`O(N^b)`$ binary choices for a fixed $`b\lt1`$. Other branches can run longer. Choose a rational $`b'\in(\max(0,b),1)`$ and use $`B=2^{\lceil b'n\rceil}`$ bits per trial.

On a word of length $`N+i`$ test the conjunction

```math
 \big(\forall t,w:\ \text{trial }(t,w)\text{ does not return }i\big)
 \quad\land\quad
 \big(\forall j\lt i\ \exists t,w:\ \text{trial }(t,w)\text{ returns }j\big) .
 \qquad (16)
```

A trial runs the entry routine directly on the given slot and choice string, truncated as specified below. Allocate one field of $`a=O(n+B)=o(N)`$ bits with a side bit and enough room on the first side for a slot and $B$ choices, on the second side for $j$. Pad unused fields and pass redundant tests. Use the first $`2^a`$ words as the tests. On the first side simulate the given choices deterministically and pass if the capped result differs from $i$. On the second side pass automatically for $`j\ge i`$ and otherwise guess a slot and a choice string and exhibit that return. Outside the interval accept below $`F_{N+i}+1`$. The count is exactly $`F_{N+i}+1`$ minus the number of failed tests. It is high precisely for (16), with every other fraction again close to high. There is at most one such $i$, whether or not the trials are single-valued, total or correct.

To cap in time with only a little-oh margin, use a tally of $`2^{\lfloor9n/8\rfloor-k}`$ steps with a sufficiently large fixed integer $k$. Generate it by doubling and rewinding, with total cost bounded by a constant times its length. Fixed transition rows of the proposed routine, a sequential tape of choice bits and a guard head advancing once per simulated step give constant cost per step, with stationary unused heads on the other tapes. The fixed multiplier is independent of the cap, since $k$ enters only in computing the exponent. Reading the external word, computing the test and preparing the other tapes cost $`O(N(n+1)^{O(1)})`$. Choose $k$ to leave room even through the shortest $`D_{1/8}(N)`$. Use one common cap for the block and fixed choices on each trial, including its source description. Enforce bounded output by a designated $`n+1`$ bit result region with a terminal return indication. Even scanning touched cells once more is within the same constant allowance.

Consequently the **capped union itself** cannot be a proper subset of $X$ covering $H$ on all qualifying blocks. Its first missing label would be high. In particular for arbitrary unsorted single-valued access at this faster time the union has at most $L$ labels and preserves the asserted coverage. The same is true if only the fast successful witnesses are promised, as long as the full set of possible returns contains fewer than $N$ labels and the capped paths still cover. For an isolated-slot relation with a crowded slot covering every label, a full union is possible. Formula (16) then gives no contradiction. Nor can (16) in general run a $`N^{3/2}`$ trial within $`D_{1/8}`$. The checkpoint and sign constructions above address these different restrictions.

[Descent.lean](Descent.lean) checks the path rule and empty leaf on a heap-indexed tree, the product ratio given a power in the stated interval, both sign implications given the finite factor bounds, and uniqueness in (16). The tree starts at heap index 1 with leaves $`N,\ldots,2N-1`$. The signed enumeration, the identification of these masses with literal histories and the complexity estimates are hand arguments.
