# Two mixed counts isolate one deadline exactly

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Published CLOCK grammar](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) · candidate for independent review

**Finding.** For each fixed description and each fixed interval of deadline ratios bounded above and away from zero, a finite set of descriptions suffices. Two calls per requested count give an exact difference identity. Their lengths are adjusted separately. The input word of the described machine stays unchanged, including every leading and trailing zero.

## The two observations

For a valid table $e$ of bit length $k$, let $`A_e(r,a)`$ count the binary words of length $r$ with **some** accepting path in at most $`2^a`$ transitions, $`r,a\ge0`$. For the fields $`P(e)P(w)1^a`$, $`P(x)=1^{|x|}0x`$, the mixed count is

```math
 T_e(\ell)=\sum_{2k+2j+c+2=\ell} A_e(j,c),\qquad j,c\ge0.
```

Here $c$ is a deadline exponent. The same word can occur at different deadlines in different bins. Within one bin and length there is just one deadline. The target counts words once, including when several accepting histories end at different times. These are observations of CLOCK's inner test. Nothing here requires a graph compiler or a transformation of aggregate graph prefix estimates.

## A table with a delayed start and an exact final time

**Timing lemma.** Given positive integers $`g\ge 3`$ and $`D\ge4`$, there is a valid table $`e[g,D]`$ such that on every $j$-bit word the accepting times are exactly the image of those of $e$ under

```math
 t\longmapsto \max\{P+t,Dt\},\qquad P=g(j+1). \qquad (1)
```

In this section $P$ without an argument denotes the initial delay. The same table works at every length and deadline. It never has to know the external deadline.

Use the actual [one-sided joint instructions](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Keep the original tapes in order and add one blank tape. The first original tape carries the external word from cell zero, and the other original tapes are initially blank. Use a marked version of each possible first letter, including blank, at the origin of the first tape. Reserve an extra bottom symbol for the added tape.

| Phase | Ticks | First tape and control |
|---|---:|---|
| Scan | $`(g-1)(j+1)`$ | Take $`g-1`$ ticks per letter, including the first blank. Mark the origin on the very first tick. On the last tick at a letter, go right if it is a bit, otherwise stay and enter the return phase. Read a marked letter by its underlying value. |
| Return | $`j+1`$ | From the first blank take one left move per cell until the origin is scanned. On the marked cell restore the original symbol, stay and finish preparation on that tick. |

At the empty word the marked blank is already at the origin and the return still costs one tick. All other original heads have stayed put. The input and every original tape are now in the required initial configuration.

During those very same $P$ ticks keep a residue modulo $`D-1`$ in finite control, initially zero. Mark cell zero on the added tape on the first tick. Move its head right on every wrap, staying otherwise. At the end its distance to the bottom marker is $n$ and the residue is $m$, where

```math
 P=(D-1)n+m,\qquad 0\le m\lt D-1 .
```

No transition is spent testing the result of the preparation. If the original initial state is accepting, the last return tick enters the sole accepting halt. Otherwise enter the simulated initial state with the residue remembered. On each subsequent simulated row use the following rules.

1. When the extra head reads blank it is strictly to the right of zero. Take the original row and one simultaneous left move on the extra tape. Keep $m$ unchanged. This costs one tick.
2. On first finding the bottom marker, the next original row costs $`D-m`$ ticks. Spend $`D-m-1`$ ticks stationary, then take the row on the final tick. Subsequent original rows cost $D$ ticks each by the same rule with zero residue. The extra head stays at the marker.
3. A row going to the original accepting state enters the new accepting halt on the **row tick**. There is no later cleanup. Illegal left moves on the original tapes stay illegal. A blocked choice cannot give an acceptance.

These are finite instructions with literal scanned tuples. In preparation all other original tapes scan blank. For stationary waiting states one can carry an original row index chosen on the first waiting tick, listing only its required read tuple and leaving all symbols unchanged. Issue that row on its last tick, including every original boundary check. A putative illegal choice can only block. In the unit-cost part, append the extra head's move to each original row. Thus an accepting path projects to a legal original path, and every legal accepting path lifts. This also avoids a product over arbitrary tuples of unread work symbols. Use initial state zero and the last state as the accepting halt with no outgoing rows. The symbols for blank and the input letters keep their original indices. List all counts, state indices and triples in unary as prescribed. The number of counters in the control is constant, each bounded by $`k+g+D+O(1)`$. Row indices, tape count, state count and alphabet size have polynomial bounds in these numeric parameters. Listing the rows, even with unary state indices, has polynomial cost in $`k+g+D+1`$. There are no wildcard instructions.

For $`t\le n`$ the finish time $`P+t`$ is at least $`Dt`$. For $`t\ge n+1`$ the cost is

```math
 P+n+(D-m)+D(t-n-1)=Dt\ge P+t .
```

This proves (1), including $`t=0`$ and $`t=n+1`$. [Delay.lean](Delay.lean) checks this arithmetic. Using a fixed delay followed by a constant cost of $D$ per step would cost $`P+Dt`$ and lose an acceptance on the last permitted tick.

## Isolating the data length

Set $`R=r+1`$, $`H=2^a`$. Choose integers

```math
 z=\lfloor\log_2(H/R)\rfloor,\qquad
 b=\max\{2,2-z\},\qquad D=2^b,\qquad q=2^{b+z-2}.
```

In particular $`q\ge1`$. The rescaled deadline $`B=DH`$ satisfies

```math
 4qR\le B\lt 8qR. \qquad (2)
```

Use $`e_-=e[3q,D]`$ and $`e_+=e[8q,D]`$, with their actual bit lengths $`k_-,k_+`$. The mixed queries use

```math
 \ell_-=2k_-+2r+a+b+2,\qquad
 \ell_+=2k_++2r+a+b+2 .
```

**Exact identity.**

```math
 T_{e_-}(\ell_-)=T_{e_+}(\ell_+)+A_e(r,a). \qquad (3)
```

In both sums the active lengths $j$ satisfy $`2j\le 2r+a+b`$. At length $j$ the deadline is $`M_j=2^{2r+a+b-2j}`$. Test a single word and any of its original times $t$.

* **Shorter words.** If $`j\lt r`$, then $`M_j\ge4B`$ and even the longer initial delay is at most $`8qR\le 2B\le M_j/2`$. Whenever $`Dt\le M_j`$ we have $`t\le M_j/4`$, so both delays fit with the extra $t$ ticks. Otherwise neither version passes for this time. They agree on the word.
* **Longer words.** If $`j\gt r`$ is active, then $`4M_j\le B\lt 8qR`$. Even the shorter initial delay exceeds $`M_j`$. Neither version can accept.
* **Target length.** At $`j=r`$ the longer delay exceeds $B$. For the shorter one, $`3qR\le3B/4`$. Every $`t\le H`$ satisfies $`t\le B/4`$ and $`Dt\le B`$. Every later time violates the latter inequality. Equality at $`t=H`$ is allowed.

Taking existence over histories and summing the resulting word indicators proves (3). [Isolation.lean](Isolation.lean) checks the statement for any relation of words and accepting times, with words indexed at fixed width and the mixed index normalized by subtracting the two delimiters and twice the actual table length.

## Effect on additive error

Write $`S(\ell)=2^{\ell/2}/\sqrt{\ell}`$ at positive lengths. For either sign the conversion factor is exactly

```math
 \frac{S(\ell_\pm)}{2^r}
 =2^{k_\pm+1}\sqrt{\frac{D2^a}{\ell_\pm}}. \qquad (4)
```

For fixed $e$ and $`0\lt c_0\le H/R\le c_1\lt\infty`$, only finitely many $z$ occur. The two descriptions are fixed for each $`(e,z)`$, $`\ell_\pm=2r+O_{e,c_0,c_1}(\log(r+2))`$, and (4) is bounded. Hence the sum of the two absolute errors is $`o(2^r)`$ uniformly on that interval if the mixed errors are $`o(S(\ell))`$ for each fixed description. No cancellation of estimation errors is assumed. The method needs neither a separately supplied interval nor a convergence modulus. The [finite timing checks](delay.py) stress the bin boundaries and the off-by-one case.
