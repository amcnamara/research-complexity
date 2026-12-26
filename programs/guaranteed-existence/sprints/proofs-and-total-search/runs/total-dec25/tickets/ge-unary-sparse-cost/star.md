# What fails on sparse direct links

**Candidate obstruction and baseline, chain alone.** For the count law in [the unrestricted comparison](../ge-unary-real/count.md) at `fbc855ab75ebca642c8c15cd997e08b90a68e724`, retaining exponential decay of every refined violation by **any** signed extension of the relevant activity marginals requires a cubic number of private cut inputs on direct subgraphs. Binary addresses give a different baseline with fewer variables and large clause cost. This obstruction concerns the specified marginals. Changing the representation or the activity law can escape it.

## The first violated identity

Use $n$ layers of $2n$ bits with sums $`C_i`$, $`C_0=n+1`$. In main link $i$ compare $`C_{i-1}+n`$ to $`2C_i`$, giving every activity on the right two ports sharing that bit. Finish with $`C_n`$ against $n$. Constants denote lists of ones. Give each port a cut beginning at its activity and ending at zero with one step per incident edge. Forbid ascents and the complete local assignments making opposite descents differ. Simplify all constants. Replace every bit by parity on $b$ private bits for fixed $b$, forbidding **all** full preimages. A violation can be refined by fixing arbitrary further bits. Call the maximum absolute value of such a refinement under a normalized signed law its peak.

Write $`(a)_{\underline s}`$ for a falling product of length $s$. The prescribed layer law has moment $`(c_i)_{\underline s}/(2n)_{\underline s}`$ on any $s$ distinct ones, $`c_i=n+2^{-i}`$. The full-link calculation uses, for a fresh port $u$, inclusion monomial $P$ with $s$ required edges locally and formal totals $H$ on the left and $K$ opposite $u$,

```math
 \mu\left(P\sum_v e_{uv}\right)
 = \frac{K-s}{H-s}\mu(PX_u).
 \qquad (1)
```

Here the $e$ are matching indicators supported on active pairs, and $`X_u`$ is the activity. See (5) at the cited revision for its degree budget. Summing over **all** opposite ports replaces their total by $K$ before subtracting used ports. This is the first loss on a subgraph. Even at $P=1$ in the first link the old moment of each incident edge is $`(c_1/(2n))/(2n+1)=1/(4n)`$. A single deletion breaks that row sum. Renormalizing individual edges need not repair (1).

In any main link, take a constant left port whose neighbors see $d$ distinct right activity names in a simple subgraph. Put $Q$ equal to their joint zero cell. By inclusion-exclusion,

```math
  \mu(Q)=\frac{(n-2^{-i})_{\underline d}}{(2n)_{\underline d}}
          \ge 8^{-d} \qquad (1\le d\le n/2).
 \qquad (2)
```

For $`n\ge2`$ each successive ratio is at least $`1/8`$. With $P=Q$, (1) requires this same value on the left, although every summand vanishes. Even a graph with many unique neighbors of every small set has this problem. A bounded-degree pattern such as the three-permutation design of [the fixed matching control](../ge-lift-alphabet/sparse.md) would give a **constant** discrepancy here. The fixed-instance test there has different coverage requirements.

## Any extension with that marginal pays

The following is a direct cut analogue of [the two-prefix bisection obstruction](../ge-lift-sparse/neighborhood.md) at `4d54e0844204dbe80c1a12c5705a0de787a8351b`. Only the value (2) of the decoded cell is required. In particular higher moments, errors of opposite signs and biased conditional parity words are allowed.

Let $`D_{uv}`$ denote the descent indicator of the step at $u$ facing $v$, and $`A_{uv}`$ its ascent. On every input,

```math
 Q=\sum_{v\sim u} Q\big[(D_{uv}-D_{vu})-A_{uv}+D_{vu}\big].
 \qquad (3)
```

Indeed $D-A$ telescopes down the cut. Each difference of descents is a sum of at most six signed mismatch violations. The ascent in (3) already violates a clause. For the last summand let the right descent occur at step $a$, from $`y_{a-1}`$ to $`y_a`$. With $Q=1$ the right cut starts at zero. Step one is impossible. Otherwise on this product $`y_{a-1}=1`$. Bisect the interval from $0$ to $a-1$, keeping a zero on the left and a one on the right. Every leaf certifies an ascent regardless of monotonicity. The leaves partition the product, their number is $`a-1\le3n`$, and the depth is at most $`\lceil\log_2(3n)\rceil`$. Even a heavily used right port has at most $3n$ neighbors.

There are at most $2d$ incident edges. Thus with $`w=d+4+\lceil\log_2(3n)\rceil`$, (3) expresses $Q$ by at most $2d(7+3n)$ signed raw violation refinements of width at most $w$. After expansion of the parity preimages the peak is at least

```math
 \frac{8^{-d}}{2d(7+3n)\,2^{(b-1)w}}
 =2^{-O_b(d+\log n)}.
 \qquad (4)
```

An isolated constant needing to descend in zero steps already gives an empty clause. For peak at most $`2^{-\gamma n}`$ at fixed $`\gamma\gt0`$, every one of the $`n^2`$ permanent left ports in the main links needs $`\Omega_{b,\gamma}(n)`$ distinct neighboring activities, counting those with $`d\gt n/2`$ as well. Each needs at least $d-1$ private cut bits. Hence the cubic input cost within this class. For a bounded maximum degree on **both** sides, bisection can even use that degree in place of $3n$, giving constant peak. A failure of this signed law by itself would give no upper bound on minimum proof mass.

**A genuine short proof after a deletion.** Isolate one constant left against exactly the two ports of a single right bit $x$, retaining every edge among the remaining ports. Their local imbalance is $1-2x$ on every input. With middle left bit $m$ the two differences are $1-m-x$ and $m-x$. Each is a signed sum of forbidden local assignments. Multiply their sum by $(1-x)-x$ and expand. This gives one, at constant integer mass even after fixed parity substitution. Here the actual unrestricted lower bound also fails.

## Variable compression with the complete logical graph

The [binary address construction](../../reports/2026-12-26-062058-ports.md) at `b3788bc41e1a5b2d212d3f32ed863d4c45555867` already has $`\Theta(n^2\log n)`$ input variables. Its support-or-mass conclusion can be strengthened to **real mass at least $`2^n`$**, all degrees and supports, for $`n\ge32`$. Use exactly its two-bit lift. Each list is padded with inactive ports to the next power of two at least $4n$. A port reads an address for its partner. Forbid the complete local patterns where the two directed choices, each gated by its own activity, disagree. Compare its cost of $`O(n^7)`$ lifted terms and clauses, width and degree $`O(\log n)`$ and at least $`\Omega(n^3)`$ distinct clauses across active pairs. It saves variables while still enumerating pairs.

Use the signed partial matching law from [the unrestricted comparison, (5)–(7)](../ge-unary-real/count.md). Zero padding adds zero inclusion moments. Give unmatched and inactive ports address zero. A gated choice is its common edge plus the unmatched-active indicator if pointing to slot zero. For any $`k\le n`$ address and activity bits, record each touched port once with its edge, inactivity or unmatched-active status, and each touched activity once. These at most $k$ records determine the bits. The marked-cell argument (7) applies without change. The total absolute cell sum for a given nonempty set of unmatched marks is at most $`2^{-n}`$, since only terminal left marks survive. For empty marks it is at most one. Any mismatch requires a mark. Thus all sign moments have magnitude at most two and all violation refinements cost at most $`2^{k-n}`$. Equations (2) and (3) there, zeroing higher raw sign moments then taking uniform parity preimages, bound the peak by $`2^{-n}`$ at every width. The same integer proof by telescoping the address choices remains polynomial in binary.

The [regular-family criterion](../ge-unary-regular-mass/window.md) at `0ae1ab01ce111df557488fa171a840027eccaefa` also needs low violation prices before it extends to all widths. Its extra bounds on local signed marginals and the splitting coins help with completion. They cannot supply the missing (1). The argument above assumes neither those coins nor any auxiliary short proofs.

## Checks

[star.py](star.py) tests all 16,383 words with prescribed bisection endpoints through interval length fourteen, all 18,724 left cuts with arbitrary facing pairs through five steps, (2) through $n=50$, the first missing edge and all four assignments of the isolated component. [Star.lean](Star.lean) checks (3) before multiplication by $Q$, the one-step estimate in (2) and the generic finite-sum bound for (4). Each prints `propext`, `Classical.choice` and `Quot.sound`. The reduction to violation refinements and the address extension are hand proofs.

```sh
python3 -B star.py
file="$PWD/Star.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
