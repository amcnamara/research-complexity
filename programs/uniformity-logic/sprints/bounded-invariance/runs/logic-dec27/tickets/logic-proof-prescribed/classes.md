# Exactly which computations does prescribed size capture?

Let $Q$ mean that the [specified graph problem](tail.md) has one deterministic algorithm running in polynomial time in unary size for every fixed sentence. In the language statements take all binary strings at each length, with leading zeros allowed. Use linear-exponent $`\mathrm E`$ and $`\mathrm{NE}`$. Every time bound below includes preparing inputs, writing queries and producing outputs.

## One sentence suffices

The following conditions are equivalent.

1. $Q$.
2. For **each** fixed sentence, there exists a polynomial-time algorithm for its unary slice. No effective selection is assumed.
3. For **one specific** fixed sentence $`\theta_*`$ constructed below, its unary slice is in $`\mathrm P`$.
4. Every $`\mathrm{NE}`$ language that is a final lexicographic interval at each length belongs to $`\mathrm E`$. This is condition $`(\ast)`$ in [the upper bound](tail.md#a-smaller-sufficient-hypothesis).
5. For every $`L\in\mathrm{NE}`$, a deterministic algorithm given $`1^k`$ computes its first accepted $k$-bit word, or reports none, in time $`2^{O(k+1)}`$.

The first two implications are immediate. For the third, use a **fixed** universal nondeterministic language $U$. Index machines by positive integers $e$ by giving a machine code and arbitrary ignored padding after its self-delimiting end, encoded as an integer with a leading one. At input length $a\gt0$ recover $e,k$ by

```math
 a=2^e(2k+1).
```

Reject if the valuation or code is invalid, $k=0$, or any bit after the first $k$ is nonzero. Simulate the recovered machine on the first $k$ bits for at most $`2^a`$ transitions. The decoding and universal simulation take polynomial time in $`a+2^a`$, so $`U\in\mathrm{NE}`$. Use [the construction](price.md#statement) once for $U$, taking $`\theta_*=\theta_U`$.

For any $`L\in\mathrm{NE}`$ choose a padded index $e$ for its machine large enough that the allotted transitions dominate its full clock at all positive $k$. On $x$ of length $k$ query the fixed slice at the graph size for $`x0^{a-k}`$ in (1). Exactly one machine index and one data length are possible at that $a$. The answer says

```math
 \exists y\in L,\quad |y|=k,\quad y\le_{\rm lex}x .
```

Indeed only zero suffixes are valid and appending the suffix preserves order. All stretching and unary writing cost $`2^{O_L(k+1)}`$ because $e$ is fixed and the graph length in bits is linear in $a$. Polynomial time on this one slice thus gives an $`\mathrm E`$ algorithm for the displayed test. At length zero one answer can be fixed separately. For final intervals this test is membership. This proves condition 4.

Conversely the displayed test itself defines a final interval at each length for **any** $`L\in\mathrm{NE}`$ and lies in $`\mathrm{NE}`$ by guessing $y$. Given condition 4 first test the last word, then use at most $k$ binary search steps to find the left endpoint of a nonempty interval. This proves condition 5. Comparing with the first word gives condition 4 from 5. The [stretched upper bound](tail.md#a-smaller-sufficient-hypothesis) gives condition 1 from 4, with an effective finite treatment of the exceptional sizes. This last step uses one deterministic decider for one language. It avoids having to select separate algorithms for the sentences.

In particular $`\mathrm E=\mathrm{NE}`$ suffices by [uniform evaluation](tail.md#consequence-and-direct-upper-bound). Under $Q$ the bit width of the first success can encode an input **length**. The location of that success within the block can encode an entire extremal word of that length.

## The exact unary restriction

Here is another equivalent form of $Q$. Consider a fixed nondeterministic polynomial-time transducer on a unary input of length $N$. It may fail on a branch. Each successful output is a nonnegative integer written in $`O(\log(N+2))`$ bits. Ask for the minimum successful value or a separate absence flag. For every such transducer, require deterministic polynomial-time computation of this function **on the inputs with $`N=2^k`$ only**. One can return a default off these lengths.

- Given this assertion and $`L\in\mathrm{NE}`$, on $`1^{2^k}`$ guess a $k$-bit word, run its nondeterministic test and output its value on success. The clock is polynomial in the unary length. Condition 5 follows by writing the input, computing the result and restoring leading zeros.
- For the other direction choose a constant integer $b\ge1$ making $`m=b(k+1)`$ bits sufficient at $`N=2^k`$. An $`\mathrm{NE}`$ language at lengths $m$ of this form guesses a transducer branch on that unary input and checks that its successful value equals the presented word's value. Reject elsewhere. The reconstruction, generation and comparison all cost $`2^{O(m)}`$. Apply condition 5 at $m$. Deterministic time $`2^{O(m)}`$ is polynomial in $N$.

This is a restriction on **both** the unary lengths and the number of output bits. By contrast, even just testing nonemptiness at **all** unary lengths for all polynomial-time nondeterministic machines is equivalent to $`\mathrm E=\mathrm{NE}`$. Encode an arbitrary word $x$ by a unary length with binary writing $1x$. The inverse writes $x$ and runs its exponential test in polynomial unary time. The converse changes a unary instance to canonical binary, regenerating the unary input in linear-exponent time. This is the classical tally comparison. See [source comparisons](sources.md).

## Adaptive questions, with the whole output required

Equivalently, take a deterministic transducer on $`1^k`$ running in $`2^{O(k+1)}`$ time with at most $`O(k+1)`$ adaptive queries to a fixed language in $`\mathrm{NP}`$. Query strings may be exponentially long. Require **every** such function to be computable deterministically within the same time class with no oracle. Requiring just the full answer transcript suffices, since knowing it permits replay and output.

For one direction, use $k+1$ queries to find a first word as before. Each final-interval query has a fixed $`\mathrm{NE}`$ verifier on $k$ bits. Append a clock of $`2^{b(k+1)}`$ unary symbols after a self-delimited query, for a sufficient fixed $b$. A single $`\mathrm{NP}`$ language simulates the verifier for the stated number of steps. Malformed queries reject. Writing the clocks and processing the answers take $`2^{O(k+1)}`$ time.

For the converse take a clocked transducer as stated. On *all* answer paths impose its time and query limits, aborting a path if needed. Use a transcript of exactly $`b(k+1)`$ bits, zero after the actual questions, with a positive integer $b$ large enough. Call a transcript feasible if the computation finishes within the limits with these answers and correct padding, and every positive reply has an accepting certificate. No certification is demanded of a negative reply. The bitwise complements of feasible transcripts form a language in $`\mathrm{NE}`$. The length recovers $k$, the queries have $`2^{O(k+1)}`$ bits at most, and checking the polynomial-size certificates on all queries is still within $`2^{O(k+1)}`$. The true transcript is feasible. At the first differing bit no feasible transcript can have one against a true zero. Up to that point the generated query is identical, and the padding is forced once the machine stops. Hence the actual transcript is the greatest feasible one. Apply condition 5 to its complement, undo the complement and replay. This is the [optimization argument](sources.md) with the output and clock adjusted.

To see the precise scale on binary inputs $w$ of length $h$, put $k$ equal to the integer with binary writing $1w$. Then $`2^h\le k\lt 2^{h+1}`$ and every positive $k$ occurs. Equivalently the transducer condition on binary inputs uses

```math
 2^{O(2^h)}\ \text{time and } O(2^h)\ \text{adaptive NP queries},
```

and the simulation must still take $`2^{O(2^h)}`$ deterministic time. One can convert inputs in either direction within these bounds. The zero length for the unary transducer is a single special case.

This implies the corresponding collapse even for functions with $`2^{2^{O(h+1)}}`$ time and $`2^{O(h+1)}`$ queries, by first padding the binary input to length $`D(h+1)`$ for a large enough constant $D$. Recover the length by division by $D$, read the first $h$ bits, check zero padding and run the original transducer. In particular deterministic and nondeterministic double-exponential time with linear inner exponents then agree, by using one question with a unary clock. **The reverse padding argument is unavailable here.** A response taking $`2^{2^{O(h)}}`$ time at $`h=\lfloor\log_2 k\rfloor`$ can take $`2^{k^{O(1)}}`$ time, outside the required budget. Also a decision on a unary input alone need not return a whole transcript. Packing both $k$ and an arbitrary bit index into a unary length of order $`k^2`$ loses the clock. No converse from those weaker conclusions is used.
