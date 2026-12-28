# Spanning fractions and one direction at a time

Work at fixed counts, with independent uniform subsets of those sizes. Write $X$ for the random $N$ by $K$ binary row matrix. Throughout these estimates $4\le K\le N-4$, $D=N-K$ and $K\le m\le N$. Write

```math
s_m=\prod_{l=0}^{K-1}(1-2^{l-m}),\qquad
f_m(X)=\frac{\#\{\text{spanning }m\text{-subsets of positions}\}}{\binom Nm s_m}.
```

Then $\mathbb E f_m=1$, $0\le f_m\le 32/9$ by the column product, and all scores are positive on the same event $G$ that $X$ spans, zero elsewhere. Put $\nu=s_N$, $\delta=1/\nu-1$, $S=2^K-1$, $F(j)=2^j-1$. In particular $\delta\le1/15$ by the union bound. Set

```math
C_{ab}=\mathbb E f_a f_b-1,\qquad V_b=C_{bb},\qquad r_b=1+\min(b,N-b)\log N .
```

All limits are as $N\to\infty$ uniformly in the displayed count and dimension ranges. Logs are natural. On $G$, $f_b\ge1/\binom Nb$ since a basis extends to a $b$-set, so $-\log f_b\le r_b$.

## Pair facts

I use the [rank expansion](../sb-three-probabilities/pairs.md#an-upper-bound-from-pair-intersections) and [count order](../sb-three-probabilities/ranges.md#two-improvements-used-through-length-twenty) at `052e76a6d0af8a702ec54d21c55cdd025f0824eb`. Here are the needed details. Define $`D_m(h)=\prod_{l=0}^{h-1} F(m-l)`$ and $`P_m(A)=\binom m{|A|}/\binom N{|A|}`$ for a set of row positions $A$. The binary character indexed by a matrix $B$ is the sign given by its entrywise inner product with $X$. For $B$ of rank $h\ge1$ with row support $A$, the coefficient of $f_m$ is

```math
(-1)^h P_m(A)/D_m(h).
```

Indeed the support must be sampled. On the sampled rows, success gives a uniform list of independent columns. Put the character in diagonal form. Average the sign from column $h$ outside the span of the first $h-1$ columns. This gives zero unless they vanish on coordinate $h$, and then gives $-1/F(m-h+1)$. Vanishing has probability $F(m-h+1)/F(m)$ and leaves the earlier columns uniform independent in that hyperplane. This proves the formula by induction.

For two sampled sets of sizes $a,b$ with intersection size $j$, let $`c_{ab}(j)`$ be their joint success probability divided by $s_as_b$, minus one. Orthogonality gives a sum over positive ranks $h\le\min(j,K)$ with terms

```math
t_h(j)=\frac{\#\{\text{rank }h\text{ matrices of size }j\times K\}}{D_a(h)D_b(h)} .
```

Write $I$ for the intersection of two independent uniform sets, identifying it with its size in formulas. Then $`C_{ab}=\mathbb E c_{ab}(I)`$. The first term is $S F(j)/(F(a)F(b))$. By factoring a rank $h$ matrix through dimension $h$ and dividing by changes of basis there, the ratio to the preceding term for $h\ge2$ is

```math
\frac{(2^j-2^{h-1})(2^K-2^{h-1})}{2^{h-1}F(h)F(a-h+1)F(b-h+1)}\le \frac{2^{h-1}}{F(h)}\le 2/3 .
```

Use $j\le a$ and $K\le b$. In particular

```math
S2^{-a-b}F(j)\le c_{ab}(j)\le 4 S2^{-a-b}F(j). \qquad (1)
```

Two orders will matter.

1. $`c_{ab}(j)/F(j)`$ is nondecreasing for positive feasible $j$. Group the characters by the size of their row support. The weight for a specified support of size $d$ is nondecreasing in $d$ by appending a copy of the first nonzero row, preserving rank. Average over a uniform nonempty subset of $j$ positions. Its size increases stochastically with $j$ by the binomial likelihood ratio.
2. $`C_{ab}`$ is nonincreasing in each count. At fixed rank $h$, relative to the full-matrix coefficient the multiplier for count $m$ is $P_m(A)D_N(h)/D_m(h)$, decreasing in support size. It has mean one over all rank $h$ characters by counting the fraction supported on a given $m$-set. Under this multiplier the support size has masses proportional to $\binom md$ times the number of rank $h$ matrices on $d$ rows with no zero rows. This size increases stochastically with $m$ by the same likelihood comparison. Thus the mean product of the two multipliers decreases in each count. Sum with the nonnegative squared full-matrix coefficients. In particular $`C_{ab}\ge\delta`$, and $`V_b\le C_{ab}`$ if $a\le b$.

## A count missing few positions

Let $`d=N-b\le N^{1/5}`$. Then

```math
0\le V_b-\delta=O\left(\delta(d^2/N+2^{-N/10})\right). \qquad (2)
```

To see this, take two $b$-sets and write $I=N-2d+u$, where $u$ is the overlap of their omitted positions. For $u=0$, compare the rank terms with those for two full masks. The ratio for $h\le N/4$ is

```math
\frac{D_{N-2d}(h)D_N(h)}{D_b(h)^2}
=\prod_{l=0}^{h-1}\frac{(1-2^{l-N+2d})(1-2^{l-N})}{(1-2^{l-N+d})^2}\le1 .
```

The last inequality is arithmetic-geometric mean. The remaining tail is $`O(2^{-N/10} S2^{-N})`$ by the ratio bound above. For $u\gt0$ use (1), and $\mathbb E 2^u\le(1+d/N)^d$ by counting subsets. Therefore $`\mathbb E[2^u\mathbf1_{\{u\gt0\}}]\le2(e^{d^2/N}-1)`$. Finally $`\delta\ge S2^{-N}`$ by the first rank term at two full masks. This proves (2). In particular $r_b(V_b-\delta)=o(\delta)$.

## The other counts

Suppose $`d=N-b\gt N^{1/5}`$. For $v\ne0$ in $\mathbb F_2^K$ let

```math
Z_b(z)=\frac{2^b\binom{N-|z|}b/\binom Nb-1}{F(b)},\qquad
W_b=\sum_{v\ne0} Z_b(Xv),\qquad H_b=f_b-1+W_b ,
```

where $`|z|`$ is Hamming weight. In the character expansion on $N$ bits, $Z_b$ has zero mean and coefficients $P_b(A)/F(b)$ for $A\ne\varnothing$, by testing that a sampled subset is all zero. Thus $-W_b$ is exactly the rank-one part of $f_b-1$, and $H_b$ the remaining ranks. Put $`V_b^{(1)}=\mathbb E W_b^2=S\,\mathbb E F(I)/F(b)^2`$ for two $b$-sets. We will use

```math
r_b V_b=o(1),\qquad r_b\,\mathbb E H_b^2=o(V_b). \qquad (3)
```

For $`b\le N^{1/10}`$ the binomial moments of $I$ satisfy $\mathbb E\binom Il\le (b^2/N)^l/l!$. Hence $\mathbb E F(I)=O(b^2/N)$ and $`\mathbb E[F(I)\mathbf1_{\{I\ge2\}}]=O((b^2/N)^2)`$, using $`I\mathbf1_{\{I\ge2\}}\le2\binom I2`$. Also $\mathbb E F(I)\ge b^2/N$. Apply (1), noting that ranks above one require $I\ge2$. This proves (3) in this range.

For larger $b$, $`\mathbb E\,2^{I-b}\le (1-d/(2N))^b`$ by the same subset expansion. Thus $V_b\le4\exp(-bd/(2N))$. For the second estimate the rank-two ratio is at most a constant times $`2^{I-b}`$ when it exists. By the geometric bound on higher ranks it suffices to bound the expectation of $`2^{I-b}`$ under the law tilted by $F(I)$. Here is a direct tail bound.

For $A_l=2^l\binom bl\binom d{b-l}$, the unnormalized $2^I$-weighted mass, one has

```math
\frac{A_{b-u-1}}{A_{b-u}}=\frac{(b-u)(d-u)}{2(u+1)^2}.
```

Write $w=\min(b,d)$. For $0\le u\lt\lfloor w/4\rfloor$ this ratio is at least two. The $F$-weighted mass at any positive index is between one half and one times $A_l$. Consequently the $F$-tilted probability of $b-I\le w/8$ is $`O(w2^{-w/8})`$. Off this event $`2^{I-b}\le2^{-w/8}`$. Since $`w\ge N^{1/10}`$ this completes (3).

In this range $`D\ge d\gt N^{1/5}`$. We also have $V_a=o(1)$ uniformly for $K\le a\le b$ by the same first bound of (3).
