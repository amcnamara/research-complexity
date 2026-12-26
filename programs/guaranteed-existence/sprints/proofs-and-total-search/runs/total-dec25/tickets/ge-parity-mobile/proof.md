# Adaptive residuals inside the pointer calls

**Theorem.** In the exact tagged endpoint model, allowing every pointer to interleave $q$ block rows with $a$ additional full residuals and the decoder to interleave $r$ rows with $`\ell`$ additional residuals, every correct graph satisfies

```math
t \lt 64(4q+4a+r+\ell+3)\le256(q+a+r+\ell+1). \qquad (1)
```

Here $t$ is the number of sites. The graph may have arbitrarily many finite labels. In particular, when $`q=r=\ell=0`$ even the pointer budget alone satisfies $`a\gt t/256-3/4`$. The constant is conservative.

The proof rules out a real signed identity. It groups completed transcripts by the linear span of their observations. It never needs to fix a pointer's next query on the basis of its first view.

## Model and reduction to a signed identity

Use the [joint model](../ge-parity-joint/proof.md#exact-model) at `14ce11cb897bf068f580e5d4e9c9b1664f2b38c7` with the additional pointer access above. At each of $`t\ge1`$ sites a row has a two-bit target $`b_i`$ and arbitrary binary two-by-three blocks $`B_{ij}`$ at $`j\ne i`$. The diagonal blocks vanish. A tag $z$ has three bits at every site. Its residual and validity are

```math
R(z)=b+Bz,\qquad V_z=[\forall i,\ (z_i\ne0)\Longleftrightarrow(R_i(z)=0)] .
```

The residual uses binary arithmetic. The [parity identity](../ge-parity/proof.md) ensures existence. All choices in a graph are deterministic and exact, with arbitrary computation and fixed nonuniform data. Each label has a fixed tag, possibly repeated. Each successor, predecessor and decoder call starts with the residual at its own tag. Queries can depend on all earlier replies in that call. A block row reply also determines the target there using the initial residual. Pointers return labels or null. Keep edges only on mutual agreement. The distinguished label is always a proper source with no predecessor, with its successor charged as usual. At every other proper source and every proper sink the decoder returns an arbitrary valid tag on the same input, without the sign, other calls' transcripts or input-dependent advice.

Let $`F_v`$ be in-degree minus out-degree. Orientation gives the pointwise integer identity $`\sum_{v\ne *}F_v=1`$. For each nonroot label run both of its pointers, the reciprocal pointer at each named neighbor if present, and, at nonzero imbalance, its decoder. A null proposal has no reciprocal edge. This handles extra sources and sinks with opposite signs. In each nonzero leaf the sign and answer are fixed and the answer is valid on every completion. A path uses at most

```math
k=3+4a+\ell\quad\text{distinct residuals},\qquad
s=4q+r\quad\text{distinct full rows}.
```

The free views are those of the label and at most two proposed neighbors. Every repeated or dependent reply is still charged to its own call. Fix the observed tags, responses, row addresses and row contents on one path. Matching these observations replays the queries in order, so the leaf is a function of just those fixed observations, including for adaptive choices of names.

Set $`D=k+s`$ and suppose $`t\ge64D`$. Introduce the binary space $`E=\mathbb F_2^{1+3t}`$ and lift a tag to $`\bar z=(1,z)`$. Homogenize the residual to $`A(c,z)=cb+Bz`$. For site $i$ write $`p_i`$ for deletion of its three tag coordinates, keeping the leading coordinate. Thus $`A_i`$ is an arbitrary linear map on the punctured space into two bits. Under the uniform input distribution these maps are independent and uniform.

For any subspace $U$ of $E$, at most $`\dim U`$ sites have $`p_i`$ noninjective on $U$. A nonzero kernel vector for each such site is supported entirely there, so these vectors are independent. If the lifted answer were outside the span $S$ of a leaf's lifted observations, some unread row would be injective on $S$ extended by the answer, since $`t\gt s+k+1`$. In that row one can prescribe the answer's residual arbitrarily while keeping the observations fixed. At least one pair violates the answer. This proves that the answer lies in $S$, even if never queried.

## Observations and Walsh characters

Use the uniform real inner product on all inputs. For $`S\le E`$ of dimension at most $k$ and a row set $T$, let $`L(S,T)`$ be the space of real functions of the restriction $`A|_S`$ and the complete rows in $T$. Define

```math
\begin{aligned}
L_s(S)&=\sum_{|T|\le s}L(S,T),\\[0pt]
Y_S(x)&=\{\bar z\in S: V_z(x)=1\},\\[0pt]
M(S)&=\{f\in L_s(S): f(x)=0\text{ whenever }Y_S(x)=\varnothing\}.
\end{aligned}
```

The sum of spaces allows different row sets in different terms. In particular it need not give one common transcript for a function. By the reduction, a correct graph implies

```math
1\in\sum_{\dim S\le k} M(S). \qquad (2)
```

We prove (2) impossible even over the reals.

Use the Walsh basis $`\chi_\xi(x)=(-1)^{\langle \xi,x\rangle}`$ on all independent input bits. The frequency $`\xi`$ has two binary vectors per row, one per output bit. A character belongs to $`L(S,T)`$ precisely when both frequency vectors at each $`i\notin T`$ belong to $`p_i S`$. Indeed, the observed linear forms span exactly these frequencies. A function of those forms is constant on cosets of the common kernel, so translation by a kernel vector kills any Fourier coefficient outside the span. Conversely each character in the span is determined by the forms. Thus $`L_s(S)`$ is spanned by the union of the indicated character sets. Orthogonal projection onto $`L(S,T)`$ is averaging over completions of the observations.

If a character belongs to both $`L_s(S)`$ and $`L_s(W)`$, put $`C=S\cap W`$. It belongs to $`L(C,U)`$ for some $`|U|\le 2D`$. Take the two witnessing paid sets and add the sites where $`p_i`$ fails to be injective on $`S+W`$. At every other site $`p_iS\cap p_iW=p_i C`$. This accounts for the missing diagonal even when the paid sets differ.

## Remove the part already supported at a smaller span

Assume (2) and use as few distinct summand spaces as possible. Choose one of maximum dimension, $M(S)$, and let $N$ be the sum of the other chosen spaces. Write $`1=f+g`$ with $`f\in M(S)`$ and $`g\in N`$. Move the orthogonal projection of $f$ onto $`M(S)\cap N`$ from $f$ to $g$. Now $`f\perp M(S)\cap N`$ and $`f\ne0`$ by minimality.

For each frequency with $`\widehat f(\xi)\ne0`$, choose another span $W$ with $`\chi_\xi\in L_s(W)`$. This is possible for nonconstant frequencies by $`f=1-g`$ and the character description. For the constant frequency use $`W=0`$. Set $`C_\xi=S\cap W`$, a proper subspace of $S$ by maximal dimension and distinctness.

The product $`\chi_\xi [Y_S\cap C_\xi\ne\varnothing]`$ belongs to $`M(S)\cap N`$. For a chosen $W$, the indicator depends only on the common restriction and its support certifies validity in both spaces. Multiplying the character by this indicator preserves the respective witnessing row sets. For $`W=0`$ the product vanishes. Orthogonality therefore gives

```math
\widehat f(\xi)
=\mathbb E_x\,\chi_\xi(x) f(x)[Y_S(x)\cap C_\xi=\varnothing] . \qquad (3)
```

The difficulty is that $`C_\xi`$ can vary with the frequency. A sum over all subspaces can cost exponentially much in the square of $k$.

## A common family of tests for all intersections

For each $`j\ge1`$ there is a function $`H_j`$ on subsets of $`\mathbb F_2^j`$ with the following properties.

* It vanishes unless the subset spans the whole space and omits zero.
* $`|H_j|\le 5^j`$.
* For every nonempty $`Y\subseteq S`$ and every subspace $`C\le S`$,

```math
[Y\cap C=\varnothing]=
\sum_{j=1}^k \mathbb E_{\pi:S\to\mathbb F_2^j,\ \pi(C)=0}H_j(\pi Y). \qquad (4)
```

The expectation is uniform over linear maps killing $C$, including maps of smaller rank. The functions are the same for all $C$.

Here is the construction. Set $`H_j`$ to zero off the stated support. For a spanning set $Z$ omitting zero, set

```math
H_j(Z)=\frac{1-\sum_{i=1}^{j-1}\mathbb E_{P:\mathbb F_2^j\to\mathbb F_2^i} H_i(PZ)}{\rho_j},
\qquad
\rho_j=\prod_{b=1}^j(1-2^{-b}).
```

The maps $P$ are uniform linear maps. By counting independent columns, $`\rho_j`$ is the probability that a square map is invertible. It is at least $`1/4`$ since after the first factor the remaining product is at least $`1-\sum_{b\ge2}2^{-b}=1/2`$. The construction is invariant under change of basis by uniformity. Induction gives $`|H_j|\le4\cdot 5^{j-1}`$ using $`1+\sum_{i=1}^{j-1}4\cdot 5^{i-1}=5^{j-1}`$.

If $Y$ meets $C$ every projected set contains zero. Otherwise let $m$ be the dimension of the span of the image of $Y$ in $`S/C`$. It is positive. Identify this span with $`\mathbb F_2^m`$ and the image with $Z$. The random maps in (4) restrict uniformly to this span, since all restrictions have equally many extensions. Terms above $m$ vanish. The term at $m$ is $`\rho_m H_m(Z)`$ by invariance, and the terms below $m$ are exactly the lower averages in its defining recursion. This proves (4).

## Rare simultaneous validity

For any map $`\pi:S\to\mathbb F_2^j`$ define $`f_\pi(x)=f(x)H_j(\pi Y_S(x))`$ and $`K=\ker\pi`$. On any cell fixing $`A|_K`$ and any $`|U|\le2D`$ rows, the conditional probability of $`H_j(\pi Y_S)\ne0`$ is at most

```math
2^{kj}(3/4)^{j(t-3D)} . \qquad (5)
```

Indeed, a nonzero test requires $j$ valid tags with independent images under $`\pi`$. There are at most $`2^{kj}`$ ordered tuples. For a fixed tuple its vectors are independent modulo $K$. Outside $U$ and the at most $k$ sites where puncturing fails on $S$, their values in a row are independent uniform pairs given the restriction to $K$. Extend a basis of the punctured kernel by the tuple to see this. Different rows remain independent. Each local constraint accepts at most three of four pairs. A union bound proves (5).

Write $`P_{K,U}`$ for the averaging projection. Conditional Cauchy–Schwarz on each cell, followed by averaging, gives

```math
\|P_{K,U} f_\pi\|_2^2
\le 25^j 2^{kj}(3/4)^{j(t-3D)} \|f\|_2^2. \qquad (6)
```

No probability bound conditional on nonzero imbalance is used.

## The contradiction

For any active frequency apply (4) in (3). Empty $`Y_S`$ causes no problem since $f$ vanishes there. We obtain the sum of $k$ averages of $`\widehat {f_\pi}(\xi)`$ over maps killing $`C_\xi`$. By Cauchy–Schwarz and the inequality between squared means and mean squares,

```math
|\widehat f(\xi)|^2\le
k\sum_{j=1}^k\ \sum_{\pi:S\to\mathbb F_2^j,\ \pi(C_\xi)=0}
|\widehat {f_\pi}(\xi)|^2 .
```

Here dropping the probability weights only increases the upper bound. For each such map the shared character lies in $`L(\ker\pi,U)`$ for some $`|U|\le2D`$, by the puncturing argument and $`C_\xi\subseteq\ker\pi`$. For fixed $`\pi`$ the sum of squared coefficients over all eligible frequencies is at most the sum of squared projection norms in (6) over all these row sets. This is Parseval in the indicated character spaces. The bound counts each map just once per row set, regardless of the number of different intersections leading to it.

There are at most $`2^{kj}`$ maps at level $j$. Let $`R_*=\sum_{i\le2D}\binom ti`$. Summing gives

```math
\|f\|_2^2 \le
k R_*\sum_{j=1}^k \left(25\,2^{2k}(3/4)^{t-3D}\right)^j \|f\|_2^2 . \qquad (7)
```

By the binomial theorem $`R_*\le32^{2D}(33/32)^t`$. Put $`B_*=25\,2^{2k}(3/4)^{t-3D}`$. Since $`t\ge64D`$, $`1\le k\le D`$ and $`(33/32)(3/4)\lt1`$,

```math
R_*B_*\le\left(102400(33/32)^{64}(3/4)^{61}\right)^D\lt 32^{-D}.
```

The last comparison is integer arithmetic after clearing denominators. Since $`R_*\ge1`$, the multiplier in (7) is at most $`k^2 R_*B_*\lt1`$ using $`k^2\le4^D`$. This contradicts $`f\ne0`$. It rules out (2) and proves (1).

## A reporting transcript with no valid tag in its span

There is a stronger form of the obstruction. Fix the pointers with a proper distinguished source on all inputs. Run the same four pointer calls and the observation part of any decoder at a reporting endpoint. Drop every assumption on the answer. For each such transcript at a nonroot label $v$, let $S$ be the span of the lifted observed tags from all five calls, and $T$ the union of observed rows. Suppose only that $`\dim S\le k`$ and $`|T|\le s`$ on paths with nonzero imbalance. For $`1\le k+s\le t/64`$ there is a nonroot $v$ and an input giving a reporting transcript with both properties below.

1. On every completion, the imbalance is unchanged and **no** lifted valid tag belongs to $S$.
2. For **every** proposed answer there is some completion invalidating it. The completion may depend on that answer.

Indeed, if every such path had a valid span member on every input reaching it, its signed indicator would already lie in $`M(S)`$. Zero paths contribute nothing. This would imply (2), just ruled out. Hence some nonzero path has no valid span member at some input. Matching observations replay every call and fix all residuals on $S$ by linearity. The missing member persists on the whole cell. For any proposed answer outside $S$, use the unread row argument with $`\dim S+1`$ in place of the number of observed tags plus one. This proves the second property, including if the answer rule can read the pooled transcript.

Here $k$ and $s$ can be upper bounds on actual ranks and row unions, even if many dependent residual queries were made. Pooling is a way to state the obstruction. Each original call still obtains only its own observations. The conclusion permits either sign of the failing endpoint and does not force a failure at each sign separately.
