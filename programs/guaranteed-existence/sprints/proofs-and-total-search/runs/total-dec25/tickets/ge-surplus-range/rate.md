# Which lower witness is stronger?

Use [the range proof](range.md), in particular $N=n+d-2$, $t=d-1$, $`\beta=\binom Nt/(n^2 2^N)`$ and the peak $b$ of the centered lift (2). All logarithms are natural. For $d=o(n)$ the loss has a definite exponent,

```math
\log(b/\beta)=\log 2+\frac{t^2}{6n}+O(t^3/n^2)+o(1). \qquad (8)
```

In particular, for $`d=o(n^{2/3})`$ the dual objective relative to the upper and lower comparisons of Tripodo is

```math
\frac{1/b}{R I(d,n)}\sim\frac18 e^{-t^2/(6n)},\qquad
\frac{1/b}{m I(d,n)}\sim\frac{n^2}{8}e^{-t^2/(6n)}. \qquad (9)
```

Indeed the binomial probability in (6) tends to one by concentration and $`R/m\sim n^2`$. The first comparison is within constant factors through square-root surplus. The second changes direction later. At $`t^2/(6n)=2\log n-\log 8+c+o(1)`$ for fixed real $c$, the objective ratio to the older lower witness tends to $`e^{-c}`$. These comparisons price the two specific witnesses. They do not determine a leading constant for the minimum. In the sublinear range with $`t/\sqrt n\to\infty`$ even changing the highest interaction alone cannot improve the exponent, by the complementary boxes in (7).

The lower estimate in (8) is immediate from (7) with the same rounded $k$. Here $`x=t/(3n)+O(1/n)`$, so $`H=tx-3nx^2/2+O(tx^2+nx^4)=t^2/(6n)+O(t^3/n^2)+o(1)`$ and the prefactor tends to two. The challenge is a uniform upper bound, since (4) alone would permit $1/2$ in place of $1/6$ in the exponent.

## Signed matrices for the two levels

Put $`z_{ij}=2f_i(j)-1`$, $`x_i=n^{-1}\sum_j z_{ij}`$, $`v_i=1+x_i`$ and $`h_{ij}=z_{ij}-x_i`$. Each row corresponds to one outside pigeon. Write $P(V)$ for a square matrix's permanent divided by its dimension factorial. Use $k$ identical columns $v$ and all hole columns $`h_{\cdot j}`$ except for a set of size $\ell$, where $`\ell=0`$ or $1$ and $N=n-\ell+k$. Thus $k=t$ when one hole is omitted and $k=t-1$ with no deletion.

Let $`B_j`$ be $P$ with hole $j$ omitted, $`A=n^{-1}\sum_j B_j`$, and $D$ be $P$ with no omission. Drop $D$ if $t=0$. Then with collision hole $j$,

```math
L_m(W)/\beta=2B_j-A+(t/n)D. \qquad (10)
```

In a uniform permutation the rows taking the $k$ identical slots are a uniform $k$-subset. The remaining rows sample holes without replacement. All $N$ entries bring a factor two relative to (3), and the level counts differ by $t/n$. This proves (10).

## Large permanents require agreement of signs

Use normalized counting measure for means, norms and inner products on each index set. Put

```math
\delta=\frac{t+1}{n}+\sqrt{\frac{\log n}{n}},\qquad
\mu=\mathbb E_i x_i,\qquad S=\mathbb E_i x_i^2.
```

Assume $`|P(V)|\ge n^{-1/4}`$. The row mean squares satisfy

```math
q_i=1+\frac{2(k+\ell z_{ij})x_i-(n+\ell-k)x_i^2}{N},
```

where $j$ is the omitted hole if any. By the permanent bound applied to rows, all $`q_i\gt0`$ and

```math
-\tfrac12\log n \le 2\log |P(V)|\le\sum_i\log q_i
\le 2(k+1)\sqrt S-(n+\ell-k)S.
```

Thus $`S=O(\delta^2)`$ by solving the quadratic in $`\sqrt S`$. The right hand side is $`O(N\delta^2)`$.

Normalize each row to unit norm, obtaining $`u_i`$. For any disjoint pairs of rows with correlations $`\rho_{ia}=\langle u_i,u_a\rangle`$, use the block permanent bound [Roos, Theorem 1.2, equation (19)](https://arxiv.org/pdf/1906.06176v2#page=7) on the transpose, leaving unpaired rows as singletons. The squared normalized permanent is at most the product of the squared block averages described below. For a pair, the factor is the expectation over distinct columns $r,s$ of

```math
\left(\frac{u_i(r)u_a(s)+u_i(s)u_a(r)}2\right)^2.
```

With independent columns this is $`(1+\rho_{ia}^2)/2`$, so conditioning on distinct columns costs at most $N/(N-1)$. Singletons cost one. Taking logs yields, for every such pairing,

```math
2\log |P(V)|\le\sum_i\log q_i+O(1)
-\tfrac12\sum_{\mathrm{pairs}}(1-\rho_{ia}^2).
```

Average over a uniformly permuted pairing leaving at most one row out. Every unordered pair has probability at least $1/N$ of inclusion. It follows that $`\mathbb E_{a,i}(1-\rho_{ia}^2)=O(\delta^2)`$ including the zero diagonal. Choose a row $a$ with $`x_a^2+\mathbb E_i(1-\rho_{ia}^2)=O(\delta^2)`$. With signs $`\epsilon_i`$ making $`\epsilon_i\rho_{ia}\ge0`$, we get $`\mathbb E_i\|u_i-\epsilon_i u_a\|^2=O(\delta^2)`$.

Restore each row to its sign vector by replacing entries of the $k$ identical slots by ones and hole entries by $`z_{ij}`$. The distance to this unit sign vector from the original row is exactly $`|x_i|`$, hence from the normalized row it is at most $`2|x_i|`$ by the reverse triangle inequality. Squared distance between sign vectors is four times the mismatch fraction. Discard the identical slots and restore the at most one missing hole at cost $O(1/n)$. On **all** holes this gives

```math
\mathbb E_i p_i=O(\delta^2),\qquad
p_i=\Pr_j[z_{ij}\ne\epsilon_i z_{aj}].
```

## Column variance supplies the missing penalty

Write $`y_j=\mathbb E_i x_i z_{ij}`$. Since $`|x_i-\epsilon_i x_a|\le 2p_i`$, we have $`|\mu|\le |x_a|+O(\delta^2)`$ and

```math
\langle y,z_a\rangle=\mathbb E_i x_i\epsilon_i(1-2p_i)
=x_a+O(\delta^2),\qquad
\mathbb E_j y_j^2\ge\mu^2-O(\delta^3).
```

The latter uses $`|x_a|=O(\delta)`$ and Cauchy–Schwarz. In particular the flips need not be the same. The column mean squares on all holes and the repeated slot are

```math
c_j=1+S-2y_j,\qquad c_v=1+S+2\mu.
```

Each differs from one by $`O(\delta)`$ uniformly, by $`|y_j|\le\sqrt S`$. Let $`G_k=c_v^{k/2}\prod_{j=1}^n\sqrt{c_j}`$, including every hole. Using $`\mathbb E_j y_j=S`$, we get

```math
\begin{aligned}
\log G_k
&\le k\mu-\tfrac n2 S-n\mathbb E_j y_j^2+O(n\delta^3)\\[0pt]
&\le k\mu-\tfrac{3n}{2}\mu^2+O(n\delta^3)
\le \frac{k^2}{6n}+O(n\delta^3).
\end{aligned} \qquad (11)
```

Indeed the linear hole sum is $-nS/2$ and the quadratic term is $`-n\mathbb E_j y_j^2+3nS^2/4`$. The repeated-slot remainder is $`O(k\delta^2)`$. The column permanent inequality now gives $`|P(V)|\le G_k\exp(O(\delta))`$ since at most one factor is absent. Smaller permanents already obey that bound with the right side of (11) in the exponent. This argument bounds $`B_j`$ and $D$ separately. For the leading factor two, the **signed average** $A$ needs one more step.

## The unpinned average

If all $`|B_j|\lt n^{-1/4}`$ we are done with this term. Otherwise apply the preceding argument to one large $`B_j`$ and use $`G_t`$ from **all** the columns. Put $`w_j=1/\sqrt{c_j}`$, $`w_v=1/\sqrt{c_v}`$ and let $r$ have entries $`1/w_j`$. On the holes $`\|w-r\|=O(\delta)`$ and $`\|r\|=O(1)`$. Each row $`g_i(j)=w_j h_{ij}`$ is orthogonal to $r$.

For any $n-1$ rows in this hyperplane, the permutation mean of the product together with one last row $w$ is bounded in modulus by

```math
\left(\sqrt{e/n}\,\|r\|+\|w-r\|\right)\prod_i\|g_i\|. \qquad (12)
```

For $w-r$ use the permanent bound. For $r$ use the [symmetric diagonal argument](../ge-surplus/loss.md) on the hyperplane. For a single unit row $g$ repeated $n-1$ times, the mean is the linear coefficient of $`\prod_j(g(j)+z r(j))`$ divided by $n$. On $`|z|=1/(\sqrt n\|r\|)`$ the mean squared modulus of the factors is $1+1/n$ by orthogonality, so the product has modulus at most $`\sqrt e`$. Circle averaging gives (12).

Condition on the rows taking the $t$ identical slots in (10). The missing hole is now uniform, represented by a dummy row of ones on the holes. Scaling every column turns the dummy into $w$ and divides the average by $`G_t`$. Apply (12) conditionally and average over those subsets. The remaining nonnegative factor is the normalized permanent of the $N$ by $N$ matrix with $t$ copies of the column $`(w_v v_i)_i`$ and $n-1$ copies of $`(\|g_i\|)_i`$. Both column types have mean square one by construction. Its permanent average is at most one. Therefore $`|A|\le O(\delta)G_t`$ in the large case.

Now $`n\delta^3=O(t^3/n^2)+o(1)`$ and $`t/n=o(1)`$. Inserting these bounds into (10) gives the upper half of (8) uniformly over every refinement.

## Pair inequality without an external premise

Here is a short proof of the special case of Roos used above. On fixed-size subsets give functions the uniform mean-square norm. For functions on $a$- and $b$-subsets of a $q$-element set, define their convolution on each $s=a+b$ subset by averaging the product over uniform ordered splits of sizes $a,b$. Its norm is at most the product of norms.

Induct on $q$. Zero sizes are immediate and $s=q$ follows by Cauchy–Schwarz on complementary subsets. Otherwise condition on the last element. Let $`A_0,A_1`$ and $`B_0,B_1`$ be the conditional norms when the element is absent or present. The induction hypothesis and triangle inequality bound the squared convolution norm by

```math
(1-s/q)A_0^2 B_0^2+(s/q)((a A_1 B_0+b A_0 B_1)/s)^2.
```

Subtract this from the product of squared norms. The difference is

```math
\frac{ab}{q^2}\left((A_0 B_0-A_1 B_1)^2+
\frac{q-s}{s}(A_1 B_0-A_0 B_1)^2\right)\ge0.
```

For each block of rows take its normalized permanent on the given column subset. Repeated convolution produces the whole normalized permanent, by first choosing column sets and then uniform bijections within them. This proves precisely the block estimate used above, with the signs inside the pair averages.
