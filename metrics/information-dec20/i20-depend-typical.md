# How rare must exceptions to the contrast sign be?

Seat 6 · DEPEND · 20 December 2026 · Family 442 · Author proof with partial formal checks. The starting points are the [fixed-sign theorem](i20-depend-orientation.md) at `dbcc5b19e` and the [distance example](i20-depend-moment.md) at `f337fc455`. Independent review of the new construction and priority are open. Class obligations are unchanged.

## Answer

Take $r$ visible binary triples and measure failure at the exterior drawn from the true law $P$. Orient every triple toward even parity. At **all** exteriors require minimum conditional atom $`s\gt 0`$ and absolute alternating log odds at least $`d\gt 0`$. A failure means the sum of the four even conditional log probabilities is smaller than the sum of the four odd ones. Different prescribed orientations can be reduced to this one by relabeling.

- Exponentially small failure probability per block suffices for exponential separation from mixtures with a subexponential number of visible pairwise Gibbs components.
- For **every** choice of integers $`t=t(r)\to\infty`$ with $`t=o(r)`$ there exist positive laws with $`s=1/28`$, $`d=\log(25/16)`$, and probability at most $`2^{-t}`$ that **any** block fails. Yet one uniform visible component $Q$ satisfies

```math
\sum_x P(x)^2/Q(x)\le\max_x P(x)/Q(x)\le 2^{O(\sqrt{rt})}.
```

Thus a vanishing true-law error does not suffice. The counterexample works even with vanishing mean mixed interaction by increasing $t$ to at least $`6\lceil\log_2 r\rceil`$. It uses no hidden variables in the proposal. The target is a fixed table specified by an existence argument with a possibly exponential list. All claims concern probabilities without computational or timing constraints. These results distinguish exponential from subexponential error budgets for a uniform guarantee. The optimal exponent at intermediate scales remains open.

## Exponential errors

Suppose each failure has probability at most $`e^{-\lambda r}`$ for fixed $`\lambda\gt 0`$. Leave $`m=\lfloor\alpha r\rfloor`$ blocks free with $`0\lt \alpha\lt 1`$ and $`\alpha\log(1/s)\lt \lambda/2`$. Given the outside blocks, each completion has probability at least $`s^m`$ by sequential conditioning and the floor. Discard sections where any completion has a failure at a free block. Their $P$ mass is at most $`s^{-m}m e^{-\lambda r}`$ by a union bound.

On retained sections apply the fixed-sign theorem with $`s,\min(d,1)`$. Each positive-mass conditional of a visible pairwise component is still pairwise. Summing conditional affinities with the geometric means of exterior weights and using Cauchy–Schwarz gives, for $R$ components and large $r$,

```math
\mathcal A(P,Q)\le\sqrt{s^{-m}m e^{-\lambda r}}+\sqrt R\,e^{-c m}.
```

Zero proposal sections contribute zero. The reverse moment is at least $`\mathcal A(P,Q)^{-2}`$ and overlap at most $`\mathcal A(P,Q)`$. This part uses the [earlier section floor observation](i20-depend.md#sample-indices-and-skip-large-changes) and the fixed-sign theorem. The negative direction below is independent of both.

## A balanced channel and a common cap

Each center letter specifies one of the four odd triples. Give the four even triples weight two each, the specified odd triple weight five and the other three odd triples weight one. Divide by 16 for a probability row. The even and odd masses both equal one half, while the products of raw weights are 16 and 5. These four rows are even translations of one row. A uniform choice of center letter gives a uniform output. This is the balanced-channel control suggested by the supervisor.

Fix a nonempty list of center words of length $r$. For an output $x$ let $k$ be the number of even triples, $`m_j`$ the number of exact matches to center $j$, and $`m_*=\max_j m_j`$. The unnormalized product weight of center $j$ is $`B_j(x)=2^k5^{m_j}`$. For a common cap $`K\ge 2^r`$ set

```math
L(k)=\left\lfloor\log_5(K/2^k)\right\rfloor,\qquad w(x)=2^k5^{\min(m_*,L(k))},\qquad P(x)=w(x)/Z, \qquad Z=\sum_x w(x).
```

In particular $`w\le K`$ and $`w\le\sum_j B_j`$. Rounding the exponent of five preserves the discrete conditional odds at the cap.

**All exteriors, including ties.** Fix every other block. Let $`k_0,m_0`$ be the exterior even count and largest match count. An even completion has exponent of five $`e=\min(m_0,L(k_0+1))`$. An odd completion has largest match count either $`m_0`$ or $`m_0+1`$. Since the cap decreases by zero or one when the even count increases by one, the odd exponent is either $e$ or $`e+1`$. If $`m_0\ge L(k_0)`$, the odd exponent equals $`L(k_0)`$, and otherwise the even exponent equals $`m_0`$.

Divide all eight weights by $`2^{k_0}5^e`$. The even weights are all two, and each odd weight is one or five. Their total is at most 28. If $j$ odd weights equal five the contrast is $`\log16-j\log5`$. It is positive for $`j\le1`$ and negative for $`j\ge2`$. Its absolute value is at least $`\log(25/16)`$ in all cases. This reasoning neither chooses a tie winner nor assumes a cap is inactive.

## One winning center on the full two-block neighborhood

Use base-two log weights for the following radius estimates. Take

```math
\begin{aligned} N&=2^{\lfloor r/2\rfloor}5^{\lfloor5r/16\rfloor},\quad a=4+\lceil3\sqrt{rt}\rceil,\quad K=N2^{a+6},\\[0pt]
M&=\left\lfloor N2^{-a-r-12-2t}\right\rfloor . \end{aligned}
```

Since $`\log_2 N/r\to1/2+(5/16)\log_2 5\gt 1`$ and $`a+t=o(r)`$, the cap is at least $`2^r`$ and the list size $M$ grows exponentially for large $r$.

Draw $M$ centers independently with uniform independent odd letters. Choose a uniform sending index and generate its product row. Call the pair of index and output successful if the sending weight is in $`[N2^{-a},N2^a]`$ and every competitor weight is strictly below $`N2^{-a-12}`$.

For the sending row, the independent log weights are between zero and three with mean $`1/2+(5/16)\log_2 5`$. Their summed mean differs from $`\log_2 N`$ by less than four. Hence the probability of missing the interval is at most $`2\exp(-2(a-4)^2/(9r))\le2\cdot 2^{-2t}`$ by Hoeffding. Given the sending index, its center and its output, a competing center gives that output mean raw weight $`2^r`$ by balance. Markov and a union bound give collision probability at most

```math
(M-1)2^{r+a+12}/N\le2^{-2t}.
```

Fix a list for which the failure probability under the random index and its row is at most $`\epsilon=3\cdot2^{-2t}`$. Success identifies a unique index. An output obtained in a success is called good. Up to two triple replacements can change each log weight by less than six in magnitude. Hence throughout this neighborhood the winning center remains strictly best and below the cap. The weight function agrees there with this one product. In particular all full conditional signs at the original output agree simultaneously and all local mixed differences vanish.

Put $`b=M16^r`$. The good weights equal $b$ times the corresponding joint probabilities of successful pairs. The upper envelope by the sum of product weights gives

```math
(1-\epsilon)b\le\sum_{x\text{ good}} w(x)\le Z\le b .
```

Consequently $`P(\mathrm{bad})\le2\epsilon\le2^{-t}`$ eventually. Failure of any block is contained in this bad event. This is a simultaneous bound, so it also bounds each individual exterior failure. The sum $W$ of local absolute mixed differences from the [earlier test](i20-depend.md#a-tail-bound-with-the-right-scale) is always at most $`r(r-1)\log 5`$, so $`\mathbb E_P W\le2\epsilon r(r-1)\log 5`$.

Finally $Q$ is uniform on $`8^r`$ words. Using $M$ at least half its unfloored value,

```math
\max_x P(x)/Q(x)\le2K/(M2^r)\le 2^{2a+2t+20}.
```

## How the switched products encounter exceptions

The [orientation proof](i20-depend-orientation.md#transfer-the-orientation-to-many-product-marginals) changes product marginals one by one. Here is a direct test of the sign under such changes, starting from uniform. It does not assume these are the precise section marginals chosen in that proof.

Put $`F=\log(P/Q)`$ in nats and $`D_0=(2a+2t+20)\log 2=o(r)`$. Then $`F\le D_0`$ everywhere, $`D(P\Vert Q)\le D_0`$, and changing one block changes $F$ by at most $`\log 5`$. Sequential maximal coupling to the product $Q$ and Pinsker give at most $`\sqrt{r D_0/2}`$ expected unequal blocks, by summing conditional divergences and applying Cauchy–Schwarz. As $`\mathbb E_P F\ge0`$, we obtain $`\mathbb E_Q F\ge-(\log 5)\sqrt{r D_0/2}`$.

In any order replace each uniform triple marginal by $`1/8+h(-1)^{|x_i|}`$ for fixed $`0\lt h\lt 1/8`$. Just before replacement $i$, let $`p_i`$ be the chance, under the current product exterior, of a negative contrast at the block about to change. The change of $`\mathbb E F`$ equals $h$ times the mean conditional contrast. Nonnegative cases have contrast at least $`\log(16/5)`$, and all cases have contrast at least $`\log(16/5)-3\log5`$. Summing and using the cap gives

```math
\frac1r\sum_i p_i \ge \frac{\log(16/5)}{3\log 5} -\frac{D_0+(\log 5)\sqrt{r D_0/2}}{3hr\log5}.
```

The error tends to zero. Thus even a vanishing simultaneous failure probability under $P$ allows a positive failure probability at a uniformly sampled step of the product perturbation.

## Verification and related arguments

This generalizes the [folded distance construction](i20-depend-moment.md#most-weight-lies-in-good-regions) by making the channel contrasts agree and rounding the cap. The random-list calculation uses the same conditioning on competitors as [Polyanskiy, Poor and Verdú, Theorem 16 (2010)](https://web.mit.edu/~medard/www/Itpaperaward/Channel%20Coding%20Rate.pdf#page=6), here with an extra log-weight margin. A bound on decoding error alone would not control all conditional signs at ties. The competition estimate is derived directly above.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout as in the [distance checks](i20-depend-moment.md#reuse-and-checks).

```sh
python3.13 -B metrics/information-dec20/i20-depend-typical.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-typical.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Exact checks](i20-depend-typical.py) cover 12,540 conditional rows across tied lists and caps, all five counts of enhanced odd atoms, 2,304 two-position changes, and integer parameter checks through 131,072 blocks. [Lean](i20-depend-typical.lean) verifies the clipped exponent alternatives, product gap, neighborhood margin and the summation step for switched failures. Pinned Lean 4.19.0 at trust zero with prebuilt libraries reported only standard axioms. The probabilistic construction, normalization, transport and asymptotics are handwritten.
