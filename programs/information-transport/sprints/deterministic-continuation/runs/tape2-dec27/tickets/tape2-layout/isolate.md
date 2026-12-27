# A common test for both answers after the first tag

**LAYOUT · [reuse](../../../../../../OBLIGATIONS.md) · candidate.** The independent set in the [crossing experiment](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md) can be chosen so that **one exact deterministic machine** takes only $O(m^2)$ steps from the cut after $Fa$ on **every** entry $Fab$ of the square, YES and NO. It starts blank, pays for exhaustive preparation **before** that cut, and decides correctly on every table. Only $O(m)$ cells near the head are needed after the cut. The trick is to check membership in a larger set with an easy test. The first tag must have no forbidden neighbor even in that larger set.

This is a limit on what the suffix alone can force with unrestricted prefix spending. It does not refute a bound conditional on a cheap prefix. A second comparison prices the information which would let the machine skip the expensive search.

## Parameters and decision

Use the [fixed machine, gate basis and field source](tags.md), including either treatment of constants. For each fixed rational $`0\lt\mu\lt1/8`$, put

```math
N=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log_2 S\rfloor,\quad
J=\lceil\log_2 L\rceil,\quad w=2^{3J},\quad m=w\lfloor 3SL/(4w)\rfloor .
```

Take sufficiently large $n$. The body $F$ consists of the first $N-2m$ positions of the polynomial projection. The diagonal $Faa$ is YES for **every** tag $a$. Put an undirected edge between distinct $m$-bit tags if the two in either order end any YES table, allowing **every** body. Let $E$ be the number of edges. Then

```math
E\le Y\le 2^{SL+O(S)}
```

where $Y$ counts full YES tables. This uses the [reachable circuit count](https://github.com/amcnamara/research-complexity/blob/312495a66ce7521d00505a29e55e4032f14eef98/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/base.md). For $j$ gates in the output cone, among at most $2j$ pins, $j-1$ discover new gates in depth-first order. At most $j+1$ name earlier discoveries, inputs or constants at cost $L+O(1)$ each. Types and flags cost $O(S)$ including the direct output case.

## Selecting the tags

Split a tag into $p=m-r$ information bits and $r$ check bits. Take $`0\lt r\lt m`$. For binary strings $d,z$ of lengths $m-1,r$ form the set

```math
C=\{(x,Tx+z):x\in\mathbb F_2^p\},\qquad
T_{ji}=d_{p-1-i+j},\quad 0\le i\lt p,\quad 0\le j\lt r .
```

Under a uniform choice of these strings both ends of any fixed edge lie in $C$ with probability at most $`2^{-2r}`$. Two distinct tags with the same information bits cannot both lie there. For a nonzero difference $u$ of information bits let $i$ be its **least** nonzero coordinate. In row $j$ of $Tu$ the largest-index contributing bit is $`d_{p-1-i+j}`$. As $j$ increases each row brings one fresh independent bit. Thus $Tu$ is uniform, and independent translation by $z$ then makes the two outputs jointly uniform. This is the standard [affine Toeplitz pairwise independence property](https://www.cslib.io/cslib-frontier/CslibFrontier/Probability/PairwiseIndependentHash/Toeplitz.html). Only the existence argument uses randomness.

Choose a set $C$ of minimum internal edge count, breaking ties lexicographically on $d,z$. The count is at most $`E2^{-2r}`$ by averaging. Let $D$ be **all isolated vertices of the graph induced on** $C$. Then

```math
|D|\ge 2^{m-r}-2E2^{-2r}.
```

Take $`r=\lceil SL/4\rceil+S\lceil\sqrt L\rceil`$. We have $`m+r=SL+\omega(S)`$, so $`4E\le 2^{m+r}`$ eventually and

```math
|D|\ge 2^{m-r-1}=2^{(1/2-o(1))SL}.
```

The choices depend only on the parameters and the full catalogue. Fix them before the machine, the body, and the draw of either tag. For **every** $`a\in D`$ and **every** $`b\in C\setminus\{a\}`$, the word $Fab$ is NO even for arbitrary $F$. In particular $D$ meets the original square specification. No statement is made about an arbitrarily specified independent set. The balanced experiment using a cyclic successor on $D$ works unchanged.

## The blank-start price

Use [doubling phases](layout.md) with literal recording, no supplied length or threshold. On each prospective length $`2^j`$ compute the parameters at $j$ and pause **on the last bit of the first tag**, already recorded. At small lengths use only the exhaustive decision. For the others perform the following operations.

1. Find the prescribed $C$ by enumeration. For each candidate count unordered distinct pairs in it for which some size-allowed circuit has the indicated ending in either order. Loop over pairs outside the loop over circuits to avoid counting one edge twice. Keep the best count and seed. Test whether the actual $a$ is in $C$ and has no internal neighbor, giving a flag for $`a\in D`$.
2. Compute the actual MCSP answer for the hypothetical $Faa$ by exhaustive circuit comparison, even if the body lacks the stated form. Place the answer and the isolation flag in control. Set up the tag check below and only then advance to the second tag. Thus all continuations start at the same head, state, and entire tape.
3. At the true marker use the saved answer if $b=a$. For $`b\ne a`$, reject if $`a\in D`$ and $`b\in C`$. In every other case invoke exact enumeration on the recorded word. If more input arrives, continue the lossless record into the next phase. Check format at premature markers.

There are $`2^{m-1+r}`$ candidates and at most $`2^{2m}`$ pairs per candidate. Even the redundant list of gate descriptions costs only $`2^{O(SL)}`$ iterations. Evaluating and comparing takes polynomial time in $N,S$ per description with a single head and marked cursors. These loops multiply, giving **total preparation and worst-case time** $`2^{O(SL)}\mathrm{poly}(N)`$, including earlier phases by monotonicity of the schedule. This particular exhaustive search itself costs $`2^{\Omega(SL)}`$. Store the raw table, one description and its gate values, loop variables, counts and a constant number of tag and parameter arrays. All fit in $O(N)$ cells since $SL=o(N)$. Keep the raw table even after the first tag. Moves and symbol changes separately cost at most the time estimate. This is a deliberately expensive upper control.

## A local test at every cut of the second tag

Prepare a copy of $a$, a blank track for $b$, a mutable track for $d$ and a track initialized to $z$ starting at cell $p-1$, with fixed end marks. All cells lie in a common $O(m)$ interval. For information bit $i$ compare with the marked bit of $a$, store the bit and advance the cursor mark. If the bit is one, XOR the aligned $r$ diagonal bits into the check track. Shift the diagonal track right by one cell dropping the last bit. A constant number of full sweeps with a carried symbol suffice. The alignment at cell $p-1+j$ before the update is exactly $`d_{p-1-i+j}`$. Keep the input paused until setup for the next step is complete. A mark distinguishes the last information bit.

The check track now contains $Tx+z$. Align these $r$ cells to the last $r$ cells of $a$ by one shift during the last setup. Return to the first check cell before advancing off the last information bit. On the last $r$ bits, compare with $a$ and the check track, record the actual bits on the spare track and move forward once per bit. Keep both mismatch flags in finite control. No preparation is repeated for a verdict. The last bit may be held in control until the marker test, so no work move or edit is needed from that final-bit cut on the square.

For every $`a\in D,b\in C`$ and every body, at **each** cut with $h$ bits of the second tag left and no inspection of the next symbol, the time through halt is

```math
\begin{cases}
h+O(1),&0\le h\le r,\\[0pt]
O((h+1)^2),&r\lt h\le m .
\end{cases}
```

Indeed each remaining information bit costs $O(m)$ and $`r=\Theta(m)`$. There is no access to the body. On the square this gives an $o(N)$ bound simultaneously for both verdicts since $`m^2=O(S^2L^2)=o(N)`$. Time bounds both unit moves and edits, and only the local interval can change. The exponential prepayment is fully compatible with a lower bound on the sum of early and late work.

## What a short common initial tape can buy

Change the choice to $`r=\lceil SL/2\rceil+S\lceil\sqrt L\rceil`$. Since $`E\lt2^{2r}`$, a minimizing $C$ has **no** internal edges. Thus $D=C$ and $`|D|=2^{(1/4-o(1))SL}`$ at the original tag length. In the comparison model allowing common initialization give the machine $n,d,z$ with delimiters, using $O(m)$ cells. This depends on length alone. Its selection by the search above is expensive. An arbitrary unverified string cannot serve instead.

Read this advice and compute the parameters. Apply the [early projection test](tags.md#early-check), retaining the advice outside the working region. With $n$ supplied one can simply try its models on the current body in turn, keep all pieces losslessly and certify the whole interval by paired counts. Record literally if trials run out. Check $`a\in C`$ and initialize the second check before leaving $a$, in $O(m^2)$ local steps besides the charged placement of the records. Test $b$ as above. Equality and successful body verification suffice for YES. Two different members of $C$ suffice for NO on every body. Use the lossless fallback otherwise. All transfers of the advice and the tag arrays can be included in the $`O(q^{13}\mathrm{poly}(n))`$ setup from the early test. Thus one fixed transition table with this common preparation decides **every** word correctly, and takes $`O(N\sqrt S)`$ total time for **both answers** on that smaller square, with the same late estimates. The external preparation, including length, is excluded only in this comparison.

One can restore the log size $`(1/2-o(1))SL`$ with that advice cost by **changing the tag length** to

```math
m'=w\lfloor S(L-10J)/w\rfloor .
```

Truncate the very same body projection $2m'$ places from the end. To see the new diagonal budget, pack its $q^2$ seed bits as well as the repeated tag. Each is divisible by $w$ eventually. The seed lookup uses its own bank of low indicators addressed by the computed pair. With $v=L-6J$, the [two-bank construction](https://github.com/amcnamara/research-complexity/blob/312495a66ce7521d00505a29e55e4032f14eef98/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/base.md) costs at most

```math
(m'+q^2)/v+2\lceil w/v\rceil 2^v+O_\mu(n^2+w+(m'+q^2)/w)\le S
```

including field evaluation and interval selection. The saving $`S-m'/v\ge4SJ/v`$ dominates $`q^2/v\le S/(256v)`$ and all remaining terms. The conflict bound still counts full YES words. Use the same larger $r$ and replace $m$ with $m'$ throughout the test. Now $`m'-r=(1/2-o(1))SL`$. This is a variant with a different cut. It is not required for the first, blank-start claim.

## Checks and consequence

[Isolate.lean](Isolate.lean) proves the finite incidence sum, choice of one seed and the two numerical guarantees from the per-edge exposure bound. Lean 4.19.0 reports `propext` and `Quot.sound`, plus `Classical.choice` for `select`. [isolate.py](isolate.py) checks exact pair counts on 604 codes in seven dimensions, 5,086 pairs and 30,928 decision scans. Across 336 graphs, including all graphs on four tags, it tests both thresholds and finds 25 instances with a nonempty proper isolated set in the selected code. The code construction, its application to actual MCSP, and the physical prices are hand proofs. These are candidate results pending independent review.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout
python3 -B "$d/isolate.py"
here="$PWD/$d"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "$here/Isolate.lean")
node graph/github_math.cjs "$d/isolate.md"
```

The [all-cuts scale test](https://github.com/amcnamara/research-complexity/blob/711955174ba320ab0b79f6cab729cf58eec7528c/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale/suffix.md) asks what can be forced even with arbitrary earlier investment. On the chosen square neither label needs a trip of order $N$ after $Fa$. A charge using the body must constrain the earlier investment, strengthen the family or involve an input outside the square. A fast blank-start realization for both answers with the original tag parameters remains open.
