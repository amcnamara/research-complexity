# One gap bit at a superlinear deadline suffices for the rate

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Table construction](table.md) · [Checks and scope](checks.md) · candidate

**Yes, with smaller positive exponents allowed.** The two statements about fractions are equivalent on their own. Only the application to the balanced spectrum uses a graph premise and the [earlier rate argument](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#quantitative-conclusion). The main resource issue is whether the growing sample test is itself one of the short tables covered by the bit guarantee.

## Quantifiers

Use [CLOCK's literal one-sided joint rows](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). For valid $e$ of bit length $k$, put $`R=r+1`$, $`U=2^r`$, $`H=2^a`$ with $`a\ge0`$. Write $`A=A_e(r,a)`$ for the number of words of length $r$ with **some** legal path of $e$ accepting from time zero through transition $H$, inclusive. Each word contributes at most one. Write $`p=A/U`$.

Each statement uses **one deterministic procedure**, without advice, in $`2^{O(R)}`$ total time with a common exponent over all inputs. The parameters defining the guarantee are fixed. Onsets in both statements are simultaneous over the whole indicated range at each length.

* [Fraction](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#start-with-uniform-mixed-totals) $`F_\epsilon`$. On $`(1^r,1^a,e)`$ output a dyadic within $`R^{-\epsilon}`$ of $p$ at every sufficiently large $r$, for all $`k\le\epsilon\log_2 R`$ and $`1\le H\le R^{1+\epsilon}`$.
* **Bit** $`B_\eta`$. On $`(1^r,e)`$ use the single deadline $`D_\eta(r)=2^{\lfloor(1+\eta)\log_2 R\rfloor}`$. At every sufficiently large $r$, for all $`k\le\eta\log_2 R`$, output zero if the fraction through this deadline is at most $`1/3`$ and one if it is at least $`2/3`$. Either bit is allowed in between. There is no promise of eventually avoiding the middle.

Inputs have field separators. On fields following the first unary length, bounded scans can give arbitrary early answers outside the eventual range. All table access, construction, calls and output are charged.

**Transfers.** For any $`\epsilon\gt0`$, $`F_\epsilon`$ implies $`B_\eta`$ for every rational $`0\lt\eta\le\epsilon`$. Conversely, given $`B_\eta`$ for a fixed positive rational $`\eta`$, let $`C\ge1`$ be the absolute constant in [the table length bound (1)](table.md). Then $`F_\epsilon`$ holds for every rational $`\epsilon\gt0`$ satisfying

```math
 2\epsilon\lt1,\qquad 3\epsilon\lt\eta,\qquad 2C\epsilon\lt\eta . \qquad (4)
```

There is no need to preserve the largest possible exponent. The same $\epsilon$ governs description length, deadline allowance and error in the conclusion.

## Fractions give the bit

For $`\eta=u/v`$ with positive integers $u,v$, the exponent of $`D_\eta(r)`$ is the integer quotient of $`\lfloor\log_2(R^{v+u})\rfloor`$ by $v$. Compute the numerator by binary length minus one. This includes exact powers. Use this exponent as the unary field $a$ in the fraction procedure. Both range conditions hold because $`\eta\le\epsilon`$. Compare the answer with $`1/2`$. Eventually $`R^{-\epsilon}\lt1/6`$, forcing both required bits even at equality in the promises. The added field has length $`O(\log(R+1))`$. Reading even a full exponential-length dyadic and comparing to half by binary arithmetic preserves the common exponential time bound.

## A growing grid from the bit

Fix $\epsilon$ as in (4). Set

```math
 q=2^{\lceil\epsilon\log_2 R\rceil+2},\qquad
 4R^\epsilon\le q\lt 8R^\epsilon,\qquad
 M=2q^2,\qquad L=4R . \qquad (5)
```

For each $`1\le i\lt q`$ list the [table](table.md) $`V(e,a,q,i)`$. Run the bit procedure on $`(1^L,V(e,a,q,i))`$. Its deadline is $`D_\eta(L)`$. The table recovers $r$ from $L$. It tests whether at least $`2iq=iM/q`$ indices in the window sample have words accepted by $e$ through the **source** deadline $H$.

### Why all these calls are covered

**Seed.** The test uses $`2r+M-1`$ bits, at most $L$ eventually since $`M\lt128R^{2\epsilon}=o(R)`$. Ignoring the rest multiplies every used seed count by the same factor. Taking $M$ entirely independent $r$-bit words would require $Mr$ bits and lose the common time bound at this step.

**Description.** By (1), $`k\le\epsilon\log_2 R`$, $`a\le(1+\epsilon)\log_2 R`$ and $`\log_2(q+1)\le\epsilon\log_2 R+4`$, the complete bit length satisfies

```math
 K\le 2C\epsilon\log_2 R+O(\log_2\log_2(R+2)+1)
 \le\eta\log_2(L+1) \qquad (6)
```

eventually. The bound includes the threshold index, denominator and binary deadline exponent. The fixed interpreter contains neither rate parameter. Its constant and the payload listing constant are independent of $\epsilon$. Thus the choice in (4) is possible before any input is given.

**Deadline.** In (3) the short-field bound $J$ is $`O(\log(R+1))`$. The total time on every branch is

```math
 O\big(R^{1+3\epsilon}(\log_2(R+1))^{c_0}\big)
 =o(R^{1+\eta}),\qquad
 D_\eta(L)\gt (L+1)^{1+\eta}/2 . \qquad (7)
```

Consequently the outer test has time to finish even at the lowest rounding of its deadline. The interpreter checks the common row sequence for each selected word separately and disallows a first success at $`H+1`$. Extra outer time cannot turn that into success. Repeated full configuration scans per source step would already risk a quadratic cost at $`H\asymp R`$, even for one sample. [Replaying the same rows per tape](table.md#one-shared-row-sequence) charges only a polynomial in $J$ per row and tape plus initialization and resets.

These bounds hold simultaneously with constants independent of $e,a,i$. The one onset for $`B_\eta`$ therefore covers this growing list of tables at length $L$. A separate eventual guarantee for each fixed table would leave this invocation unsupported.

### From a seed population to forced replies

Take all $`N=2^L`$ seeds, with equal weights for the calculation. The deterministic reduction never draws a sample. Split a seed as in (2) into an $r$-bit mask $x$, an $`(r+M-1)`$-bit string $y$ and unused bits. Word $`w_j`$ is the mask exclusive-or the window starting at $j$. It is uniform by the mask. For $`i'\lt j`$ fix any two target words $u,v$. Choose the first $j$ bits of $y$ freely. In order $`0\le t\lt r`$ set

```math
 y[j+t]=y[i'+t]\mathbin{\oplus}u[t]\mathbin{\oplus}v[t],\qquad
 x[t]=y[i'+t]\mathbin{\oplus}u[t] . \qquad (8)
```

The required earlier bit is available even for overlapping windows. The suffix after these $r$ new bits and all unused bits are free. This gives exactly $`2^{L-2r}`$ completions per ordered pair, including equal words. [Samples.lean](Samples.lean) checks uniqueness given the initial segment.

For seed $s$ let $`I_j(s)`$ be the zero-one indicator that word $`w_j`$ has a successful source path. Put $`Z_j=U I_j-A`$ and $`D=\sum_{j=0}^{M-1}Z_j`$. Each index succeeds on $`NA/U`$ seeds. A distinct ordered pair succeeds together on $`NA^2/U^2`$ seeds. Expanding the products gives

```math
 \sum_s Z_j(s)^2=N A(U-A),\qquad
 \sum_s Z_j(s)Z_l(s)=0\quad(j\ne l),\qquad
 \sum_s D(s)^2=NM A(U-A). \qquad (9)
```

If the sample success fraction differs from $p$ by at least $`1/q`$, then $`|D|\ge MU/q=2qU`$. Since $`4A(U-A)\le U^2`$, at most $`N/8`$ seeds are this far by (9). [Variance.lean](Variance.lean) checks the sum of squares from the pair moments and this integer bound.

* At $`p\le(i-1)/q`$ every passing seed is far, so at most $`1/8`$ pass. The bit must be zero.
* At $`p\ge(i+1)/q`$ every failing seed is far, so at least $`7/8`$ pass. The bit must be one.

Repeated words count with their index multiplicities in the sample. The threshold test is existential in successful paths, and the outer fraction counts each successful seed once. No path multiplicity enters (9).

### Readout and common deterministic time

Let $`d_*`$ be the largest index returning one, or zero if there is none. Output $`d_*/q`$, an exact dyadic. When $`d_*\gt0`$, its positive reply implies $`p\gt(d_*-1)/q`$. When $`d_*+1\lt q`$, the next reply is zero and implies $`p\lt(d_*+2)/q`$. The missing bounds at the two ends follow from $`0\le p\le1`$. Thus

```math
  \left|d_*/q-p\right|\le 2/q\le R^{-\epsilon}. \qquad (10)
```

The [integer bounds](Samples.lean) use only those two implications. Arbitrary reversals among replies inside the gap are harmless.

For $`\epsilon=u/v`$ use integer comparisons $`2^{kv}\le R^u`$ and $`2^{av}\le R^{v+u}`$ after scanning each of $k,a$ up to $R$ and rejecting overflow. Determine $`q/4`$ as the least power of two whose $v$-th power is at least $`R^u`$. Return zero on a failed range or syntax check or if the seed does not fit. These conventions also bound the work at small lengths. No onset is supplied to the procedure. Listing and writing the $`q-1`$ inputs takes polynomial time in $R$, including the unary strings. The calls together take $`q\,2^{O(L+1)}=2^{O(R)}`$ time by the common exponent, including reading the replies. The maximum and dyadic output take polynomial time. This proves the converse.

## Batch consequence and boundary

Assume the [exact image](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#transfer-to-one-graph-size) for one fixed sentence. At positive size $n$ the bit $`B(n)`$ means existence of a simple graph of maximum degree three with exactly half its singleton markings successful. Set $`B(0)=0`$. For fixed positive integers $c,d$ assume all positive bits occur at

```math
 S(j)=2c(2j+4+(j+2)^d)^2,\qquad j\ge1,
```

and the bit there is the CLOCK test on $y$ when $j$ has canonical binary numeral $1y$. By the [rate comparison](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#quantitative-conclusion), the existence of $`B_\eta`$ for some positive rational $\eta$ would then be equivalent to the following statement.

One deterministic procedure on $`1^X`$ alone writes integer estimates for all $`\sum_{n=1}^N B(n)`$, $`0\le N\lt X`$, in total polynomial time in $X$. At every sufficiently large $`X=2^s`$ their mean absolute error is at most $`2^{s/(4d)}s^{-1/2-\delta}`$ for some fixed $`\delta\gt0`$.

The [earlier one-deadline argument](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit) holds the sample parameters fixed for each eventual guarantee, uses a linear deadline and obtains vanishing fractional error by interval refinement. Here (6) and (7) permit a single growing grid at a slightly superlinear deadline. The simultaneous onset is essential to this proof. No bit procedure is supplied. Even the fraction accuracy in (10) can hide the contribution of one word. The comparison alone gives neither a unary decision algorithm at a specified size nor a lower bound on one.
