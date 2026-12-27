# Filling the ring twice in the same order

ONLINE · Candidate upper bound · [Model and lower bounds](links.md#machine-and-costs) · [Layout audit](batches.py)

## A uniform family

Fix the exponent $`0\lt\nu\lt1`$ rational. The following single stateless family works for all batch sizes and rotation budgets. It even supports a **deterministic** machine as well as the suggested equality verifier. Use length $`m=2^j`$ and payload width $`b=2^{\lfloor\nu j\rfloor-2}`$ when this width is integral and $`j+3+2b\le m`$. Reject unused lengths, including zero. At a used length require the format

```math
1^j\,0\,t\,u\,v\,0^{m-j-3-2b},
\qquad |t|=2,\quad |u|=|v|=b .
\qquad (9)
```

Reject bad formats. The two-bit tag chooses the following YES rule.

| Tag | YES on formatted words | Use |
| --- | --- | --- |
| `00` | $`u=v`$ | Check a copy on YES |
| `01` | $`u\ne v`$ | Check a copy on NO |
| `10` | $`\bigoplus_r u_r v_r=1`$ | Read a partial parity |
| `11` | Never | Unused |

The number of YES words is $`2^{2b}+(2^b-1)2^{b-1}`$. This is at most $`2^{2b+1}\le2^{m^\nu}`$. The family depends on neither the input length nor the slot. It is a counting example. No circuit membership predicate is assumed.

## Schedule

Use $`h=\lceil\log n\rceil`$ and $`N=2^h`$. Below $j$ is chosen from $n$, with $`b\le N`$ so that $b$ divides $N$. Handle any finite set of too-small lengths directly in fixed control. Decode the delimited binary header and check that exactly $n$ pairs precede the marker. The work tape records the pairs in order starting at position zero. Extend the two tracks through position $`2N-1`$ by zeros. The input stays at its marker.

List the following $`q=hN/b`$ calls, **first by lag exponent and then by increasing source base**.

```math
0\le e\lt h,\qquad a=0,b,\ldots,N-b,\qquad l=2^e,\qquad
u=x_{[a,a+b)} .
```

For tag `10` put $`v=z_{[a+l,a+l+b)}`$ and XOR the reply into a running bit. For either copy tag guess $`v_r`$ at position $`a+l+r`$ and XOR $`z_{a+l+r}v_r`$ into the running bit. Require the specified copy reply, rejecting immediately on failure. At the end accept exactly on odd parity.

Group the list into batches of $B$ consecutive calls, allowing a final batch of size $`1\le f\le B`$. Do **not** end a batch just because the next lag starts. Each batch starts at slot zero with the ring empty. For a batch of size $`u_*`$ use slots zero through $`u_*-1`$.

1. **First pass.** In increasing slot order write the header, tag and data block of each call. Apply one clockwise turn between consecutive used slots. The unused final slots get no appends. Pay $`B-u_*+1`$ further turns from the last used slot to slot zero. This includes the wrap. The first pass costs exactly $B$ turns.
2. **Second pass.** Visit the same slots in the same order. In each, write the second block and all required padding, submit, and process the reply. Pay one turn between used slots. For another batch pay the remaining wrap to zero. After the very last submission there is **no** final return.
3. **Tape motion.** Within one lag the source intervals occur consecutively in the first pass, and so do the translated request intervals in the second. They fit below $`2N`$ since $`l\le N/2`$. Use one forward scan through the layout and its full paid return for each maximal same-lag run of a batch in each pass. At a change of lag finish the scan and return while retaining the ring position. The two passes use at most $`2(\lceil q/B\rceil+h-1)`$ scans in total, since either a batch boundary or a lag boundary starts a new run. Substantial overlap between data used at different lags causes no alignment assumption.
4. **Loop control.** The input header and the measured length determine $B,j,b$ and the list. For $`\alpha=a_0/b_0`$ in positive integers, find the smallest $B$ with $`B^{b_0}\ge n^{a_0}`$ by binary search. A batch start, its local index and integer quotient and remainder by $`N/b`$ suffice to recover both lag and base in either pass. The control counts each paid turn with scratch counters, with no help from the hidden cursor. Only payload values in the two copy modes are choices. They cannot change the number of slots, the position of the first zero, the tag, either payload width, the padding, the number of turns or the submit step. A short, extended or shifted certificate is either impossible as a path or differs at a payload bit and fails. A shortened word could receive NO, so this enforcement is essential for tag `01`.

Every true term in [(1)](links.md#machine-and-costs) appears at one base and one offset of its lag. Additional terms vanish by the zero extension on the consistent path. For either copy tag the single sequence of successful choices is $`v=u`$ at every call, even on padded and repeated data. Thus these machines are unambiguous on positives, reject all negatives and halt on all branches. An early rejection only reduces the cost. The deterministic tag needs no private bits.

## Physical prices

Use the [single-head counter construction](../tape-online-price/sweeps.md#exact-schedule-on-one-physical-head) at `3fc7cee8ebf2699d30c5900f57aa85710a4cfa03`. A fixed number of tracks uses a product alphabet. A marked data position carries a neighboring delimited area of polynomial size in $`h+1`$ on scratch tracks. Length, loop and padding counters and intermediate integer products have $`O(h+1)`$ bits for the schedules below. Binary arithmetic can use polynomially many traversals of this small area and return to the mark. Move it a cell at a time with each scan and return, copying from high to low on right shifts and in reverse order on left shifts. The growing length counter works this way while reading the input, with pauses. This also permits counted padding much longer than the data block without an extra full tape sweep per slot. Every update, stay, guess, mark, bit append and motion is paid.

For $`q=kB+f`$ where $k$ is the number of full batches **preceding** the final one,

```math
R=2kB+B+f-1,\qquad V=R+1-B=2q-f,\qquad q\le V\lt 2q .
\qquad (10)
```

These counts are on completed schedules. For indexed access use the same slot list with direct selection, fewer than $`2q`$ changes from index zero, including the resets of the index between passes. There are $q$ submissions and exactly $`qm`$ appends. The total time on **every** path is at most

```math
O\!\left(\big[n(\lceil q/B\rceil+h)+qm+B\big]\,
\mathrm{poly}(h+1)\right).
\qquad (11)
```

Indeed each complete scan and return costs $`4N`$ layout steps before local overhead. Also $`R\le2q+B-1`$, so the turns fit the displayed bound.

## Unrestricted turns

Choose $`j=\lceil(1-\alpha)h\rceil`$. Thus $`m=\Theta(n/B)`$ and $`b=\Theta((n/B)^\nu)`$. With $`E=1+(1-\alpha)(1-\nu)`$ and $`\gamma=1-\nu+\alpha\nu`$,

```math
q=\Theta(n^\gamma\log n),\qquad
qm=\Theta(n^E\log n),\qquad
nq/B=\Theta(n^E\log n).
```

By (11) both models attain $`O(n^E\,\mathrm{polylog}(n))`$ time. The construction balances total writing and tape scans at a word length of order $`n/B`$. Paying the clockwise turns does not increase the exponent.

## A cap on changes or returns

For fixed rational $`0\le\rho\le1`$ cap $V$ by $`\lfloor n^\rho\rfloor`$. For indexed selection $V$ denotes the change count. On the ring this allowance is $`R\le B-1+\lfloor n^\rho\rfloor`$. The [lower power (8)](links.md#time-and-turns) is attained up to powers of logs.

* For $`\rho\le1-\nu`$ use only slot zero with $`j=h`$. For each call do both passes on that slot and erase before the next. This special schedule makes **zero** turns or index changes. Its time is $`O(n^{2-\nu}\,\mathrm{polylog}(n))`$.
* Otherwise let $`\eta=\min(\rho,\gamma)`$, $`s=(1-\eta)/\nu`$ and $`d=\lceil\log(h+1)\rceil`$. Set

```math
j=\lceil s h\rceil+\left\lceil(d+6)/\nu\right\rceil .
\qquad (12)
```

Here $`0\lt s\lt1`$. We have $`m=\Theta(n^s h^{1/\nu})`$, $`b=\Theta(n^{1-\eta}h)`$ and eventually $`b\le N`$. More precisely $`b\ge 8\cdot2^d N^{1-\eta}`$, giving $`q\lt N^\eta/8\lt n^\eta/4`$. This slack places both $`2q`$ and the actual number of returns within the cap. For the finite range before these conditions hold, a direct finite-control answer uses no slots.

The time from (11) has power at most $`\eta+s`$ up to logs, since $`1+\eta-\alpha\le\eta+s`$ follows from $`\eta\le\gamma`$. This gives exactly the interpolation in (8). All parameters are computed using only the fixed rationals and binary integers.

### Equal numerical budgets

Alternatively impose $`R\le\lfloor n^\rho\rfloor`$ on the ring and $`S\le\lfloor n^\rho\rfloor`$ on the indexed model. The indexed exponent is still $`e(\rho)`$. For $`\rho\le\alpha`$ the ring has $`R\le B`$, so its exponent is $`2-\nu`$. For $`\rho\gt\alpha`$ the same indexed power is possible on the ring, because the extra $`B-1`$ is $`o(n^\rho)`$ and $`2q\lt n^\rho/2`$ in the nontrivial case. In particular there is a strict separation for $`1-\nu\lt\rho\le\alpha`$. With $`\alpha=\nu=\rho=3/4`$ the ring exponent under this cap is $`5/4`$, the indexed exponent is $`13/12`$ and both unrestricted exponents are $`17/16`$. The distinction is in the **additional** cap on operations. The original problem pays their elapsed time only.

## Finite checks

Run `python3 -B batches.py` here. [The audit](batches.py) iterates $`2\le n\le64`$, every $`1\le B\le n`$ and all dyadic block widths through $N$. It checks the actual shift and wrap count, first-pass ownership, second-pass erasure, disposition of every lag edge, charged length and scan bound. Of 13,845 layouts, 12,494 mix lags in a batch and 11,168 have a partially used final batch. The tests count 1,319,778 submissions, 2,784,156 rotations, 2,564,468 index changes, 2,836,767 genuine terms and 1,746,001 padded lanes. Lengths are counted symbolically. Separately 2,208 short format cases include altered lengths and padding, and 1,398 rational parameter cases check the cap arithmetic in (12). These are finite checks, without a formal derivation of transition counts.
