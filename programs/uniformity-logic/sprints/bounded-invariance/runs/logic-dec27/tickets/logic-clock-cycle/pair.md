# A different trigger leaves one free bit per letter in even rows

CLOCK · controlled variation of [the physical return](../logic-clock-sparse/four.md) · [clock obligation](../../../../../../OBLIGATIONS.md)

Use increment coordinates. Replace each physical letter $a$ by $`(-a)\bmod4`$. The original trigger is digit two. Change just that trigger to digit one (physical three), including the unique nonzero digit of the header and exit. Write $`K_n`$ for the modified hitting time. For every $`n\ge2`$,

```math
D_n=K_n+2,\qquad 2n\mid D_n,\qquad
D_n\le 2n\,2^n,\qquad D_{2n}=4D_n .
```

In particular $`D_n=2n^2`$ on powers of two, starting with $`D_2=8`$. The variation fails the unit checked binary test at all sufficiently large widths even after any constant saving in peak gap. The original trigger fails the induction itself.

## Single productive path

Complete the rotation on all nonzero queues of length $n$ by copying the front digit on an all-zero surviving suffix. Otherwise add one modulo four to the popped digit when the last nonzero digit of the suffix is one. This is a permutation by fixing the suffix. The predecessor of the seed $`0^{n-1}1`$ is the exit $`10^{n-1}`$. Queues with sole member two or three amid zeros stay on separate rotation cycles.

Use two bits per letter and two deterministic one-way heads on one word. After the left marker, hold the trailer while the leader reads a positive number of zeros and a one in digit coordinates. Then advance both in pairs of bits. Require the appended digit to equal the old digit plus the active bit modulo four. A nonzero emission resets that bit to the indicator of digit one. Zero preserves the bit. It starts active. At leader EOF require alignment and check the whole unconsumed queue with the trailer for the exit through EOF. Reject every malformed input.

The real rule agrees with the permutation up to the first exit. The bit records the last nonzero digit in the queue, and no earlier queue has a zero surviving suffix. Crossing the exit emits two, leaving $`0^{n-1}2`$ with inactive control. This queue just rotates thereafter. Exactly one word per width can accept, of length $`2(n+K_n)`$ and peak $`2n`$ bits including both markers. No guarantee on rejected words is used.

## A constraint across the physical boundary

For analysis prepend one fictitious move from $`0^n`$ with active bit one. It creates the seed. Include the real step across the exit, so $`D_n`$ counts through creation of $`0^{n-1}2`$. Write $`x_t`$ for the departing digit at move $`t\ge0`$ and $`c_t`$ for its incoming active bit. A row is $n$ moves starting at a multiple of $n$. Define

```math
\begin{aligned}
x_{t+n}&=(x_t+c_t)\bmod 4,\qquad
c_{t+1}=[x_{t+n}=1]\lor([x_{t+n}=0]\land c_t),\\[0pt]
p_t&=\lfloor t/n\rfloor\bmod2,\qquad s_t=[n\mid(t+1)],\\[0pt]
\ell(x)&=x\bmod2,\qquad H(x)=\lfloor x/2\rfloor,\qquad
\phi_p(0,1,2,3)=(0,p,1,1).
\end{aligned}
```

The last notation lists four values in order. Both relations below hold even on continuing past the exit.

```math
c_t=1\ \Longrightarrow\ \ell(x_t)=p_t,\qquad
\ell(x_{t+1})=\phi_{p_t}(x_t)\oplus s_t .
\qquad (1)
```

For $`0\le t\lt n`$ the adjacent relation follows from the initial zeros and $`x_n=1`$ at the boundary. The incoming condition holds at zero. Given both statements at $t$, put $`x=x_t`$, $`y=x_{t+1}`$, $`p=p_t`$, $`s=s_t`$, $`u=x_{t+n}`$ and $`b=c_{t+1}`$. If $b=1$, either one is copied, zero is incremented with $p=0$, or three is incremented with $p=1$. In all three cases $`\ell(y)=p\oplus s`$. In every case

```math
\phi_{1-p}(u)=\phi_p(x)\oplus b .
```

Indeed a copied one toggles its value under the change of phase, while the other copies leave it fixed. For an increment the input parity is $p$, giving the identity directly for the four digits. Since $`\ell(x_{t+n+1})=\ell(y)\oplus b`$, this proves the adjacent relation at $`t+n`$ and the incoming condition at $`t+1`$. Induction gives (1).

At the exit the departing one is active, so $`p_t=1`$. Its successor is zero. Equation (1) forces $`s_t=1`$. Hence $`D_n=t+1`$ is divisible by $`2n`$.

## Counting rows

Let $z$ be a row's first digit, $x$ its last and $d$ the initial bit. Up to and including the row which first starts with the sink queue, we have

```math
d=1-H(x),\qquad \ell(z)=1\ \Longrightarrow\ d=1 .
\qquad (2)
```

To prove this, observe that a last digit equal to zero always receives carry one on this trajectory. If every digit is zero this occurs only at initialization. Otherwise every trailing zero is preceded within the row by a zero or a one by (1). The last nonzero is therefore a one. When followed by zero, that one cannot receive a carry by (1), so it is copied, sending a carry through all following zeros.

Start (2) with the initialized row. For old last digit $x$ and last carry $b$, let $x'$ be the new digit and $d'$ the outgoing bit. The zero case just proved and the three other inputs give $`d'=1-H(x')`$. If the new first digit is odd, the boundary equation in (1) requires $`\phi_p(x)=0`$. Either $x=0$, or $x=1$ with $p=0$ and no carry. Both give $d'=1$. This proves (2).

In an even row the first digit is even by (1) and (2). The low bit of every later digit equals the high bit of the preceding digit. Thus the $n$ high bits specify the entire row and its starting control. There are at most $`2^n`$ such starts. Before the sink they are distinct by the first-exit proof, including the separate all-zero start. This proves the bound on $`D_n`$.

For a fixed saving of $k$ whole letters, the [unit threshold](../logic-clock-sparse/four.md) requires $`n+K_n\ge4^{n-k-1}`$. The row bound excludes it eventually. Any fixed bit saving is covered by rounding up to whole letters. Indeed $`\log_2(2(n+K_n)+2)\le n+O(\log n)`$, so every fixed positive external multiplier strictly below two fails eventually.

## Doubling preserves the actual control

Replace each digit $x$ of a row by the pair

```math
(h+2\ell(x),x)
```

where $h$ is the preceding high bit, taken as zero at the first digit. Run two rows over these pairs. They yield the encoding of the next small row and its correct final control.

Here is the local comparison. Let $c$ enter $x$ in the small row, let $u$ be its replacement and $b$ its outgoing bit. Feed the expanded pair on the first pass with bit $a$ and on the second with $c$, where

```math
a=(1-h)\land(\ell(x)\lor c) .
```

Whenever $h=1$ we have $`\ell(x)=1`$ by (1). In the allowed cases the pair after both passes, and the two outgoing bits in order, are

```math
\big((\ell(x)\land(1-c))+2\ell(u),u\big),\qquad
\big([x=1]\lor([x=0]\land c),b\big).
\qquad (3)
```

One can check (3) by the six possible first pairs $00,02,21,23,31,33$ with two choices of $c$. At any internal neighbor $y$, equation (1) gives $`\ell(y)=\phi_p(x)`$. Substituting in (3) gives

```math
[x=1]\lor([x=0]\land c)=(1-H(x))\land(\ell(y)\lor b),\qquad
H(u)=\ell(y)\land(1-b).
```

This supplies both inputs of the next pair and its correct new preceding high bit.

For the first pair, (2) makes both input bits equal to $d$ and its new preceding high bit zero. At the last pair the first outgoing bit in (3) equals $d$ by (2) and the last-zero observation. Thus the first pass actually delivers the required start of the second. The second pass ends with the small row's final control. Computing both passes in parallel for this check is valid because the second reads the first pass's outputs, and we just verified their boundary condition.

The initial all-zero queues correspond. The sink encodes to the larger sink, and reading the second member of each pair recovers the smaller queue. The first arrival at the larger sink is at an even row boundary by (1) applied at width $`2n`$. It can neither precede nor follow the corresponding arrival at width $n$. Two rows of twice the width cost four times as many single moves. This proves $`D_{2n}=4D_n`$.

## Failure on the requested trigger and verification

For digit two, the initial all-zero fictitious move would have to inject two. Increment with one active bit already fails to do that. At width five all sixteen adjacent pairs occur even within aligned rows if one injects the required two separately and follows the physical rule. At widths three and six the respective values of $`J_n+2`$ are 31 and 1,665. They violate divisibility and the scaling law. The asymptotic question for that trigger remains separate.

[Pair.lean](Pair.lean) checks the single-move induction identities (`link`), the last-digit implication (`edge`), the two passes (`tile_step`), adjacent joins (`join`) and boundary (`seam`). The trajectory induction, zero-suffix argument, counting and end test are hand proofs. Lean 4.19.0 at trust zero with warnings as errors printed only `propext` or no axioms. [pair.py](pair.py) compares each even row and its actual control at the doubled width with the encoding of each smaller row through the sink, for widths two through thirteen, sixteen and thirty-two. It tests the stated adverse cases separately. Run `python3 -B pair.py` here. From `lean/` use `~/.elan/bin/lean -t0 -DwarningAsError=true` followed by the relative path to the Lean file.
