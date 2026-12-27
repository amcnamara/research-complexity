# How many inclusive descriptions suffice?

Use the fixed oracle, machine $W$ and blocks of the [separation](exact.md). The question here concerns an **additional** service that returns the true inclusive answer to a description and a unary bound, taking one step after both have been written. The reduction also retains ordinary membership access to $A$. This is more generous than paying to write the canonical padded address.

A reduction is one deterministic procedure correct on all unary inputs of this slice, with polynomial total work including all writes. Let $`D_k`$ be the number of distinct descriptions asked of the additional service on the actual runs over $`N\le n\lt 2N`$, $`N=2^k`$. Let $`B_k`$ be the maximum such bound, with zero for no calls. Target descriptions can be chosen adaptively. Count the union of the descriptions across this interval, not the number of executions or calls.

For every such reduction, for all sufficiently large $k$,

```math
D_k\,\lceil\log_2(B_k+2)\rceil \ \ge\ N-O(k^2).
```

In particular it needs $`\Omega(N/\log N)`$ different descriptions. For every fixed positive rational $d$ there is a reduction with $`B_k=O(N^d)`$ and

```math
D_k\le (1+o(1))\,\frac{N}{dk}.
```

Thus even the leading factor for that bound scale is attained. Neither a production algorithm for a time degree nor a computable list of reachable targets is assumed.

## Lower bound with direct membership

Apply the second test in the [recursive construction](exact.md#two-tests-on-the-same-table). Any polynomial time on this slice fits within $`R/N=2^{k^2-k}`$ per input eventually. All $N$ answers are correct. Hence the truthful string must take more than $N-4k$ bits.

Suppose the actual polynomial runtime is at most $`N^a`$ for large $k$ for some fixed $a$. In the coded part of ordinary membership there are $`O_a(k)`$ reachable descriptions, since $`2^{|M|}\le \log_2(N^a)`$. Each threshold needs $`O_a(k)`$ bits. The two unary widths cost $`O_a(k)`$ as well. For the additional service the exact charge in the string is one field of width $`\lceil\log_2(B_k+2)\rceil`$ for each distinct description. This proves the bound. The string need not describe the targets or the words at which hits occur. The adaptive simulation recovers the former, and the counting lemma already pays for the latter.

In particular a finite set of inclusive targets cannot help even in the presence of direct membership. One can also see this weaker consequence without the second test. Hardwire one first time or an emptiness flag per target, and answer arbitrarily on targets outside that finite set. Induction on the actual computations eliminates the additional calls, contradicting the direct lower bound. This uses the finite-range observation of [SYNTH](../logic-synth/queries.md#which-queries-preserve-the-comparison) at `2d2007f1d19360a774cab8338d975a820f031717`, now with a hard oracle slice and the direct interface left available.

## Packing a group into one threshold

For a single time $n$, changing the description makes one query easy. For example, hardwire the row $x$ corresponding to $n$ into a machine which asks $`0xy`$ for a guessed $y$ and accepts only on yes. More generally, an exact-time test can be isolated for any fixed source by adding a count up to $n$ in the finite control and allowing only an accepting halt at that count. The initial state handles zero. Both transformations vary the description with the input.

For the sharp upper bound, group consecutive $k$-bit rows in groups of $`g=\max(1,\lfloor dk\rfloor)`$, truncating the last group. There are $`\lceil N/g\rceil`$ groups. Use the following single target code for each group, shared by all its rows. The code is effectively produced from $k$ and the group index, without any oracle answers. Let the group have $h$ rows, in a fixed order. Treat its true bits as an integer $`v_*`$ with the first bit least significant.

1. Guess a mask $v$ of $h$ bits. For each one, guess a payload and check membership of the corresponding raw word, rejecting on no. A zero makes no claim. Thus successful masks are exactly the submasks of $`v_*`$.
2. On a separate ordinary tape prepare $h$ low-bit-first digits of $`z=2^h-1-v`$ with the low cell tagged and a sentinel after the last digit. Keep all successful branches on the same schedule up to the countdown. An explicit implementation uses finite-control chains, one per row. Choose a flag in one transition while writing its complement to the next cell. A one uses $L$ transitions to write the raw word and one to query. The known prefix and row are hardwired, and each unknown payload bit is written on its own guessing transition. A zero idles for $L+1$ transitions. Write the sentinel, rewind and enter the countdown. The code size and this common setup time $P$ are polynomial in $k$ for fixed $d$. The query tape clears on every reply.
3. Run the countdown of the [exact clock](exact.md#one-source-with-an-exact-clock) with width $h$, without the compensating unary delay. Its cost is

```math
F_h(z)=4z-2\,\mathrm{popcount}(z)+h+1 .
```

It strictly increases with $z$, since one additional positive value requires another decrement. All halts counted here are legal. The earliest acceptance is at $`P+F_h(2^h-1-v_*)`$. Indeed the all-zero mask always passes, all passing masks are at most $`v_*`$ numerically, and $`v_*`$ itself passes. The construction never tests that a guessed zero is a true negative.

Use binary search at bounds $`P+F_h(j)`$ on that one description to recover the least index giving yes. This uses at most $h$ answers and determines the requested bit. The largest bound is $`O_d(\mathrm{poly}(k)+2^h)=O_d(N^d)`$. Writing every code and unary bound takes polynomial total time. The finitely many small sizes below the construction's start can be answered directly. This proves the matching upper bound. Each queried target here has one threshold. Repeated calls locate it without revealing additional accepting times.

The affordable additional service is essential to this upper bound. Literally substituting the positive inspector for $A$ charges a description-dependent prefix. Even a machine specifying just one long row can be far beyond a polynomial address budget. The lower bound covers all deterministic use of membership, including attempts to avoid that particular implementation.

## A binary consequence

On binary $k$-bit inputs $x$ with $`k\ge K`$, consider the language given by the row bits. Guessing $`k^2`$ bits and asking the raw question takes quadratic time on a fixed multitape machine, with at most one accepting choice sequence per input. On shorter inputs reject. A deterministic $`2^{O(k)}`$-time oracle algorithm for this language would give a polynomial-time exact inspector for $W$ by converting the unary time to its binary form $1x$. Consequently $`\mathrm E^A\ne\mathrm{NE}^A`$ in the charged oracle model. This follows directly from the construction, without assuming a general relativization of an exact-time characterization. Nothing here separates the ordinary classes.
