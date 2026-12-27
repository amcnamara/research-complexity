# The same binary-address DNF with arbitrary unary forms

**Additional candidate, outside the original review pin.** Keep exactly the DNF and data pool of [the depth-four test](depth.md#model-and-the-family), with the least power of two $`N\ge2m^2`$. For the same shifts $`2^{-hn/12}\le\epsilon\le1`$, even at ordinary depth **five** we obtain

```math
\log_2 S\ge \frac{h}{16\Delta}\,m\exp(-32\sqrt{\ln m})
\quad\text{for sufficiently large }m.
\qquad (7)
```

Here $S$ counts formula leaves, $m$ is the number of edges and $`K=\Theta(m^2)`$ counts all input bits. Thus the log-size lower bound has order at least $`K^{1/2-o(1)}`$, including for DAG size up to constant factors in the logarithm. This test allows the bottom inputs to be arbitrary nonnegative unary forms. The [larger or redundant address constructions](unary.md) are unnecessary for (7).

## Pay directly for factors with many selected positions

Use the notation and charge argument of [unary.md](unary.md#what-the-functional-charges), replacing its condition (3). Set

```math
y=\sqrt{\ln m},\quad \theta=1/y,\quad u=m\exp(-32y),
\quad \eta=\frac{\theta h\ln 2}{4096\Delta}.
```

Take $m$ sufficiently large that $`0\lt\theta\lt1/2`$. We can assume $`S\le2^{u/2}`$, since larger sizes satisfy (7). Keep the same definitions of small, medium and large factors with this new $\eta$. If the output is a product, the last paragraph of [the depth-five argument](unary.md#consequence-at-this-depth) still reduces to (1), giving a stronger bound. Consider a sum output.

Fix a top product. On an injective slice, at most $`m/u`$ medium factors have **more** than $u$ selected data bits, by disjointness. For each of these, pay $S$ for the given unary decomposition after averaging. Each term is bounded by one after factor normalization. All remaining medium factors have at most $u$ hits. Within each of these the total cost of terms with $`L_{j\ell}\gt 2u`$ is at most $`t=S2^{-u}`$, since each retained maximum is at most its data mean times $`2^u`$ and that mean is at most $`2^{-L_{j\ell}}`$.

The point of this payment is to lower the allowed bias mass of a sampled label from $`2m`$ to $`2u`$. Sample labels exactly as before with this new cutoff and dummy budget $t$, for **every** medium factor, on **every** raw word. In particular do not remove factors with more than $u$ hits from the probability experiment. The hit count might reveal unknown address bits. Their costs have already been covered directly. Including them also in $H$ and $X$ below only increases the upper bound, since each additional multiplier is at least one.

## Vary the fraction of address bits exposed

Classify a medium hit as heavy for $H$ when $`u_{ej}\gt\theta r`$. All remaining medium hits use $X$. As in [the three factor estimates](unary.md#three-bounds-on-normalized-factors), $`\mathbb E[8^C\mid I]\le\exp(7\eta m)`$. At most $`1/\theta`$ factors per role can be heavy, so each draw hits one with conditional probability at most $`2\eta/\theta`$. This gives $`\mathbb E[8^H\mid I]\le\exp(14\eta m/\theta)`$.

Retain each medium factor independently with probability $`\theta/2`$. A role is free if at most $`2\theta r`$ of its bits are in the retained factors. Conditional on retaining the factor of a light hit, the expected additional exposure is at most $`\theta r/2`$. Hence each summand of $X$ survives with probability at least $`\theta/4`$. Repeating the convexity step (6) gives

```math
\mathbb E[8^X\mid I]\le2\mathbb E[2^{(12/\theta)X_J}].
```

In this last, unconditioned experiment, given the retained selector bits and labels, the free addresses are independent. With plain $`r=\log_2 N`$ bit selectors their point probabilities are bounded by $`\rho=N^{-1+2\theta}\le m^{-2+4\theta}`$. Each free role contributes at most one with conditional mean at most $`2\rho u m/\eta`$, by the bound $`2u`$ for each of at most $`m/\eta`$ sampled labels. The chord bound works because

```math
2^{12/\theta}\,\frac{2\rho u m}{\eta}
\le \frac{2}{\eta}\exp\big((12\ln 2-28)y\big)
\le\eta
```

eventually, since $`1/\eta=O(y)`$. Thus $`\mathbb E[8^X\mid I]\le2\exp(\eta m)`$. Also $`(1+t)^{m/\eta}\le2`$ eventually, since $`t\le2^{-u/2}`$.

## Sum the charges

Hölder gives the combined moment of $`2^{C+H+X}`$ at most $`2\exp(8\eta m/\theta)`$, since $`(7+14/\theta+1)/3\le8/\theta`$. Including the direct payment, the common-slice argument with [Lee's functional](unary.md#what-the-functional-charges) yields

```math
\epsilon\,2^{hn/6}
\le4M S^{1+1/\eta+m/u}\exp(8\eta m/\theta),\qquad
M=\binom m2+n .
```

Here $`8\eta m/\theta\le hn(\ln2)/1024`$. Taking base-two logarithms and using the specified shift gives $`(1+1/\eta+m/u)\log_2 S\ge hn/16`$ eventually. Since $`1+1/\eta\le m/u`$ eventually and $`m\le\Delta n/2`$, this proves (7). The argument uses a bound on summed maxima after averaging unused data. It gives no corresponding bound on the number of unary products after expansion, and does not address arbitrarily small shifts.
