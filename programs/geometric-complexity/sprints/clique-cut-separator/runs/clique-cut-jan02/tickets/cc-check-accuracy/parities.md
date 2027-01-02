# Accuracy below the square root

**Independent check of the second question.** For $`0\le\alpha\lt1/2`$ the answer is yes on all unequal raw words. One can use a deterministic family of subsets. The family is classical. The extra accounting here is the price of the products that implement its complementary parity tests. The independent construction below is supplementary to the [pinned argument](https://github.com/amcnamara/research-complexity/blob/bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix/threshold.md#a-cheap-payment-below-the-threshold).

## Start with the folded distance

Use $L$ bits in the prescribed order. Let $H$ count disagreements and $`D=(a(x)-a(y))^2`$. Write $`r_i(x)=2^{L-i}+f_{i+1}(x)`$. Induction gives $`1\le r_i\le 2^L`$. When the bits agree, the squared difference of the two $`f_i`$ values equals that of the two tails. Otherwise the change is the difference of a squared sum and a squared difference. Telescoping after division by four gives

```math
D=\sum_{i:x_i\ne y_i} r_i(x)r_i(y).
```

Each oriented mismatch is a product of indicators. For each orientation use $`(r_i(x)-1)r_i(y)+(r_i(y)-1)`$ to give $`D-H`$ at width at most $`4L`$. For the reverse comparison the same two orientations with $`(2^L-r_i(x))r_i(y)+2^L(2^L-r_i(y))`$ give $`2^{2L}H-D`$ at the same cost.

## Complementary parity fees

For a set of bit positions $B$ let $`g_B`$ be the disagreement of the two parities on it. At an XOR gate joining disjoint sets with disagreement bits $c,d$, the output disagreement is $`c+d-2cd`$. The term $`2cd`$ uses four products. For each of the four pairs of input parities on the row, the column must have both bits reversed.

In two disjoint trees for $B$ and its complement, the sum over gates of these terms is $`H-g_B-g_{\bar B}`$. This holds for empty trees too, with constant zero parity. For any distribution over partitions use

```math
P=(D-H)+(1-\epsilon)H+
\epsilon\,\mathbb E[H-g_B-g_{\bar B}].
```

This uses nonnegative factors for every prescribed $`0\lt\epsilon\le 1`$. The first two terms cost at most $`6L`$ in total. For the last, **one set of four products suffices per distinct gate**. Weight it by $`\epsilon`$ times its expected multiplicity in the two trees. This follows by expanding all trees first and collecting identical terms. Reusing a gate in different trees does not require observing the other word or choosing a partition after seeing a pair.

## A finite family and its price

Use the basis extension in [Alon, Goldreich, Håstad and Peralta, remark following Construction 3 and Proposition 3](https://www.math.tau.ac.il/~nogaa/PDFS/aghp4.pdf#page=11). Let $`q=2^b`$, $`b\ge1`$. In a fixed binary basis $`e_0,\ldots,e_{b-1}`$ of the field of size $q$, pack successive blocks of $b$ raw bits into polynomial coefficients. Number bits from zero here and pad by zeros at the end. Put

```math
p_x(T)=\sum_{j=0}^{\lceil L/b\rceil-1}
\left(\sum_{\ell=0}^{b-1} x_{jb+\ell}e_\ell\right)T^j .
```

Use all $`q^2`$ pairs of a field point $t$ and a binary linear functional $`\lambda`$ on the field, including zero, with equal weights. Put bit $`jb+\ell`$ in $B$ when $`\lambda(e_\ell t^j)=1`$. If $H$ is odd the two fees always sum to one. If $H$ is even they coincide. Averaging over the functionals, their sum has mean one unless $`p_x(t)=p_y(t)`$, in which case it vanishes. Indeed a nonzero vector is detected by exactly half the functionals. For unequal words the difference polynomial is nonzero. Counting its roots gives a one-sided bound

```math
0\le P-(D-\epsilon)\le\epsilon\,\frac{\lceil L/b\rceil-1}{q}
\le \epsilon\,\frac{L}{bq}.
```

For fixed $t$ first compute the parities of groups of positions having the same field label $`e_\ell t^j`$, in at most $L$ XOR gates. To produce the two outputs for all functionals on the label bits, split the labels into two halves by their first coordinate. Recursively produce both outputs on both halves for every shorter functional. For a fixed shorter functional, combine the two output pairs straight across when the first coefficient is zero and crossed when it is one. Every join has disjoint inputs. This uses four gates per shorter functional, with a trivial pair of the group and zero at the base. Hence the additional count satisfies $`C(1)=0`$ and $`C(q)\le2C(q/2)+2q`$, so $`C(q)\le2qb`$. The actual product count satisfies

```math
u\le 6L+4q(L+2qb).
```

Choose $`b=\max(1,\lceil\log_2(L)/(1-2\alpha)\rceil)`$. Then $`q\ge L`$ and the width is polynomial in $L$ for fixed $`\alpha`$. The error divided by the permitted error is bounded by

```math
\frac{L}{bq}(u+4)^\alpha
= O\left(L q^{2\alpha-1} b^{\alpha-1}\right)
= O\left(b^{\alpha-1}\right)\longrightarrow 0.
```

For any finite exceptions to this asymptotic choice take $`b\ge L`$, giving exact fees on unequal words. On the diagonal the list is zero, as required by the construction. Its error guarantee excludes those pairs. No randomness or advice about the particular pair remains. Changing the shift changes weights only.

## Checks

The argument also checks the parent's probabilistic price independently. Using separate chains instead, for each partition attach $`(1-\epsilon)`$ times each bit disagreement to its running parity gate. Grouping on the row bit and preceding row parity takes at most four products per bit including this charge. With $s$ fair partitions, an even nonempty difference has a centered fee that is a fair sign. The odd case is identically centered at zero. The union bound at deviation $`2\sqrt{(L+1)/s}`$ costs at most $`2^{L+1}e^{-2(L+1)}\lt1`$. At width $`4L(s+1)`$, taking $`s=\lceil L^a\rceil`$ gives exponent $`(1-a)/2+\alpha(1+a)`$ for the error ratio. This is negative under the stated strict bound $`a\gt(1+2\alpha)/(1-2\alpha)`$. Compare the sampling estimate in [Moore and Russell, introduction](https://arxiv.org/pdf/1205.6218v3#page=2).

Run `python3 -B payments.py` here. It builds the shared parity gates, propagates their output multiplicities backwards, and evaluates the nonzero outer products over all ordered pairs for lengths one through six and field sizes two through sixteen in powers of two. It checks the price, diagonal, exact root count for even disagreements, and zero error for odd ones. Shifts are $`1,1/3,2^{-257}`$. The 65,520 readings use integer arithmetic after clearing denominators, with maximum observed width 572. These finite checks exercise the accounting. The general error estimate and asymptotics are by hand.
