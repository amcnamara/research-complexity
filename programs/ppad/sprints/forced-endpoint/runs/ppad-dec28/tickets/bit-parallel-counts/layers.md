# When a comparison can see identities

Use the [same joint restriction](restriction.md) and call an $n$-set good when both transcripts and the positive-monomial representation there hold. On such a set write $f,g$ for normalized scores, $`h_i=H_i(A)\ge1`$ and $`h=h_1+h_2`$. Each score is integral, nowhere zero and has coefficient norm at most $`h_i`$. In a product multiply the norms, reducing repeated variables by $`x^2=x`$. Everything below allows the two scores to reuse the same tests.

## Just one symmetric answer suffices for an exponential lower bound

Assume **one** of the two answer bits is constant on each layer $`|X|=k`$. It can be a different constant on every layer. No symmetry of the scores or of the other answer is required. For $`1\le t\le n`$, $`s=\lceil t/2\rceil`$, every good $A$ satisfies

```math
 h\ge L=\binom ns/\binom ts.                                 \qquad (1)
```

Take any $t$-subset $T$ of $A$ and restrict both scores to $T$ by zeroing the other variables. A score of degree $j$ has mean on layer $k$ equal to a polynomial in $k$ of degree at most $j$, since a monomial on $u$ variables has mean $`\binom ku/\binom tu`$. Suppose the first answer is layer-constant. Across any two adjacent layers parity changes.

* If the first answer changes, the first mean has opposite strict signs.
* Otherwise the same row of the table must return two different bits. The row is bijective, so the second answer is forced throughout both layers and changes. The second mean has opposite strict signs.

Thus at least $t$ distinct roots in the open intervals between integers are required in total. A mean identically zero can never be chosen to witness a sign change. At least one score has degree at least $s$, so every $T$ contains a support of size at least $s$. Count these supports as in [the covering argument](restriction.md#quantitative-consequence) to obtain (1). The same proof works if the two answers change roles from one $T$ to the next.

Apply (4) of that argument with this $L$. At $`t=\lfloor n/2\rfloor`$ use $`L\ge 2^{\lceil t/2\rceil}`$. For $`M=4^n`$, $`q,Q=2^{o(n)}`$ the expected total cost on the top layer is at least $`(1-o(1))2^{n/4-O(1)}`$. This rules out every superlogarithmic ambiguity under polynomial budgets when even one answer bit is a function of the count alone. It also applies when just one bit is symmetric after fixing the common restriction.

If all $r$ answers are layer-constant then the corresponding lower bound uses $`s=\lceil t/r\rceil`$. At least one bit flips at each step, and all their means follow those signs. Include all decoder branches in the avoidance estimate. The [list argument](lists.md) gives a separate estimate without a union bound over branches. For the direct extension to growing $r$, (1) holds whenever the decoder is fixed on the subcube. The estimate with $Q$ requires $`nQ/M`$ small to be useful.

## What any subexponential exception must do

Suppose now both bits can depend on the mark identities. An affine truth table already pays exponentially by the [signed product test](restriction.md#if-a-pair-of-answers-never-occurs). For any remaining nonconstant table orient the two scores so the exceptional pair is $`(+,+)`$. Call layers requiring that pair positive, and the alternating layers negative. On every positive layer all three functions $f,g,fg$ are at least one.

Fix $`1\le t\lt n`$. For a function $p$ of coefficient norm at most $w$, write $`D(w)=\lfloor\log_{n/t}(2w)\rfloor`$. The mean on layer $k$ of the $n$-cube is

```math
 \overline p(k)=\sum_{U\subseteq A} c_U\binom{k}{|U|}/\binom{n}{|U|},
 \qquad p(X)=\sum_{U\subseteq X} c_U .
```

For $`0\le k\le t`$ truncate the sum at $`|U|\le D(w)`$. The discarded part is bounded in absolute value by $`w(t/n)^{D(w)+1}\lt1/2`$. Subtract $1/2$ from the truncated polynomial. For $`p\in\{f,g,fg\}`$ the result is strictly positive on the positive layers and strictly negative where the original mean is nonpositive. Each such negative layer internal to $`[0,t]`$ forces two distinct roots. Consequently on all but at most

```math
 \frac{D(h_1)+D(h_2)+D(h_1h_2)}{2}                            \qquad (2)
```

of the internal negative layers, **all three means are strictly positive**. A positive mean for $f$ requires an occurrence of $`(+,-)`$, one for $g$ requires $`(-,+)`$ and one for $fg$ requires $`(-,-)`$. All three rejecting patterns occur on each of these layers. The means themselves give stronger information, since each of the three must receive more than half its absolute weight on its own positive pattern.

For $`h=2^{o(n)}`$ and any fixed $`0\lt\alpha\lt1`$, take $`t=\lfloor\alpha n\rfloor`$. Only $o(n)$ internal negative layers can escape this conclusion. This holds on **each** good restriction under that cap. Under subexponential caps and queries the probability of a good restriction tends to one. The same polynomial argument works on every further coordinate subcube of linear dimension by fixing other variables at zero or one. The coefficient norm cannot increase and the required parity orientation can be adjusted.

### Why averaging both scores is insufficient

A negative layer can have positive means for all three functions. On three equally likely inputs use

```math
 (f,g)=(9,-1),\ (-1,9),\ (-5,-5).
```

The means are $1,1,7/3$. All three pairs reject for AND. These are odd scores. For a direct board example one may multiply both scores by three so both halves can be occupied with nonzero charges. For this local example use a universe of size divisible by three, with the singleton inputs divided into three equal groups. For each score start at $3$ on the empty input. At a marked singleton change to three times the indicated entry by adding the corresponding integer number of signed right seam pairs, each changing the score by two. The initial value uses two positive pairs and one fixed left exterior face. This example needs only inputs of sizes zero and one. It blocks replacing a joint sign condition by a sign condition on the two means or the product mean without further proof.
