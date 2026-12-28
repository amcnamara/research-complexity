# Comparable history counts without a supplied reference

28 December 2026 · Supervisor deduction · [Decision](../../../../../OBLIGATIONS.md) · Candidate

**Receiving decision.** Retain [DECIDE's reference calculation (19)–(20)](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/weights.md#a-reference-count-permits-the-larger-bounds-of-11) with the stated integer approximation in total absolute error. It covers exponentially many paths at a common unknown multiplicity. Merely agreeing within a factor of two need not give that integer approximation. I get the same open exponents in work space and binary choices for this latter case as well. The obstruction uses at most one high throughout. Unrestricted generation, decision and priority remain open.

## Question and bounds

Keep the [address model](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/access.md#quantifiers). Write $`N=2^n`$, $`L=2^{\lceil3n/5\rceil}`$. A printed CLOCK source $e$ has at most $`n/32`$ bits. Label $`0\le i\lt N`$ is high if at least two thirds of the words of length $`r=N+i`$ have an accepting history through inclusive tick $`2^{\lfloor(9/8)\log_2(r+1)\rfloor}`$. Count a word just once. Assume only $`|H|\le1`$ for the set of highs, with no other fraction promise.

A fixed one-sided multitape entry routine receives binary $`N,e,t`$ at slot $`0\le t\lt L`$, without advice, preprocessing or the counted word. Let $m_{ti}$ count its actual terminal histories returning $i$ at $t$, without padding, failed paths or duplication for unused choices. Put
```math
 m_i=\sum_t m_{ti},\qquad p_t=\sum_{i\ne j}m_{ti}m_{tj}.
```
Use the usual per-branch bounds on every sufficiently large qualifying input. No guarantee is needed on any other input. For nonnegative exponents take
```math
 \text{time }O(N^{3/2}),\quad
 \text{work cells including output }O(N^s),\quad
 \text{binary choices }O(N^b),\quad
 s+\rho/2\lt5/8,\quad b+\rho/2\lt1 .
 \qquad (1)
```
A vector has spread at most $R$ if its largest positive entry is at most $R$ times its smallest positive entry. The all-zero vector qualifies. The following guarantees are each impossible under (1).

* The union of the returned labels is proper and covers $H$, and the vector of all $m_i$ has spread $`O(N^\rho)`$.
* Every high occurs in a slot returning only that label. The vector of all $m_{ti}$ and the vector of all $p_t$ **separately** have spread $`O(N^\rho)`$. The two scales need have no relation. All labels may occur somewhere.
* In particular, each slot has at most one distinct return, every high occurs and the nonempty slots have comparable counts with that same spread bound. There is no requirement to sort or to return different labels across slots.

Subpolynomial spread permits every $`s\lt5/8`$, $`b\lt1`$ by choosing small positive $\rho$. The number of distinct counts may be as large as the number of slots. Compare the [separate result for few distinct counts](https://github.com/amcnamara/research-complexity/blob/e0c2cc900142dcd8c22c4b186d8aa6181f7e5897/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/distinct-counts.md), which permits arbitrary ratios. Both results depend on the [counted-record implementation (5)–(7)](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/records.md#encoding-a-signed-sum).

## A common denominator using two moments

Here is the finite claim used in the proof. Take a nonnegative integer vector $v$ of length at most $N^2$ and $`R=2^\ell`$ for an integer $`\ell\ge0`$. Set $`M=\max(1,\max_i v_i)`$. Call an entry large if $`R v_i\ge M`$ and small if $`1024R v_i\le M`$. There are integer polynomials with a single positive denominator $Z$ and numerators $Y_i$, of total degree $`O((n+1)^2\sqrt R)`$, satisfying
```math
 0\le Y_i\le Z,\qquad
 \left|Y_i-Z{\bf1}_{i\ {\rm large}}\right|\le 2^{-2n-4}Z
 \quad\text{on every large or small entry}.
 \qquad (2)
```
No assertion of accuracy is made inside the gap. In particular if the spread is at most $R$, large means positive exactly.

Append the constant one for the two sums only. Take $`a=2n+2`$ and put
```math
 A=\sum_j v_j^a,\qquad C=4\sum_j v_j^{a+1},
 \qquad MA\le C\le4MA.
 \qquad (3)
```
Indeed the entries below $`M/2`$ contribute at most $`(N^2+1)2^{-a}M^a\le M^a`$ to $A$. At least that much mass occurs at or above $`M/2`$. This proves the first inequality. The second follows termwise. In particular $`x=v_i A/C`$ lies in $[0,1]$ even on an input violating every spread promise. The maximum $M$ never needs to be computed or named in a trial.

Start with $`u_0=x`$, $`f_0=1`$ and use
```math
 u_{j+1}=4u_j(1-u_j),\qquad f_{j+1}=f_j(1-u_j).
```
Both stay in the unit interval. Induction gives
```math
 u_j=4^j x f_j,\qquad
 1-f_j\le\sum_{i\lt j}u_i\le (4^j-1)x/3 .
 \qquad (4)
```
Choose $`q=\lceil(\ell+6)/2\rceil`$, so $`64R\le 4^q\le128R`$. A large entry has $`4^q x\ge16`$, so $`f_q\le1/16`$. A small one has $`4^q x\le1/8`$, so $`1-f_q\le1/16`$. This finite product is also obtained from the double-angle identity by writing $`x=\sin^2\theta`$. Only (4) is used.

To clear denominators put $`U_0=v_i A`$, $`C_0=C`$ and use
```math
 C_{j+1}=C_j^2,\qquad U_{j+1}=4U_j(C_j-U_j),\qquad
 G=\prod_{j\lt q} C_j,\qquad F_i=\prod_{j\lt q}(C_j-U_j).
```
Then $`F_i/G=f_q`$. With $`t_0=2n+4`$ take
```math
 Z=G^{t_0},\qquad
 Y_i=\sum_{\substack{S\subseteq\{1,\ldots,t_0\}\\ |S|\gt t_0/2}}
       (G-F_i)^{|S|}F_i^{t_0-|S|}.
 \qquad (5)
```
This is the strict majority probability with success parameter $`1-f_q`$, multiplied by $Z$. On either promised side a wrong outcome needs at least half the trials wrong. Its probability is at most $`2^{t_0}16^{-t_0/2}=2^{-t_0}`$ even with a tie counted as wrong. The degree is at most $`(a+1)(2^q-1)t_0`$. This proves (2).

## Selecting one missing label without first assuming the promise

For the spread versions slightly enlarge $`\rho,s,b`$ to rationals with strict slack in (1), retaining the notation, and set $`\ell=\lceil\rho n\rceil`$. This absorbs the implied constants. First use **capped** deterministic trials, with one slot and one fixed string of choices, requiring zero unused suffix for a history to count. All labels in the block use the same capped return relation even if the putative routine fails to halt. Form the polynomials symbolically on these counts.

In the aggregate case use $`\lambda=Z`$, $`c_i=Y_i`$ for the vector of aggregate counts. In the slot case write $`Y_{ti},Z`$ for (5) on the first vector and $`Y'_t,Z'`$ on the pair counts. Take
```math
 \lambda=ZZ',\qquad c_i=\sum_t Y_{ti}(Z'-Y'_t).
 \qquad (6)
```
These are integers and $\lambda$ is always positive. The scaling is common across every occurrence of a label and every turn of the descent. None of the values is evaluated explicitly.

For a proposed label follow its path down the binary tree. At a split with $h$ labels per child let $c$ be the sum of $c_i$ over the left child. Use $`\sigma=1`$ on a left turn and $`-1`$ on a right turn. Use the [scaled test](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/weights.md) on these new polynomials,
```math
 x=2\sigma\big((2h-1)\lambda-2c\big),\qquad
 P(x)=\prod_{j=0}^{n+2}(x+2^j\lambda)^{2(n+1)} .
 \qquad (7)
```
Take the product over turns of $P(x)$ minus the sum of the $n$ versions reflecting one argument to its negative. A nonpositive argument gives a reflected product at least as large as the first, factor by factor in absolute value. All powered terms are nonnegative. Two different paths have opposite arguments at their first difference. Thus **at most one label has positive score**, even outside the promised counts.

The word construction below makes this score positive exactly at high labels. The fixed source eventually fits the printed length bound and therefore qualifies before any resource or coverage promise is applied. The caps now count actual histories. In the aggregate case take $v_i$ equal to the indicator of a returned label. In the slot case take $v_i$ equal to the number of slots returning $i$ alone. Since $p_t$ detects two distinct values, (2) and (6) give
```math
 \sum_i v_i\lt N,\qquad
 \sum_i |c_i-\lambda v_i|
 \le 2 NL\,2^{-2n-4}\lambda\le\lambda/8.
 \qquad (8)
```
Indeed a product of two unit interval estimates has error at most the sum of their errors. For the first inequality use the proper union in the first case and $`L\lt N`$ eventually in the second. Each high must have $`v_i\ge1`$.

For the argument only, at each split turn left if the ideal left sum of the $v_i$ is less than $h$, right otherwise. The visited node sum stays below its size, so its final leaf has $`v_i=0`$. The ideal signed odd comparison is between one and $`2N-1`$. The error in $x$ is at most $`4(\lambda/8)`$, so every selected argument lies in $`[\lambda,(4N-1)\lambda]`$. A dyadic multiple of $\lambda$ between $`x/2`$ and $x$ gives a ratio of absolute values at most $`1/3`$ on reflection. The other factors have ratio at most one. The original product is positive and each reflected product is at most $`9^{-n-1}`$ times as large. This is precisely the [descent comparison](https://github.com/amcnamara/research-complexity/blob/d681f83daddd23f82594415ef7cd256dfc97c140/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/descent.md#a-single-signed-test). The chosen leaf is high, contradicting coverage.

The proof also rules out the following weaker requirements for a fixed $`\ell=\lceil\rho n\rceil`$ with rational $\rho$ satisfying (1). Each entry in each used vector must be large or small, but small entries may be positive. In the aggregate version the large labels must cover the highs and omit one label. In the slot version count a pair $`(t,i)`$ when $m_{ti}$ is large and $p_t$ small using their respective scales. Require fewer than $N$ counted pairs and coverage by these pairs. Define $v_i$ by these conditions and (8) still holds. An interval of uncontrolled intermediate counts would invalidate that step.

## Cost of one signed term

Use the printed self-input and fixed word format of [DECIDE (5)–(7)](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/records.md#what-makes-a-record-checkable). A fixed body receives its literal text from an initial chain, computes the prefixed source description, and derives $N,i$ from the word length. A seed describes one term with multiplicity and sign.

1. Select the original product or a single reflection with the appropriate sign. In each of $`2n(n+1)(n+3)`$ linear factors, select $`a'\lambda`$ or $`-4\tau c`$ where $`a'=2^j+2\tau(2h-1)`$ and $\tau$ is the possibly reflected sign. Use an integer field of $`n+4`$ bits for the absolute multiplicity. Select one left label and any required slot in (6). Expand each sum or difference with its sign.
2. In (5) choose the subset by its bit mask and verify the threshold. For $`G-F_i`$ choose one signed summand. An occurrence of $G$ or $F_i$ has a product over $`j\lt q`$. Each constituent is expanded by a full binary tree with $2^j$ leaves. For $`4U_j(C_j-U_j)`$ select two arbitrary bits for four copies and one signed summand on the right. For $`C_j^2`$ use two independent copies. All unused fields are zero on a contributing seed. The tree shape depends only on depth.
3. Each leaf requires at most $`a+1`$ count factors after selecting one coordinate, including the additional constant one in (3). In a power the coordinate stays fixed and histories are selected independently. The factor four in $C$ again costs two bits. An aggregate history chooses a slot. A pair count uses two ordered trials at the same slot and checks distinct valid returns. Each actual choice is encoded once with zero tail. Invalid indices, zero factors, failed tests and noncanonical padding contribute zero. Reserve dummy deterministic calls for unused positions.

This uses $`J=O(2^q(n+1)^5)=O(N^{\rho/2}(n+1)^5)`$ calls per seed. The extra selection fields use $`O(J(n+1)^{O(1)})`$ bits. A depth-first traversal on work tapes keeps a stack of depth $`O(n+1)`$ with short indices and signs. Write the commands and consume all choices and terminal summaries sequentially, preserving the slot and coordinate within each power. There is no scan across earlier long fields per call. Fixed arrays of fields are padded to the worst case. The controller takes linear time in the field and record lengths times a polynomial in $`n+1`$.

Choose a small positive rational $\delta$ such that $`s+\rho/2+2\delta\lt5/8`$. Give each trial $`2^{\lceil bn\rceil}`$ choice bits and $`2^{\lceil(3/2+\delta)n\rceil}`$ ticks. Cut into pieces of at most $`2^{\lfloor(9/8-\delta)n\rfloor}`$ ticks. The seed and record lengths satisfy
```math
 A_0=O\big(N^{b+\rho/2}(n+1)^{O(1)}\big),\qquad
 B_0=O\big(N^{3/8+2\delta+s+\rho/2}(n+1)^{O(1)}\big).
```
Each is $o(N)$. Every seed has exactly one correct record. The parent existential defect check can locate an incorrect field or one wrong segment by an extra sequential pass and one replay. The branch cost, including malformed inputs, is $`O((N+A_0+B_0+N^{9/8-\delta})(n+1)^{O(1)})=o(N^{9/8})`$. This fits even the shortest inclusive deadline eventually.

On the initial $`2^{A_0+B_0+1}`$ words use seed, record and tag. An incorrect record accepts both tags by some defect, however many defects exist. A correct record accepts $`1+z`$ tags for the signed contribution $z$. Elsewhere accept below $`\lfloor2^r(2/3)\rfloor+2^{A_0}`$. By summing over these fields the true count is the floor plus the score, so a high is equivalent to strict positivity. This counts external words once. The large integer denominators and term counts appear only in the proof.

## A separating example and checks

For $`0\le i\lt L`$ let slot $i$ name just $i$ with $`K(L+i)`$ histories for a common positive integer $K$. Designate zero as high. This is an array comparison. Spread is below two, the number of distinct counts is $L$, and the total is at least $`KL^2`$. Under DECIDE (19) a possible reference $\lambda$ would satisfy $`\lambda\gt4K`$ eventually since $`L^2\gt4N+1`$. Neighbouring integer units would then differ by at most $`K/\lambda+1/4\lt1/2`$. Thus they would be constant on those labels and positive at zero. The first label forces $`\lambda\le4KL/3`$, but the endpoint difference $`K(L-1)`$ exceeds $`\lambda/4`$. This contradicts the total error allowance. The distinct-count application would require an exponent of at least $`3/5`$ for the number of values, outside its charged range. Conversely two singleton slots of masses one and $`2^{n^2}`$ pass the finite distinct-count test but can fail any fixed polynomial spread bound.

[CountSpread.lean](CountSpread.lean) checks seven real inequalities and identities covering (3) from the split bounds, (4), both separated endpoints and multiplication of estimates. [The integer replay](count_spread.py) ran on 369 aggregate vectors with proper support, 40 full score signs, 256 two-slot tables, 325 signed recurrence checks, 60 scale comparisons and a control where two tiny positive counts are ignored. Use `python3 -B count_spread.py` here. The pinned entry controls and 19 parent Lean declarations replayed. All Lean checks used 4.19.0 with trust zero and warnings treated as errors. Tree enumeration, literal timing and the overall implication are hand arguments.

Review the common normalization and independent power fields first, then the order of qualification and the record bounds. The near-threshold sources permit trivial output of the full set under the original fraction promises. The obstruction concerns these cover guarantees only. It does not exclude unrestricted address generation at the pooled deadline or establish any graph decision lower bound.
