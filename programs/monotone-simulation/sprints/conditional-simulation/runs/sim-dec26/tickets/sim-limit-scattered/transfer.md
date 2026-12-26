# Arbitrary positive layer gaps force exact positive bands

**LIMIT · candidate for [obstruction](../../../../../../OBLIGATIONS.md).** An arbitrary-depth positive continuation is allowed. There is no cap on individual gaps beyond their probability range, no spacing condition, and no regularity assumption on the two scores or their centers.

## Quantitative implication

Use labelled HALF-CLIQUE (HC) at order $`t`$, edge count $`N=\binom t2`$ and threshold $`\lceil t/2\rceil`$. Fix one finite input-independent law of single-output circuits at this length, with the costs in [the variation lemma](variation.md) at `96353e2ec5bafdefe6999d9382f765616d216d72`. That is, each draw has at most $`q=\lfloor\log_2 N\rfloor`$ NOTs. Charge binary AND, OR and every unary NOT, including input inversions. Constants, wires, fan-out and sharing are free. The mean actual size is polynomial. In a topological order of the NOTs, after fixing any earlier prefix the next NOT input admits a positive unbounded-fan-in description of depth at most two. The mean total description size over all prefixes including unreachable ones is polynomial. Freeze the size bounds before varying the order.

Let $`P(x)`$ be the original acceptance probability. For $`I_N=[\lceil N/3\rceil,\lfloor2N/3\rfloor]\cap\mathbb Z`$ put

```math
\begin{aligned}
Y_w&=\min_{|x|=w,\,\mathrm{HC}(x)=1}P(x),&
Z_w&=\max_{|x|=w,\,\mathrm{HC}(x)=0}P(x),\\[0pt]
M&=\sum_{w\in I_N}(Y_w-Z_w)_+,&
R&=(\log_2 N)^{3/2}.
\end{aligned} \qquad (9)
```

Both labels occur at all these weights for large $`t`$, for instance by planting a threshold clique or taking a subgraph of a balanced four-partite graph. Write $`e(w)=[w\in I_N,\ Y_w\gt Z_w]`$, defining it to be zero off $`I_N`$.

There are constants $`c\gt0`$ and $`B_*`$ and an integer $`1/\beta`$ depending only on the size bounds with the following property. For large $`t`$ put

```math
V=\lfloor t/128\rfloor,\quad s=\lfloor V^\beta/128\rfloor,\quad
v=128s,\quad n=\binom s2,\quad m=\binom v2 .
```

If $`M\ge1`$, each band of $`d`$ consecutive weights in $`[0,n]`$ satisfying

```math
1\le d\le n+1,\qquad (d-1)R\le cM \qquad (10)
```

has one positive circuit of size at most $`n^{B_*}`$ exact on every graph of order $`s`$ with weight in that band. Different starts and widths may use different circuits with the **same** exponent. This is a single-length implication. For every desired sufficiently large order $`s`$ use $`t=128(128s)^{1/\beta}`$. Thus an eventual law with $`M/R\to\infty`$ suffices for an eventual common width tending to infinity at every start. No ordinary-size assumption enters (10).

## Two sets of free edges

Use the [outer join](../../reports/layer_gaps.md#from-the-interval-sum-to-a-fixed-circuit) at `0e959d0021b1561318faa3af54f6bbe19707dc37`. For order $`a\ge128b`$ embed HC of order $`b`$ by joining the $`b`$ vertices to a clique of order $`k-l`$ where $`k=\lceil a/2\rceil`$ and $`l=\lceil b/2\rceil`$. Each remaining vertex may independently have any subset of the edges to a fixed set of $`k-2`$ vertices of this join. The remaining vertices form an independent set. No such vertex can enter a threshold clique. The HC label is therefore preserved for **all** optional settings. The fixed-one and optional counts are

```math
B(a,b)=\binom{k-l}2+(k-l)b,\qquad
F(a,b)=(a-k+l-b)(k-2).
```

Relative to $`\binom a2`$, fixed ones plus all data have fraction at most $`(1/2+1/128)^2+o(1)`$, while fixed plus optional ones have fraction at least $`(1/2-1/128)^2+1/2-1/128-o(1)`$. Both margins are linear.

Apply this with $`(a,b)=(t,V)`$. Write $`B_0=B(t,V)`$, $`F=F(t,V)`$ and $`Q=\binom V2`$. The first free set consists of these $`F=\Theta(N)`$ optional edges. Choose $`j`$ uniformly in $`0,\ldots,F`$, then a **uniform subset of size** $`j`$ of those edges, independently of the input and the circuit. This change from a fixed prefix will permit (1).

The second free set lies inside the $`V`$ vertices. Use the [restriction and signed correction](../sim-limit-raw/bands.md#restrictions) at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d`. Choose $`A`$ large enough that total mean cost including descriptions and any padding to $`q`$ tests is at most $`V^{A-10}`$, and put

```math
h=4(A+8),\qquad \lambda=\frac1{64h(h+2)^2},\qquad \beta=\lambda/16
```

as in [the two-anchor comparison](../sim-limit-raw/anchor.md#parameters-and-comparison). Here $`A`$ is a fixed integer. The number of tests is $`\log_2 Q+O(1)`$ and the number of prefixes is polynomial in $`V`$.

Join a clique of $`\lceil V/2\rceil-\lceil v/2\rceil`$ vertices completely to a pool of $`\lfloor V/4\rfloor`$ vertices, isolating the rest within the $`V`$ vertices. Write $`B_1`$ for the new fixed ones and $`L=\binom{\lfloor V/4\rfloor}2=\Theta(N)`$ for the pool edges. Choose $`p`$ uniformly in $`[5/32,7/32]`$, and $`X`$ the product completion on these $`L`$ edges at bias $`p`$. Choose an independent uniform subset $`S`$ of $`v`$ pool vertices. All this is independent of the draw and the optional settings.

Let $`H=|X_{E(S)}|`$. Require $`m/8\le H\le m/4`$, at most $`v/3`$ neighbors in $`S`$ for each outside pool vertex, and no clique of size above $`v/8`$ among the outside pool vertices. Call this event $`G`$. The failure probability is smaller than each fixed inverse power of $`N`$ by concentration and the clique union bound in [the restriction proof](../sim-limit-raw/bands.md#restrictions), since $`v=\Theta(V^\beta)`$. On $`G`$ a pool clique meeting the outside has size at most $`v/3+v/8\lt \lceil v/2\rceil`$. Consequently **every** replacement of the internal $`m`$ edges leaves the answer equal to HC on those edges.

## One placement for the band

Fix the desired start $`l_0`$ and width $`d`$. Use the constant offset $`U=\lceil m/4\rceil`$ and define

```math
C=B_0+B_1+|X|+U,\qquad W=C+j . \qquad (11)
```

The use decision is $`\mathbf1_G e(W)`$, the same for every input. On failure output zero. In particular $`W`$ uses the **auxiliary** completion, independently of $`S`$. For every $`X`$, as $`j`$ varies, $`W`$ visits every weight of $`I_N`$ exactly once. Indeed $`B_1+|X|\le Q`$, $`B_0+Q\lt N/3`$ and $`B_0+F\gt 2N/3`$ with linear margins, and $`m=o(N)`$. For a fixed small $`\sigma\gt 0`$ all $`j`$ with $`e(W)=1`$, as well as $`j-i`$ for $`0\le i\lt d`$, lie in $`[\lceil\sigma F\rceil,\lfloor(1-\sigma)F\rfloor]`$ since $`d\le n+1=o(N)`$.

On $`G`$ insert the order-$`s`$ input into $`S`$ by the same join with $`(a,b)=(v,s)`$. Fix exactly $`H+U-B(v,s)-l_0`$ of its optional edges high. This count lies in $`[0,F(v,s)]`$ because $`B(v,s)+n\lt m/3`$, $`B(v,s)+F(v,s)\gt 2m/3`$ and

```math
m/3\le H+U\le H+U+n\le 2m/3
```

eventually. Use one further uniform vertex bijection onto $`S`$, independently chosen. The pins and the bijection are fixed for the entire input cube. A graph at index $`i`$ in the band has $`H+U+i`$ internal edges, hence ambient weight $`W+i`$. All inner choices, including the permutation, can be made on $`G`$ independently of the outer optional settings. Nothing queries the index $`i`$.

## Shift only in the comparison

Fix $`p,X,S`$ on $`G`$, the inner placement and the permutation. Fix a yes input at index $`i`$ and a no input at index $`a`$ in the band. Let $`y_i(j)`$ and $`z_a(j)`$ be their respective mean outputs of the **original** law, averaged over a uniform outer optional set of size $`j`$. The subscripts refer to these particular graphs, with all other coordinates pinned. The law and those pins are fixed throughout the variation estimate for each graph.

Let $`J=\{j:e(C+j)=1\}`$. At each $`j\in J`$ reducing the number of outer optional ones to $`j-i`$ and $`j-a`$ respectively keeps the two labels and puts both words at **exactly** $`W`$. Hence

```math
y_i(j-i)-z_a(j-a)\ge Y_{C+j}-Z_{C+j}.
```

By [interior variation (1)](variation.md), for the yes graph,

```math
\sum_{j\in J}|y_i(j)-y_i(j-i)|
 \le \sum_{b=1}^i\sum_{j\in J}|y_i(j-b+1)-y_i(j-b)|
 \le O(iR).
```

For each $`b`$, all lower indices $`j-b`$ are distinct and interior. The no graph costs $`O(aR)`$. Using both estimates and the bijection of $`J`$ with the full set of positive gaps gives

```math
\sum_{j\in J}(y_i(j)-z_a(j))\ \ge\ M-O((d-1)R). \qquad (12)
```

The reduction of the optional count is only a comparison of two means. The implemented draw always has one common setting of the optional edges, with count $`j`$. In particular we never have to recover a negated input bit to adjust that count. Divide (12) by $`F+1`$ and average over the earlier choices. Zeroing failures of $`G`$ costs $`o(1/N)`$ since the normalized outputs are bounded. This step uses the original law before any changes depending on individual draws.

## Signed correction on the other pool

At fixed outer optional **settings**, now consider the truncated output $`y(X)`$ at the auxiliary completion. Replace combined costs above $`V^A`$ by zero at loss at most $`V^{-10}`$. Use the masks of [the stopped reads](../sim-limit-raw/reads.md#which-positions-to-charge), independently of $`S`$. They are those of (2) with $`\rho=1/8`$ and with a sufficiently large logarithmic bottom width. Write $`r_f`$ for normalized read probabilities at pool edges $`f`$. Apply [literal removal (9)–(11)](../sim-limit-raw/bands.md#remove-both-signs-of-a-literal) on the entire $`m`$-cube **before** plugging in the inner join. Recall its conclusions.

* Discard to zero if the restricted transcript depends on at least two positions, or if it depends on one but the output depends on at least two. Otherwise keep constants and positive constant-transcript continuations, subject to the following literal rule.
* At a rising literal on edge $`f`$, replace by zero with probability $`r_f`$ and put $`u=r_f`$. At a falling literal replace by one and put $`u=-1`$. Otherwise put $`u=0`$. Each surviving output is positive. The expected change at a literal is subtraction of $`u`$ times that edge.
* At each fixed outer setting both the discard probability and the following mean error are uniformly negligible.

```math
\mathbb E\left|u-\sum_{f\in E(S)}r_f\Delta_f y\right|=o(1/N). \qquad (13)
```

For clarity, the [joint bound (5)–(7)](../sim-limit-raw/reads.md#the-continuation-at-a-queried-edge) is $`J_*=O((m/L)V^{-\lambda}(\log N)^4)`$, and the two-position transcript bound is $`\eta\le 2V^{-6}+O(q^2 V^{2/100+3\beta-21/8})`$. The discard probability is at most $`\eta+J_*`$, and (13) is bounded by $`m(\eta+J_*)+J_*`$. These are $`o(1/N)`$ by $`4\beta\lt \lambda`$, $`m=O(V^{2\beta})`$ and $`N=\Theta(V^2)`$. The earlier proof uses a switching tail with prefactor $`4^q`$, still polynomial here. Fixed outer pins preserve all frozen descriptions, and the draw and pins remain fixed during the density integration. These facts permit (13) **without conditioning** on any selected weights or on $`G`$.

Let $`e_0=e(W)`$. We have $`|u|\le1`$. To estimate the expectation, first remove the indicator of $`G`$ and replace $`u`$ by the sum in (13). For this sum only, condition on the outer settings, $`p`$, the draw and $`X`$. Since $`e_0`$ is independent of $`S`$ in this conditioning and $`S`$ has edge inclusion probability $`m/L`$, (13) gives

```math
\begin{aligned}
\frac1m\left|\mathbb E(\mathbf1_G e_0 u)\right|
&\le \frac1L\left|\mathbb E e_0\sum_{f}r_f\Delta_f y\right|
       +o(1/N)\\[0pt]
&=O(R/N)+o(1/N).
\end{aligned} \qquad (14)
```

Here $`\mathbf1_G`$ denotes the indicator. Its removal costs at most $`\Pr(G^c)/m`$. The last line is [the arbitrary multiplier estimate (4)](variation.md#moving-the-multiplier-past-a-read) with $`f`$ there the function $`k\mapsto e(B_0+B_1+U+j+k)`$ of the full pool weight. The estimate holds at each fixed draw, outer setting and bias. Selection can oscillate with $`|X|`$ on the finest scale. No smoothing offset or assumption about the sign of $`u`$ is needed.

The distinguished edge is chosen before the independent internal bijection. Under this permutation its mean on the two inputs is $`(H+U+i)/m`$ and $`(H+U+a)/m`$, respectively, by edge transitivity. Thus in their difference the correction subtracts exactly $`(i-a)\mathbb E(\mathbf1_G e_0 u)/m`$. The common random offset cancels even when it is correlated with the coefficient. All truncations and discards may be paid unconditionally since the selection indicator is bounded by one.

Combining (12) and (14), the corrected positive draws achieve a difference on **every** such pair of at least

```math
\frac{M}{F+1}-O\left(\frac{(d-1)R}{N}\right)-o(1/N). \qquad (15)
```

The error from (14) after multiplying by $`|i-a|`$ is included in the term proportional to $`d-1`$. The constants are uniform in the start, width, inputs and original law at the fixed cost bounds. Although the two variation applications use different pins and auxiliary product spaces, neither changes the common distribution of the implemented circuit.

## Exact recovery

Since $`F+1\le N`$, choose $`c`$ in (10) sufficiently small to leave separation at least $`1/(2N)`$ for large $`N`$. Take $`\lceil 256(n+1)N^2\rceil`$ independent draws. Hoeffding and a union bound over at most $`2^n`$ inputs give a list with all empirical means within $`1/(8N)`$ of their expectations. Fix one list nonuniformly. With both labels present, a single integer count threshold now separates them. Use a constant when only one label is present. The selectors, real biases, draws, permutations and replacement coins have all been fixed. No real arithmetic is performed by the circuit.

Each draw uses at most $`V^A+O(1)`$ positive binary gates. With list length $`b`$ the threshold uses $`O(b^2)`$ further gates by prefix counting. Thus the cost is $`O(b(V^A+1)+b^2)`$, bounded by a single power of $`n`$ since $`n=\Theta(N^\beta)`$. This proves (10).

[Shift.lean](Shift.lean) checks the summed shift for arbitrary finite selected sets with room for the offsets, the comparison of the two labels and the cancellation identity. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings fatal reported only propext, Classical.choice and Quot.sound. [shift.py](shift.py) checks 34,992 selected shifts, including 812 nonzero equalities, and 256,000 placement endpoint combinations at moderate ratios. In 6,097 comparisons a strictly positive reference sum had nonpositive uncorrected sum after the shift, so the variation term matters. These are finite arithmetic tests. The graph argument, asymptotic estimates, random restrictions and recovery remain hand proofs pending independent review.
