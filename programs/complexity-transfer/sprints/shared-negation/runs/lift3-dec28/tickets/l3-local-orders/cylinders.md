# Global comparisons on hidden data

**PRODUCT · candidate.** The atoms in [the adaptive estimate](filter.md#abstract-comparison) can include products of arbitrary bounded functions each missing just one column of a binary array. They can represent decisions with unrestricted real coefficients. This allows an ordinary query to depend simultaneously on every raw position.

## A cancellation bound

Take $n$ independent rows of $`d\ge2`$ independent fair bits and sign

```math
 \chi(z)=(-1)^{\sum_{i=1}^n\prod_{j=1}^d z_{ij}} .
```

One atom is $`\prod_{j=1}^d a_j(z_{-j})`$, where $`a_j`$ is complex of modulus at most one and sees every column except column $j$. The atoms include one and are closed under multiplication. The repeated Cauchy–Schwarz argument for generalized inner product gives

```math
 |\mathbb E\chi A|\le(1-2^{1-d})^{n/2^d}
 \le \exp(-2n/4^d)=:\delta. \qquad (12)
```

For completeness, in order $`j=1,\ldots,d`$ pull the product of the factors of type $j$ outside the conditional expectation over column $j$. Bound these by one and square by Cauchy–Schwarz on the other columns, retaining all already created copies among the conditioning variables. The square of the absolute inner mean uses two fresh copies of column $j$, conjugating the second integrand. The remaining factors retain their missing columns. After $d$ steps the $`2^d`$-th power is bounded by the expectation of the product of the signs on all corners. The exponent modulo two becomes $`\sum_i\prod_j(z_{ij}^0\oplus z_{ij}^1)`$ by distribution. Each row product is one with probability $`2^{-d}`$ independently, proving (12). In particular this bounds the sign bias. We will have $`\delta\le1/2`$. Compare [Babai, Nisan and Szegedy, Theorem 2, as stated by Kabanets et al., Theorem 22](https://arxiv.org/pdf/2002.08533#page=17). We use the elementary product estimate above.

## Exact indicators

Substitute into each physical input either a constant or a literal of the array. Either outcome of a Boolean real polynomial threshold of degree less than $d$ in these inputs has atom budget

```math
 B\le C D\log(2D),\qquad D=(P+1)^d . \qquad (13)
```

Here $P$ is the number of physical inputs. Indeed each monomial, after multilinearizing on the raw cube, is a Boolean feature avoiding at least one column. There are at most $D$ features including one. More generally one may threshold any real linear combination of $D$ Boolean features each avoiding some column, without restrictions on the computation within a feature. Include the constant in $D$.

First represent the chosen indicator by a strict positive test with integer coefficients of magnitude at most $`D!`$. Shift the threshold off ties on the finite set of inputs, reversing the score first for the opposite indicator if needed. Multiply each feature row by the desired sign, so that scaling gives a system of linear inequalities with right side one and at least one feasible point. Keep a maximal independent set of columns of this signed matrix. They span all the original columns, so feasibility persists. In the reduced full-column-rank system, move from any feasible point along a nonzero direction orthogonal to all currently tight rows if those rows do not span. Some row is nonorthogonal. Choose the sign so at least one decreases and stop at the first new tight row. The tight rank increases. At full rank use Cramer's rule on an independent tight square, multiplying the solution by the absolute determinant. This gives the claimed integer bound by determinant expansion, and all signed evaluations remain at least one.

The score has magnitude at most $`D D!`$. On the cyclic group of order $`M=2D D!+1`$, expand the indicator of the first $`(M-1)/2`$ positive residues in additive characters with normalized Fourier coefficients. The constant costs at most one. For $`1\le j\lt M`$ the coefficient has modulus at most $`1/(M|\sin(\pi j/M)|)\le 1/(2\min(j,M-j))`$ by the geometric sum. The absolute sum is $`O(\log M)`$. Each character of the score is a product of phases of the individual summands. Group them by one chosen missing column per feature. This is a single atom, proving (13).

This last step also covers comparisons of integer sums of arbitrary missing-column scores with a known total range $`[-T,T]`$ at cost $`O(\log(2+T))`$ per outcome. If the score is a polynomial of degree less than $d$ modulo two on the raw bits, its sign is one atom and either bit indicator costs at most one. Deterministic adaptive decisions of depth $J$ over these Boolean primitives cost at most $`(2B)^J`$ per outcome, by summing the products on root-to-leaf paths with the designated outcome. This allows a different next comparison under every previous answer. In particular a table on $J$ arbitrarily overlapping counts or real comparisons, each giving one bit, is covered with the same bound.

Only the restricted indicators need expansions. Two different substitutions for the two ranks are allowed, with the same hidden array. For a public query both replies together cost at most the product of their individual budgets if using the exact [bound (7)](filter.md#abstract-comparison). Alternatively substitute these primitives in [formula bound (9)](formulas.md#a-size-bound-for-either-reply), which charges by the square root of the number of leaf occurrences even for highly unbalanced Boolean postprocessing. These are information bounds. A measurement charged to the positive physical budget must still have the required positive producer.
