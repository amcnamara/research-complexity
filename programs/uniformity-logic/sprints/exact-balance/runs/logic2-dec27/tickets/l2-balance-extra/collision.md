# The extra area excludes a competing pair

Use [the original two length fields](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) and the [assigned rescaling](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/block.md). Write $`f(z)=1^{|z|}0z`$. A framed numeral is $`1f(e)f(z)1^a`$, where $a$ is any nonnegative integer. For this lemma even an invalid machine description $e$ is allowed. The fixed clock exponent $d$ is at least two. For index $i$ use height $i+1$, side $`W_i`$ and area $`K_i`$ given by

```math
A(u)=\big(L((u+1)^d+2u+1)+1\big)^2,\qquad K_i=W_i^2=A(i+1).
```

Let $R$ be any fixed integer with $`A(0)=(2L+1)^2\lt R`$. We will use the area of one particular accepted input. Set

```math
p=2d,\quad k=p-1,\quad C=(p+8)2^k,\qquad 2^\beta\gt\max\{R,4(C+p)\}.
```

Take the least such natural $`\beta`$. For target index $j$ with the displayed frame and numeral length $`\ell`$, define

```math
t_0=2|e|+2|z|+3,\qquad t_{r+1}=2(pt_r+\beta),\qquad \ell=t_0+a\ge t_7 .
```

**Claim.** For any framed indices $`i,i'\lt j`$,

```math
K_i+K_{i'}\ne K_j+R .
```

The competitors have no padding requirement. A fixed modulus on all framed indices would be inadequate, since even the one-state accepting machine supplies arbitrarily long intervals of consecutive indices. We use the leading powers to obtain a modulus that applies to both competitors in a putative equality.

## Choose a precision shared by both competitors

This part uses the [frame rounding proof](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/result.md#why-the-three-positions-per-summand-suffice). Pad each competitor on the left to $`\ell`$ bits. Mark the number of bits consumed at three places. The first mark $`b_0`$ counts the leading pad zeros, $`b_1`$ includes the initial one and the machine frame, and $`b_2`$ includes the input frame. Thus for that competitor's own parameters

```math
b_1=b_0+2|e'|+2,\qquad b_2=b_1+2|z'|+1=\ell-a' .
```

The six marks miss at least one of the seven intervals $`(t_r,t_{r+1}]`$. Choose its $`t=t_r`$ and write

```math
G=pt+\beta,\qquad X=2^\ell,\quad Q=2^{\ell-t},\quad S=2^{\ell-G},\quad Z=2^{G-t}.
```

Thus $`2G\le\ell`$, $`R\lt2^\beta\le Q`$ and the target height $H=j+1$ is a multiple of $Q$ because its trailing ones cover the last $`\ell-t`$ bits. For each competitor height $x=i+1$ take a rounded height $u$ as follows.

| Last mark at most $t$ | Rounded height |
|---|---|
| None | Zero |
| $`b_0`$ | Fill the whole numeral with ones, keep the pad zeros, then add one |
| $`b_1`$ | Fill everything after the machine frame with ones, then add one |
| $`b_2`$ | Keep $x$ |

In each case $`0\le u\le X`$, $`Q\mid u`$, $`|u-x|\le S`$, and $`u\ne H`$. For a dropped term $`b_0\gt2G`$. For an exact term the last mark is at most $t$ and $`x\lt H`$. In either middle case the first replaced zero is a delimiter at column $`z_0`$ counted from one, with $`2z_0=b_0+b_1+2`$ or $`2z_0=b_1+b_2+1`$. Thus $`G+1\le z_0`$ and $`2z_0\le t+\ell+2`$, whence $`\ell-z_0\ge G-t`$ since $`t\ge2`$. The increase lies in $`[2^{\ell-z_0},2^{\ell-z_0+1})`$, so it is between $Z$ and $S$. A completed numeral with leading padding has height at most $`2^{\ell-1}\lt H`$. Without padding, an all-ones numeral lacks both length delimiters, and a completion after the first frame lacks the second. Neither is the target. In particular if $`u\ne0`$, then either $u=x$ or $`u\ge x+Z`$.

## The leading powers and the constant term

For positive $`x\le X`$ we have

```math
L^2 x^p\le A(x)\le L^2((x+1)^d+2(x+1))^2\le L^2(x^p+CX^k).
```

Indeed the change in $`x^p`$ is bounded by $`p(2X)^k`$ under a unit increment, and the two other exponents after expansion are at most $k$. Apply the bounds to the target and both actual heights $x,y$. Write $u,v$ for their rounded values. A collision would imply

```math
H^p\le x^p+y^p+2CX^k,\qquad x^p+y^p\le H^p+CX^k+R .
```

Here $`R\lt Q\le X\le CX^k`$. Each rounding changes a leading power by at most $`pSX^k`$. The margins are

```math
4(C+p)SX^k\lt 2^\beta SX^k=Q^p,\qquad 3CX^k\lt2^\beta X^k=ZQ^k.
```

Hence $`|u^p+v^p-H^p|\lt Q^p`$. The integer inside the absolute value is a multiple of $`Q^p`$, giving $`u^p+v^p=H^p`$. Both terms survive since either zero would force the other rounded height to equal $H$.

If a surviving term is rounded up, say $`u\ge x+Z`$, then $`u^p-x^p\ge Zu^k\ge ZQ^k`$. The other term cannot decrease. This contradicts the first collision inequality. Thus both terms are exact, so $Q$ divides $x,y,H$. Since $A$ has integer coefficients, the original equation implies

```math
2A(0)\equiv A(0)+R\pmod Q .
```

But $`A(0)\lt R\lt Q`$. This last contradiction replaces the appeal to Fermat's Last Theorem in the earlier two-term argument. It uses the actual constant term after rescaling.

## Replay

[Extra.lean](Extra.lean) checks the area inequalities, the rounded argument, and the deduction from two frame records and seven intervals. The [replay script](replay.py) retrieves the hash-checked [integer lemmas](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/Isolation.lean) and [frame lemmas](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/Frames.lean) from the pinned commit. Within a temporary directory it exposes the intermediate lemmas by removing their private visibility. No proof or statement is altered. The two [binary concatenation identities](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/evidence.md#scope-of-verification) supply the inputs to `Deadline.fromDigits` for each numeral. The interpretation of the binary fields is by hand.

Run `python3 -B programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/replay.py` from the root with the Lean 4.19.0 toolchain and the prebuilt Mathlib dependencies at the indicated workspace location. With Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` the reported axioms for `Extra.separate` and `Extra.framed` are `propext`, `Classical.choice` and `Quot.sound`. These declarations need no Fermat hypothesis.
