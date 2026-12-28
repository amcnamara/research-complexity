# Exact single-length laws can miss a half set chosen after sampling

SYNTH · Adverse control · [Exact counts](lines.py) · [Correction arithmetic](Correction.lean) · [Positive result](classes.md)

**Claim.** There is one fixed, easy, deterministic CLOCK table with a prefix family of VC dimension at most four on each sufficiently large block, all fractions exactly half. For every fixed number $`k\ge2`$ there is a linear-time sampler on at most $5N$ bits with the following properties eventually on those blocks.

* Its $k$ full sample words of length $2N$ are uniform and pairwise independent.
* At **every fixed length** the entire string of $k$ acceptance bits has exactly the law of independent fair bits.
* With probability tending to one, some length accepts all samples and another rejects all samples. Each behavior occurs at an unbounded number of lengths.

Consequently every fixed positive sample threshold up through unanimity gives an overflowing list with probability tending to one for every fixed cap. This example tests an inference from marginal laws. Its sampler does not have the signature guarantee of [the powered walk](classes.md#transfer-the-entire-signature-sequence). No failure of a general size decider is implied.

## The actual prefix class

Let $`N=2^J`$, $`a=\lfloor J/4\rfloor`$, $`q=2^a`$ and $`s=\lceil\log_2(J+1)\rceil`$. Use the affine plane over the field of order $q$. Its $`q(q+1)`$ lines have equations $`\ell(P)=c`$ where the linear form is either $`(x,y)\mapsto y-mx`$ for some slope $m$, or $`(x,y)\mapsto x`$. The mate $`L'`$ of line $L$ uses the same form and constant $`c+1`$. It is disjoint from $L$, and taking the mate twice returns $L$.

Each input begins with a point $P$ using $2a$ bits, a string of $s$ gate bits, then a flag $`f\in\{-1,1\}`$ from one bit. Say the gate is open if its bits are zero, of probability $`\beta=2^{-s}`$. Ignore the remaining input. For line $L$ output an acceptance sign as follows.

1. With open gate, output $f$.
2. Otherwise output $`+1`$ on $L$, $`-1`$ on $`L'`$ and $f$ elsewhere.

Accept exactly at sign $`+1`$. Each set has measure half since the two lines have equal size. The gate-open region is constant across the class, so it contributes no point to a shattered set. In the other region, on flag $`-1`$ the class consists of lines and on flag $`+1`$ of complements of lines. Each part has VC dimension at most two. Three collinear points cannot realize just a specified pair by a line, and three noncollinear points cannot all lie on a line. Repeated point coordinates in a part cannot help shattering. Complementing preserves the dimension. Thus no shattered set has more than four points.

Assign line indices by $`(r-N)\bmod(q(q+1))`$ in a fixed order for $`N\le r\lt 2N`$. The common data fit the first $N$ positions. Each line is used at least $`\lfloor N/(q(q+1))\rfloor`$ times, tending to infinity. Use arbitrary fixed rejection on finitely many small blocks where the format does not fit.

**Fixed table cost.** Compute the length in binary by repeated halving of unary tallies. All index arithmetic takes polynomial work in $J$. Choose the first monic irreducible polynomial of degree $a$ over the binary field in coefficient order. Existence is classical, for instance [Conrad, Theorem 4.1](https://kconrad.math.uconn.edu/math5211s13/handouts/finitefield.pdf#page=6). Enumerating monic candidates and testing divisibility by monic polynomials through degree $`\lfloor a/2\rfloor`$ takes $`O(q^{3/2}\mathrm{poly}(J))=o(N)`$ steps. Reduce polynomial arithmetic modulo this choice. The table and sampler use the same order. All operations including scanning fit an effective linear clock. Apply [paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) to the table. No geometry is supplied as advice.

## A first sample and its error

Take distinct public parameters $`t_1,\ldots,t_k`$ in the field, available eventually since $k$ is fixed. Use independent uniform points $`A,V`$ and put

```math
P_i=A+t_i V.
```

Every pair is independent uniform by the invertible linear map on $`(A,V)`$. Yet all the points lie on one line, with any line through $A$ possible when $`V=0`$. Give the words independent uniform gate strings and initially independent fair flags. Use independent randomness for suffixes as specified below.

Write $`P_0`$ for the probability law on sign strings at a fixed line before the correction, and $`U_0`$ for the uniform law on $k$ signs. The same $`P_0`$ works at **every** line. In fact $`\ell(A)-c`$ and $`\ell(V)`$ are independent uniform field elements, and membership in the line and its mate is tested by whether their affine evaluation at $`t_i`$ is zero or one. The fixed-line signs are pairwise independent and fair. A direct coupling to the flags gives total variation at most $`2k/q`$. The next step makes this error exactly zero.

## Correction on the all-open event

The event that all gates open has probability $`\rho=\beta^k`$. Only on this event replace the flag law by

```math
Q(f)=U_0(f)+\frac{U_0(f)-P_0(f)}{\rho}.
\qquad (1)
```

Draw this new vector independently of the points given the all-open event. The law sums to one, with the original uniform marginals on each one or two positions, since $`P_0`$ and $`U_0`$ agree on those marginals. It is eventually nonnegative, for example by $`2k/q\le\rho 2^{-k}`$ for all large $J$ at fixed $k$. On all other gate outcomes keep independent flags. Conditional on **any** gate vector, every pair of flags is independent and fair and independent of the points. Thus the complete sample words remain pairwise independent. For each fixed line the new output law is

```math
P_0-\rho U_0+\rho Q=U_0 .
```

This uses the fact that output on the modified event is precisely the flag vector. [Correction.lean](Correction.lean) checks these scalar and marginal identities with their hypotheses.

### Explicit dyadic implementation

For $`S\subseteq\{1,\ldots,k\}`$ write $`\chi_S(f)=\prod_{i\in S}f_i`$. Under $`P_0`$ the nonempty moments at sizes one and two vanish. At size $`u\ge3`$ all the selected affine evaluations would have to lie in $`\{0,1\}`$ to contribute a nonzero conditional expectation, because the other positions use fair flags. A nonconstant affine function takes distinct values on the $`t_i`$, so only slope zero contributes. The two constant choices have probability $`1/q^2`$ each. Thus odd moments vanish and the even moments at $`u\ge4`$ equal $`2(1-\beta)^u/q^2`$. Fourier inversion on the sign cube, or multiplying the factors $`1+f_i X_i`$ and averaging over output $X$, now gives

```math
Q(f)=\frac{1}{2^k q^2}\left(
q^2-2\sum_{\substack{S\subseteq [k]\\[0pt]|S|\ge4,\ |S|\ {\rm even}}}
  (2^s-1)^{|S|}\,2^{s(k-|S|)}\,\chi_S(f)\right).
\qquad (2)
```

Here $`[k]=\{1,\ldots,k\}`$. The absolute correction inside the parentheses is at most $`2^{1+k+ks}`$. Impose $`q^2\ge2^{1+k+ks}`$ and $`q\ge k`$, which hold eventually. There is a genuine small-parameter issue. With $`q=8`$, $`k=6`$ and $`s=1`$ the all-positive numerator would be $`64-2(15\cdot4+1)=-58`$. On omitted small blocks use a default such as repeated copies of one uniform word. The claims concern sufficiently large blocks.

The integer weights in (2) sum to $`2^k q^2`$. Enumerating them and drawing by successive intervals uses $`k+2a`$ fresh bits and polynomial work in $J$ for each fixed $k$. These operations depend on no selected line. The same randomness can supply the ordinary independent flags off the all-open event.

For suffix length $`l=2N-2a-s-1`$, use a fresh uniform word of length $l$ added by exclusive-or to each of $k$ successive windows of another fresh word of length $`l+k-1`$. This gives pairwise independent uniform suffixes by [the sliding-window argument](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit). The total seed, including point choices, gate bits, flags and suffixes, uses

```math
4a+ks+(k+2a)+2l+k-1
=4N+2a+(k-2)s+2k-3\le5N
```

eventually. Generation and copying take $`O_k(N)`$ work. This is an alternative sample used to test the inference from one-set laws. It would even fit the $`8N+t`$ row input when using unweighted ranks.

## The missed set

All gates are closed with probability $`(1-\beta)^k\ge1-k\beta`$, tending to one. On that event choose a line containing every observed point. That line's set accepts every word, and its mate's set rejects every word. Both sets have true measure half, regardless of the flags. In particular the sample misses an actual half set chosen after seeing the sample. This occurs for the **same fixed table** at every sufficiently large block for each fixed sample count, even though each individual success count is exactly binomial.

Changing the single length $N$ to full or empty gives the same contrast with one exceptional length. All represented lines still have unbounded multiplicity after losing one copy. The prescribed exceptional acceptance bit is constant on its samples. The preceding discrepancy concerns ordinary lengths and persists on the changed table.
