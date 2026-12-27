# Private advice for four parity-selected addresses

**Candidate for redesign.** A private supplier can erase the growing advantage of an early request with about one third of an address per row. The reader can already serve one position per row. Giving roughly one third of the rows a second served position suffices for pointwise success $2/3$. The converse allows one supplier message encoding the entire array jointly.

## Contract and result

Let $h=2^n$, $n\ge2$, $t=h$, with zero-based indices. The supplier sees $`x\in([h]^4)^t`$ and privately sends the observer $p$ bits without seeing the row or table. The observer also has $u\in[t]$ and an arbitrary $`V\in\{0,1\}^h`$. The reader knows only $`(u,x_u)`$ and the public coins when sending an $n$-bit hint to the observer. A $q$-bit observer reply ends communication. All lengths are fixed including padding and control. Local work and shared randomness are free. For every fixed input, including repeated addresses, the reader must output $`V_{(x_u)_{c(V)}}`$ with probability at least $2/3$ over the independent coins. The two parities of the equal table halves are the two bits of $c(V)\in[4]$.

Let $`q_*(p)`$ minimize the observer length at the stated supplier and reader budgets. For every integer $p\ge0$, write $`H=\max\{1,\sqrt h\,2^{-3p/(2t)}\}`$. Then

```math
\max\left\{1,\frac{\sqrt h}{24576}\,2^{-3p/(2t)}\right\}
\le q_*(p)\le4H.
\qquad (1)
```

For $`p=\lfloor\lambda nt\rfloor`$ and fixed $0\le\lambda\le1$ this gives

```math
q_*(p)=\Theta\!\left(h^{\max\{0,(1-3\lambda)/2\}}\right).
\qquad (2)
```

Thus the bounded-cost threshold is $\lambda=1/3$, inclusive. More generally $`q_*(p)=O(1)`$ along a sequence exactly when $p\ge nt/3-O(t)$. The gap diverges precisely when $n-3p/t\to+\infty$. At $`p=\lfloor nt/3\rfloor`$ two reply bits suffice. At $`p\ge n\lceil t/3\rceil`$ one bit is optimal. We do not assert exact finite optima throughout.

**Earlier request.** Keep $p,n$ unchanged. The observer can ignore the advice and send one selector bit identifying a pair of positions. The reader sends the address at a uniformly chosen position of that pair. The observer returns its bit for a match and a fair bit otherwise. This gives success $3/4$ everywhere with two observer bits including the request. For a public fixed order allowing an optional request, any one-bit observer protocol can be simulated with a fixed hint. If the bit is a request with no subsequent reply, defer it and send a dummy hint. Hence two bits are necessary eventually whenever the fixed-hint cost diverges. The comparison concerns the observer length and the additive saving with $p,n$ held fixed.

## Construction without disclosing advice to the reader

Let $`m=\lceil t/3\rceil`$ and $`r=\min\{n,\lfloor p/m\rfloor\}`$. Use a uniform public cyclic shift to mark $m$ consecutive rows, wrapping around. Independently choose a uniform cyclic order of the four positions, with first two positions called $a,b$. The supplier sends the first $r$ bits of address $b$ in each marked row in public order and pads to $p$. No row or position headers are needed.

* In an unmarked row the reader sends all $n$ bits of address $a$. For selector $a$ the observer returns the true answer, otherwise a fair bit. Pad this reply to the common length.
* In a marked row let $`d=\lceil(n+r)/2\rceil`$. The reader sends the first $d$ bits of address $a$ and the next $n-d$ bits of address $b$ **after** its first $r$ bits. The reader knows the split and both addresses from its own input. The observer now knows prefixes of lengths $d$ and $n+r-d$. Each prefix determines a consecutive block of at most $`D=2^{\lceil(n-r)/2\rceil}`$ table bits.
* For a match with either position send one bit naming which block and then its contents padded to $D$ bits. The reader uses the remaining low bits as an offset. On a miss send the first block label and fill every slot with the same fair bit. The reader applies the identical decoding rule. This prices the common reply at $1+D$.

For any fixed row and selector, the chance of a served position is $`(1+m/t)/4`$. Conditional on a miss the answer is fair. Thus success is $`1/2+(1+m/t)/8\ge2/3`$. The argument uses position labels even if two addresses are equal.

When $r\lt n$, $`3p/t-p/m=(3m-t)p/(mt)\le2n/t\le1`$. Thus $`n-r\le\max\{0,n-3p/t\}+2`$, also true at $r=n$. This gives $D\le 2^{3/2}H$ and (1)'s upper bound.

**Rounding at saturation.** Since $3m-t\le2$ and $t\ge2n$, we have $`m(n-1)\le\lfloor nt/3\rfloor`$. For $r=n-1$ the first address is known exactly and the second has two possibilities. Send the two candidate bits for the second position or duplicate the known answer for the first position. On a miss duplicate a fair bit. The reader always indexes by the last bit of address $b$. This uses two bits with no flag. For $r=n$ both addresses are known and one bit suffices, including the fair fallback. Unmarked rows use the same common lengths. With no observer bits a fixed reader input cannot distinguish the all-zero and all-one tables.

## Converse

Use uniform independent $X,U,V$. Average success at least $2/3$ suffices. Fix a public seed achieving that average. Write $A(X)$ for the supplier message and $`M_{a,u}(z)`$ for the hint on row tuple $z$. We even allow the reader to see the advice $a$ in this **lower bound**. The only restriction on this hint function is its alphabet of at most $h$ values and its indicated arguments.

At fixed advice $a$, row $u$, hint $b$ and selector $c$, define $`g_{a,u,b,c}(i)`$ as the maximum prediction bias (twice success minus one) for bit $V_i$ from the reply on a uniform table with selector $c$. Extend the protocol arbitrarily at unused transcripts. The selector is uniform, and for fixed $x,u,c$ the decoder is one such prediction rule, even if it uses the whole row. Define

```math
S_{a,u}(z)=\sum_{c\in[4]}g_{a,u,M_{a,u}(z),c}(z_c).
\qquad
\mathbb E_X\sum_{u\in[t]}(S_{A(X),u}(X_u)-1)\ge t/3.
\qquad (3)
```

Indeed the mean score is at least four times the protocol bias $1/3$. The subtraction removes the one position affordable without advice.

**Table budget.** Fix $a,u,b,c$, abbreviate the score by $g(i)$ and the reply by $W$. Within this selector fiber $V$ has entropy $h-2$ bits. The optimal prediction and its error flag recover each bit. Hence $`H(V_i\mid W)\le H_2((1-g(i))/2)`$, with $H_2$ binary entropy. Conditional subadditivity gives $`\sum_i H(V_i\mid W)\ge H(V\mid W)\ge h-2-q`$. By $`1-H_2((1-y)/2)\ge y^2/(2\ln2)`$ (differentiate twice) and $q\ge1$,

```math
0\le g(i)\le1,\qquad \sum_i g(i)^2\le2(\ln2)(q+2)\le B,\qquad B=6q.
\qquad (4)
```

**A row at fixed advice.** Assume $`L=h/B^2\ge1`$. Otherwise the lower bound in (1) follows directly. Let $Z$ be a fresh uniform tuple of four independent addresses. Fix $a,u$, abbreviate the scores selected by its joint hint as $`y_c=g_{a,u,M_{a,u}(Z),c}(Z_c)`$, and write $`S=\sum_c y_c`$. For $0\le y\le1$, convexity gives $`L^{y/2}\le 1-y+y\sqrt L`$. Squaring,

```math
L^S\le16\prod_{c\in[4]}(1+L y_c^2).
\qquad (5)
```

Expand the product. The constant and each singleton term are at most $L$. For any set $T$ of $d\ge2$ positions, replace the chosen hint by a sum over all hints **before** using independence. The corresponding monomial has mean bounded by

```math
\begin{aligned}
\mathbb E_Z\prod_{c\in T}L y_c^2
&\le \sum_{b\in[h]} \prod_{c\in T}
  \left(\frac Lh\sum_{i\in[h]}g_{a,u,b,c}(i)^2\right)\\[0pt]
&\le h(LB/h)^d=L B^{2-d}\le L .
\end{aligned}
\qquad (6)
```

Every one of the sixteen terms costs at most $L$. Therefore $`\mathbb E_Z L^{S_{a,u}(Z)-1}\le256`$. Summing over hints for the singleton terms too would lose the free first position.

**A whole array.** The preceding bound is under the original uniform row law. For each *fixed* advice string first take a product over the independent rows. Sum over all advice strings only once. Jensen and (3) then give

```math
L^{t/3}
\le \mathbb E_X L^{\sum_u(S_{A(X),u}(X_u)-1)}
\le \sum_{a\in\{0,1\}^p}\prod_{u\in[t]}
       \mathbb E_Z L^{S_{a,u}(Z)-1}
\le 2^p 256^t .
\qquad (7)
```

In particular we never conditioned the rows on their joint message when factoring. Rearranging (7) gives $`L\le2^{24+3p/t}`$. With $B=6q$ this proves (1). The floor in (2) changes the exponent of two by at most $3/(2t)$.

## Formal coverage and dependencies

[Advice.lean](Advice.lean) checks the finite exponential argument. `RowAdvice.term` handles each monomial, `row` checks the row moment, `array` sums over advice, and `price` includes the Jensen step via an exponential tangent. In `price` take four positions, $h$ addresses, $t$ rows, $`2^p`$ advice strings, $`s=\ln L`$ and $`\delta=1/3`$. The hypotheses are exactly the score excess in (3), the unit and squared-sum bounds in (4) and the stated scale condition. All four declarations report only `propext`, `Classical.choice` and `Quot.sound`. The entropy reduction, protocol and interpretation are hand arguments. No independent verdict or priority claim is implied.

The [fixed-hint bound](https://github.com/amcnamara/research-complexity/blob/1ff0ac4327f1eb83042dcfba4f56650a7e9b5282/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-accuracy/accuracy.md) supplies the conditional table law and product estimate. The [one-address row tradeoff](https://github.com/amcnamara/research-complexity/blob/eae10f8adb525e4a6c5db91cc6b6092ec32c4153/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md) supplies the public row selection and half-argument inequality. The new step in this derivation is keeping the degree-zero and degree-one terms separate while passing to an exponential moment that survives a joint private message.

For the local Lean 4.19.0 toolchain with built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and dependencies, run from the repository root.

```sh
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
cd lean
"$HOME/.elan/bin/lean" ../programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-advice/Advice.lean
```
