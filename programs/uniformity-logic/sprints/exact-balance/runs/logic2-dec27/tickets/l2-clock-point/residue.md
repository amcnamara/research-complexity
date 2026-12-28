# One horizon for all the small tables

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Conventions and forward transfer](batch.md) · [Finite identities](Filter.lean) · [Controls](residue.py)

**Claim.** Assume the exact CLOCK image in [the conventions](batch.md#conventions). For positive rational $b$ and rational $`0\lt\alpha\lt1`$, the pointwise prefix premise $`\mathcal P_b`$ implies $`\mathcal F_{b/5}`$. All eligible sources and all eligible deadlines at one data length can use a **single batch**. Their outputs can even be returned together within the individual time bound.

Recall that $R=r+1$, $`m=\lceil\log_2 R\rceil`$ and $`u_v(m)=\lfloor v m^\alpha\rfloor`$. For $v$ positive rational, $`\mathcal F_v`$ asks for simultaneous dyadic estimates of the fractions of accepted words at length $r$ with

```math
 |e|=k\le u_v(m),\qquad 0\le a\le m+u_v(m),\qquad
 |\widehat p_e(r,a)-p_e(r,a)|\le 2^{-u_v(m)}.
 \qquad (9)
```

One deterministic machine on $`(1^r,1^a,e)`$ has total time $`2^{O(R)}`$ everywhere and a common onset for (9) on valid tables. Define $`\mathcal G_v`$ by the same time and width on $`(1^r,e)`$ at the single exponent $`a=m+u_v(m)`$, with a bit forced to zero for a fraction at most $1/3$ and one for a fraction at least $2/3$. The middle is free. Every sufficiently large length is covered. Then

```math
 \mathcal P_b\Longrightarrow\mathcal F_{b/5}
 \Longrightarrow \mathcal G_{b/5},
 \qquad
 \mathcal G_v\Longrightarrow\mathcal F_{v/4}
 \Longrightarrow\mathcal P_{v/120}.
 \qquad (10)
```

The middle bit in the first chain is obtained by thresholding the estimate at $1/2$. In fact the same rule works whenever the true fraction differs from $1/2$ by more than $`2^{-u_{b/5}(m)}`$. Thus width, extra deadline bits and bits of inverse additive error can all grow together.

## Separating lengths before taking a difference

Set

```math
 u=u_{b/5}(m),\quad f=m+u+\lceil m^{\alpha/2}\rceil,\quad
 M=f+1,\quad K=\lceil9u/8\rceil,\quad
 \ell=2K+2R+f+2 .
 \qquad (11)
```

All logarithms are base two. Integer powers and comparisons suffice to compute each floor or ceiling. Work at sufficiently large $r$ with $`k\le u`$ and $`a\le m+u`$. Construct a table $V$ as follows.

* Require a first zero bit, rejecting the empty word and a first one. Use the [known-symbol loader](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/capacity.md#charging-the-controller-and-the-continuation) on zero. The address contains $e$ verbatim padded up to $u$ bits on the right, and frames for the binary numerals of $k,a,M$ and $`R\bmod M`$. Put the frames first and use a single bit for the numeral zero. The original word and the payload are available at handoff. Failure to load never accepts.
* Count the actual external length $n$. Require $`n\equiv R\pmod M`$. On the suffix after the first bit, test acceptance by $e$ through tick $`H=2^a`$ inclusive, with this **same** logical deadline at every length. Use [one shared list of joint rows](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence) projected successively on all tapes, checking all reads and every attempted exit before acceptance. A time-zero acceptance uses an empty list. One physical accepting path suffices. No step guesses a different list for another projection.
* Include this fixed continuation, all unused tape triples and the initial bit test in the literal size. The address has $`u+O(\log m)`$ bits. The loader's complete charge is at most $`u/\lambda+o(u)`$ uniformly, including the small $k$ cases. In the [root notation](batch.md#a-joint-budget-for-source-bits-and-precision), $`x\lt53/100`$ by substitution and monotonicity, and $`2^8(53/100)^9\lt1`$. Hence $`\lambda\gt8/9`$. Pad up to **exactly** $K$ by increasing the unary alphabet size in the header by one unit per missing bit. The [syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) only requires the existing symbol indices to be in range. No new symbols appear on any tape or in any row. Paths and times are unchanged.

Listing and padding cost polynomial time in $m$. For $`n\le R`$ the [sequential sweep bound](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#charging-the-sweeps) including length checks, failed guesses and initialization gives a bound on every path of

```math
 (R+H)m^{O(1)} \le 2^{m+u}m^{O(1)}=o(2^f).
```

For example the list is appended once, with at most $H$ rows, then replayed once per source tape with blocks of $`k+O(1)`$ symbols per simulated cell. The powers of $m$ cover all counters, the multiplicity of tapes, the sequential scans of the description and the loader. The modulo test uses one scan and short counters. A longer word failing the test cannot accept even if interrupted.

In the mixed total $`T_V(\ell)`$, length $n$ requires physical exponent $`f+2(R-n)\ge0`$. Any larger qualifying length is at least $R+M$, so none occur. At every qualifying shorter length the physical time is at least $`2^f`$. For each $`n=R-iM\ge1`$ a word starting with zero contributes exactly when its $`r-iM`$ bit suffix succeeds through $H$. This is a bijection of successful **words**, with no multiplicity for paths. Consequently

```math
 T_V(\ell)=\sum_{i\ge0,\ iM\le r} A_e(r-iM,a),\qquad
 0\le T_V(\ell)-A_e(r,a)\lt 2^{r-f}.
 \qquad (12)
```

Indeed when $`r\ge M`$ the entire shorter population is at most $`\sum_{j=0}^{r-M}2^j=2^{r-M+1}-1`$. Otherwise it is zero. This proves the needed accuracy without another observation.

There is an exact version. For $`r\ge M`$ the same table at $`\ell-2M`$ includes exactly the terms with $`i\ge1`$. The target has negative physical exponent there. The other exponents are $`f+2(i-1)M\ge f`$. Subtracting the second true total recovers $`A_e(r,a)`$ exactly. Subtracting at $`\ell-2`$ would be unsafe since even the target might finish at the reduced deadline. This differs from the [earlier two-length construction](https://github.com/amcnamara/research-complexity/blob/69ae7622a47c0fd22e3cd7c13768db5643584959/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-rates/mixed.md) which enforces a physical delay, and from the [two-table identity](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/gate.md) which adjusts delays and pays the actual size of each table. Here it is the length test that removes the target from the second total. The internal budget never changes.

## Spending the full error of one array

Let $`J=2^\ell`$, $`B_0=2^{\ell-2K-1}`$ and let $`[A,A+B_0)`$ be the bin of $`1P(V)`$ in the index band $`[J,2J)`$. Use [the empty intervals](https://github.com/amcnamara/research-complexity/blob/7a8ec2e40dd724bdea53082bfa275ed605f4f07a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/census.md#from-the-table-to-one-total) and [their normalized price](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#two-mixed-counts-from-the-batch). The valid table contains a zero, so there is a next bin of the same width. The first quarter of each has no successful index because two initial zero tail bits give an empty word followed by a forbidden zero. Consecutive sizes are separated by at least $`J^{p-1}`$ by the fixed polynomial $S$ with positive leading coefficient and nonnegative lower coefficients.

Choose one fixed integer $`h_0\ge0`$ such that $`2^{p\ell+h_0}\gt S(2J)`$ in every band, possible by the degree bound. Take

```math
 h=p\ell+h_0,\qquad Q=B_0J^{p-1}/4 .
```

All $2Q$ positions below are distinct and less than $`2^h`$. Inclusive prefixes have

```math
 C(S(A+B_0)+i)-C(S(A)+i)=T_V(\ell),\qquad 0\le i\lt Q .
```

Replace the prefixes by the outputs at just this horizon. Average the $Q$ differences and divide by $`2^r`$. By the [disjoint interval inequality](https://github.com/amcnamara/research-complexity/blob/e101a50bc3747b7523f231976cd149f8dc987b3f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-rate/Window.lean), the deviation from $`2^{-r}T_V(\ell)`$ is at most

```math
 \frac{2^h E(h)}{Q2^r}
 = 2^{h_0+2K+3+\rho h-r}\frac{z_h}{\sqrt h}
 = O\left(2^{3K}\sqrt{2^f/h}\ z_h\right).
 \qquad (13)
```

The last step uses $`\rho h=K+R+f/2+1+\rho h_0`$ and $R=r+1$. This charges the entire absolute error even if it is concentrated on a single endpoint. Reusing the bound for each pair of windows proves simultaneous individual guarantees. We never assume the errors are evenly divided among tables.

Since $`h=\Theta(R)`$, $`\log_2 h=m+O(1)`$ and $`L(h)=m^\alpha+O(1)`$. In particular the price, taking account of the **padded** length, is

```math
 3K+\frac{f-\log_2 h}{2}\le
 \left(\frac{27}{8}+\frac12\right)u+o(u)=\frac{31}{8}u+o(u).
```

The premise supplies $`b L(h)\ge5u-O(1)`$ bits. Thus (13) is at most $`2^{-9u/8+o(u)}=o(2^{-u})`$. The extra fraction in (12) is less than $`2^{-f}`$. Clip the answer to $`[0,1]`$ and round to denominator $`2^r`$, adding at most $`2^{-r}`$. These three bounds give (9). Even the optional exact subtraction works with estimates, by bounding each error separately at $h$ and $`h-2pM`$. In the second application of (13) division still uses $`2^r`$, so its power of two gains $`2^{-M}`$ while $`L(h-2pM)=m^\alpha+O(1)`$. No cancellation of estimation errors across horizons is needed.

Constructing the unary input, running the batch, and reading **all** its outputs cost $`2^{O(R)}`$ since $`h=O(R)`$. At most $`(m+u+1)2^{u+1}`$ labels need consideration. Even rescanning the array for each, computing all indices and exact rational sums and writing all rounded answers fit the same form of bound. The individual integers have at most the bit length allowed by total batch time. Sorting or unit-cost large arithmetic is unnecessary. On a single query scan the parameters after $`1^r`$ only up to their prescribed bounds plus a terminator, with default answers outside the range, on invalid descriptions or if an explicit fit check fails. This gives one exponent and does not require advice about the first good length.


## From a single gap bit back to the fractions

Assume $`\mathcal G_v`$ and put $`t=u_{v/4}(m)`$. For $`k\le t`$, $`0\le a\le m+t`$ use the [threshold tests](batch.md#a-joint-budget-for-source-bits-and-precision) at **one** length $l=4R$. Set $`g=t+2`$, $`q=2^g`$ and use $`2q^2`$ indices. Here the table recovers $`r=l/4-1`$ directly. Store the $k$ source bits, $g$ threshold bits and frames of $k,a,g$. The two leading bits still split the population into automatic acceptance on `10`, rejection on `11` and active tests on a first zero, with the next bit skipped.

Writing $`m'=\lceil\log_2(l+1)\rceil`$, the [known-symbol charge](https://github.com/amcnamara/research-complexity/blob/242f9edc38ab63f11f1f432c670230e6501ef736/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload/capacity.md#charging-the-controller-and-the-continuation) including the split, with optional address padding, is at most

```math
 2t/\lambda+o(t)\lt4t\le u_v(m').
```

The seed uses $`2r+2q^2+1\le l`$ bits including the split for large $r$, as $`t=o(m)`$. By the same sweep bound, every branch takes at most

```math
 (2q^2+1)(R+2^a)m^{O(1)}
 \le 2^{m+3t+o(t)}=o\left(2^{m'+u_v(m')}\right).
```

The actual single deadline therefore suffices. The forced replies give error at most $`2/q\le2^{-t}`$ by the last-one rule, with no repetitions. Listing and processing the $q-1$ charged queries including reading all replies cost $`2^{O(R)}`$ overall. The same bounded scans and defaults apply. This proves $`\mathcal F_{v/4}`$. The [second calculation for the batch](batch.md#a-second-input-to-the-same-calculation) finishes (10).

For fixed rational $`0\lt\alpha\lt1`$ this gives equivalence of **existence for some positive coefficient** in the three statements. Combining (1) with (10) gives the explicit coefficient $1/160$ for (9) under (14) when $`\alpha\gt2/3`$. The original hypothesis uses widths and extra deadline bits of order $m$. Both budgets here are $o(m)$ with no exceptional lengths. This route gives no return to the original range and proves no separation of the hypotheses.

## Verification boundary

[Filter.lean](Filter.lean) proves separation for congruent lengths, subtraction with the full modulus, the population bound with its strict endpoint, a rational bracket for the loader and the integer part of the price inequality. [residue.py](residue.py) checks finite populations, timing boundaries, endpoint errors, changed widths and a waiting control. The loader and simulation, asymptotic estimates, computation costs and the full theorem are hand deductions pending independent review.
