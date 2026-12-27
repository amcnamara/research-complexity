# When must the reader learn which address matters?

**Candidate for the redesign obligation.** At error $1/3$, two addresses need just one observer bit even if the reader speaks first. Four addresses require order $\sqrt h$ bits in that order. Letting the observer ask first costs [exactly two bits for large tables](requests.md), including the request. The threshold depends on how far the required accuracy exceeds the success of serving a whole number of addresses.

## Cost law

Let $`k=2^\ell`$, $\ell\ge1$, $`h=2^n\ge\ell`$ with integer parameters. Use zero-based indices. The supplier is silent and the reader sees the entire arbitrary tuple $z=x\in[h]^k$, including possible repetitions. The observer sees only $`V\in\{0,1\}^h`$. Parities of $\ell$ public, nonempty consecutive groups of sizes differing by at most one form the binary label $c(V)\in[k]$. The target is $`V_{z_{c(V)}}`$.

All inputs are fixed before independent shared coins. Every legal pair must have success at least $`(1+\rho)/2`$, $0\lt\rho\le1$. For a **fixed hint**, the reader sends $n$ bits using $z$ and the coins. The observer sends a fixed-length reply. For an **early request**, the observer may speak first, followed by the same reader budget and a reply. Count the maximum total observer bits including the request, flags and all control. No timing information is free. The reader outputs. Local computation is free. Denote the minima by $`q_F,q_R`$, respectively.

Set $s=k\rho$. Uniformly over $h,\rho$ for each fixed $k$,

```math
1\le q_R\le\ell+1,\qquad
q_F=1\quad(0\lt s\le1).
```

For $1\lt s\le k$, let $`j=\lceil s\rceil-1`$ and $`\delta=s-j\in(0,1]`$. Then

```math
q_F=\Theta_k(M),\qquad
M=\max\left\{h^{1-1/j},\ (h^j\delta^2)^{1/(j+1)}\right\}.
\qquad (1)
```

At $s=d$ integral the cost is $`\Theta_k(h^{1-1/d})`$. Approaching an integer from below gives that same order. Just above $j$ the ratio of the second term in (1) to the first is $`(\delta^2 h^{1/j})^{1/(j+1)}`$. Hence the transition occurs at excess of order $`h^{-1/(2j)}`$. In particular the saving in observer bits tends to infinity exactly when $`\sqrt h\,\max\{k\rho-1,0\}\to\infty`$. Adding the identical reader budget preserves the additive saving.

This extends the [exact two-address example](https://github.com/amcnamara/research-complexity/blob/4d3c05be3b3055a801534dd30cd2d3073de72649/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-order/order.md) at one row, silent supply and full address budget. Its exact result of $`1+\sqrt h`$ for even positive $n$ is stronger at $k=2,\rho=1$. The [earlier public-coin table](https://github.com/amcnamara/research-complexity/blob/eae10f8adb525e4a6c5db91cc6b6092ec32c4153/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md) motivates the squared-bias bound. Here the reader can use the whole tuple to encode and decode, and the table itself chooses the address.

## Converse for every joint hint

Choose independent uniform $Z\in[h]^k$ and $`V\in\{0,1\}^h`$. Pointwise success implies the same average guarantee. Fix a seed achieving that average and let $m(z)$ be the resulting hint with at most $h$ values. For each possible hint $m$ write $W_m$ for the observer reply of length $q$. Grant the decoder the selector for this lower bound. For each label $c$ and address $i$, let $g(m,c,i)$ be the best prediction bias (twice success minus one) of $V_i$ from $W_m$ under the law conditioned on $c(V)=c$. These scores lie in $[0,1]$.

The selector is uniform since the parity groups are disjoint and nonempty. Each fiber contains $`2^{h-\ell}`$ tables. For fixed $z,c$, the decoder using $z$ is just one prediction rule under that law, even when several entries of $z$ coincide. Thus

```math
s\le\mathbb E_Z\sum_{c\in[k]}g(m(Z),c,Z_c).
\qquad (2)
```

Fix $m,c$ and compute all entropies in bits within this fiber. For each $i$, its prediction and error flag recover $V_i$. Hence $`H(V_i\mid W_m)\le H_2((1-g(m,c,i))/2)`$, with $H_2$ binary entropy. Using $`1-H_2((1-u)/2)\ge u^2/(2\ln 2)`$ (differentiate twice), subadditivity and $`H(V\mid W_m)\ge h-\ell-q`$ gives

```math
\sum_{i\in[h]} g(m,c,i)^2
\le 2\ln 2\left(h-\sum_i H(V_i\mid W_m)\right)
\le 2(\ln 2)(q+\ell)=E.
\qquad (3)
```

This accounts for the parity constraints even if a group is a singleton. It never assumes the table bits stay independent after conditioning.

Fix $1\le d\le k$. For any $k$ scores $u_c\in[0,1]$,

```math
\sum_c u_c \le d-1+\sum_{|T|=d}\prod_{c\in T}u_c.
\qquad (4)
```

Indeed, in independent Bernoulli trials of these means, the count $N$ of successes satisfies $`N\le d-1+\binom{N}{d}`$. Take expectations. The trials justify a numerical inequality only. The protocol’s predictions may be correlated.

Write $`Y_T=\prod_{c\in T}g(m(Z),c,Z_c)`$. Drop the constraint selecting the actual hint by summing the nonnegative squares over all possible hints. Only then use independence of the original tuple entries. For each $T$ of size $d$,

```math
\mathbb E_Z Y_T^2
\le\sum_m\prod_{c\in T}\left(\frac1h\sum_i g(m,c,i)^2\right)
\le h(E/h)^d.
\qquad (5)
```

Equations (2), (4), (5) and Cauchy–Schwarz yield

```math
\big(\max\{s-d+1,0\}\big)^2
\le \binom{k}{d}^2 h(E/h)^d.
\qquad (6)
```

A zero-bit observer cannot handle the constant tuples on both the all-zero and all-one tables with positive bias. Therefore $q\ge1$ and $`E\le2(\ln 2)(1+\ell)q`$. For (1) use (6) twice. With $d=j$ the excess is at least one. With $d=j+1$ it equals $\delta$. This proves both lower terms with constants independent of the excess.

## Protocol with no accuracy loss from rounding

With an early request, send the $\ell$-bit selector, receive the selected $n$-bit address, and send its table bit. For $s\le1$ a fixed hint need only name the address in one uniformly random position. If the selector matches that position, send the bit at the received address. Otherwise send a fair bit. The reader returns the one bit it received. This gives bias $1/k$ on each input without sending the selector.

For (1), put $`a=\lfloor\log_2(h/M)\rfloor`$. Since $`1\le M\le h`$ and $`M\ge h^{1-1/j}`$, we have $0\le ja\le n$. Take a uniform public permutation of the $k$ positions. The reader sends the top $a$ bits of each of the first $j$ addresses and the top $n-ja$ bits of the next address, in this order. The corresponding block lengths satisfy

```math
A=h2^{-a}\le 2M,\qquad B=2^{ja},\qquad
\delta^2 B\le\delta^2(h/M)^j\le M.
\qquad (7)
```

The observer sends the selector in $\ell$ bits and **one** payload padded to the maximum length. For one of the first $j$ positions send all $A$ bits of its block. For the next position send a random access code of bias at least $\delta$ for its $B$ bits, described below. Otherwise send zeros and let the reader output an independent fair bit. Knowing the selector and permutation, the reader knows which case applies and uses the low bits of its address for the offset. For each fixed input the selector occupies a uniform position, independent of the code randomness. The bias is at least $`(j+\delta)/k=\rho`$, regardless of repetitions.

**Weak block.** Split it into groups of length at most $`L=\max\{1,\lfloor1/(3\delta^2)\rfloor\}`$, using full groups except possibly the last. Send one majority sign per group after multiplying its bit signs by independent fair public signs. Use either fixed tie rule. The reader multiplies back the sign at the requested offset. This is the classical majority construction with shared randomization, as in [Ambainis et al., v3, Lemma 1 and Theorem 2](https://arxiv.org/pdf/0810.2937v3#page=8).

For a group of size $r$, the masked signs are independent fair signs for every fixed table. By symmetry each position has correlation $`\mathbb E|S|/r`$, where $S$ is their sum. We have $`\mathbb E S^2=r`$ and $`\mathbb E S^4=3r^2-2r`$. Hölder gives $`(\mathbb E S^2)^3\le(\mathbb E|S|)^2\mathbb E S^4`$. The bias is at least $`1/\sqrt{3r}`$, and is one for a singleton. Hence every group meets the target. Since $`1/L\le6\delta^2`$, the payload needs at most $`\lceil B/L\rceil\le1+6M`$ bits. Together with (7), the charged reply fits $`\ell+1+6M`$ bits. All random choices have finite laws, independent of the inputs.

## Formal boundary

[Threshold.lean](Threshold.lean) checks the finite step from (2) and (3) to (6). `TableThreshold.excess` proves (4) by induction. `TableThreshold.joint` proves the unnormalized (5) for an arbitrary joint hint. `TableThreshold.threshold` combines these with two finite Cauchy–Schwarz inequalities. In that declaration take the position type $I=[k]$, address type $A=[h]$, message type of cardinality $h$, the natural parameter $d-1$ and nonnegative excess $`s-d+1`$ when $s\ge d-1$. Divide by $`h^{2k}`$. The remaining case has zero left side. All three report only `propext`, `Classical.choice` and `Quot.sound`.

The information reduction, constructions and asymptotics are hand proofs. This result has no independent verdict. It permits arbitrary functions in the specified message order. It gives no bound for unrestricted implementations or other probe schedules.

For Lean 4.19.0 with built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and dependencies, replay from the repository root using the local build.

```sh
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
cd lean
"$HOME/.elan/bin/lean" ../programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-accuracy/Threshold.lean
```
