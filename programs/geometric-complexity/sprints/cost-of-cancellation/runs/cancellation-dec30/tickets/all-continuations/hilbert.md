# A linear lower bound from polynomial evaluations

**Signed · author theorem.** On the complete McCormick body with $b$ labels and $`d=b+\binom b2`$, fix any signed support graph of arbitrary size. Even on **one binary resolution per vertex**, for every linear section, the joint correction rank is strictly greater than $`0.023b`$ for all sufficiently large $b$. In particular the [all-execution control](prices.md) at `04a2f50baf4efb416b654e627596651152ffafaa` has the optimal order of growth at its stated budget. The bound applies to choosing either slot of every persistent tie, including different choices in different executions. The all-execution conclusion continues to hold if fractional tie masks are included, because the set still contains the binary resolutions.

## 1. Count by affine dimension of backward vectors

For a finite set $V$ in real coordinates let $`H_V(j)`$ be the dimension of the functions on $V$ obtained by evaluating polynomials of total degree at most $j$. Suppose a list of binary resolutions has gradient set $V$ and its passed coefficient vectors have affine dimension $k$. Then

```math
H_V(j)\ \le\ \sum_{i=0}^j\binom{k}{i}.                                 \qquad (1)
```

Use [the backward recurrence](readout.md#1-which-choices-count). Regard each coordinate of $\delta$ as a scalar function on the chosen list. Start with the constant function one. Scan the physical gates in **reverse** topological order, keeping a coordinate as a pivot exactly when it is independent of the functions already kept. This keeps exactly $k$ coordinates, by the rank of the matrix with rows $`(1,\delta)`$. Every skipped coordinate is an affine function of later pivots on this list.

Order the pivots by their original forward indices and write them as $`z_1,\ldots,z_k`$. At each pivot the incoming coefficient is an affine function $`A_i`$ of strictly later pivots. The passed coefficient is either zero or that full amount. Consequently on the list

```math
z_i^2=z_i A_i(z_{i+1},\ldots,z_k).
```

Substituting these relations for squares never increases total degree. It decreases the exponent of the first changed variable, so it terminates among the finitely many monomials of bounded degree. All remaining monomials are squarefree. The gradient is affine in the pivots, and pulling back functions from $V$ to the list is injective. This proves (1). It uses neither the number of unfolded occurrences nor an inference that skipped gates can be removed.

This is the elementary standard-monomial bound, compare [Felszeghy and Rónyai, Section 2.2, pp. 4–5](https://old.sztaki.hu/~ronyai/Felszeghy-Ronyai-grobner_combinatorics.pdf#page=4), [2009 edition](https://doi.org/10.1007/978-3-642-01960-9_6). The point here is that the leading squares survive a reduction from all physical labels to exactly the observed affine dimension, despite the triangular coefficients and shared signs.

## 2. Extra functions visible on fractional vertices

Take $V$ to be all vertices in the [sign chart](../incident-pairs/gates.md#1-sign-coordinates-and-vertex-certificates) at `f31a422817bb69cd07500c71efc079ea02c1b908`. Affine changes of coordinates with affine inverses preserve $`H_V`$. Write $`\theta_i=|t_i|=t_i^2`$ for the indicator of an integral single. Two elementary identities on all these vertices are

```math
\theta_i t_j=t_i C_{ij},\qquad \theta_i\theta_j=(C_{ij}^2-1+t_i^2+t_j^2)/2 .                                      \qquad (2)
```

For the first, either $`t_i=0`$ or $`C_{ij}=t_i t_j`$. For the second, square $`|C_{ij}|=|\theta_i+\theta_j-1|`$. Thus pairing a flag with either another flag or a single uses degree two in total.

Fix a triangle on three anchor labels. For $`0\le s\le\min(j,b-3)`$ take a set $S$ of $s$ other labels. Choose any $`J\subseteq S`$, omitting $`J=\varnothing`$ when $s$ is odd. Choose a set $E$ of $j-s$ edges avoiding the labels of $S$ and avoiding the **three anchor edges**. Edges from an anchor to a nonanchor are allowed. Use the function

```math
f_{S,J,E}=\prod_{i\in S\setminus J}\theta_i\ \prod_{i\in J}t_i\ \prod_{e\in E}C_e .
```

Pair the flags among themselves and, if one remains, use a single from $J$. By (2) these functions have degree at most $j$ in the original gradient coordinates.

**Independence.** To challenge a linear relation pick a support $S$ of least size with a nonzero coefficient. Set the integral singles to be exactly those of $S$, taking arbitrary signs there. All other singles vanish, including those of the three anchors. Give the three anchor edges sign minus, all other edges among half-integral labels arbitrary independent signs, and every remaining pair its forced product. These are vertices because the fractional clique contains a negative triangle. The criterion is the complete-graph case of [Lindgren, Dimakis and Klivans, ICML 2017, Theorem 5](https://proceedings.mlr.press/v70/lindgren17a/lindgren17a.pdf#page=5), also proved in the linked chart.

A term with any special label outside $S$ vanishes. All terms indexed by smaller supports have zero coefficient by choice. The terms on $S$ itself reduce to distinct sign characters on the free singles and free edges. They are independent by multiplying by a character and averaging, since one unmatched sign flips the product of two distinct characters. This contradicts the choice of $S$. Consequently, for any truncation $`a\le\min(j,b-3)`$,

```math
H_V(j)\ \ge\ \sum_{s=0}^a\binom{b-3}{s}\big(2^s-\mathbf1_{\{s\ \mathrm{odd}\}}\big)\binom{\binom{b-s}{2}-3}{j-s}.       \qquad (3)
```

The anchors cost only three edge variables. Discarding all edges incident on the anchors would cost a linear number of edge coordinates in the dimension comparison.

## 3. Quantitative comparison

Let $`e=\binom b2`$, $`j=\lfloor xb\rfloor`$ for fixed $x\gt0$, and keep $a$ fixed. Divide both bounds by $`\binom ej`$. For a fixed $s$, put $`e_s=\binom{b-s}{2}-3=e-sb+O_s(1)`$. Then

```math
\frac{\binom e{j-s}}{\binom ej}\sim(2x/b)^s,\qquad \frac{\binom{e_s}{j-s}}{\binom e{j-s}}\longrightarrow\exp(-2sx).
```

The first ratio is a product of $s$ successive downward ratios. For the second take the product of $j-s$ factors $`1-(e-e_s)/(e-i)`$ starting at $i=0$. Each is $`1-2s/b+O_{s,x}(1/b^2)`$. Thus the normalized lower sum tends to

```math
\sum_{s=0}^a (2^s-\mathbf1_{\{s\ \mathrm{odd}\}})\frac{z^s}{s!},\qquad z=2x\exp(-2x).
```

If $`k\le d+cb`$, enlarge $k$ in (1) to $`e+\lfloor(1+c)b\rfloor`$. The last binomial coefficient dominates the sum up to a factor $`1+O(1/b)`$ by the geometric tail bound. The same product computation gives normalized upper limit $`\exp(2x(1+c))`$.

Use $`a=4`$, $`x=1/20`$, $`c=23/1000`$. The lower limit is $`1+z+2z^2+7z^3/6+2z^4/3`$. It exceeds the upper limit by more than $`1/20000`$. For a rational check, replace $`\exp(-1/10)`$ by its fifth-order Taylor lower bound and $`\exp(u)`$, $`u=1023/10000`$, by its fifth-order Taylor polynomial plus $`2u^6/720`$. The latter bounds the remaining series by a geometric sum with ratio below one half. [Hilbert.lean](Hilbert.lean) verifies this rational comparison.

Hence $`k\gt d+0.023b`$ eventually. By [the section formula (1)](readout.md#1-which-choices-count), every section leaves rank greater than $`0.023b`$. A larger execution list can only increase the optimum rank on this same set of gradients. The result is uniform over graph size, arbitrary affine constants, reuse, order, open regions and binary choices. It requires no assumption about the irredundancy of a circuit.

## 4. Scope and finite checks

The [last varying coefficient argument](../incident-pairs/gates.md#5-why-zero-on-every-fractional-vertex-is-impossible) supplies positivity for $`b\ge4`$ via one two-level reading. This argument forces linearly many additional dimensions by testing simultaneous higher moments. It gives only $`G\ge k\gt d+0.023b`$ on physical cost. Indeed (1) by itself always holds with $k=d$ on a binary vertex set by ordinary multilinear reduction. On this fractional body it holds with $k=d+b$ by the [actual graph](prices.md). A super-counting cost needs a separate ingredient.

[hilbert.py](hilbert.py) checks 17,600 paired flag identities, and directly checks the evaluation matrices on anchored vertices in degrees two and three for five and six labels. The ranks over the field of three elements are 31, 41, 99 and 326, respectively, certifying real independence by integer minors. It evaluates 13,440 sample reductions and the rational enclosures. At $`b=40000`$, $`j=2000`$, (3) exceeds even the geometric upper bound on (1) for $k=d+920$. This example gives no finite cutoff for the full asymptotic assertion.

[Hilbert.lean](Hilbert.lean) proves the square rule, the paired flag identities under the vertex equations, orthogonality by a sign flip, linear independence from triangular coefficient readings, and the numerical separation. All report `propext`, `Classical.choice` and `Quot.sound`. The pivot reduction, construction of the family and readings, binomial estimates and passage to the joint rank are hand arguments.
