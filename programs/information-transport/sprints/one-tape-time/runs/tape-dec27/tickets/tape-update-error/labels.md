# A sublinear change count with two-sided error on the full domain

**UPDATE · candidate counterexample.** The constant-error claim is false. At threshold $`S=n^2`$, one fixed machine can answer every truth table with error at most $`1/4`$ per input. On the prescribed YES word $X$ it accepts surely, on **every** coin outcome using only

```math
W=O\!\left(2^{5n/8}\,\mathrm{poly}(n)\right),\qquad N=2^n .
\qquad (1)
```

Here $W$ counts transitions actually altering a work symbol, including restorations. This bounds the expectation on that word. In fact for any fixed $`\varepsilon,\delta\gt0`$, with a fixed table allowed to depend on them, error at most $`\varepsilon`$ is possible with $`W=O(N^{1/2+\delta})`$ there.

Use the [same word, gate costs and tape model](../tape-update-rewrites/rewrites.md) at `605d92b8b1945a8719f9a3c55f83373006c5dfaa`. The work line is blank at the start. There is one work head, a separate one-way pausable input with permanent marker, independent fresh local fair coins and one verdict. There is no length advice, clock, position signal or reset. For clarity use any total exact decision procedure on a stored finite string as fallback. Its existence follows from decidability for a finite gate catalogue. The construction below only wraps it. Give any total behavior, say rejection, outside the specified lengths.

The obstacle for a cheap test of $X$ is deciding the original problem after the test fails. We keep **the raw bits of the current comparison** until that comparison has passed. Detecting the first differing piece is enough to reconstruct the whole consumed prefix. The comparison pieces have constant size, so this uses finite control.

## Groups and labels

For a candidate parameter $n$, write

```math
s=\lceil\log_2 n\rceil,\quad b=2^s,\quad r=n-s,\quad
h=8\lfloor n/16\rfloor,\quad \ell=r-h .
```

Use the special procedure for $`n\ge64`$. A row of $X$ is the $r$-bit index followed by $`b-r`$ zeros. The high $h$ bits of this index form a group number $u$. In each group the low $`\ell`$ bits run through all values in order. Put

```math
G=2^h,\qquad B=b2^\ell=2^{n-h},\qquad t=h/8.
```

There are $G$ groups of $B$ input bits each. A multiplexer selecting one of the high address bits or zero by the column index has cost at most $`8n`$, so the prescribed word is YES.

Generate independent uniform two-bit colors for all 256 possible eight-bit strings using 512 fair tosses. Keep this table $C$ in finite control. The same colors are used throughout the computation. Split the high field $u$ into $t$ consecutive bytes and write $`c(u)`$ for the vector of their colors. Its length varies with $n$, so this vector lives on tape. The number of possible color vectors is

```math
T=4^t=2^{h/4}.
```

For each such vector $v$ prepare one delimited list. It contains a record for each low field in increasing order. Each record consists of the $t$ colors of $v$ as individual tagged symbols, the literal low field and the literal padding zeros. Field and record boundaries are marked statically. Use one dedicated temporary flag track. The length of each list is $`O(B)`$. All groups with the same vector reuse that list.

## Entering without a length signal

Let $a$ be the number of input bits through the first one. For a prescribed word it equals $`b+r`$, so $`b\lt a\le2b`$. As in the [earlier length control](../tape-update-rewrites/controls.md#an-accepting-path-with-sublinear-total-changes), derive

```math
b=2^{\lfloor\log_2(a-1)\rfloor},\quad
r=a-b,\quad n=r+\log_2 b .
```

Count through that one in unary. Use fallback on a missing one, $`a\lt2`$, failed parameter checks or small $n$. Recover the observed prefix exactly from the tally and whether the one appeared. Check the defining equations above, including the power-of-two rounding for $b$.

**Copy the first group literally before any large setup.** We have already read only the $a$ bits described by the tally, fewer than $B$ for the retained candidates. Write them out and append the remaining input through the first $B$ bits or the marker, whichever comes first. A moving binary counter of $`O(n)`$ bits just beyond the copy can count down, shifting by one position per append. This costs $`\mathrm{poly}(n)`$ changes per bit. If the input stops short, use the copy for fallback. Otherwise check the copy against prescribed group zero. Generate the expected fields in scratch and use a moving cursor flag for the copied word. This also uses $`O(B\,\mathrm{poly}(n))`$ changes. On a mismatch use the copy and the rest of the input for fallback.

This gate ensures that a candidate much larger than the real input does not trigger a large construction. If the physical input length is $m$, then $`n=O(a)=O(m)`$ whenever the tally succeeds. Only polynomial work in $m$ has been used so far. Upon passing this test we have $`m\ge B\ge2^{n/2}`$, hence $`2^n\le m^2`$.

## One-head access and recovery

Build the lists in order to one side of the scratch area. Nested binary counters give the vector, low field and field position. An end flag identifies where to append. A shuttle from scratch to the flag writes the next symbol and advances the flag. The return follows delimiters without changing the intervening cells. Building all lists this way costs $`O(TB\,\mathrm{poly}(n))`$ changes. All tracks and the symbol types are fixed across lengths.

For each $`u=1,\ldots,G-1`$ store $u$ in scratch, compute its vector and select the corresponding list. Treat the vector as a base-four index. Put a flag at list zero and use a scratch countdown. To advance the flag, find it by a scan, clear it and mark the next header by a read-only scan between the two headers. Return to scratch and update the countdown. Remove the last flag when starting the selected scan. At most $`O(T\,\mathrm{poly}(n))`$ changes suffice per group. The number of **cells crossed** in this procedure can be much larger.

Scan that list once, without any changes on the matching path. At each color token keep the work head still while reading up to eight input bits into finite control. Compare the color of the resulting byte with the token. At a literal token compare one input bit directly. Advance the work head only as the list requires. The end delimiter permits a read-only return to scratch for the next group. There is no counter to increment per row. On finishing the final group accept if the marker is present.

At any failure, including a partial byte at the marker, stop the comparison. Mark the current token and keep the raw consumed part of this token in control. With the input paused, the group number and a scan from the header to the marked token identify the candidate prefix ending just **before** this token. Reconstruct that prefix of $X$, append the actual buffered bits and copy the remaining input literally. This can be done with ordinary counters, flags and scans on the same tape. If extra input follows the final group, take the candidate prefix to be the whole prescribed word and append that extra input. Run fallback on the reconstructed word. The possibly expensive reconstruction never occurs on $X$. It takes polynomial work in $m$ after the first-group test, and the reconstructed length is always the true input length, even if an earlier color collision occurred.

## Soundness and completeness

Fix any physical input **before** sampling the colors. The candidate parameters and the result of the first-group test are color independent. If the input passes that test but is not the prescribed word for those parameters, consider the first comparison token with differing raw data, including a premature end or an extra tail. This token and the two strings compared there are fixed independently of the colors. Every previous comparison passes for every color table, and every previous raw bit is correct. Different choices of list can affect travel time without changing this statement.

Length failures and literal mismatches are detected surely. A different complete byte has probability exactly $`1/4`$ of getting the expected color. On detection the reconstructed word is exactly the original, since all preceding data agreed and the differing token itself was buffered. Even if every collision of this first unequal byte leads to a wrong verdict, the per-input error is at most $`1/4`$. There is no union over tokens. The proof works for other YES tables as well as for NO tables. It does not require correctness of a fixed coloring on all inputs. All paths halt when the fallback is total.

## Costs and the time comparison

On $X$ the number of changes is bounded by

```math
O\!\left((B+TB+GT)\,\mathrm{poly}(n)\right).
```

Here $`h=n/2+O(1)`$, giving (1). This counts setup, counters, every flag update, and all revisits that actually alter symbols. Every step before fallback, including stays and travel, fits a polynomial in the physical length on every path. For example each of the shuttles above crosses at most the whole layout of polynomial length. Repeating the scans a polynomial number of times suffices.

For the general constants choose a fixed color width $c$ with $`2^{-c}\le\varepsilon`$ and a fixed chunk width $k$ with $`c/(2k)\lt\delta`$. Replace $h$ by $`k\lfloor n/(2k)\rfloor`$, and $T$ by $`2^{ch/k}`$. Raise the small-length cutoff as needed. The finite color table, fixed control and alphabet can depend on $c$ and $k$. The new exponent before polynomial factors in $n$ is $`1/2+c/(2k)`$.

**Polynomial time on every input.** The unconditional construction uses arbitrary fallback time. If a bounded-error polynomial-time recognizer for the full problem in the question exists, this modification can preserve polynomial time with a possibly larger degree. On fallback run that recognizer independently a fixed number of times on the stored string, reducing its error below $`1/12`$ by majority. Use fresh coins independent of the comparison. Delimited work regions and moving cursor marks simulate the input and work heads on the one physical tape with polynomial overhead. This cost is confined to fallback. A union bound gives total error at most $`1/4+1/12=1/3`$. Thus a polynomial cap alone would give no such change lower bound in any nonempty class allowing arbitrary fixed polynomial degrees. No unconditional polynomial-time full recognizer or preservation of a specified small degree is asserted.
