# Entropy and affine prediction on the complete four-vertex cycle space

DEPEND · j20-depend-nonregular-code · 21 December 2026 · start `cc1e5d62a`. Scoped results by hand, with a required numerical enclosure and partial Lean checks. Independent review and priority open.

## Comparison

Let $C$ consist of the even-degree edge subsets of the complete graph on four vertices. There are eight letters, the empty set, four triangles and three four-cycles. The request is known and fixed, the uniform law $P$ on $`C^n`$. With no observations or shared seed a private encoder sends one of $M$ labels, followed by a private draw from the selected distribution. Each distribution is in the closure of the family proportional to $`\exp L`$ on all $`6n`$ visible bits, with $L$ an arbitrary real quadratic including fields, any cross edges, and no hidden vertices. This costs $`\lceil\log_2 M\rceil`$ bits. Parameters and computation are free. The encoder uses the mixture weights, so simulation and mixing agree exactly. Measure whole-word TV, in particular at tolerance $`1/8`$.

The [earlier mask comparison](j20-depend-linear-support.md#a-strict-gap-in-the-criterion) with its [check](j20-check-linear-support.md) gives the unrestricted lower rate $`3-\log_2((1+\sqrt{57})/2)`$ and upper rate one. The one- and two-copy legal-only face counts are four and sixteen. Prior exposure included these counts and the [four-bit](j20-depend-weighted-parity.md) and [positive](j20-depend-parity-interior.md) order estimates. The initial prediction was a one-bit rate. A larger legal face on a fixed tile or a strict gain via leakage would falsify it. Translations by $C$ and graph symmetries preserve the model. Independent products multiply list sizes and add at most their TV costs. The lower bounds include joint decoders that dispense with any prescribed partition.

**Unrestricted improvement.** At every fixed positive overlap the lower rate is at least $`11/12`$ bits. More precisely, with $`\omega=1-\mathrm{TV}(P,Q)`$ for an $M$-component mixture $Q$,

```math
\frac{11n}{12}\le\log_2 M+\frac{93}{43}\log_2(1/\omega). \qquad (1)
```

**Sharp transfer.** One bit suffices even exactly. Any exponential saving requires violating a prediction condition. On each component, after choosing a vertex per copy, try to recover the three incident edges from all remaining edges by affine prediction. Allow coefficients polynomial in $`o(n)`$ arbitrary real summaries of the word. If the degree is bounded and the mean error vanishes with bounded evaluated coefficient norms, then the rate is at least one. The exact version allows unbounded norms. The statement below gives the coverage threshold and permits subexponentially many different predictors per label.

## Entropy with an order cost

Use natural logs, $`h(x)=-x\ln x`$ with $`h(0)=0`$, $`K=\ln2`$. For any law $R$ supported on $`C^n`$ and quadratic component $q$ we prove

```math
H(R)\le \frac{25}{12}Kn+\frac{50}{43}D(R\Vert q). \qquad (2)
```

Assume $q$ positive, passing to limits for finite divergence at the end. Take two independent draws from $R$ and let $S$ be their bitwise difference. At each changed position the two local words are determined up to order by their agreement bits together with the mask. They are also determined up to order by their disagreement bits and the mask. Indeed, for any nonempty $`s\in C`$ only zero and $s$ are supported on $s$, and only zero is supported on its complement. Write $J$ for the list of these unordered pairs.

Under two independent proposal draws, conditional on the mask, agreement and disagreement bits are independent. Crossing edges in the sum of two quadratic scores cancel in sign coordinates. Under the true pair law $J$ is a common function of those two sectors given the mask. Thus $`H(J\mid S)\le2D(R\Vert q)`$ by conditional mutual information and the divergence chain rule.

Reveal $`S,J`$ and then the two words in parallel, letter by letter. At one position let $`P,P'`$ be the two conditional letter laws given their respective pasts alone. They are independent random vectors of the same law, with mean $p$. Set $`u=\sum_j p_j^2`$ and let $s$ now denote the local mask distribution. The local contribution after separating out $`H(J\mid S)`$ and using subadditivity on $`H(S)`$ is at most

```math
H(s)+(1-u)K+\sum_j p_j\mathbb E h(P_j) -\mathbb E\,\mathrm{JS}(P\otimes P',P'\otimes P), \qquad (3)
```

where $`\mathrm{JS}`$ is the average divergence to the midpoint. At equality of the two letters, retain only the two pasts and equality. Their common law has weights proportional to $`P_j P'_j`$, so its cross entropy against $P$ gives the third term after including the event weight. On change retain the unordered pair and the pasts. For each such pair the entropy saving over a fair order bit is exactly its contribution to the last term, by swapping the two weights. The diagonal contributes zero.

### A scalar charge for variable posteriors

For distributions $`P,Q`$, write $`\rho=\sum_j\sqrt{P_j Q_j}`$. The [binary entropy chord](j20-depend-parity-interior.md#two-binary-entropy-facts) gives $`\mathrm{JS}(P\otimes Q,Q\otimes P)\ge K(1-\rho^2)\ge K(1-\rho)`$. For independent copies the expected last expression equals $`K\sum_j \mathrm{Var}(\sqrt{P_j})`$.

For one atom put $`x=\mathbb E P_j\gt 0`$, $`W=\sqrt{P_j}`$, $`w=\mathbb E W`$ and $`d=h(x)-\mathbb E h(P_j)`$. We use

```math
d\le L(x)\mathrm{Var}(W),\qquad L(x)=3-\ln x+2\ln((1+2\sqrt{x})/3).
```

Indeed for $`f(w)=2w^2\ln w`$ the second derivative is $`6+4\ln w`$. In Taylor's integral remainder, Jensen under density $`2(1-t)`$ for $`0\le t\le1`$ bounds the coefficient of $`(W-w)^2`$ by $`3+2\ln((2w+W)/3)`$. This extends to $`W=0`$ by continuity and $`w\gt 0`$. Use $`W\le1`$ and $`w\le\sqrt{x}`$. After averaging, the other term is $`f(w)-x\ln x\le-(\ln x)\mathrm{Var}(W)`$. This proves the bound. The function $L$ is positive and decreasing, as follows also from $`L(x)=3+2\ln((2+1/\sqrt x)/3)`$.

Take $`c=.28`$ and $`t(x)=\min(c,x+K/L(x))`$ with $`t(0)=0`$. Since $`0\le d\le h(x)`$,

```math
x\mathbb E h(P_j)-K\mathrm{Var}(W) \le (x-t(x))h(x)+c\mathbb E h(P_j).
```

Thus it suffices to bound

```math
H(s)+(1-u)K+\sum_j(p_j-t(p_j))h(p_j)\le(2-c)\frac{25}{12}K. \qquad (4)
```

In fact summing (3) then gives $`2H(R)\le2D(R\Vert q)+(2-c)(25/12)nK+cH(R)`$, proving (2).

### An omitted difference

The four largest atoms realize at most six of the seven nonzero differences. Choose an omitted one. Translation by it pairs the top four with the other four. For a pair of masses $`x,y`$, larger first, its contribution to that mask probability is $`2xy`$. Use cross entropy for $s$ with weights $`\alpha=.21`$ on zero, $`\beta=.085`$ on the omitted mask, $`\gamma=(1-\alpha-\beta)/6`$ on each other mask. Write

```math
f_\lambda(x)=x^2\ln(\gamma/(2\alpha))+(x-t(x))h(x)-\lambda x .
```

For each pair it suffices to verify

```math
\ln(2/\gamma)+\lambda+ 4(f_\lambda(x)+f_\lambda(y)+2xy\ln(\gamma/\beta)) \le(2-c)\frac{25}{12}K . \qquad (5)
```

Average over the four pairs using the same $`\lambda`$ and their total mass one. This gives (4), since $`s_0=u`$.

Choose $i$ from zero through nine so the fifth largest mass lies in $`[i/50,(i+1)/50]`$. The [interval program](j20-depend-nonregular-code.py) proves (5) on $`x\ge i/50`$, $`0\le y\le(i+1)/50`$, $`x\ge y`$, $`x+y\le1`$. It takes $`-1000\lambda`$ successively equal to

```math
357,\ 342,\ 327,\ 310,\ 302,\ 302,\ 283,\ 259,\ 241,\ 227.
```

The 41,086 visited boxes include discarded regions. This uses only the [preceding arithmetic helpers](j20-depend-parity-interior.py) with integer endpoints scaled by $`10^{24}`$, outward products, reciprocals and square roots, and correctly rounded Decimal logs with two units of padding at that scale. On each atom interval use a lower bound for $t$ from its left endpoint since $h$ is nonnegative. Near zero the code uses $`0\le h\le1`$ when the interval extends beyond $`1/4`$.

For (1), normalize the pointwise minimum of $`P,Q`$ by its mass $`\omega`$ and extend to the label using the mixture posterior. The density relative to either word law is at most $`1/\omega`$. The resulting entropy is at least $`3nK-\ln(1/\omega)`$, and by the joint divergence chain rule the mean divergence of its label conditionals to the original components is at most $`\ln(1/\omega)`$. Apply (2) and spend at most $`\ln M`$ on the label.

## Sharp rate under affine prediction

Use sign coordinates. At each copy choose one vertex. The three opposite rim edge signs $`x_1,x_2,x_3`$ are free, and the spoke signs are exactly $`x_1x_2,x_1x_3,x_2x_3`$ by the degree conditions. An affine predictor for a spoke uses all $`3n`$ free signs. Its intercept and slopes are polynomials of degree at most $d$ in $k$ real numbers $z$ that can be arbitrary functions of the whole word.

Consider any subset of legal words where the same predictors work. If all predictions are exact, its cardinality is at most

```math
4^n\binom{k+3nd}{k}. \qquad (6)
```

More generally assume the evaluated absolute coefficient sums, including the intercept, are at most $B$ for every row. If all errors have absolute value at most $`\delta\le1`$, and $`j\ge0`$ is an integer with

```math
8^n(B+1)^{3n}\delta^{j+1}\lt 1,
```

then the cardinality is at most

```math
4^n\binom{k+3nd}{k}\binom{3n+j}{j}. \qquad (7)
```

Indeed, each word has an indicator polynomial in the free signs, the product of $`(1\pm x_i)/2`$ with signs chosen for that word. Its absolute coefficient sum is one. In each monomial replace squares by one and any within-copy pair of distinct signs by its affine predictor plus a residual variable for that spoke. Every replacement lowers free degree at least one. After at most $`3n`$ steps along a branch there is at most one free sign per copy. The coefficient degree in $z$ is at most $`3nd`$. With the residuals set to their actual errors the evaluations agree exactly. Under exact prediction keep only terms without residuals. This gives (6) by counting features since the evaluation matrix is the identity.

In the approximate case truncate at residual degree $j$. For each point, evaluate the coefficient polynomials at its own $z$ before bounding the expansion. Each step multiplies the total absolute weight along the expansion tree by at most $`B+1`$, so the discarded terms change each entry by at most $`(B+1)^{3n}\delta^{j+1}`$. The evaluation matrix stays invertible by diagonal dominance, giving (7) by counting retained features. No discretization or bounded range of the summaries is used.

For bounded $`d,B`$, $`k=o(n)`$ and $`\delta=o(1)`$ one can choose $`j=o(n)`$ and both binomial costs are subexponential. The same rate holds if each covered word has mean absolute error $`o(1)`$ over spokes, uniformly on the covered set. Discard copies with some error larger than the square root of the mean bound. Record the exceptional locations and their free signs at cost $`o(n)`$ bits. Pinning those values preserves the remaining prediction format and the row bound. Apply (7) to each resulting set. Exact prediction needs no coefficient bound. In particular any real affine system with full column rank on the spoke variables gives (6) with $`k=0`$ by solving for them. Even rank deficiency $`o(n)`$ suffices by recording the free spoke parameters.

Allow $`\exp(o(n))`$ such descriptions per label with uniform asymptotic bounds. It is enough that the total mixture-weighted mass of legal words missed by their own label's descriptions is smaller than $`\omega`$ by a fixed positive amount. The union of the covered sets must then have target mass bounded below, since the remaining overlap is at most this missed mass. Counting by (6) or (7) gives $`\log_2 M\ge n-o(n)`$. In particular if the mixture has bounded row norms and vanishing mean absolute prediction error on legal outputs, discard words beyond the square root of that bound by Markov. Exponentially cheaper simulation would require violating this coverage test.

For attainment in the exact affine subclass, require each spoke **bit** to equal the ordinary sum of its two incident rim bits. The negative sum of squared discrepancies exposes the four legal letters with at most one rim bit set. Translating by the triangle of all rim edges gives the complementary four. Uniformly choosing one of these faces per copy and sampling uniformly within it realizes the target exactly. The affine equations also hold in signs after a change of constants.

## A barrier for a site-by-site entropy proof

The scalar order method has a strict limitation even if one retains the exact conditional order costs. Replace the third term in (3) by the true entropy of the common letter given the two histories and local equality, weighted by its probability. Call the resulting expression $W$. A proposed sitewise proof of one bit by sorting, as in the positive-parity argument, would use

```math
W-4K\le c(\mathbb E H(P)-2K),\qquad 0\le c\le2 . \qquad (8)
```

This is false for abstract random conditional laws. The same counterexample works with (3).

Let $F$ be the four-letter face used for attainment. Its six pair differences are distinct and the missing difference $d$ is the triangle of all rim edges. Take $`z\in F+d`$. For $`0\lt \epsilon\lt 1`$, use a random conditional law equal to the point mass at $z$ with probability $`\epsilon`$, otherwise equal to a mixture of uniform on $F$ with probability $`1-\epsilon/8`$ and $z$ with probability $`\epsilon/8`$. Then

```math
\begin{aligned} \mathbb E H(P)-2K &= \tfrac18 \epsilon\ln(1/\epsilon)+O(\epsilon),\\[0pt]
W-4K &= \tfrac9{16}\epsilon\ln(1/\epsilon)+O(\epsilon). \end{aligned}
```

Indeed the mean rare mass is $`r=9\epsilon/8-\epsilon^2/8`$. The formerly missing mask has mass $`r(1-r)/2`$ and all other mask cells remain near their positive values. The order cost in (3) is $`O(\epsilon)`$ by coincidence of the two conditional laws except on an event of that order. For the equal-letter term the two common histories still yield equal weights on $F$ and only $`O(\epsilon^2)`$ weight on $z$. Other histories contribute at most $`O(\epsilon)`$. At zero the mask distribution has probabilities $`1/4`$ and six times $`1/8`$, the order budget is $`3K/4`$, and the weighted common-letter entropy is $`K/2`$. This proves both expansions. In particular the skew arises at a positive conditional entropy excess. A single-site comparison cannot charge the seventh mask using only these savings. These histories need not arise simultaneously under a legal quadratic decoder. An argument using compatibility across masks or histories is still possible.

A separate failed restriction argument uses $n$ random binary linear equations on the $`3n`$ free bits. The corresponding kernel $D$ can be chosen with

```math
\sum_{s\in D}|D[s]||D[\bar s]|=O(4^n),
```

where $`D[T]`$ denotes words vanishing outside the indicated edge set. Indeed the expected zero contribution is at most $`1+4^n`$. For a nonzero mask changing $j$ sites, the two ambient shortened dimensions are $j$ and $`3(n-j)`$. Conditional on the mask being in the kernel, the first space contains the mask and the second meets it trivially. Independent fair rows of the equations therefore give expected product at most $`(2+2^{j-n})(1+2^{3(n-j)-n})`$. Multiply by $`2^{-n}`$ for the mask and sum with multiplicity $`\binom nj 7^j`$. Apart from $`O(4^n)`$ this uses only terms of order $`(15/4)^n`$ and $`(22/8)^n`$.

The first update of the [mask recursion](j20-depend-linear-support.md#entropy-with-a-divergence-penalty) now gives $`H(R)\le nK+O(1)+D(R\Vert q)`$ inside one coset. But splitting a general legal law by its coset charges that label entropy once in the word entropy and once more in the divergence to the unchanged proposal. Conditioning the proposal on arbitrary linear equations modulo two may destroy independence across the two sectors of a mask. Thus the kernel count supplies no one-bit converse.

## Comparison with prior results

[Csikvári and Imolay, Theorem 1.1](https://arxiv.org/pdf/1905.06678v5#page=2) give the convolution for Eulerian graphs. Here all four degrees are odd and the resource is a list of arbitrary quadratic laws, including leakage. [Cuff, Corollary VII.2](https://arxiv.org/pdf/1208.4415#page=16) supplies the general empirical channel upper construction. Here disjoint translates attain one bit exactly. For fixed summaries absent and exact prediction, the polynomial reduction is the classical footprint bound as recalled in [Geil and Martínez-Peñas, Corollary 1](https://arxiv.org/pdf/1707.01354#page=6). In total degree order, all same-copy pair products are leading monomials, leaving four squarefree choices per copy. The transfer above keeps arbitrary real summaries as additional variables and controls a vanishing prediction error through truncated indicators. The entropy inequality is unconditional over visible quadratic mixtures. Independent verification and literature priority remain open.

## Checks

The same interval program verifies the local barrier at $`\epsilon=2^{-40}`$ by a lower bound on $W$, checks all 70 possible top sets, and evaluates 4,096 indicator reductions using dense affine coefficients depending on one summary. These checks illustrate the rank premise. The interval proof of (5) is essential.

The [Lean replay](j20-depend-nonregular-code.lean) verifies the near-identity rank bound in (7), the one-atom entropy charge and the final arithmetic of (1) and (2). It uses Lean 4.19.0 at trust zero with only propositional extensionality, classical choice and quotient soundness. The mask reduction, variance proof, interval program, polynomial expansion, interpretation of the rank premise, asymptotics and conversion are outside Lean.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-nonregular-code.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-nonregular-code.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
