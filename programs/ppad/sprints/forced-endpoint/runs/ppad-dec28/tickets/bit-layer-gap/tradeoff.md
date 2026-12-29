# Two unrestricted answers on the same input

Use the [parent observation model](https://github.com/amcnamara/research-complexity/blob/9a44d91305e806ec5456a282fb242d6babaf2faf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-counts/restriction.md#model) throughout. We improve its quantitative bounds without requiring either answer to be constant on any layer.

## From observations to a fixed cube

There are at most $n$ marks in a set of $`M=4^n`$ addresses. The target is their parity, with exact deterministic correctness. Prepare two threshold boards before receiving either answer. Each threshold tests positivity of the literal right charge $`d_i`$. Use the [prescribed exterior, sign agreement, radius coverage and actual face cap](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#geometry-and-signs) on **every** allowed input for **each** board. Correctness off promise is free. One arbitrary valid full triangle may be supplied with each question. The decoder receives two bits and may use the entire setup including any supplied data. It can query membership again. Both computations may reuse all physical gates, wires and previous observations.

Charge the full explicit print including address wires and headers. Let $q$ bound membership probes to evaluate any one padded face address, including computing the setup, any supplied faces, the three labels, half and orientation. An invalid address contributes zero and each actual address has just one padding. The membership model permits arbitrary processing of visible data. Polynomial-time preparation with polynomial oracle circuits qualifies by evaluating the physical gates once per vertex. Let $Q$ cover all addresses probed in preparation on the empty input and all four subsequent empty-input decoder branches together. Clock the counterfactual branches too. A supplied face is part of the charged data produced by the reduction. No outside party communicates advice by selecting a face.

Write $`z_i=2d_i-1`$. Total charge one makes this precisely the sum of right face signs and reversed left face signs. Write $`H_i(X)`$ for total full faces. For a strict comparison of two counts, use twice its signed words and a negative constant instead, counting all these units in $`H_i`$. In both cases every score is an odd nonzero integer.

For uniform $n$-set $A$, put $`\epsilon=nq/(M-n)\lt1`$ and $`\mu=\mathbb E[H_1(A)+H_2(A)]`$. Except with probability at most

```math
 nQ/M+\epsilon\mu/(1-\epsilon),                         \qquad (1)
```

one fixed truth table decodes on every $`X\subseteq A`$, and each score is a sum of $`H_i(A)`$ signed unit monomials $`[U\subseteq X]`$. This is the [common restriction](https://github.com/amcnamara/research-complexity/blob/9a44d91305e806ec5456a282fb242d6babaf2faf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-counts/restriction.md#paying-for-both-boards-on-the-same-input). Avoid the $Q$ probes and expand each address inspection into its nonzero leaves. Conditional on containing a leaf's required positives, $A$ hits a required negative with probability at most $\epsilon$. Thus the probability that such a hit spoils the leaf is at most $`\epsilon/(1-\epsilon)`$ times its probability of firing at $A$. Sum over all leaves. On success every leaf firing anywhere on the cube fires at $A$, and all its negative tests are automatic there. This includes arbitrary adaptive inspections and different cancellations on different inputs.

On any such good cube put $`H_i=H_i(A)`$, $`L_i=\log_2(2H_i)`$. Everything below holds also on each subcube of dimension $b$ obtained by fixing other variables, with $n$ replaced by $b$. Fixing variables cannot increase coefficient norm and changes parity at most by complementation. One can count only the surviving unit monomials there.

## Normalizing before multiplying

For a Boolean-cube polynomial $P$ write $`\|P\|`$ for the sum of the absolute coefficients in the ordinary multilinear basis $`[U\subseteq X]`$. This norm is submultiplicative since products take unions. In particular $`\|z_i\|\le H_i`$. If $P$ has the desired parity sign, up to a fixed orientation, with absolute margin $m_0$, then

```math
 \|P\|\ge m_0\,3^n.                                     \qquad (2)
```

Indeed its alternating sum with weights $`(-1)^{|X|}2^{n-|X|}`$ has this magnitude or more, and the contribution of one unit monomial has magnitude one by the binomial theorem. Real weights and repeated supports are allowed.

For positive lists of scales $`S_i`$ allowing repetitions, define

```math
 W_i^\sigma=\prod_{a\in S_i}(1+\sigma z_i/a),\qquad
 P=\sum_{\sigma,\tau=\pm1}D(\sigma,\tau) W_1^\sigma W_2^\tau ,
 \qquad (3)
```

where $D$ encodes the frozen decoder by signs with positive sign for even parity. Write $`C_i`$ for the weight at the correct sign of the respective score and $`\rho_i`$ for the absolute ratio of wrong to correct weights. Then $`C_i\ge1`$. Oriented toward the correct answer the value of $P$ is at least

```math
 C_1C_2(1-\rho_1-\rho_2-\rho_1\rho_2).
```

The wrong weights can be negative. This bound allows all three wrong branches to act against us. Whenever the displayed expression is at least $`m_0\gt0`$ everywhere, (2) implies

```math
 n\log_2 3+\log_2 m_0
 \le 2+\sum_i\sum_{a\in S_i}\log_2(1+H_i/a).             \qquad (4)
```

Relative to the [earlier dyadic calculation](https://github.com/amcnamara/research-complexity/blob/9a44d91305e806ec5456a282fb242d6babaf2faf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-counts/lists.md#an-unsigned-bound-for-arbitrary-decoding), this keeps the margin from dividing by every scale and uses first powers. It is an inequality on the fixed cube. It does not require printing rational face weights, learning the shifts from the input, or paying for evaluating a new decoder.

## A larger leading constant

Take $`S_i=\{23^j:-1\le j\le\lfloor\log_{23} H_i\rfloor+2\}`$. If $`|z_i|=23^a x`$ for $`1\le x\le23`$ with $a$ its floor index, consider the factors at indices $`a,a+1`$ and $`a-1,a+2`$. For $`w=x+23/x\ge2\sqrt{23}\gt9591/1000`$, their two paired absolute ratios are

```math
 \frac{24-w}{24+w}\le \frac{429}{1000},
 \qquad
 \frac{12168-23w}{12168+23w}\le\frac{965}{1000}.
```

Here $`w\le24`$ by the range of $x$. All other ratios are at most one. Their product with these two is at most $`207/500`$, giving $`m_0=151/250000`$ by (3).

For $`h=\log_2 H`$, $`a=\log_2 23`$, use $`\log_2(1+2^v)\le1+\max(v,0)`$. Summing the arithmetic progression gives

```math
 \sum_{j=-1}^{\lfloor h/a\rfloor+2}\log_2(1+H/23^j)
 \le h^2/(2a)+O(h+1).
```

Thus on **every good top set** the larger activity obeys

```math
 \boxed{\log_2\max(H_1,H_2)
 \ge\sqrt{(\log_2 3)(\log_2 23)n}-O(1).}                 \qquad (5)
```

The coefficient is about $2.678$, improving the previous worst-cap coefficient $`\sqrt{\log_2 3}/2`$ and mean-total coefficient $1/2$. A finite bound follows by retaining the sum in (4). With $`q,Q=2^{o(n)}`$, (5) holds for a $`1-o(1)`$ fraction of top sets when the caps are subexponential. Even without such caps, if the lower bound on total good-top activity is $B$, (1) gives $`\mu\ge (1-nQ/M)B/(1+\epsilon B/(1-\epsilon))`$. One may take $`B=2^{\sqrt{(\log_2 3)(\log_2 23)n}-O(1)}`$ here.

## Unequal prices on one restriction

Take $`J_1=\{\lfloor\log_2 |z_1(X)|\rfloor:X\subseteq A\}`$ and put

```math
 U_1=\sum_{j\in J_1}\log_2(1+H_1/2^j)
 \le L_1 |J_1|\le L_1^2.
```

Choose any positive integer $t$. On the first score take $t$ copies of each occupied dyadic scale $`2^j`$. On the second take $`2^{jt}`$ for $`0\le j\le\lfloor(\log_2 H_2)/t\rfloor`$. Then $`\rho_1\le3^{-t}`$. For the second score let $`x=|z_2|/2^{jt}`$ at its own floor index, so $`1\le x\le2^t`$. Its single factor gives $`C_2\ge 1+x`$ and $`\rho_2\le(x-1)/(x+1)`$. Together these give the uniform oriented margin

```math
 C_1C_2(1-\rho_1-\rho_2-\rho_1\rho_2)
 \ge 2-2x/3^t\ge 2/3.
```

This is useful even when the second approximation alone has almost no advantage. Equation (4) gives

```math
 n\log_2 3-\log_2 6\le t U_1+L_2(1+L_2/t).
```

Set $`t=\lceil L_2/\sqrt{U_1}\rceil`$ and repeat with the roles exchanged. Hence

```math
 \begin{aligned}
 n\log_2 3-\log_2 6&\le U_1+L_2+2L_2\sqrt{U_1},\\[0pt]
 n\log_2 3-\log_2 6&\le 4L_1 L_2.                          \qquad (6)
 \end{aligned}
```

For the last inequality name the smaller $L_i$ first. In particular a board of polynomial activity in $n$ forces the other to use $`2^{\Omega(n/\log n)}`$ units. Bounded activity on one side forces exponential activity on the other. These prices occur on the same good input.

For $`L=\max_i L_i=o(n)`$, each $`U_i\le L^2`$ and (6) force **each** score separately to occupy $`\Omega(n^2/L^3)`$ dyadic scales. In fact $`U_i\le L\sqrt{U_i}`$ and $`|J_i|\ge U_i/L`$. If one score uses boundedly many scales, then $`L=\Omega(n^{2/3})`$ even with arbitrary scale use on the other score. If one score takes only a bounded number of distinct absolute values, include just these exact values as scales and set its leakage to zero. Take a single scale one for the other score. Then its correct weight minus the absolute wrong weight is two, giving $`m_0=2`$ and $`L=\Omega(n)`$ by (4). These conclusions permit both bits to depend on the identities of the marks.
