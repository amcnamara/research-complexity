# What a deadline buys on one work tape

ONLINE · tape-dec27 · [Online obligation](../../../../../../OBLIGATIONS.md) · Hand argument, independent review open

A fixed binary convolution forces many new probes **if all the answers must be delivered in order with small average lag**. The result below counts lag in input positions, so it allows arbitrary pauses and bursts of computation. It also identifies the step that needs actual answers.

## Experiment and source

Use one fixed deterministic finite control, one two-way work head on an initially blank tape of fixed finite alphabet and one separate pausable read-only input advancing only to the right. A transition inspects one work cell, may rewrite it, and moves by at most one. Count all transitions, including parsing, precomputation, pauses, output, finalization and any voluntary returns. Output is a write-only append operation, invisible to subsequent transitions, with no readable clock. No reset, normal form for stored data, or restriction on copying. Fixed alphabets can be encoded in constant-size binary blocks.

Feed a pattern $F$ of length $m$ in **oldest to newest** order, a separator, and a binary word $x$ of length $n$ followed by an end marker. Use zero history before arrival zero. All sums of bits are modulo two. With $`f_d=F[m-1-d]`$ for $`0\le d\lt m`$ and zero otherwise, demand

```math
y_i=\bigoplus_{j=0}^{i} f_{i-j}x_j,\qquad 0\le i\lt n .
```

[Clifford, Jalsenius and Sach, *Time Bounds for Streaming Problems*](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf), Theory of Computing 15(2), 7 September 2019, Problem 1.1 and Theorem 1.2, use a fixed public pattern and require each answer before the next arrival. Their cell-probe lower bound is expected amortized $`\Omega((\delta/w)\log m)`$ per symbol for alphabet size $q$ and $`\delta=\lceil\log_2 q\rceil`$. Computation between probes is free. Section 1.2 takes $`w=\Omega(\log m)`$. With binary data and address-sized words this bound alone would only give a constant at $`w=\Theta(\log m)`$. Lemmas 3.1, 3.4, 3.9 and §4.2 give the decoder and the explicit power-of-two lags. We use their pattern and interval argument, paying for the actual tape head separately. We need neither the randomized theorem nor a small-word extension.

## A bound for adaptive delays

Let $m,n$ be powers of two with $`2\le m\le n`$. Take the fixed pattern $`f_d=1`$ exactly at $`d=1,2,4,\ldots,m/2`$. The pure online schedule is public. Allow even arbitrary starting work contents and head position independent of $x$ for the lower bound. Any actual preparation from blank only adds cost.

Slot $i$ begins just before the first inspection of $`x_i`$ and includes the transition leaving it. Charge any tail after the stream to the last slot. Require one bit for each index in order, never earlier than its own slot. Lag $`d_i`$ is the slot of emission minus $i$. Delays can depend on the data. Use one common distribution of independent fair $`x_i`$. For total time $T$, put $`D=\mathbb E\sum_i d_i`$ and $`\bar d=D/n`$. Then

```math
\mathbb E T=\Omega\!\left(n\left(1+\log^+\frac{m}{1+\bar d}\right)\right),
\qquad \log^+ a=\max(0,\log_2 a).
\qquad (1)
```

In particular immediate answers cost $`\Omega(n\log m)`$. A uniform lag cap $B$ can replace $`\bar d`$ in (1). A known post-stream query does not affect the argument if all the ordered outputs are still required. This is a lower bound, with no assertion that (1) is tight.

### Which bits have to cross

In the balanced binary tree of slots take any sibling pair $L,R$ of equal length $h$, where $`2\le h\le m/2`$. Fix all input outside $L$. For the outputs indexed by $R$, the coefficient of left bit $j$ in right row $i$, with both indices local and zero based, is $`f_{h+i-j}`$. The diagonal is one. Below it all lags lie strictly between $h$ and $2h$, hence all coefficients vanish. This unit upper triangular matrix is invertible. In particular the first $`h/2`$ right answers are jointly uniform given the outside, with entropy $`h/2`$ bits. Earlier windows, including other blocks of length $m$, merely add known constants.

Let $U$ and $V$ be the work cells probed in $L$ and $R$, respectively. Write $`c=|U\cap V|`$, $s$ for steps during the pair and $a$ for the number of those first $`h/2`$ right answers still missing at the end of $R$. We claim

```math
h/2 \ \le\ \mathbb E\big[a+C(1+\log_2 h+s/h+c)\big].
\qquad (2)
```

Here and below $C$ depends only on the fixed machine. Use the following prefix-free message conditional on the outside.

1. Send the control state on entry to $R$ and the work-head displacement from entry to $L$. A one-head nearest-neighbor walk probes an interval in each half. Send an empty flag or both endpoints of the intersection relative to entry to $L$, and all its cell symbols as of entry to $R$, in spatial order. Every signed displacement is at most $s$ in magnitude. Use a sign, unary quotient by $h$ with terminator, and $`\log_2 h`$ remainder bits. No address-sized work alphabet or global time bound is needed.
2. Send the count $`r\in\{0,\ldots,h\}`$ of outputs indexed by $R$ already emitted by its end. Append the $`a=\max(0,h/2-r)`$ missing bits. Their number is determined by the count.
3. Simulate to entry to $L$, skip it, and resume on the known input at entry to $R$. Use the sent intersection as a patch to the pre-left tape. Every probed cell outside the patch is either unchanged by $L$ or has already been handled by the simulation of $R$. This follows inductively on each probe, including stays. The input symbol and every pause are reproduced. Stop on the advance out of $R$ or at halt for a final interval. Because early emission is forbidden and outputs are in order, the last $r$ emitted bits during $R$ are the available prefix of the right answers. Complete the desired first half from the appended bits.

Expected prefix-free length dominates entropy, giving (2) first conditionally and then unconditionally. Agreement on a deterministic prefix is used in replay to the start of $L$. An accepting path whose earlier guesses encode later symbols need not be reproducible from the outside. This test cannot be applied unchanged to guessed witnesses.

### Why this is time on a single run

For every shared cell charge its first probe in $R$. The preceding probe of that cell is in $L$. This pair of probe slots has a unique least common ancestor, so the charged probe cannot pay again at another node. Thus $`\sum c\le T`$ pathwise. Counting all probes includes read-only reuse. At a fixed $h$, the intervals are disjoint so $`\sum s\le T`$. Over dyadic scales the sum of the $`s/h`$ terms is at most $T$. The fixed overhead sums to $`O(n)`$ since there are $`n/(2h)`$ pairs at each scale and $`\sum_{j\ge 1}(1+j)/2^j`$ converges.

At one scale the left side of (2) sums to $`n/4`$. Any missing bit was indexed in the first half of $R$ and has lag at least $`h/2`$. Thus the expected sum of $a$ at this scale is at most $`2D/h`$. For every dyadic $`h\ge\max(2,16\bar d)`$ up to $`m/2`$, at least $`n/8`$ therefore remains to charge. Sum (2) over just these scales. Their number is at least $`\log^+(m/(1+\bar d))-O(1)`$. The preceding pathwise bounds and $`T\ge n`$ prove (1), including the case with no retained scales. A worst-case input exists by averaging.

## The first unforced read

The decoder at step 3 needs the right answers, or another quantity from which it can recover them. For a terminal bit, a right interval strictly before the end can have **no observable output**. Appending all the missing bits to the message pays the entire entropy lower bound in (2). A different continuation for each omitted answer cannot be inserted into this single-run sum.

More generally, consider the proof method that lower-bounds each overlap solely by the conditional entropy of functions of the required output in $R$ given the fixed outside. If only $b$ bits are due at the very end on a fixed schedule, all other right intervals contribute zero. At the final interval of each scale, the total recoverable entropy there is at most $`\min(h,b)`$, even with many decoders using the same outside information. For $`1\le b\le n`$ the sum over the whole tree is at most

```math
\sum_{h=1,2,4,\ldots,n/2}\min(h,b)
\ \le\ b\big(2+\log_2(n/b)\big).
```

This limits that particular entropy argument. It places no upper bound on running time, communication needed to evaluate a bit, or information that **must** be stored for alternative futures. A method using elapsed time, head traces or latent summaries must first prove that these observables are forced. The decision task provides none of them as extra output.
