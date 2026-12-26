# A matching order of real mass on the count chain

**Sharper candidate for the count block alone.** Fix the common ordering of ports in the [original width-eight count chain](../ge-synth-simultaneous/product.md#one-formula). For $`n\ge256`$ the minimum masses of **all** real and integer proofs satisfy

```math
8n(2n-1)2^n \ \le\ L_{\mathbb R}(A)
\ \le\ L_{\mathbb Z}(A)\ \le\ O(n^2 2^n).
\qquad (14)
```

These are the two-bit lifted clauses on all the original variables. Changing the **test** suffices. No input changes. The degree-eight polynomial binary comparator is (4) of [count.md](count.md) at `7c6288fef11cdbfd3a4f4b5fab5d384a2f41d20a`. The [joint proof](joint.md) at `c3231d1c2da01e897e0fc5e66ce96af99aceb267` gives $`2^n`$ for the three-block conjunction. The larger lower bound in (14) does not follow for that conjunction.

## Which low moments can be improved?

Keep the latent moment law of [count.md](count.md) through the same ranks. In the final link only, if a left port is active and unmatched, send its cut descent to a slot sampled independently from a distribution $`\pi`$ on the $n$ right ports. Use the same distribution for each left port. Each chosen edge still puts the descent at the chosen partner. Other cuts retain the first-slot default. A modified cut bit equals its old suffix edge sum plus the port discrepancy times the indicator that its sampled slot is in this suffix. At any fixed choice of the slots it is still linear in the latent edges and activity. The finer port records in the proof of (7) determine the modified bits given the slots. All the character bounds and all annihilations of unmarked discrepancies apply conditionally and after averaging.

Write $`\delta=2^{-n}`$, $`H=n+\delta`$ and $`d_j=3`$ for $`j\lt n`$, $`d_n=2`$. Define the peak to be the maximum absolute value on a violation with **any** additional literal tests. For this choice of $`\pi`$, among all signed completions agreeing on the raw events described just below, the smallest possible lifted peak is

```math
\Delta_\pi=\frac{\delta}{2n}\max_{1\le j\le n}\frac{\pi_j}{2^{d_j}} .
\qquad (15)
```

Even fixing the projected raw event values alone suffices for the lower bound on the peak. Uniform parity completion and zero higher sign moments attain it. This is a statement about the best test subject to these low constraints. Equation (14) is a statement about unrestricted proofs.

**Unavoidable peak.** Let $u$ be the first left port of the terminal link. At slot $j$ require a descent on the left and none at the corresponding right step. This specifies exactly one violation of raw width $`d_j`$. In fact the right step is its first, with first bit constant one, while the left step has two free positions except at the last slot where its endpoint is constant zero. Its raw value is exactly

```math
\pi_j\mu(R_u)=\pi_j\,\frac{\delta}{H}\frac{H}{2n}
=\frac{\pi_j\delta}{2n}.
\qquad (16)
```

Indeed a common edge gives both descents. The unmatched left contribution is the selected event, with the right discrepancy subtracted on their intersection. This intersection has zero value by expanding the left discrepancy and using (5) at the right port. The same calculation holds for the last left port, whose facing right step is last and has no discrepancy term. The opposite mismatch orientation has zero value in both cases.

There are $`2^{d_j}`$ full parity preimages of this event, all actual violation cubes. Their signed values add to (16) **for any completion** with these projected values. This forces (15) as a lower bound on the peak, even for asymmetric completions. In particular this obstruction is already fixed by the projected moments through three bits.

## A completion attaining the peak

Keep the induced low sign moments through $n$, set higher ones to zero, and fill the parities uniformly as in [count.md](count.md). We must charge every extra literal, including arbitrarily many negative ones. An incompletely observed pair costs $1/2$ and tests no raw variable. Let $k$ be the number of complete pairs in the cube. They decode to a raw conjunction $W$ extending a particular violation $V$ on $`r\le4`$ bits.

### Up to one quarter of the rank

First suppose $`k\le n/4`$. Ascents give zero. Inserting the signed difference of the two fixed descents in a mismatch yields zero outside the terminal link by (5). In the terminal link it leaves, up to sign, just the contribution at a designated active unmatched left port $u$ conditional on its slot being $j$, times $`\pi_j`$. The right discrepancy vanishes against the test even after the slot choice, since each fixed bit uses at most one latent factor in its expansion. A reverse mismatch vanishes, as a left discrepancy at that slot implies a left descent.

For the remaining contribution record the queried activities and queried ports as in (7) of [count.md](count.md). The left port is queried since every one of its steps uses at least one internal cut position. The set $D$ of observed active unmatched ports contains $u$. Terms with any other type of unmatched port have zero value. For fixed $D$ of size $`d\ge1`$ the absolute falling-factor ratio in (7) is at most

```math
\frac{\delta(d-1)!}{(n-k+1)^d}
```

because the number $s$ of terminal edges in the remaining record satisfies $`s+d\le k`$. Sum the nonnegative active moments on the right of (7) starting with $`X_u=1`$. This now costs at most $H/(2n)$ by (5). There are at most $`\binom{k-1}{d-1}`$ choices for $D$. Thus before lifting the price of the mismatch satisfies

```math
\begin{aligned}
|\mu(W)| &\le \pi_j\frac{\delta H}{2n(n-k+1)}
\sum_{a=0}^{k-1}\left(\frac{k-1}{n-k+1}\right)^a \\[0pt]
&\le \pi_j\frac{\delta H}{2n(n-2k+2)}
\le \frac{\pi_j\delta}{n}.
\end{aligned}
\qquad (17)
```

If $`k\ge d_j+1`$, the factor $`2^{-k}`$ from the lift pays for the factor two between (16) and (17). Otherwise the right port must see its first or last step, since every internal right step uses two bits. The full pairs then fix just the boundary violation already calculated in (16). This covers both orientations and partial extra pairs.

### All larger widths

For $`k\gt n/4`$, split off $V$ and expand **only the extra literals** in signs. An extra character on $a$ bits, multiplied by $V$, has absolute expectation at most

```math
\delta\, 2^{r+a}.
\qquad (18)
```

When $`r+a\le n`$, use the detailed observation record on these bits. With a discrepancy inserted, at least one marked port is mandatory. Each nonempty choice of unmatched ports contributes at most $`\delta`$ in absolute record mass by (7). The extra character has magnitude one on each cell. This also covers the case where the discrepancy is impossible, giving zero. When $`r+a\gt n`$, expand $V$ too. The sum of absolute coefficients of its sign expansion is one. Every completed sign moment has magnitude at most two, and $`2\le\delta 2^{r+a}`$ in this range. This handles the uncontrolled degrees without assuming that the original latent law bounds them.

Putting (18) into the binomial average, the entire lifted test costs at most

```math
2^{-k}2^{-(k-r)}\sum_{a=0}^{k-r}\binom{k-r}{a}\delta 2^{r+a}
=\delta(3/4)^{k-r}\le\frac{\delta}{16n^2}\le\Delta_\pi .
\qquad (19)
```

For the numerical inequality check $`16n^2(3/4)^{\lfloor n/4\rfloor-4}\le1`$ at $n=256,257,258,259$. Each increase by four multiplies the expression by $`3(n+4)^2/(4n^2)\lt1`$. The final inequality uses $`\max_j\pi_j\ge1/n`$. This proves attainment of (15).

## Optimize the free entries

To minimize the maximum in (15), take $`\pi_j`$ proportional to $`2^{d_j}`$. Their normalizing sum is $8(n-1)+4=4(2n-1)$. No smaller maximum is possible since the probabilities sum to one. The resulting peak is $`\delta/[8n(2n-1)]`$, proving (14). The extreme cases give a useful comparison.

| Default slot rule | Best possible peak with those raw values | Lower bound from rescaling |
| --- | --- | --- |
| First slot | $`\delta/(16n)`$ | $`16n\,2^n`$ |
| Uniform | $`\delta/(8n^2)`$ | $`8n^2\,2^n`$ |
| Twice the weight on each ordinary slot as on the last | $`\delta/[8n(2n-1)]`$ | $`8n(2n-1)2^n`$ |

Thus varying **unprescribed high moments** with the old first-slot values cannot give the matching order. Changing a low marginal gives that improvement while retaining the original clauses and binary proof. The unknown constant in the unrestricted minimum is not determined by the constrained dual optimum.

## Checks

[Ceiling.lean](Ceiling.lean) checks the summed peak constraint and the geometric estimate for (17), printing only `propext`, `Classical.choice` and `Quot.sound`. [ceiling.py](ceiling.py) uses inclusion-exclusion on every exact activity set and exact partial matching of the terminal link at $n=2,3,4$. It tests all facing bare mismatch patterns under all three rules. For $n=4$ there are 95,744 latent configurations and the respective lifted bare peaks are $1/1024$, $1/2048$ and $1/3584$. These small examples verify the boundary calculation, without testing a theorem at $`n\ge256`$ by extrapolation. The code separately tests the scalar tail and falling-factor estimates. The full argument is by hand.

```sh
python3 -B ceiling.py
file="$PWD/Ceiling.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
