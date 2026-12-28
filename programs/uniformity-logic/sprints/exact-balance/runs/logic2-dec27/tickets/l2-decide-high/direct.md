# Removing the reports even when the decoder sees the source

DECIDE · [Decision](../../../../../../OBLIGATIONS.md) · [Permanent background](shield.md) · [Finite checks](Direct.lean) · candidate for review

## A consequence for arbitrary readout

Use [the same literal input and powers (7)](shield.md#literal-question-and-layout) throughout. In particular $`\xi=1/8`$ and $`9/16\lt\kappa\lt3519/6250`$. The complete block is the input unit. A procedure on $`1^N,e`$ must produce all promised bits at $`N+i`$, $`0\le i\lt N`$, on every large dyadic $N$ and every valid short $e$ with $`|H|\le N^\kappa`$. Intermediate fractions are arbitrary. A procedure for one requested component at a time with a common exponential bound also gives the block procedure by $N$ calls.

For each fixed rational $`0\lt b\le 1/32`$ consider two assertions with source width $`|e|\le b\log_2 N`$.

* $`A(b)`$ allows any one deterministic algorithm with time $`2^{O(N)}`$ including all preparation, with common constants and no advice.
* $`R(b)`$ gives such a deterministic readout **also** the complete array of the [parent questions](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/clock.md#machine-quantifiers) at the same source and block. It must be right on **every clean legal array**, including all choices on unforced positions. It can inspect $e$, reconstruct and inspect the compiled descriptions, and compute directly within its budget. Its only extra input is the supplied array. Robust recovery with the parent common-position error budget implies this assertion.

Each algorithm has the stated common time bound on all inputs, with dummy answers allowed outside its eventual guarantee. The same assertions apply when the parent uses its shrinking-gap variant with any one fixed permitted exponent. We obtain

```math
 A(b)\ \Longrightarrow\ R(b)\ \Longrightarrow\ A(b')
 \quad (0\lt b'\lt b\le 1/32).
 \qquad (16)
```

In particular the two families quantified over **all** strictly subcritical rational widths are equivalent. One readout at the original width yields one direct algorithm covering every fixed source, even covering changing sources uniformly at each fixed smaller width. The first implication just ignores the answers. The second will simulate an invocation of the readout on another valid printed source with a polynomial-time legal array. It assumes no procedure for finding legal arrays in general. The implication does not cover a readout receiving additional information from other calls. If existence of the readout itself is conditional on the simultaneous premise, the resulting existence claim is conditional too.

## The source transformation

Fix a large constant power of two $`\lambda`$ as specified below. Write $`M=\lambda N`$. Build a single literal source $`e^*`$ from $e$, uniform over all its input lengths. The finite control knows the fixed layout parameters and $`\lambda`$. It has no string of special labels and no block number built into it.

On input length $`r'=M+j`$, infer $M$ from the length and then $N$ by division. Compute [the permanent set (9)–(12)](shield.md#permanent-labels) at **$M$** with the parent layout for that block. Use the first $N$ positions outside this set, in increasing order, for an injection $`f:\{0,\ldots,N-1\}\to\{0,\ldots,M-1\}`$. There is room eventually by (12) and $`\lambda\ge2`$. At all positions except these $N$, perform the strict alternating cutoff (13), including the unused free positions. At $`j=f(i)`$, do the following.

1. Compute $`r=N+i`$. Retain the prefix of length $r$ on tape one and clear **all** later input letters. Restore its head to zero. Keep the original work tapes blank at zero during setup. For example save the word on a fresh tape, mark the input origin, and copy back the required prefix while clearing the tail. An origin mark on a parallel work tape and the saved first letter allow exact restoration. Use additional tapes for the computation of the set and ranks. Charge the forward and return scans.
2. Compute $`a=\lfloor \log_2((r+1)^9)/8\rfloor`$ from the bit length minus one **before division by eight**. Put exactly $`D=2^a=D_\xi(r)`$ consecutive marks on a guard tape starting at zero, with its head returned to zero. Use doubling from one mark, alternating two buffers. Each pass scans its input, writes twice as many marks, and resets and clears buffers by sequential scans. Origin flags on work tracks permit the resets. Copy the final tally to the guard if necessary, with the guard marks all identical and its first unmarked cell blank. This costs $`c_0D+(\log M)^{O(1)}`$ ticks or less for an absolute fixed $`c_0`$, since the lengths form a geometric sum. Park the remaining auxiliary heads at known symbols, for example blank, before dispatch.
3. Enter the translated old initial state directly. If it was accepting this enters the unique accepting halt immediately. Each old joint row is available with exactly its old source-tape fields and one extra guard condition. Read a mark, preserve it and move the guard head right. Keep all other auxiliary heads stationary at their parked symbols. No setup row is available in this mode. Thus step $`t+1`$ can occur only for $`t\lt D`$. The old left-boundary checks apply to that very step. Acceptance at the last step needs no further tick. Use the same accepting halt for a successful alternating cutoff in the other mode.

The input scan and [all set computations (15)](shield.md#finding-the-permanent-set-on-a-source-tape) take $`o(M^{9/8})`$ ticks uniformly. Computing which old input length to use is part of that calculation. Every source row still takes **one** tick regardless of its printed width. Choose $`\lambda`$ with

```math
 (c_0+1)\,2^{9/8}\lt\lambda^{9/8}/4.
 \qquad (17)
```

The constant for tally production is independent of $`\lambda`$ and $e$. Since $`r+1\le 2N`$, even the full tally plus $D$ old steps fits in $`M^{9/8}/4`$. The remaining overhead eventually fits in another quarter. The new deadline is at least $`(r'+1)^{9/8}/2`$. Hence exactly the desired paths through the old ceiling are available, including acceptance at time zero. On small blocks use dummy branches if a size, rank or format check fails.

## Width including all joint triples

This step matters even though the readout has exponential time. It needs a **valid input** to its promised recovery assertion.

Let $`k=|e|`$. Remove duplicate joint rows. Identify all originally blank work tapes whose columns of ordered triples are identical after this deletion. Keep tape one separate. Equal columns start alike and stay alike on every legal row sequence. Conversely each sequence legal after projection lifts by duplicating these same tapes, preserving legality, times and halt. This is the [column observation from the timer construction](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/gate.md#charging-every-unary-field). Deleting equal columns cannot identify previously distinct rows because a removed field has an identical surviving field at every row.

Let $s,u$ be the remaining numbers of rows and old tapes. Distinct binary strings of total length at most $k$ number $`O(1+k/\log(k+2))`$. Indeed with $`l=\lfloor(\log_2 k)/2\rfloor`$ there are fewer than $`2^l`$ shorter strings and at most $`k/l`$ others for $`l\ge1`$. Apply this first to the complete distinct row strings, then separately to the distinct work columns of triples. All fields have self-delimiting unary codes. The empty column when there are no rows costs at most one work tape. Thus both $s$ and $u$ have that bound. The [earlier finite estimate](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/Columns.lean) also suffices for each count using its parameter equal to $`\lfloor\log_2 k\rfloor`$.

Give setup a fixed number of low states including state zero and shift the old states by that fixed number. Keep the original accepting state last. Extend the alphabet by taking the maximum with a constant size. Low auxiliary symbols may use old indices because their use on work tapes is separate and the input tape is restored. No old alphabet index needs to shift. Setup has a fixed number of rows even when the number of old tapes grows, since the extra old tapes are all parked on blanks. These rows cost $`O(1+u)`$ **except** for any target naming the old accepting state. For the latter, a large unused old state count could otherwise cost order $k$ even in just one field. Before shifting, keep just the old initial, accepting and mentioned states, renumbered in order. This never increases the encoding and leaves at most $`2s+2`$ states. A constant number of final dispatch rows now cost $`O(1+s+u)`$.

There is exactly one translated old row for each retained row. Every auxiliary triple there has constant size, with no wildcard, duplicate or extra stop rule. Each state field increases by a constant. The unary header increases by at most a constant in all. Altogether, including setup and the guard,

```math
 |e^*|\le k+C(1+s+u)
 \le k+C'\left(1+\frac{k}{\log_2(k+2)}\right).
 \qquad (18)
```

The constants belong to one fixed compiler. All deletions, tests, renumberings and listing take polynomial time in $`k+1`$. If $`k\le b'\log_2 N`$ this fits $`b\log_2 M`$ uniformly eventually. The original index cost for the parent at $M$ is then unchanged, including its [blank auxiliary loader and simulation charges](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/clock.md#paying-for-descriptions-paths-and-readout).

## What is recovered

Let $`p'_{f(i)}`$ be the new fraction and $`r'=M+f(i)`$. Every original word has exactly $`2^{r'-r}`$ completions, and they all have the same existential answer. Consequently

```math
 p'_{f(i)}=p_i,\qquad H'=f(H),\qquad
 S'=f(S)\cup(\{0,\ldots,M-1\}\setminus f(X)).
 \qquad (19)
```

Here $X$ is the original set of $N$ labels and the union is disjoint. In particular $`|H'|\le N^\kappa\le M^\kappa`$ on every qualifying input. The other labels of the new block have fractions strictly below $`2/3`$ by just one rounding operation. There are at least $`M-N`$ such labels. The readout must allow this dense background.

At $`1^M,e^*`$ give the readout the [full array (14)](shield.md#legal-replies-on-actual-words) including the name, flag and padding entries. All these bits are legal without errors. Compute the array by enumeration and write any required descriptions and unary fields. Pull back the answer $`O'`$ by including $i$ exactly if $`f(i)\in O'`$. This gives $`H\subseteq O\subseteq S`$. Beyond the invocation of the readout all costs are polynomial in $M$, including the array and the rank computation. Enforce the new width cap before invoking the readout. On overlong descriptions scan at most the cap plus one, and on failed checks return dummy answers. The readout uses common time $`2^{O(M)}=2^{O(N)}`$. This proves (16).

If the input guarantee is expressed via **all procedures satisfying the simultaneous premise**, the array used here can also be made by a single such procedure conditional on a baseline. At length $\ell$ recover the outer block and $M$, form all valid source strings of length at most $`b'\log_2 N`$, and compute their translated columns whenever they fit. Only polynomially many strings and columns occur. Return the full entry for every match, including matches from sources that violate the high cap. Legality only needs the permanent set. At a fixed $M$ these entries do not depend on the translated source, and each matching literal column determines its index by the loader. Pass other cases to the baseline. The original common exceptional set suffices eventually. This observation does not simulate a baseline on arbitrary queries, nor does it transfer a guarantee tailored to one special procedure.

## The boundary of the reduction

The same transformation uses only the arithmetic of source lengths and the literal parent layout. It would preserve arbitrary hidden populations under (19) even without the high cap. Invoking $`R(b)`$ on such populations would need its correctness beyond its promise. No unrestricted shell algorithm follows from (16).

At the exact width endpoint $`k\le b n`$ one can preserve the width promise by accepting a time loss. For example define

```math
 F(n)=n+c\left(1+\max_{1\le j\le n}
 \left\lceil\frac{j}{1+\lfloor\log_2(j+1)\rfloor}\right\rceil\right),\qquad M=2^{F(n)} .
 \qquad (20)
```

This is strictly increasing and invertible on its range in polynomial time in $`\log M`$ by scanning candidate indices. Replace division by $`\lambda`$ by this inversion, using the alternating cutoff on blocks outside the range. The extra logarithm of block length has order $`cn/\log(n+2)`$ for fixed $`c\ge1`$. To keep the choice of $c$ independent of the overhead constant in (18), implement the inversion by a fixed routine taking $c$ as data. For This is strictly increasing and invertible on its range in polynomial time in $`\log M`$ by scanning candidate indices. Replace division by $`\lambda`$ by this inversion, using the alternating cutoff on blocks outside the range. The extra logarithm of block length has order $`cn/\log(n+2)`$ for fixed $`c\ge1`$. To keep the choice of $c$ independent of the overhead constant in (18), implement the inversion by a fixed routine taking $c$ as data. c=2^j`$ use a chain of $j$ extra states to write one tally mark per state. Compute the power from the tally in the fixed routine. These setup states use a fixed number of low-symbol rows per state, and increase the state shift and the number of setup rows by $`O(1+j)`$. Thus the coefficient of $`1+s+u`$ in (18) is at most polynomial in $`j+1`$, dominated by $`2^j`$. For sufficiently large fixed $j$ the width fits and $`M/N`$ eventually exceeds the factor required in (17). This yields time $`2^{O(N\,2^{O(n/\log(n+2))})}`$ at the endpoint. It does not establish exact-width preservation at common time $`2^{O(N)}`$.

[Direct.lean](Direct.lean) checks the tick interval, both endpoints after multiplying by all suffixes, the pullback with the cardinality of the high set, and finite width arithmetic. The compiler, set computation and asymptotics are hand arguments.
