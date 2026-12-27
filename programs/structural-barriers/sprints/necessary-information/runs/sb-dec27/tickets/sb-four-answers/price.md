# Three reports are sharp up to an additive constant

Here is a fixed supplier budget test of the [three-report comparison](proof.md#three-reports-at-lower-auxiliary-error). For a task $F$ and the particular binary lift $F'$ of its displayed decoder, write $`q_e(F,p)`$ for the minimum report length over all public-coin chains at pointwise error at most $e$ and supplier cost at most $p$. The comparison gives

```math
q_{1/3}(F,p)\le 3q_{1/16}(F',p).
```

For every integer $`p\ge0`$ and $`r\ge1`$ we construct a task satisfying all the hypotheses with

```math
3r-16\le q_{1/3}(F,p)\le 3q_{1/16}(F',p)\le 3r.
\qquad (1)
```

Thus the constant three in this comparison cannot be decreased, even with additive cost $`o(r)`$. The lower bound permits arbitrary redesign of both chain maps and the reader. It concerns a **specific lift** and a specified first budget. The family has much larger cover weight than $r$.

## Seven parity questions per direction

Use the four labels and the seven tests $T$ from the main proof. Two of them, $`t_1,t_2`$, return the two coordinate bits. Let $`H=\mathbb F_2^r`$, $`J=T\times H`$, $`d=7\cdot2^r`$ and $`n=2048(p+1)`$.

* Ordinary suppliers are words $`x\in J^n`$. Include one extra supplier $`\ast`$.
* An observer has a row $`u\in[n]`$ and a tuple $`W=(W_t)_{t\in T}\in H^T`$.
* A reader has $`z=(v,t,a)\in[n]\times T\times H`$. Require $`Q(y,z)=[u=v]`$. For ordinary suppliers require $`P(x,z)=[x_v=(t,a)]`$. For $`\ast`$ require $`t\in\{t_1,t_2\}`$ and $`a=e_1`$, the first unit vector.

On exactly these triples return $`a\cdot W_t`$ over the binary field. The first separate decoder uses zero bits. Use the exact decoder $`D_2(l,(v,t,a))=t(l)`$. For ordinary suppliers the sender knows the unique active query and can choose any label giving its answer. Every test takes both values. For $`\ast`$ send the ordered pair of first bits of $`W_{t_1},W_{t_2}`$. Those two questions realize all four answer patterns at a single supplier and row. Hence two exact bits are necessary against all separate encoders, as well as sufficient.

Here $w=nd$. One rectangle per reader suffices. Sample an ordinary supplier uniformly and choose its legal question in a uniform row. A rectangle of positive mass with $k$ right questions must use $k$ distinct rows. It requires each prescribed entry of the word, so its mass is at most $`(k/n)d^{-k}\le1/(nd)`$. Average the fractional covering inequalities.

The decoder columns are already normalized. In the lift a legal question has exactly the test in the observer input. The observer can send its $r$-bit block without a first message, so $`q_{1/16}(F',p)\le r`$. This proves the two upper bounds in (1).

## Removing the advantage of the first message

Suppose a chain of lengths $p,q$ works. Draw the ordinary word, row and seven blocks independently and uniformly, and read the query in that row of the word. Fix a tape attaining average success at least $2/3$. For a possible first message $m$, row $u$ and query $`j=(t,a)`$, let $`C_{m,u}(j)`$ be the probability over $W$ of the right answer at this row and query if the observer is given $m$. Define this expression at every $j$ using the public maps and arbitrary defaults. No guarantee on counterfactual messages is assumed.

Write $`\bar C_{m,u}`$ for its uniform query average. For fixed $m$ the independent centered scores $`C_{m,u}(X_u)-\bar C_{m,u}`$ have ranges of length at most one. For $`s\gt0`$, the exponential moment of $s$ times their sum is at most $`\exp(ns^2/8)`$. For example the log moment of each centered summand starts with value and derivative zero, and its second derivative is a tilted variance at most $1/4$. Bounding the exponential of a maximum by a sum and using Jensen gives

```math
\mathbb E\max_m\frac1n\sum_{u=1}^n
 \big(C_{m,u}(X_u)-\bar C_{m,u}\big)
\le\frac{p\ln 2}{ns}+\frac{s}{8}\le\frac1{64}
```

at $`s=1/16`$. This pays for **any** choice $`m=A(X)`$. The first sender does not know the row. Consequently there are fixed $m,u$ with $`\bar C_{m,u}\ge2/3-1/64`$. At these values the observer maps the seven independent uniform blocks into a single report, and the independent question is uniform on $J$. This is a comparison of expected scores, with no presumption that the chosen message is correct on every query.

## Recovering an arbitrary parity

Write $`M=M(W)`$ for the $q$-bit report at these fixed values. Use decoder signs $`d_{b,t}(a)\in\{-1,1\}`$ for any possible report $b$, with zero encoded by $+1$. Put

```math
z_{b,t}(w)=2^{-r}\sum_{a\in H}d_{b,t}(a)(-1)^{a\cdot w}.
```

By character orthogonality, $`\sum_{w\in H}z_{b,t}(w)^2=1`$. Indeed all terms with different directions in the expanded square cancel upon summing over $w$. Our success guarantee says

```math
\mathbb E_W\sum_{t\in T}|z_{M,t}(W_t)|
\ge 7(1/3-1/32)\gt2+1/10.
\qquad (2)
```

For any seven numbers $`x_t\in[0,1]`$,

```math
\sum_t x_t\le2+\sum_{U\subseteq T,\ |U|=3}\prod_{t\in U}x_t.
\qquad (3)
```

To see this, take independent indicators with these means and let $N$ be their sum. Apply $`N\le2+\binom N3`$ and take expectations. The indicators are just a proof of the scalar inequality. The scores on the selected report can be arbitrarily dependent.

For a fixed triple $U$, apply Cauchy–Schwarz and then sum over all reports before using independence,

```math
\begin{aligned}
\left(\mathbb E_W\prod_{t\in U}|z_{M,t}(W_t)|\right)^2
&\le\sum_b\mathbb E_W\prod_{t\in U}z_{b,t}(W_t)^2\\[0pt]
&\le 2^q 2^{-3r}.
\end{aligned}
```

Combining (2) and (3) gives $`1/10\lt35\cdot2^{(q-3r)/2}`$. Since $`350^2\lt2^{17}`$ and lengths are integral, $`q\ge3r-16`$. This proves (1). The proof has no requirement that the observer encode the blocks separately.

The coefficient here compares the original optimum with the binary optimum for the indicated expansion. It does not bound below the ratio of two worst-case optima taken over unrelated tasks. In this example $`3r=o(w)`$ as $r$ grows. The construction therefore tests the price of a transfer while respecting the uniform conclusion.

## Both separate budgets can be necessary

For $`p\ge12`$ one can attain (1) with **both separate optima equal to two** at their respective error requirements. Append to every supplier an independent word in $`[16]^3`$. Add a single new reader question admitted by every supplier. The old observers exclude it. Additional observers admit only that question and ask whether one named entry of the new word equals their proposed value.

The fractional weight stays $nd$. The old column rectangles on the enlarged suppliers can each include the new question. Together these rectangles cover it since every supplier had a legal old question. Restriction back to fixed extra data and the old questions gives the converse.

Use the [three-label test at the parent pin](https://github.com/amcnamara/research-complexity/blob/c2666a2b0814c265d8ee36d96849d56bcbd5f7b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/labels.md#the-label-test) as the first message on all inputs. The old decoder ignores it. On the new question, the test accepts true guesses with ideal probability $`61/90`$ and false ones with $`29/90`$, with slack for finite rounding. A one-bit encoder would give a one-bit solution for the isolated test by fixing the old supplier data. Its acceptance gap between true and independently uniform guesses must be at least $`7/24`$, while orthogonality of the three centered coordinate projections bounds it by $`1/(2\sqrt3)`$ as shown at the pin. For the exact code use the first coordinate test $`t_1`$ at the new question, sending a label with that coordinate equal to the answer. The original two-question obstruction still forces two bits.

In the auxiliary chain the supplier can send all twelve new bits. The observer reports the appropriate $r$-bit parity block in the old mode, and the single test answer padded to $r$ bits in the new mode. The question tells the reader which decoding rule applies. This is exact. Restricting the original task back to the old mode still gives the lower bound for **every** $p$-bit supplier strategy. The new and old inputs need no mode bit in either message.
