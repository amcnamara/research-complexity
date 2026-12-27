# Paying for the two tails from a blank start

ONLINE · Candidate uniform comparison · [Literal-prefix theorem](tiles.md) · [Physical sweeps](sweeps.md)

## Result

For each fixed rational $`0\lt\nu\lt1`$, one fixed family of **surrogate** predicates has the genuine positive count, all leading margins by opposite circuit cost, and all the coordinate restriction, diagonal and selector properties [specified here](tiles.md#precisely-which-circuit-information-is-preserved). On lengths other than powers of two take constant rejection. A fixed deterministic machine with access only to this family in the [erased model](sweeps.md#quantifiers-and-cost) uses

```math
O_\nu(n^{2-\nu}\,\mathrm{polylog}(n))
\qquad (12)
```

total transitions on every input for the one final bit (2). All append operations, shorter calls, work head steps and computing query lengths are included. The lower exponent in [the earlier (15)](../tape-online-replies/scale.md#length-movement-and-time-on-the-same-input) at `c5d406f07184d9442e08a01a52454af20279c827` still applies by the genuine count. Here the bound is for a family chosen jointly over all lengths. An arbitrary sequence of large submatrices, one per length, would give no such access guarantee.

## Fix all tails before choosing any replies

Write $`m=2^h`$. For each $`h\ge h_0`$ large enough for [(8)](tiles.md#precisely-which-circuit-information-is-preserved), use

```math
b_h=2^{\lfloor\nu h\rfloor-2\lceil\log_2 h\rceil},
\qquad D_h=1+b_h,\qquad
\tau_h=0^{D_h}R_h\,0^{D_h}S_h .
```

The two tails $`R_h,S_h`$ are the common tails of (8) at this length. Thus $`\tau_h`$ is exactly $m$ bits. For every length fix such a choice and the partners from the genuine table. These depend only on the finite packing conditions at that length, **independently of the replies to be prescribed**. One could fix the first successful pool and choices in a fixed ordering. No work tape or advice string is supplied to the machine at this point.

Let

```math
K=\lceil4/\nu\rceil,\qquad t(h)=K\lceil\log_2 h\rceil .
\qquad (13)
```

Fix a sufficiently large constant $`H\ge h_0`$. For $`h\gt H`$ put $`t=t(h)`$, $`r=2^t`$. We require

```math
h_0\le t\lt h,\qquad
r\le(2h)^K,\qquad b_t\ge 2h+1 .
\qquad (14)
```

These hold eventually since $`2^{\nu t}\ge h^4`$ and $`b_t\ge2^{\nu t}/(8t^2)`$. In particular the helper length $r$ is polynomial in $h$, the logarithm of the length being prepared.

## Two address types on the same predicate

At every arity $`a\ge h_0`$ prescribe the following table on the entire programmable rectangle of that arity.

* **Data.** At addresses $`(0u,0v)`$ with $`b_a`$ bits per payload use (5) of [the sweeps](sweeps.md#query-format).
* **Template.** For every $`h\gt H`$ with $`t(h)=a`$ and $`0\le i\lt2^h`$, use the addresses

```math
\left(
1\,1^h0\,\mathrm{bin}_h(i)\,0^{b_a-2h-1},\quad
0^{D_a}
\right)
\qquad (15)
```

and prescribe the bit at offset $i$ of $`\tau_h`$. Here $`\mathrm{bin}_h`$ includes leading zeros. The initial one distinguishes this from data. The subsequent unary field ends at its first zero. The next $h$ bits specify $i$, so larger arities sharing a helper length are distinguished exactly. Both prefixes have length $`D_a`$ by (14). All unused programmable addresses can retain their genuine ones.

Now apply the switches of (8) once at each used length to realize this specification. At smaller powers of two keep the genuine predicate. This yields **one fixed stateless family**. Any changes required to implement the template bits are covered by the same switches and counts as the data bits. No value in (15) is defined in terms of a reply yet to be chosen. The bits being named come from the already fixed tails.

## A physical cost bound for loading

The work head must obtain $`\tau_h`$ on a separate track of the **same** work tape before starting the four-pass schedule. For the finite range $`h_0\le h\le H`$, fixed control suffices to write the finitely many base strings sequentially, paying for all bits and returns. These constants can depend on the fixed family and $`\nu`$. This uses no growing list in the control. Input lengths below the first relevant scale can be treated directly in fixed control as in the count comparison.

For larger $h$, consider the following deliberately wasteful accounting. Build the result consecutively at offsets $`0,\ldots,2^h-1`$. At **each** offset $i$, before appending anything to the buffer, prepare $`\tau_t`$ recursively on adjacent work cells. This repeats even when two consecutive requests need exactly the same template. With this shorter template available, append the left prefix of (15), its tail from $`\tau_t`$, the zero right prefix and its tail from $`\tau_t`$. Submit this $r$-bit word, erase, and write the returned bit at offset $i$. Induction on $h$ proves that the output track receives the required template. The recursion always returns with an empty query buffer. Every open query is completed without any intervening call.

Here is one implementation of the memory convention used in this accounting.

1. In a frame the head is next to the unfilled output position, with a delimited header holding $h$, the current $i$ and counters in binary on the right. Store the outer computation's data on other tracks. The active header can move one position between output bits at polynomial cost in $h$ by the [moving-area rule](sweeps.md#exact-schedule-on-one-physical-head).
2. Start a child frame immediately to the right of that header, with the child arity copied there. Its output and its own scratch grow to the right. Use fixed delimiter symbols for the beginning of a frame and its current active header. On completion clear its temporary cells, leave the output in order and walk back across that output to its beginning. A delimiter at the parent header marks where the caller resumes. This needs no stored pointer of unbounded size in the control. The current phase and return instruction are part of the header. Deeper headers are gone before resuming the parent.
3. After this return the parent can use even repeated **whole** scans of its header and the $r$ child cells to generate and append its word. All counters, including $`b_t`$ and $`D_t`$, use polynomially many bits in $h$. Even a head trip through that interval for each of the $r$ bits costs $`\mathrm{poly}_\nu(h)`$ in total. Retain the reply in the control while erasing the child output, return to the marked position, write the bit and advance the header. There is no trip across the completed parent prefix per bit. Returning across the completed template at the end of a frame costs $`O(2^h)`$.

All frame operations use fixed tracks and ordinary unit moves. A polynomial in the caller's arity bounds work between child invocations. In particular, the child computation itself is charged **once per produced bit**. If $`T(h)`$ is the time including the final return, then for some constants $C,d$,

```math
T(h)\le2^h\big(T(t(h))+C h^d\big).
\qquad (16)
```

To solve this without assuming a uniform polynomial bound on a growing stack, first induct to get $`T(h)\le A2^{2h}`$. For sufficiently large $h$, $`(2h)^{2K}+C h^d\le 2^h`$. Take $`A\ge1`$ large enough for the finite remaining range and use (14) in the induction step. Substituting this coarse bound for the child in (16) gives

```math
T(h)\le2^h\big(A(2h)^{2K}+C h^d\big)
       =O_\nu(m\,\mathrm{poly}(h)).
\qquad (17)
```

A single application at the input scale $`h=\lceil\log_2 n\rceil`$ fits the setup of [(7)](sweeps.md#exact-schedule-on-one-physical-head), giving (12). All subsequent data requests involve only scans of stored input and the prepared template. The two initial tracks are prepared after starting blank, with the input head paused or on the end marker.

## Why the access model matters

Supplying a favorable half on a second tape, choosing an index using an uncharged lookup, or guessing a successful template would each remove a real obligation. In particular, a guess of both tails has no soundness guarantee. In a programmed data query with intended answer zero, one can instead use the same prefixes and zero tails. Such halves cost $`O(D_h h)=o(s)`$ by their sparse support, so the selector forces YES. A free guess can therefore change the reply. The construction above uses only actual replies to uniquely specified words. Every smaller request it relies on is charged.

For the **genuine** family the programmed rectangle is all YES. Even with the right tails supplied, differing data replies would be lost, and the requests (15) would not in general return the required bits. This identifies the failure of this construction on the true predicate. No time upper bound for it is inferred.

## Address and ordering audit

Run `python3 -B headers.py` here. [The test](headers.py) checks 8,064 distinct padded address pairs across three small artificial helper lengths, each used for two different target arities. On a two-level example it checks 131,072 base visits, 132,096 submissions and 8,519,680 appends with no outstanding partial word on recursive entry. Separately it checks 56 transitions of (13) over six rational exponents and several arities. These are position and accounting checks only. They use no genuine circuit catalogue, and do not certify (16) for a transition table.
