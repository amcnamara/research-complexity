# When one delayed decision does force work during the scan

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Candidate tradeoff, hand proof

An end test that can recover any one of the online answers need not force the machine to pay for all of them. A sufficient extra hypothesis is that many answers are **already determined near the head**. The following bound charges the actual scan even if a separate computation to decode each local view would be very slow. It also gives an alternative physical cost when the views are ambiguous.

## What must be determined

Use the [one-head conventions and power-of-two pattern](deadlines.md) with $`2\le m\le n`$ powers of two and independent fair $x$. Use one fixed deterministic machine that processes all $n$ data bits in order and advances past the last. It may be a one-bit decider. There is **no** online output requirement. The pattern, lengths and initial work configuration can be known in the analysis and fixed independently of $x$. No other readable state or clock is available.

Let $`C_i`$ be the configuration reached just after leaving $`x_i`$, **before** inspecting the next symbol. Let $P$ count only transitions with the input head on the data, including all stays and advances, excluding the header and everything after leaving the last bit. Thus $`P\ge n`$. At $`C_i`$ give an observer the control state, absolute work-head position and all symbols within distance $r$ of that head. Give the observer $i$ and the fixed parameters too. Define $`\rho_i(x)`$ to be the smallest nonnegative integer $r$ for which all prefixes of length $`i+1`$ producing this same view agree on $`y_i`$. Use infinity if no such radius exists. This is a property of the actual representation, with arbitrary copies and intermediate encodings allowed. It can be computed by finite replay of all prefixes, with no efficiency claim.

Write $`L_i=\log^+(m/(1+\rho_i))`$, interpreted as zero for infinite radius. Then

```math
\mathbb E P=\Omega\!\left(n+\sum_{i=0}^{n-1}\mathbb E L_i\right).
\qquad (4)
```

The constant depends only on the machine. In particular, if a fixed positive fraction of random input and uniform index pairs has $`1+\rho_i\le m^{1-\epsilon}`$ for fixed $`\epsilon\gt0`$, the actual scan costs $`\Omega(n\log m)`$ in expectation. This implication needs no bound on the running time **after** the data.

## A consequence for an actual terminal probe

Suppose for each $i$ a common legal suffix $`z_i`$ after any prefix of length $`i+1`$ makes the decision equal to $`y_i`$. It may include fixed padding to preserve total length. Then each $`\rho_i`$ is finite since complete equal configurations have equal decisions and there are finitely many prefixes. For $`\rho_i\gt0`$, compare the actual prefix with one agreeing through radius $`\rho_i-1`$ and having a different answer. On suffix $`z_i`$ the executions agree until some probe outside that neighborhood. Otherwise all observations and the decision would agree. **Both** must travel at least $`\rho_i`$ cells from the common head position. This conclusion still holds if the machine is allowed to linger, duplicate data or defer work past the input end.

For example, suppose $`\mathbb E P=O(n)`$. For a uniform index independent of the data, (4) gives $`\mathbb E L_i=O(1)`$. By Markov's inequality at least half the pairs have $`1+\rho_i\ge c m`$ for some fixed $`c\gt0`$. On those actual prefixes the corresponding suffix forces travel of order $m$ for large $m$. These are **alternative endings**. Their individual costs do not sum to a lower bound for a single completed word. The [late selector](selector.md) exhibits this distinction.

In the unannounced-stop version take $`z_i`$ to be just the end marker. This presumes all these shorter words are legal and the machine has no advance length information that distinguishes them. Let $`\tau`$ be the mean number of steps from $`C_i`$ through the final answer on stopping there, averaged over the data and an independent uniform index. Since this time dominates the required travel, convexity of the positive part of the negative logarithm in (4) gives

```math
\mathbb E P=\Omega\!\left(n\left(1+\log^+\frac{m}{1+\tau}\right)\right).
```

Thus even a **mean** bound on termination time can transfer the charge without executing a sequence of resets. At a prescribed length only, a family of legal continuations or another recovery argument would be required.

## Proof of (4)

### Recover the locally forced answers

Use all dyadic sibling pairs $U',V'$ of equal length $h$ in the input tree with $`1\le h\le m/2`$. Below, $U,V$ are the intervals of work cells probed in those two halves. Write $`c=|U\cap V|`$ and $s$ for their total steps. Set

```math
r_h=\left\lfloor h^2/m\right\rfloor,\qquad
I=U\cap\big(V+[-r_h-1,r_h+1]\big).
```

Fix the data outside $U'$. The $h$ right answers have conditional entropy $h$ by the unit upper triangular matrix in [the online argument](deadlines.md#which-bits-have-to-cross), also for $`h=1`$. Send the state and head displacement at entry to $V'$ as there, and patch the pre-left tape with the symbols at that entry on the interval $I$. Encode its endpoints relative to the head at entry to $U'$, or an empty flag. They lie in $U$ whenever present, so the same signed quotient and remainder code costs $`O(1+\log_2 h+s/h)`$ for positions and control. At most $`c+2(r_h+1)`$ symbols are sent.

The decoder simulates the actual right half starting from this patch. Every actual probe in $V$ is correct by induction. At each right index $i$, the post-advance head is at distance at most one from $V$. Its full radius $`r_h`$ view is therefore correct as well. In particular, an unprobed cell in this neighborhood changed by the left half is covered by the enlarged patch. Later right writes have not yet occurred when the decoder inspects the view.

Enumerate **all** prefixes of the appropriate length and compare their views. If the answer is unique, read it off. For every ambiguous view append one literal answer bit to the message in index order. Send their count using $`\lceil\log_2(h+1)\rceil`$ bits. The resulting message is prefix-free. The decoder's enumeration is part of the entropy proof and gives no free operation to the machine. Subtracting the expected number of appended bits from the entropy bound gives

```math
\mathbb E\sum_{i\in V'} {\bf 1}\{\rho_i\le r_h\}
\ \le\ C\,\mathbb E[1+\log_2 h+s/h+c+r_h].
\qquad (5)
```

In particular, no continuation is run on the charged tape to obtain (5). Determinism is used to reconstruct the state before $U'$ from just the preceding data. A nondeterministic choice made in anticipation of later bits breaks this reconstruction.

### Sum on the real run

As in [the probe accounting](deadlines.md#why-this-is-time-on-a-single-run), $`\sum c\le P`$ by unique consecutive probes of a cell, $`\sum s/h\le 2P`$ by disjointness within each scale and the geometric sum, and the fixed overhead totals $`O(n)`$. The extra cells in the enlarged intervals cost only

```math
\sum_h\frac{n}{2h}r_h
\ \le\ \frac{n}{2m}\sum_{h=1,2,4,\ldots,m/2} h
\ \lt\ n/2 .
```

Thus the sum of the left sides of (5) is $`O(\mathbb E P)`$. This charges overlap only on the one actual execution, counting the extra neighborhoods separately.

### Allow the radius to depend on the index and the data

Put $`p=\log_2 m`$. Number scales by $`j=1,\ldots,p`$, with $`h=m/2^j`$. An index belongs to the right half precisely when the $j$-th most significant bit of its residue modulo $m$ is one. Let $`w_i(k)`$ count ones in the first $k$ such bits. For each word, put $`k_i=\lfloor L_i/2\rfloor`$. At each $`1\le j\le k_i`$ we have $`h^2/m=m/4^j\ge 1+\rho_i`$. Hence index $i$ contributes at least $`w_i(k_i)`$ to the count before taking expectations.

One cannot assume that these selected digits remain unbiased. Instead put $`a_i=\max_{0\le k\le p}(k/4-w_i(k))`$. Across the **full** set of indices each residue occurs equally often. Taking a sum in place of a maximum gives

```math
\frac1n\sum_i 2^{a_i}
\ \le\ \sum_{k=0}^{p} 2^{k/4}\frac1n\sum_i 2^{-w_i(k)}
\ =\ \sum_{k=0}^{p}(2^{1/4}\cdot 3/4)^k
\ =\ O(1).
```

The equality uses the uniform $k$-bit prefixes of the residues. The ratio is below one. Consequently $`\sum_i a_i=O(n)`$ by concavity of the logarithm. For **every** choice of the radii,

```math
\sum_i w_i(k_i)\ \ge\ \sum_i (L_i/8-1/4-a_i).
```

Combine the last inequality with the sum of (5), take expectations and use $`P\ge n`$. This proves (4).

### Finite check of adaptive selection in Lean

[Prefixes.lean](Prefixes.lean) gives a second proof of the selection step with an explicit additive constant. On one complete block of $`m=2^p`$ indices, assign **any** allowed prefix length to each $p$-bit index. The theorem `TapeOnline.selectedPrefixes` gives

```math
\sum_i k_i\le 4\sum_i w_i(k_i)+6m.
```

It reads pairs of bits and bounds the exponential moment of a counter that adds one for two zeroes and subtracts one down to zero for each other pair. Apply the theorem separately in each block and for each word, so choices may differ between blocks. This suffices in place of the geometric calculation. From `lean/` run the following command.

```sh
$HOME/.elan/bin/lean -t 0 -DwarningAsError=true ../programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online/Prefixes.lean
```

The pinned Lean 4.19.0 check reports only `propext` and `Quot.sound`. It does not formalize machines, entropy, the assignment of scales, or (4) itself.

## Boundary

The argument concerns this binary convolution stream, with a single deterministic prefix for all futures. An arbitrary Boolean decision does not supply the labels, their conditional entropy, or local determination. A free transition table with exponentially many control states violates the fixed-control premise. Prefix information stored far from the head may escape (4) while remaining usable in a single later sweep. To import the argument one needs compatible labels with a conditional entropy bound and either a local determination guarantee or a separate way to charge the distant probes on the **same** completion.
