# An upper limit on the exponent certified by bounded differences

[McDiarmid, Concentration, Theorem 3.1 (14) and Lemmas 3.2–3.3](https://www.math.cmu.edu/~ctsourak/T797003/Readings/concentration/mcdiamird-conc-survey.pdf#page=10) gives an upper bound on a lower-tail probability, hence a **lower** bound on $g$. Could this settle the quarter question in the opposite direction, given even the exact independence-number mean? The answer for the following entire class of applications is no.

Use the [actual threshold and shift](shift.md#the-correct-center) in $`G(w,q)`$ and write $W$ for its independence number. Partition the potential edges in any way into nonempty blocks. Apply the independent bounded differences theorem once to **any real function** $`f(W)`$, allowing clipping, with arbitrary oscillation bounds $`c_i`$ for resampling a whole block. The function and partition may depend on the length and bias. To upper-bound rejection use a threshold $A$ with $`f(j)\le A`$ for $`1\le j\lt k`$. Write $`B^2=\sum_i c_i^2`$. For a constant statistic take the certified cost to be zero. Otherwise the certified exponent satisfies

```math
\frac{2(\mathbb E f(W)-A)_+^2}{B^2}
\le \left(\frac{125}{576}+o(1)\right)u^2 L,\qquad
\frac{125}{576}\lt\frac14 .
\qquad (1)
```

The inequality concerns the **best guarantee from that formula**. It gives no upper bound on $g$. It applies also with either tail sign by negating $f$. For the raw variable $W$, even an arbitrary representation by a finite list of independent inputs has the same obstruction. We give a separate fixed-count statement below.

## The true gap in the mean

Let $`M(n,p)`$ denote the mean at order $n$ and probability $p$, $F$ the number of vertices belonging to every optimum and $`f_n(p)=\mathbb E(F/n)`$. This last notation is independent of the scalar transform. Use the [new-vertex and pair identities](giant.md#2-gaining-vertices-and-losing-edges-near-the-half-threshold)

```math
M(n+1,p)-M(n,p)=f_{n+1}(p),\qquad
-\partial_p M(n,p)=\mathbb E\binom F2/(1-p).
```

A new vertex increases the independence number only if it misses all previously forced vertices. For $`w\le n\le w+\lfloor\sqrt x\rfloor`$ and $`|Qp-s_0|\le 3x`$, put $`d_0=2s_0/w`$. Then $`np=d_0+o(1)`$ and $`F/n\le W(G(n,p))/n=1/2+o_{\Pr}(1)`$ uniformly by the same mean coupling and concentration. Since $`d_0\ge5/2`$, on $`[0,1/2]`$ the chord gives

```math
e^{-d_0 z}\le 1-2(1-e^{-d_0/2})z\le 1-\frac75 z .
```

Here $`e^{-5/4}\lt3/10`$. Thus $`f_{n+1}(p)\le\mathbb E(1-p)^F\le1-(7/5)f_n(p)+o(1)`$. The error from truncating to the chord interval tends to zero in mean by boundedness. Averaging over the orders now gives an average forced fraction at most $`5/12+o(1)`$ by cancellation of the one-step offset. Moreover $`\mathbb E[(F/n)^2]\le f_n(p)/2+o(1)`$. Hence the average of $`-\partial_p M(n,p)/Q`$ is at most $`5/24+o(1)`$. Integrate from $q$ to $`q_0=s_0/Q`$. Replacing the order average by the value at $w$ costs $`O(\sqrt x)`$ at each endpoint. Also $`M(w,q_0)=k+O(\sqrt w)`$ by coupling to exactly $`s_0`$ edges. Thus

```math
(M(w,q)-k+1)_+\le (5/24+o(1))u x .
\qquad (2)
```

The same proof at $`p=s/Q`$ and the count coupling give $`(m_s-k+1)_+\le(5/24)v_s x+o(x)`$ for $`0\le v_s=(s_0-s)/x\le3`$.

## Arbitrary independent inputs for the raw statistic

If an integer variable on a product has range of diameter $R$, the sum of squared coordinate oscillations is at least $R$. Join two extremizers by replacing one coordinate at a time. Each nonzero absolute jump is an integer, bounded by the square of that coordinate's oscillation. The same proof for almost-sure bounds takes two independent samples conditioned on opposite extrema. The finitely many intermediate comparisons still satisfy the bounds by absolute continuity from independent unconditioned samples. For $W$ the empty and complete graphs give $`R=w-1`$. The lists of incident edges to earlier vertices attain this sum exactly, with the first empty list omitted. In particular the variance proxy here is at least $`(w-1)/4`$ in the convention $`\exp(-t^2/(2\sigma^2))`$, regardless of actual variance. Substituting (2) gives (1) since $`2x^2/w=d_0 L\le5L`$.

For the fixed-count version in the same window, the range of $`W_s`$ is at least $`w/2-O(\sqrt w)`$. Put all $s$ edges on $`O(\sqrt w)`$ vertices for one extreme. For the other include a matching of size $`\lfloor w/2\rfloor`$ and add arbitrary further edges. Both fit since $`s=\Theta(w)`$ and $`d_0\ge5/2`$. At each fixed $`0\lt v\le1/2`$ and $`s=\lceil s_0-vx\rceil`$, the best direct raw bound on $`h_s`$ from this theorem is therefore at most

```math
\left(2\cdot\frac{125}{576}+o(1)\right)v^2
\lt v^2/2=B(v)
```

using $`B(v)`$ from [the fixed-count criterion](shift.md#fixed-count-criterion). Thus the same approach at fixed counts cannot supply the required opposite inequality either.

## Arbitrary scalar transforms on edge blocks

A range argument alone would allow clipping to help. Instead we compare every intermediate jump of the independence number near the crossing. Put $`b=\lceil\sqrt w\rceil`$. For block $i$ let $`\nu_i`$ and $`\tau_i`$ be the matching number and minimum vertex cover size of the graph consisting of that block. Put $`r_i=\min(\nu_i,b)`$, except that a triangle gets $`r_i=2`$.

For all large $w$ the following facts hold.

1. $`\sum_i r_i^2\ge w-1`$. The union of covers covers the complete graph. For $`\nu_i\ge2`$, the endpoints of a maximum matching cover the block, so $`\tau_i\le2\nu_i\le \nu_i^2`$, and also $`\tau_i\le w\le b^2`$. A nonempty graph of matching number one is a star or triangle apart from isolated vertices. Indeed if two edges meet at a vertex and some edge avoids it, that edge must join the other two endpoints. No other edge can intersect all three. This proves $`\tau_i\le r_i^2`$ in all cases.
2. For each $`k\le j\le w`$ and $`1\le t\le r_i`$ with $`j-t\ge k-1`$, one can change $W$ from $j$ to $`j-t`$ by changing just block $i$. Take $j$ independent vertices including the endpoints of $t$ disjoint edges of the block, possible since $`2b\le k`$ eventually. Make all exterior vertices universal. Insert just the matching. For a triangle and $`t=2`$ insert its three edges instead. Exterior universality means no independent set using an exterior vertex has size above one. Both configurations have positive probability under the product law.

It follows by breaking an interval into steps of size at most $`r_i`$ that for $`j\ge k`$,

```math
r_i(f(j)-A)_+\le r_i\left\lceil\frac{j-k+1}{r_i}\right\rceil c_i
\le (j-k+1+b)c_i .
```

Square, sum over blocks, and take square roots. The result extends trivially to the rejecting values with the positive part below. Consequently

```math
\frac{(\mathbb E f(W)-A)_+}{B}
\le\frac{\mathbb E(W-k+1)_++b}{\sqrt{w-1}}
\le\frac{(M(w,q)-k+1)_++O(\sqrt w)}{\sqrt{w-1}}.
```

For the last step use $`\mathbb E|W-M(w,q)|=O(\sqrt w)`$ from vertex-list concentration. Equation (2) gives (1). In particular, for these scalar statistics the ordinary exposure by vertex lists already attains the best exponent up to $`o(L)`$ with $`f(j)=j`$ and $`A=k-1`$.

This calculation leaves open other observables of the labelled graph, exceptional-set arguments with better local sensitivities, conditional variance methods and other ways to bound the true probability. It concerns direct application of the specified independent bounded differences formula.

## Checks

[Blocks.lean](Blocks.lean) checks the averaged recurrence, chaining over bounded scalar jumps, squared summation over blocks and both constant comparisons. The four lemmas passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic and graph arguments are by hand. [blocks.py](blocks.py) enumerates all 33,861 nonempty blocks on two through six vertices and checks 292,699 elementary jumps where the endpoints fit, as well as 31 ranges at fixed counts. Run from this directory with [the pinned setup](shift.md#checks).

```sh
python3 -B blocks.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Blocks.lean")
```
