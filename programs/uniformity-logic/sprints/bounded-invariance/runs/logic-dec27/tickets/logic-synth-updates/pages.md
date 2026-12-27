# A quartic log of updates, read two pages at a time

Keep the [forward tester and proof rules](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/interface.md#quantifiers). Write $`L(n)=\lceil\log_2(n+2)\rceil`$. For $`t\ge1`$ set

```math
w=\max(1,\lfloor L(t)^3/8\rfloor),\quad b=\min(t,L(t)^4),\quad N(t)=2tw.
```

A word passing $Y$ has $t$ blocks, each interleaving the old and new rows of $w$ bits in column order, old bit first. The next block starts with exactly the preceding new row. In block $i$ only column $`i\bmod w`$ can change, and only for $`i\lt b`$. All indices start at zero. Untyped lengths fail. $Y$ is the [cyclic test](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/cuts.md#only-one-bit-may-change-at-a-known-address) at this cap. The guard is external and covers the entire word.

## How many bits and how many inputs?

An exact description at $t$ is the initial $w$ bits followed by **one new bit per opportunity**, including unchanged replacements. Equivalently supply one flip indicator at each opportunity. Reading the schedule fixes the expanded string, and its first old row and designated pairs recover the description. Thus the number of admissible custom words at that length is exactly

```math
2^{w+b}.
```

Through a horizon $h$ the count is $`\sum_{N(t)\le h}2^{w(t)+b(t)}`$. For sufficiently large $t$ the logarithm of the single-level count is $`\Theta(L(t)^4)`$. Listing only values at **strict changes** without their positions is ambiguous. From $00$, new bits $10$ and $01$ both report the singleton $1$, although the first new bit in column zero distinguishes the inputs. This example uses a two-column toy row. At every actual width at least two use the same first two columns, initially all zeros, then keep every value unchanged. With all opportunity bits, there is no ambiguity at mixed bounds.

## A criterion with no consistency predicate on the data

Use a positive unary scale $n$ and put $`k=L(n)`$, $`p=k^3`$. The data are **any** list of $k+1$ immutable $p$-bit pages $`x_0,\ldots,x_k`$. This is $`k^4+k^3`$ free bits. Write $I(a,c)$ for the columnwise interleaving of two pages. The tested machine gets binary $n$ and a single forward head with stays on the following marked sequence of observations.

```math
 I(x_0,x_1)^p\, I(x_1,x_2)^p\,\cdots\, I(x_{k-1},x_k)^p\, x_k^n .
```

Here powers mean concatenation, so every adjacent pair gets $p$ full scans and the last page gets $n$ further scans. No bit needs to be consistent with any separately guessed copy. The machine has polynomial clock $`a(n+2)^h`$ and $`cL(n)^2`$ visited cells per one-sided work tape. Include origins, final moves, stays at both markers and clipping at the right. A violation prevents acceptance. A halt can precede the end of the view. The sequence has length $`2kp^2+np`$ and can equally be presented by the fixed schedule on the one unexpanded data word. All access costs are polynomial. The order of access matters.

* $`A_{\rm pair}`$ requires a single nondeterministic recognizer of absence of a legal accepting path on the **supplied** pages. Correctness is required for every tester, scale and page list. For each fixed tester require a polynomial shortest accepting time in $n+1$ uniformly over lists at clean scales, where no error occurs on any list at any positive scale through $n$.
* $`J_{\rm pair}`$ recognizes that clean-scale assertion itself with the same shortest-time convention on true instances. Scale zero is vacuously clean. Recognizers have unrestricted work space.

With the [parent notation](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/interface.md), the two independent equivalences are

```math
\mathcal A_Y\iff A_{\rm pair},\qquad \mathcal J_Y\iff J_{\rm pair}.
```

Both reductions below are deterministic transformations of descriptions, with deterministic maps on the supplied data. They preserve the tested answer on **each** typed input and map every error back. The same proofs therefore hold with deterministic pointwise deciders and time polynomial at clean bounds, and separately with deterministic finite inspectors. The joint reductions preserve affirmative polarity.

## Encoding a changing row by adjacent scans

For a $Y$ stream of parameter $t$, use page scale $`n=(t+2)^{64}`$. Record complete rows at times

```math
0,\ w,\ 2w,\ \ldots,\ \lfloor b/w\rfloor w,\quad b
```

omitting a duplicate endpoint. There are $`q=\lceil b/w\rceil`$ successive intervals. Place the rows in the **last** $q+1$ pages, zero extending to $p$ columns, and put zero pages first. Indeed $`w\ge L(t)^3/16`$, so $`q\le16L(t)\le k`$, $`p\ge w`$ and $`n\ge t`$. These inequalities include $t=1$.

The new tester inverts the length function on the binary scale, rejects off-image scales and checks all spare bits. For each interval of length $d$ between endpoints $a,c$ require the two pages to agree from column $d$ through $w-1$. At local step $`0\le j\lt d`$, column $h$ has old and new bits

```math
 \big(\,c_h\ \text{if }h\lt j\ \text{else }a_h,\quad
        c_h\ \text{if }h\le j\ \text{else }a_h\,\big).
```

Use one entire interleaved scan for this block, buffering the pair when the first simulated bit needs the second real bit. Ignore leftover scans. This recovers exactly the sweep because each column can be updated only once in the interval. The suffix condition deals with a partial final sweep. A full page pair is available even if the original stops without inspecting the suffix. During the terminal scans, supply the final row twice interleaved with itself for each of the $t-b$ remaining blocks. The final page gives this row without an extra copy on work tape.

The live simulation receives binary $N(t)$, markers and its own clock and work limits. Keep the exposed bit through stays. Simulate any remaining right-marker steps and finish validation on all data even if the original computation stopped early. Reject failed encodings. Every valid code gives a legal $Y$ stream and the prescribed encoding is unique. [Pages.lean](Pages.lean) proves the per-column recovery and converse with an arbitrary partial last interval.

## Encoding adjacent scans by a changing row

Conversely take page scale $n$ and use $`T=(n+2)^{64}`$ with row width $W=w(T)$. Allocate physical columns $2j,2j+1$ to column $j$ of banks zero and one. Require every other physical column to stay zero. Initially store $`x_0,x_1`$ in the two banks.

1. For edge $i$ make one **stable** sweep of $W$ blocks, requiring equality in every pair. Bank $`i\bmod 2`$ holds $`x_i`$, the other holds $`x_{i+1}`$. In the first $p$ blocks give the tester one interleaving per block, swapping the two bits within each column when necessary. Ignore extra blocks in the sweep.
2. Unless this is the last edge, take a full replacement sweep of $W$ blocks. Require equality except at designated positions of the old bank. At those positions put $`x_{i+2}`$. The other bank cannot change. It is exactly the old bank for edge $i+1$. Iterate.
3. Keep both banks constant for the remaining blocks. In the next $n$ blocks provide the $n$ scans of $`x_k`$ from its bank. Check equality and spare zeros all the way to the end.

There is enough room. For $`K=L(T)`$ we have $`32k\le K\le65k`$ and $`W\ge2p`$. Since $`2(65k)^4\le(n+2)^{64}`$ for $`n\ge1`$ by $`k\le n+2`$ and $`3^{60}\ge2\cdot65^4`$,

```math
 (2k-1)W\le kK^3/4\le K^4=b(T)\le T-n .
```

Thus every replacement is within the allowed prefix. Greater allowance is harmless since the simulated tester verifies all the extra equalities. The guard supplies adjacent agreement, and the local checks force exactly one page tuple with all $k$ views in the prescribed order. [Pages.lean](Pages.lean) checks the shared bank across a sweep. An illegal late change cannot support a simulated error. Validate the scale and length including the inverse of $N$, and retain the original budgets and markers as before.

## Transport through a horizon

The two image lengths are strictly increasing and polynomial in the original scale, respectively $`(t+2)^{64}`$ and $`N((n+2)^{64})`$. Inverses and all indices can be evaluated by bounded counters, with arithmetic saturated at one past the supplied scale or length as appropriate. The live simulations need a constant number of saved bits and logarithmic counters beyond their simulated work. Effective larger clock and work coefficients suffice per description. No new description depends on a query.

For a horizon on stream length use its largest $t$ with $`N(t)`$ within the horizon and then the corresponding page scale. If there is no such $t$, accept. For a horizon on pages use the displayed image stream length for its last positive scale, accepting directly at zero. No bad word can occur between image lengths. In the pointwise reductions return absence on a failed original guard directly. At mixed bounds, an affirmative answer for the encoded **particular** list or stream is still necessary and sufficient. At clean bounds the associated destination horizon is clean. Query writing costs polynomial time including unary padding. This proves the equivalences without deciding when a first failure will occur.

## Finite checks

[pages.py](pages.py) compared 283,140 small candidate strings with the exact log description, found 252 legal streams, and caught all 136 mutated partial suffixes. It checked 780 round trips between pages and banks. Of 1,024 logs with two physical columns just eight passed the additional bank checks, precisely the intended eight lists. The final unauthorized change was rejected. There were 16,387 checks of the two scale choices. The small cases use variable toy widths and caps to exercise both partial and full sweeps.
