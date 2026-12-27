# Averaging before comparing the products

**Candidate sufficient condition in all dimensions.** Take the three independent channel laws of the question. If a group has size at most two use [the two-selected theorem](double.md), so suppose all three groups have size at least three. No center selection is needed in this argument.

Let $s_m=s(m,K)$ be the success probability of a uniform matrix of $m$ rows, and $\nu=s_N$. Each channel $i$ has count law $P_i$ and single success probability $a_i=\sum_m P_i(m)s_m$. Assume $a_i\gt0$. Use a new probability law for the mask of each receiver, still independent,

```math
\pi_i(m)=P_i(m)s_m/a_i,\qquad u_i=\mathbb E_{\pi_i}(m/N),
```

with positions still uniform given their count. This weights by single success without changing the conditional uniform positions. Let $H_i(X)$ be the receiver's probability of selecting a spanning subset of the common matrix $X$ under its **original** law. Put $f_i=H_i/a_i$ and

```math
C_{ij}=\mathbb E f_i f_j-1,\qquad C_{\max}=\max_i C_{ii}.
```

An index can refer to a law or to an individual of that law. Diagonal moments use two independent masks of the same law.

## A lower bound from four representatives

The actual joint probability satisfies

```math
\frac{T}{\prod_i a_i}\ \ge \max\left\{\nu^{-1/2}(1+C_{\max})^{3/2}, \nu^{-2}(1+\max_{i,j\ \mathrm{different\ groups}} C_{ij})^3\right\}. \qquad (1)
```

Here the product runs over all receivers. Indeed on any four fixed masks, the joint success probability is at least the product of the marginal of **any one** and the actual joint success of the other three. To see this, use the [pivot proof](../sb-erasure-mean/five.md#removing-a-receiver) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece` without reserving or splitting any rows. Each row missed by the pivot and shared by the other receivers is heard by at least two of the other three. Thus its omitted sets among those three are disjoint, exactly the hypothesis used in that proof. Private rows need no conditioning. This preserves the full marginal joint experiment on deletion. The same holds for fewer receivers. Average over independent masks.

For the three groups in any order write $\Phi(v)=\log\mathbb E\prod_{i=1}^3 f_i^{v_i}$ at positive real vectors $v$. Its Hessian is a covariance matrix, or apply Hölder for convexity. The support on which all three functions are positive has probability at most $\nu$, since the whole matrix must span. Compute also the moments on coordinate faces by integrating on this same support. Removing a factor there gives at most the ordinary moment of the remaining factors, and $\Phi(0)\le\log\nu$. For Bernoulli channels the support is precisely full rank. More generally the pivot bound gives positive mass on the common support.

At $v=(2,1,1)$ each partial derivative is nonnegative by comparison to $v-e_i$ and the four-receiver pivot inequality. Also $v\cdot\nabla\Phi(v)\ge\Phi(v)-\log\nu$. For the target multiplicity vector $n$ every entry of $n-(3/2)v$ is nonnegative. The tangent bound gives

```math
\Phi(n)\ge\Phi(v)+(n-v)\cdot\nabla\Phi(v)
\ge(3/2)\Phi(v)-(1/2)\log\nu.
```

Delete the two single representatives in turn to bound $\exp(\Phi(v))$ below by $1+C_{11}$. Put the maximizing law first. Using $v=(1,1,1)$ and the factor three instead proves the second bound. In particular $T/\prod_i a_i\ge 1+(3/2) C_{\max}$. The entire lower bound works for arbitrary independent laws within this three-group specification.

## An upper bound from pair intersections

For fixed feasible counts $m_i$ and common count $J$, let $r$ be the rank on those $J$ common rows. The normalized probabilities conditional on them are

```math
g_m(r)=s(m-J,K-r)/s_m,\qquad
\mathbb E_r g_m=1,\qquad
\max_r g_m=1/s(m,\min(J,K)).
```

The maximum follows from the column product. Write $c_{ab}(J)$ for the covariance of $g_a,g_b$ over that rank. These functions are nonnegative nondecreasing in $r$. Thus $c_{ab}(J)\ge0$, and

```math
\mathbb E_r\prod_i g_{m_i}-1
\ \le\ \sum_{i\lt j} c_{m_i m_j}(J)\prod_{\ell\ne i,j}\max_r g_{m_\ell}(r). \qquad (2)
```

Add the factors in order. Each covariance with the preceding product is at most the sum of the pair covariances times the maxima of the remaining preceding factors, by telescoping the difference between the product at two independent ranks. The individual differences have the same sign. The maxima are at least one, so extending them to all other factors gives (2).

There is a useful positive expansion

```math
c_{ab}(j)=\sum_{d=1}^j w_d(a,b)\binom jd,\qquad w_d(a,b)\ge0. \qquad (3)
```

Expand the two normalized rank indicators on their $a$ and $b$ rows in binary characters. At a character matrix of rank $h\ge1$ the normalized coefficient for $m$ rows is

```math
\frac{(-1)^h}{\prod_{l=0}^{h-1}(2^{m-l}-1)} .
```

Indeed under full rank the columns are a uniform ordered independent list. By changes of basis the character depends on the first $h$ columns via the sum of their first $h$ diagonal entries in the rectangular matrix. Average the last of these columns outside the span of the preceding ones. The mean of its sign is zero unless the first $h-1$ columns vanish in coordinate $h$, in which case it is $-1/(2^{m-h+1}-1)$. The probability of this vanishing is

```math
\prod_{l=0}^{h-2}\frac{2^{m-1}-2^l}{2^m-2^l}
=\frac{2^{m-h+1}-1}{2^m-1}.
```

Conditional on vanishing, the earlier columns are uniform independent in the hyperplane, so induction gives the claim. The case $h=0$ has coefficient one. Averaging private rows keeps only characters supported on the shared rows. Orthogonality then pairs identical characters with equal signs. Group the nonconstant terms by the $d$ positions of nonzero character rows, proving (3). In particular the covariance for two actual receivers with mask intersection size $I$ at counts $a,b$ is $c_{ab}(I)$ after this normalization.

Under the independent laws $\pi_i$ for all masks,

```math
R/\prod_i a_i=\mathbb E_{\pi}\mathbb E_r\prod_i g_{m_i}(r),\qquad
 C_{ij}=\mathbb E_{\pi} c_{m_i m_j}(I_{ij}).
```

Here $I_{ij}$ is the pair intersection size. The counts and $J$ use the same masks in the first formula. In particular (2) and (3) compare the pair contributions by shortening an actual intersection to one heard by everyone. This comparison is not an assertion of positive product correlation at each fresh-row exposure.
