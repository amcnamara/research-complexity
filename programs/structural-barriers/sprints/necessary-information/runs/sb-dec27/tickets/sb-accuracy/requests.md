# Pricing the request itself

Under the [same pointwise guarantee and costs](accuracy.md), **four addresses at error $1/3$ need exactly two observer bits for sufficiently large tables**. Ask which half contains the selected position, then serve a random position within that half. The first bit chooses the half. The second returns the answer for a match or a fair bit for a miss. This succeeds with probability $3/4$ on each input. The reader always sends just $n$ bits.

## A cap on early observer bits

Write $F(k,h,s)$ for the order function in [the cost law](accuracy.md#cost-law), equal to one for $s\le1$ and to $M$ in (1) otherwise. Here $s=k\rho$. Fix $0\le r\le\ell$. If the observer can send up to $r$ bits before the hint, the minimum **total** observer cost is

```math
\Theta_k\!\left(F(k,h,s/2^r)\right).
\qquad (8)
```

The same order holds if the request must have length exactly $r$. In particular the stated crossover widths apply after rescaling $s$. The constants are uniform in the accuracy.

**Upper bound.** Send the first $r$ selector bits. Both parties can now restrict attention to the indicated $`k/2^r`$ positions. Use the fixed-hint protocol on those positions. Its success proof holds for every fixed selector and table. The residual selector costs $\ell-r$ bits where needed. If one position remains, send its address and return the bit exactly. This spends $r$ plus the fixed-hint reply length at scaled target $`s/2^r`$. The additive cost is bounded for fixed $k$.

**Lower bound.** Guess the padded request uniformly in public, independently of the original coins. Have the reader send the corresponding hint, using defaults for impossible transcripts. The observer checks the guess and returns one flag plus the usual reply, padding to the maximum. On a miss the reader uses an independent fair bit. Conditional on *each* input and original seed, the guess matches with probability $`2^{-r}`$. Thus the pointwise bias is at least $`\rho/2^r`$. With total observer budget $q$ the simulation costs at most $q+1$ observer bits. The fixed-hint converse applies at $`s/2^r`$, and $q\ge1$ absorbs the flag. This covers requests depending on all table bits. If lengths vary, the public binary tree determines the end of the request from its bits and the public coins. Pad unused early slots with zeros.

## More turns cannot improve the eventual constant

For fixed $k,\rho$, set $`b=\max\{0,\lceil\log_2(k\rho)\rceil\}`$. For all sufficiently large $h$, the least total observer cost with an optional request satisfies

```math
q_R=1+b.
\qquad (9)
```

This equality even allows arbitrary public binary communication trees with a silent supplier, at most $n$ reader bits, and every control decision charged as in the [original order model](https://github.com/amcnamara/research-complexity/blob/4d3c05be3b3055a801534dd30cd2d3073de72649/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-order/order.md). The upper bound uses the first $b$ selector bits as a single request. Serving one uniform remaining position gives bias $`2^b/k\ge\rho`$ with just one further observer bit.

For the converse, suppose a tree uses at most $q\ge1$ observer bits. After a leaf append dummy zero observer bits so that the count is exactly $q$, retaining the reader output. Fix the seed and use defaults and public caps on impossible paths. Guess the first $q-1$ observer bits uniformly. The reader simulates up to the last observer node using these guesses, sends its ordered string of reader bits padded to $n$, and retains the simulated state. The observer can replay this prefix by following the tree using that string and its own input. Return a mismatch flag and the last observer bit, filling unused slots arbitrarily. On a match the reader can compute any remaining reader-only suffix locally. On a mismatch it guesses fairly.

By induction up to the first discrepancy, the two simulations and the true path coincide while the guesses agree. Exactly one guess string matches, including the required padding. Consequently

```math
q_F(k,h,\rho/2^{q-1})\le2,
\qquad (10)
```

where the third argument of $q_F$ is the bias. A zero-bit observer is impossible. If $b\ge1$ and $q\le b$, then $`s/2^{q-1}\ge s/2^{b-1}\gt1`$. At fixed accuracy (1) makes the left side diverge, proving (9). In the four-address example $b=1$. For two addresses at the same error $b=0$, so one bit suffices in either order for every $h$.

For moving accuracy, (6) at $d=2$ and (10) imply $`s/2^{q-1}\le1+O_k(h^{-1/2})`$. This leaves an integer-cost question in a vanishing interval above powers of two. The uniform order bounds (1) and (8) do not require choosing between neighboring constants there. These simulations concern communication with free local computation. They do not charge reads of the table or extend to an active supplier.

The request simulations are hand proofs. A cyclic shift sampled with fair bits can replace the public permutation in either upper bound because each individual position has uniform rank.
