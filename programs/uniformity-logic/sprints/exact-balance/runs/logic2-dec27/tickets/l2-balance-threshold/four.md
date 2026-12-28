# Four summands at two binary precisions

**Claim.** Keep the original $`w(j)=2(j+2)+(j+2)^d`$, with its fixed integer $`d\ge2`$. Under the conditions below, $`w(j)^2`$ is never a sum of two, three or four areas $`w(i)^2`$ from valid frames. Repetitions are allowed. We use syntax, including the last instruction field, without needing acceptance of the competing frames.

The new case has three positive terms at the first precision, with a fourth discarded as small. One proper rounding can lose more than all the lower-degree terms. A discarded term might supply that loss. The proof uses parity and a **second** comparison of the leading powers.

## Target

Use the [actual framing](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) $`f(z)=1^{|z|}0z`$. The canonical target numeral is $`1f(e)f(x)1^a`$, with $`E=|e|`$, $`m=|x|`$. For any description $e$ let $C_e$ be one plus the integer with numeral $`1f(e)`$. It is odd since the last unary field ends in zero. Use

```math
p=2d,\qquad k=p-1,\qquad C=(p+8)2^k,\qquad 2^B>5(C+p).
```

Take the least nonnegative such $B$. Define $`T(s)=2(ps+B)`$ for the precision calculation only, and write $`T^{[r]}`$ for its $r$-fold iterate. Define

```math
D=2E+2,\qquad N=D+2m+1,\qquad L=N+a,\qquad R=2^L .
```

Use a valid description and impose these conditions.

* $`2^{E+1}\ge16p`$, $`3\nmid C_e`$ and $`2p-1\nmid 2E+1`$.
* The word $x$ starts with `01` and ends in `0`, with $`m\ge T^{[7]}(D)`$.
* The exponent $a$ is positive and even, with $`L\ge T^{[13]}(N)`$.

[The reduction](result.md) supplies them at linear bit cost. Write $`H=j+1`$, $`W=C_e2^{L-D}`$ and $`A=2^{m+1}-1-\mathrm{val}(x)`$, where $`\mathrm{val}`$ reads a bit string in base two. Direct concatenation gives

```math
W-H=A2^a,\qquad \frac32\,2^m\le A\le\frac74\,2^m,\qquad \nu_2(H)=a . \qquad (1)
```

Indeed $A$ is odd by the last bit of $x$, and $`L-D=2m+1+a`$. Here $`\nu_2`$ denotes the exponent of two dividing a positive integer. Both $W$ and $H$ are strictly between $R/2$ and $R$.

## First precision

Suppose the target area equals the sum of $r$ other areas, $`2\le r\le4`$. Positivity and strict increase give $`i\lt j`$ for each competing index. Put $`h_i=i+1`$. For each index use its own numeral length $L_i$, description length $E_i$, input length $m_i$ and deadline $a_i$. With $`o_i=L-L_i`$ mark the three positions

```math
o_i,\qquad d_i=o_i+2E_i+2,\qquad n_i=d_i+2m_i+1=L-a_i .
```

Use the [first rounding argument](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/result.md) with the new $B$. There are at most twelve marks. From the thirteen successive disjoint intervals $`(t,T(t)]`$ beginning at $N$, choose one containing no mark. Put $G=pt+B$, so $`2G\le L`$. For each index use the last mark at most $t$.

| Last mark | Rounded height $u_i$ |
|---|---|
| None | $0$ |
| $o_i$ | $`2^{L-o_i}`$ |
| $d_i$ | $`C_{e_i}2^{L-d_i}`$ |
| $n_i$ | $h_i$ |

Here $e_i$ is the corresponding whole machine description. The conclusions we need are as follows, with $`Q=2^{L-t}`$, $`S_0=2^{L-G}`$, $`Z=2^{G-t}`$.

* $H$ and every $u_i$ are multiples of $Q$ in $[0,R]$. Each change has size at most $S_0$. A positive rounded height is either exact or exceeds $h_i$ by at least $Z$.
* No $u_i$ equals $H$. A completed prefix lacks a required length delimiter, or gives a numeral shorter than the target. An exact competitor is strictly smaller.

For the change bounds, a dropped term has $`o_i>2G`$. In a proper completion the first replaced zero has position $z$ satisfying $`2z=o_i+d_i+2`$ or $`2z=d_i+n_i+1`$. Thus $`G+1\le z\le L-G+t`$ and the change lies in $`[2^{L-z},2^{L-z+1})`$. The final mark uses all the ones in that particular deadline, including a possible empty suffix.

Write $`F(y)=((y+1)^d+2(y+1))^2`$. The [power estimates](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/separation.md) give $`0\le F(y)-y^p\le CR^k`$ for positive $`y\le R`$, and $`|h_i^p-u_i^p|\le pS_0 R^k`$. Consequently

```math
\left|H^p-\sum_i u_i^p\right|\le 5(C+p)S_0R^k\lt Q^p,\qquad ZQ^k=2^B R^k>4CR^k.
```

The first difference is a multiple of $Q^p$. Hence

```math
H^p=\sum_i u_i^p . \qquad (2)
```

One surviving term is impossible by the delimiter test. Two contradict Fermat's Last Theorem since $`p\ge4`$. If **all** terms survive, a proper completion gains at least $`ZQ^k`$ in leading power, more than the total lower-order allowance. This gives $`\sum_i F(h_i)\lt F(H)`$. If all are exact, $`F(y)/y^p`$ decreases strictly, giving $`\sum_i F(h_i)>F(H)`$ by (2). Thus the only remaining possibility is four terms with exactly three surviving in (2).

## Which term can carry the smallest power of two?

The target index is odd. A side has the parity of its index. Squares are zero or one modulo four, so exactly one of the four competing indices is odd. Every even index ends with a zero, hence has $a_i=0$ and odd $`L_i=2E_i+2m_i+3`$. Such a survivor cannot be exact in the table since $n_i=L$. Its rounded height has **odd** valuation, either $L_i$ or $`L_i-2E_i-2`$.

Let $v$ be the smallest valuation of the three positive rounded heights. After factoring $2^{pv}$ from their sum of powers, the result modulo four is the number attaining $v$, between one and three. Equation (2) and (1) force $v=a$, attained just once. Since $a$ is even, the unique odd index survives and carries this minimum. The dropped term is even.

**The odd survivor cannot be exact.** If it were, its true height and $H$ would both be divisible by $2^a$. Their $F$ values are both nine modulo $2^a$. In the original area equality the other three sides would therefore have squares summing to zero modulo $2^a$. For three squares, divisibility of their sum by four forces every base even. Divide by four and repeat to conclude that all three sides are divisible by $`2^{a/2}`$.

For an even index $i$ the following strict length bound contradicts that conclusion on the dropped term, which has $`L_i=L-o_i\lt L-N=a`$.

```math
\nu_2(w(i))\le1+\max(m_i,4)\lt L_i/2 . \qquad (3)
```

To check (3), the bit just before the input is zero. When $`m_i\ge2`$, neither $i+2$ nor $i+4$ can be a multiple of $`2^{m_i+1}`$ because the required residue for $i$ would have that bit one. At $m_i=1$ the numeral ends in `0100` including the last bit of the machine description. At $m_i=0$ it ends in at least two zeros. The run of ones immediately before these two zeros has length at most two. A nonempty instruction table ends with a move code with index at most two. With zero rows the zero row count is preceded by the terminator of the alphabet-size field. Thus $`\nu_2(i+2),\nu_2(i+4)\le\max(m_i,4)`$. For $`d\ge3`$ the factor $`(i+2)^{d-1}+2`$ in $w(i)$ has valuation one. For $d=2$ use $`w(i)=(i+2)(i+4)`$ and one of these two even factors has valuation one. Finally $`E_i\ge9`$ gives strictness.

## Second precision

All three surviving $u_i$ are now upper endpoints. Each is $`2^{L-o_i}`$ or $`C_{e_i}2^{L-d_i}`$. Among the seven successive intervals beginning at $D$, find one $`(s,2g]`$, $g=ps+B$, containing none of their at most six marks $o_i,d_i$. We have $`2g\le m`$. Round each positive $u_i$ again.

* If $`o_i>2g`$, set $v_i=0$.
* Otherwise keep a pure power of two. For a machine endpoint with $`d_i>2g`$, put $`v_i=2^{L-o_i}`$. Keep the other endpoints unchanged.

Each change has size at most $`2^{L-g}`$ by the same delimiter bound. The target now rounds from $H$ to $W$, also within $`2^{L-g}`$ by (1). All the new quantities are multiples of $`2^{L-s}`$. Equation (2) gives

```math
\left|W^p-\sum_i v_i^p\right|\le4p\,2^{L-g}R^k\lt2^{p(L-s)},\qquad W^p=\sum_i v_i^p . \qquad (4)
```

Again there must be three positive terms. A sole positive term could not be $W$. An unchanged endpoint is below $H$ by (2), and $W$ is strictly between consecutive powers of two. Two terms are excluded by Fermat's Last Theorem.

The odd index had valuation $a$ at the first precision. If its $u_i$ were a pure power, its offset would be $`L-a=N>2g`$, so it would have disappeared. Therefore it has machine endpoint $`U=C_{e'}2^a`$, with $e'$ of length $E'$ and offset $o$ satisfying

```math
o+2E'+2=N=2E+2m+3,\qquad o\le s . \qquad (5)
```

Since its second mark $N$ is above $2g$, this endpoint changes to $`P=2^{L-o}`$. The number $W$ is prime to three by construction. Reducing (4) modulo three and using that $p$ is even, precisely **one** of the three positive terms is prime to three. That term is $P$. The other two must be unchanged, since a change to a positive value would also give a power of two. Cancel these two terms from (2) and (4) to obtain

```math
W^p-H^p=P^p-U^p . \qquad (6)
```

## The two changes cannot match

By the machine frame, $`P-U=B'2^a`$ where $`B'=2^{E'+1}-1-\mathrm{val}(e')`$ lies in $`[2^{E'},2^{E'+1})`$. By (5) and $`o\le s\le m`$ we have $`E'\ge E`$. The leading ones give $`H/R\ge1-2^{-(E+1)}`$ and $`U/P\ge1-2^{-(E'+1)}`$. Thus $`H^k\ge(15/16)R^k`$ and $`U^k\ge(15/16)P^k`$ by Bernoulli's inequality and the choice of $E$.

Factor each power difference in (6). Bound each of the $p$ monomials between the lower endpoint raised to $k$ and the upper endpoint raised to $k$. Using $`R/P=2^o`$ and cancelling $`p2^a`$ yields

```math
\frac{15}{16}A\le\frac{B'}{2^{ok}}\le\frac{16}{15}A .
```

By (1) the middle expression is strictly between $2^m$ and $`2^{m+1}`$. Its binary scale gives $`E'=m+ok`$. Substitution in (5) forces $`2E+1=(2k+1)o=(2p-1)o`$, excluded by construction. This closes the dropped-term case.

[Four.lean](Four.lean) checks selected arithmetic steps. [Evidence](evidence.md) separates formal coverage from the hand argument and records the limits at larger arity.
