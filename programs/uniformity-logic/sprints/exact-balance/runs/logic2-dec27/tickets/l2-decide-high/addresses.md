# What would suffice to use the short list of literal sources

DECIDE · [Decision](../../../../../../OBLIGATIONS.md) · [Address and omission checks](Addresses.lean) · candidate for review

The [finite bound (2)](masks.md#which-task-is-addressed) uses many different populations. At the literal width something stronger than a failure of that counting argument occurs. Even the **union** of the required positive labels of all admissible sources is small enough to test individually. Here is what it would cost to exploit this fact, and a time bound that is impossible for one way of realizing it.

## A small list exists on every block

Keep [the literal conventions and exponents (7)](shield.md#literal-question-and-layout), so $`N=2^n`$, $`W=8N`$, $`\xi=1/8`$, $`\eta=1/2`$, $`\beta=1/32`$. For valid source $e$ let $`H_e`$ be the offsets with fraction at least $`2/3`$ under the inclusive source deadline. On a fixed block let $`\mathcal E_N`$ comprise those valid sources of length at most $`n/32`$ with $`|H_e|\le N^\kappa`$. Then

```math
 \left|\bigcup_{e\in\mathcal E_N} H_e\right|
 \le 2N^{1/32+\kappa}=o(N^{3/5}),
 \qquad \frac1{32}+\frac{3519}{6250}=0.59429 .
 \qquad (21)
```

This counts every binary string through the length cap. No word history or statistic is provided. In particular the union is defined by a semantic restriction on which sources to include.

Set $`L=2^{\lceil 3n/5\rceil}`$. Giving this union in a list of $L$ slots would need $`O(L(n+1))`$ bits with ordinary indices and padding. This is shared information for one block. Merely counting it does not place it in a short program, allow the table to see a guide available only to the decoder, or give a within-deadline procedure computing the entries.

## A paid positive transfer with changed questions

Assume $`G^{\rm all}_{\eta,\gamma}`$ as in (7). Suppose a fixed deterministic one-sided multitape routine on the actual $`N,e,t`$ in binary, $`0\le t\lt L`$, computes label $`a_t\lt N`$ or the padding value $N$. For every qualifying input require

```math
 H_e\subseteq\{a_t:0\le t\lt L\},
 \qquad \text{time per entry }o(N^{3/2})
 \qquad (22)
```

uniformly, with no preprocessing or advice. This can use **any** cover, possibly different for every source. No restriction on fractions outside the high set is made. In particular an entry algorithm for the union in (21) would suffice.

Use the same $`m=2^{\lceil n/8\rceil}`$ columns as in the parent. Allocate $`T=2^{\lfloor13n/25\rfloor}`$ consecutive positions in one column per address, then advance by blocks of $T$, filling each column before starting another. The arithmetic is

```math
 T\mid W,\qquad
 LT\le mW,\qquad T\gt 2CW^{1-\gamma}
 \quad\text{eventually}.
 \qquad (23)
```

Indeed $`3/5+13/25=28/25\lt9/8`$ and $`1-\gamma\lt13/25`$. Use the [same blank loader and payload (18)](https://github.com/amcnamara/research-complexity/blob/bdd0f2a53656e2d05b60633e8f51191773af5458/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-middle/clock.md#paying-for-descriptions-paths-and-readout). The source and column cost at most $`(5/32)n+O(\log(n+2))`$ payload bits and the full table length is at most $`\eta\log_2 W`$ eventually. The routine is fixed. Its address is $`t=c(W/T)+\lfloor(\ell-W)/T\rfloor`$ for column $c$ and actual length $\ell$. It has the raw source, the recovered block, and its address on ordinary tapes. Use it directly as a subroutine with stationary loader tapes. There is no need for a general variable-machine simulation of the address computation.

Reject unused and padding slots. Otherwise use **just the original prefix** of length $`N+a_t`$ of the restored external word. The table accepts exactly when this prefix has a legal source history through $`D_{1/8}(N+a_t)`$. Use the [fixed joint-row history and replay](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#the-event-at-one-length), checking the initial state, the common sequence on every tape, the final movement and the inclusive ceiling. The clock exponent is the bit length of $`(N+a_t+1)^9`$ minus one, divided by eight rounding down. With head travel, copying the input and the scan to its blank, the remaining charge is $`O(N^{9/8}(n+1)^{O(1)})`$. Together with (22) this fits $`D_{1/2}(\ell)`$ eventually. Equal suffix multiplicities give exactly the original population at this address.

Take majority at each occupied address. Include any represented label with a positive majority and leave other labels out. By (23) every high passes and no low can pass for any free replies. Repeated middle labels cause no problem. For readout recompute addresses with a deterministic cutoff of $`N^2`$ steps per slot and use defaults on failure. All qualifying slots eventually fit. Even if the routine is partial off the promise, the compiled predicates are evaluated through the fixed CLOCK deadline, and the deterministic calls have a common time bound. Thus building the columns, writing and making all $mW$ calls in one round and reading the result cost $`2^{O(N)}`$. No value of $C$ is required.

One can even use a fixed **single-valued nondeterministic** routine in (22) when every branch on qualifying inputs has the stated bound, at least one returns a value and every returning branch has the same value. Require rejecting branches to have no output. To avoid searching for its path in the readout, also test each of the $`n+1`$ address bits on its own $T$ positions by requiring a returning path with that bit set. These bits are forced on all words or none. The membership test guesses a returning path, then uses its unique output. There is no multiplicity weighting. Replace $LT$ in (23) by $`(n+2)LT=o(mW)`$ and use quotient and remainder on the slot number to identify the test. All calls and the loader still fit. The obstruction below is for deterministic generation.

**Dense test case.** Restrict only the locations of high labels to the first $L$ labels outside the [permanent set](shield.md#permanent-labels) in increasing order. The deterministic address computation in [equation (15)](shield.md#finding-the-permanent-set-on-a-source-tape) takes $`o(N^{9/8})`$ per request, including the requested rank. This yields recovery on that subclass with arbitrarily many intermediates at any distance below $`2/3`$. It even allows all $L$ listed positions to be high if the size promise is removed on this subclass. The two fixed sources at the end of that calculation already obey this location rule, so the changed questions distinguish the very sources with identical old replies. The new tests use one source length and exactly the same description and position limits.

## A deterministic list cannot always be generated inside the source clock

Here is a restriction already for $`|H_e|\le1`$. Let a fixed deterministic routine, with access even to the printed source, have either of these obligations on every sufficiently large qualifying block.

1. Write an entire list of at most $L$ labels containing every high, in time $`o(N^{9/8})`$.
2. Return arbitrary requested entries of a **strictly increasing** list of at most $L$ labels containing every high, padded on the right by $N$, in time $`o(N^{9/8}/n)`$ uniformly over the addresses.

**Neither routine exists.** It suffices that the correctness and time guarantees are eventual separately for each fixed source, with the same routine. The conclusion in case 2 concerns sorted access. It does not exclude (22).

For case 1 sort and deduplicate if needed, then return the first missing label $z$. Binary radix passes, a scan and counters cost $`O(L(n+1)^{O(1)})=o(N^{9/8})`$ on valid lists. For case 2 find the first $t$ with $`a_t\ne t`$, using $`t=L`$ as a sentinel. Equality holds on an initial segment, since entries rise strictly until the padding and all indices are zero-based. With sentinel success before zero and failure at $L$, halve the interval to find $t$ and set $`z=t`$. Every earlier entry is smaller and every later entry is larger or padding. Since $`L\lt N`$ eventually, this is an omitted label. There are $`O(n)`$ calls with resets. Erase touched work by scans bounded by a constant times the time of each call plus input size. Both interfaces thus give a deterministic missing-label computation of cost $`o(N^{9/8})`$ on the claimed inputs. In malformed cases enforce at most one selected label, for example by rejecting a final number outside the block.

### Obtaining the literal description

We spell out the fixed-point step so that there is no assumed efficient universal interpreter. The standard self-application method is discussed in [Moschovakis, Theorems 1 and 2](https://www.math.ucla.edu/~ynm/papers/ynmcsl2009.pdf#page=1). Here only a constant computation at the start of a fixed program is needed.

Use a fixed layout for a body with one external input tape, a separate parameter tape and a fixed number of work tapes. For a finite body string $b$ and data string $d$, let $`P(b,d)`$ be a computable literal CLOCK listing. It prefixes to the body a chain writing the constant $d$ on the parameter tape, resets its head and enters the body. Keep the external input intact. Duplicate initialization rows for its two first-letter possibilities and blank, keeping all other nonparameter tapes blank. The reset can use the known number of steps. Shift the body states, preserve the unique accepting halt and write every field of every row. Body strings are ordinary encodings of finite row tables under the designated entry convention. This textual transformation acts on strings without running the body.

Now build **one fixed body** $b$ which, on parameter $d$, computes $`P(d,d)`$ as data. The function $P$ is just the preceding finite listing operation. It can be computed by ordinary tape scans with any required fixed finite control. The body also contains the proposed missing-label routine directly with its own fixed tapes. Set the actual source to $`e=P(b,b)`$. The body then obtains exactly this $e$. Producing it on entry takes a constant depending only on that fixed source. In particular there is no time overhead of interpreting arbitrary printed programs on the subsequent growing computation. All the routine's transitions can be used directly with parked extra heads or with fixed finite tracks. The source description, however large, eventually fits $`n/32`$.

### Why the source is inside the promise

At length $`N+i`$ determine $N,i$ by a scan and counters. Record whether the word is below, equal to, or above the alternating cutoff in [equation (13)](shield.md#legal-replies-on-actual-words). Call the proposed missing-label computation on **just** $N,e$, otherwise using initialized blank work. The choices of its addresses depend only on these arguments and previous deterministic outputs. Keep the comparison, external input and $i$ separate. If a valid label $z$ is selected, accept by the nonstrict cutoff at $`i=z`$, and the strict cutoff elsewhere. Do not accept before selection.

On a given block the unbounded computation either never selects a valid label or selects one common label. Timing out through the CLOCK deadline can only remove accepting words. Thus at most one high is possible, **even before** assuming any correctness, time bound or promise of termination for the proposed routine. It must therefore meet its guarantee on this source. For all sufficiently large blocks the computation finishes through every source deadline, because besides the fixed entry cost it takes

```math
 O(N(n+1)^{O(1)})+o(N^{9/8})=o(N^{9/8}).
 \qquad (24)
```

The strict cutoff is then just below $`2/3`$, and the nonstrict cutoff is above it by rounding. The omitted label $z$ is high, contradicting the cover guarantee. The same argument could use zero and one in place of the strict and nonstrict fractions. This is an obstruction to producing a short cover on the specified time scale. A decision output may include any intermediate labels and need not supply a short cover at all.

[Addresses.lean](Addresses.lean) checks the union charge, packing, readout given the guaranteed bits, the one-high implication, omission and halving arithmetic. The tape constructions and asymptotic bounds are hand arguments. The remaining positive test is a uniform method for obtaining the needed addresses within the **pooled** deadline. Their small number in (21) alone supplies no such method.
