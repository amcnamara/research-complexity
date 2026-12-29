# Changing the positions in the final interval

Consider any ordinary circuit on the full pair of prints, with all fan-out and unrestricted communication. Use the [unique domain and printed paths](paths.md). Write $`x_0,\ldots,x_t`$ for the true path including its sink. The circuit outputs polynomially many candidate left indices, each using $`O(m)`$ bits. Just one must be good. It need never reveal which, nor any earlier tests, nor even the right index $j$ in a bracket $`i\le t\lt j`$. Allow the other candidates to be entirely spurious.

Here are two separate requirements for goodness. In both, $`0\le i\le t`$. Each template needs **only one** of the following guarantees.

1. **Few continuations given the prefix.** For each length, $i$, $t$ and literal prefix $`x_0,\ldots,x_i`$, there is a fixed set of at most $`2^{b_m}`$ continuations, where $`b_m=o(N)`$ uniformly. For a good $i$ the genuine $`x_{i+1},\ldots,x_t`$ is in the set. These sets may be computationally unbounded. A continuation encoder with $`o(N)`$ bits and arbitrary fixed decoder suffices. Include in that budget any extra input-dependent choice of decoder, private summary, right position or side information beyond the stated data. Even $`O(m)`$ more bits, for example the sink word, do not change the conclusion.
2. **Efficient interior access.** A polynomial-size circuit can read the word at any requested $`i\lt k\lt t`$ for that candidate. It gets the candidate number, all state emitted by the selector, $k$ and **both full prints**. There is no requirement for other requests, even $`k=t`$. The reader must be a total circuit, so its size is bounded on all requests. This condition puts no limit on the number of distinct possible continuations.

**Theorem.** Polynomial total physical size for either task on all unique prints is equivalent to

```math
   \mathsf{PSPACE}\subseteq\mathsf{P/poly}. \qquad (1)
```

Necessity holds even if different good entries satisfy different alternatives, provided both verification interfaces are fixed (one family of sets and one reader). No verification of goodness by the circuit is required. For sufficiency one can implement the [earlier communication protocol](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/simulation.md#the-transcript) at $`O(m(1+\log\log(m+2)))`$ crossing producers. The statement concerns a requirement **in addition** to computing the colour. The colour alone on the adverse family is one pin.

## Why the earlier rule is included

For a genuine prefix, the earlier scheme counts ordered syntactic successor descriptions consistent with it. For adjacent checkpoints $`i,j`$, the fraction still consistent through $`j-1`$ exceeds $`2^{-m}`$. Since $`i\le t\lt j`$, the same is true through $t$. The distinct continuations through $t$ have disjoint mass. Thus there are at most $`2^m`$ heavy choices. The argument works with *any* conditional distribution for each prefix and even with arbitrary changes to the positioning rule, provided that the selected continuation has probability at least $`2^{-o(N)}`$ under one of $`2^{o(N)}`$ fixed priors. This test only concerns the last successful bracket. It does not demand a full orbit cover, a first drop, or a count field.

For the converse under (1), the earlier protocol computes its fields by polynomial-space local functions on the print half, public indices and transcript. Unroll polynomially many such bits in fixed send order. Charge the circuit for each local bit, each update and all decoding. The total is polynomial and the only crossing producers needed are the sent bits. The interior reader, if requested as well, can iterate $S$ in polynomial space given $k$. It can reside with the successor holder for the actual protocol. Neither (1) nor this converse supplies a uniform polynomial-time simulator.

## Extracting a list without recognizing the right entry

Fix a language in polynomial space. Use the tuple printer of [the construction](paths.md#copying-the-late-symbols) with a fixed colour, and choose $`\theta`$ uniformly among the $`q^M`$ arrays, independently of the tuple. Fix the tuple first. Then $`h,e,s,t`$ and all core path words are fixed.

For each $`i\lt s`$ all prefixes through $i$ coincide. The true continuations distinguish **every** array, since they contain all $q$ final principal pulse words. For this $i$ at most $`2^{b_m}`$ arrays allow the first guarantee. Union over all $`i\lt s`$, even if the selection saw the entire array and all mixed computation was shared. At most

```math
   2^m 2^{b_m}/q^M=2^{-\Omega(N)}
```

of the arrays admit any such early good choice. Here $`\log_2(q^M)=\Theta(N)`$ and $`m=o(N)`$. The estimate even permits the continuation sets to depend on this fixed tuple, so long as they are independent of the varying array. Thus with probability at least one half for every sufficiently large length, every candidate satisfying this guarantee has $`i\ge s`$, so the integer quotient from the construction recovers $a$.

For the second guarantee, if $`i\ge e`$ use the same quotient. Otherwise request

```math
    k=\max\{h,i+1\}.
```

Then $`i\lt k`$ and $`h\le k\le e\lt t`$. Read the held answer field. This alternative works for every array. The circuit need not know $e$ or $t$. Include both possible answers per index, interpreting unused or ill-formed results arbitrarily as $n$ bits. Pad to a power of two $`B=\mathrm{poly}(n)`$ entries. Even if deciding whether $i$ is good is intractable, this list contains the entire correct vector with probability at least one half **for each tuple**.

The distinction between the hypotheses matters. With unbounded time and full $P$, the sink word and $t$ suffice to read the entire path backwards. Information conditioned on $P$ can therefore be cheap. And an implementation producing just the final colour need never support indexing, even if an analysis discusses conceptual intermediate paths.

## Removing the list and randomness

This is a direct product argument. Compare [The Value of Help Bits in Randomized and Average-Case Complexity, Lemma 4](https://arxiv.org/pdf/1408.0499#page=5). Here are the details for arbitrary input distributions, including how queries are used.

Take any distribution on length-$n$ inputs. Draw $n$ independent samples from it and a uniformly random entry of the random list. Let $`p_i`$ be the probability of correctly answering the first $i$ samples together. Then $`p_0=1`$ and $`p_n\ge1/(2B)`$. For large $n$, $`2B(3/4)^n\lt1`$. Some $`1\le i\le n`$ must satisfy $`p_i\ge3p_{i-1}/4`$.

Place one fresh input at position $i$. Fill every other position with an independent sample with known label. Run the list generator once. If the selected entry is right on all earlier positions, output its bit at $i$. Otherwise use an independent fair bit. The success probability is

```math
 p_i+(1-p_{i-1})/2\ \ge\ 1/2+p_{i-1}/4\ \ge\ 1/2+1/(8B).
```

Fix the other samples, their labels, the entry, the array and fallback bit by averaging. For **any** input distribution, some circuit from the same finite library has advantage at least $`\delta=1/(8B)`$. The library consists only of choices of these constants and the position, with a common size bound. In particular no unknown label of the fresh input is supplied.

For completeness start with unit weights on all $`2^n`$ inputs. Repeatedly choose a circuit for the distribution proportional to the current weights and multiply the weight on each input by $`\exp(-\delta v)`$, where $`v=1`$ for correct and $`v=-1`$ for incorrect. For $`0\le\delta\le1`$ the multiplier is at most $`1-\delta v+\delta^2`$ by the exponential series. The sum shrinks by a factor at most $`1-\delta^2`$. After more than $`n\ln(2)/\delta^2`$ choices the sum is below one, so every input has a strict correct majority. The choices need only exist nonuniformly. Finitely many small lengths can be tabulated.

**Gate accounting.** Let $A$ bound the selector size, $H$ one reader size, $J$ the tuple printer size, all including output wiring if desired. If no reader is promised omit it. One library circuit needs at most one printer and selector, $B$ reader copies, and $`O(B(m+n)^3)`$ additional gates. This covers saturated arithmetic on $`O(m+n)`$ bits, division by a fixed period, trace selection even by a full scan, prefix comparisons and extraction. Truncate or pad out-of-range requests to fixed widths. With $`u=O(nB^2)`$ choices, the total is at most

```math
 O\big(u(J+A+BH+B(m+n)^3)+u^2\big)
```

using even a quadratic majority. Hardwired samples and arrays are polynomial length per choice. Physical sharing is allowed everywhere. The bound even permits paying for every duplicate. If calls in these circuits are made through a legal promise interface on every executed branch, choosing constants and taking majorities preserves that property. There is no need to recognize invalid positions using another call.

[Lists.lean](Lists.lean) checks the prefix and advantage inequalities after clearing denominators. The probability and majority argument, the print construction and the circuit implications are hand proofs.
