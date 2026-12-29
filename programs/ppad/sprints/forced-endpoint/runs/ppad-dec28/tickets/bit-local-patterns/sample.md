# A sample which keeps three patterns under reweighting

The construction below is for a **single pair** chosen before the base, partition and test. The competing scores are allowed to depend on identities. Fix $`\sqrt n\le k\le n^{3/5}`$ integral and $`m=\Theta(n^{29/40})`$, and put

```math
 R=km/n .
```

Thus $R$ grows at least as a positive power of $n$. Inputs are sets of at most $n$ marks among $`4^n`$ positions. We give one polynomial-advice sample with $`\exp(O(k))`$ active signed words. Its normalized sum is denoted by $Z$.

## Laws and tests

Fix a base $X$ and a disjoint pool $V$ with $`|X|+|V|\le n`$. The random input is $`X\cup Y`$. Consider the following laws for $Y$, including every choice of grouping or smaller pool.

1. For $`q=|V|\ge\delta n`$, use the uniform $j$-subsets, or the [grouped law](groups.md#bases-samples-and-quantifiers) with $`b=\lfloor q/m\rfloor`$ conditioned on exactly $j$ marks, for $`m/4\le j\le m`$. Here $`0\lt\delta\lt1`$ is fixed.
2. Instead take any $m$ reserved addresses and the uniform $j$-subsets of these addresses for $`m/4\le j\le3m/4`$. This includes any fixed ordinary candidate cube used in [the density calculation](counts.md#many-compatible-ordinary-cubes).

Write $B$ for $`q/m`$ or $b$ in case 1, respectively, and $`4/3`$ in case 2. Every specified set of $a$ new marks is included with probability at most $`B^{-a}`$, by sampling without replacement or by the grouping rule. In particular $`\ln B=\Theta(\ln n)`$ in case 1.

For each law let $W$ be **any** nonnegative function on that layer with positive mean. Divide it by its mean. Allow either of the following budgets for this normalized function, with a sufficiently small absolute $`\gamma\gt0`$.

* It is the restriction of a membership polynomial with coefficient norm at most $`\exp(\gamma R\ln B)`$.
* It has degree at most $`\lfloor\gamma R\ln B/\ln n\rfloor`$ on the layer with **no coefficient bound**. In case 1 this permits degree $`\Omega(R)`$. On groups the degree may be measured in groups.

Then simultaneously for all those laws and weights and $`0\le d\le16`$,

```math
 \mathbb E\,W Z_{X\cup Y}^{\,d}=\mathbb E G^d+o(1),
 \qquad G\sim N(0,1).                                     \qquad (1)
```

The weight may use all the sample coefficients and can even be chosen separately on different layers. Normalization matters for weights on rare events. If a test first selects a base and a pool by an arbitrary observation, (1) holds there as well. An additional restriction of the extension law to an event must pay for its normalized indicator to invoke (1).

## Choosing the words

Use [tagged subsets with variable sizes](https://github.com/amcnamara/research-complexity/blob/c90c8281339732e1b11b82a96e7ae47d4a240009/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/projection.md#preparing-the-sample) with this new $k$. For every subset of size $`0\le t\le 8k`$ take $`2^k`$ potential tags, each selected with probability $`\theta^t`$ for a power of two $`k/(2n)\lt\theta\le k/n`$. A selected word is active at $A$ if its whole support is contained in $A$. The active index set is $`I_A`$, its cardinality $`N_A`$. Assign one fixed sign $`\sigma_u`$ to each selected index. Define the following quantities at $A$.

```math
 S_A=\sum_{u\in I_A}\sigma_u,\qquad Z_A=S_A/\sqrt{N_A}.
```

For $`p=2n^2`$ fix a $`p`$-wise independent selection satisfying for every allowed input

```math
 N_A=(1+O(n^{-8}))2^k(1+\theta)^{|A|}.                       \qquad (2)
```

Indeed the centered count moment of order $p$ is at most $`p^p \mu^{p/2}`$ for expectation $`\mu\ge1`$, by grouping repeated indices, discarding singletons and bounding each repeated moment by its Bernoulli mean. The expectation is at least $`2^k`$ and the omitted binomial tail above $`8k`$ before tagging is at most $`\sum_{t\gt8k}(e/8)^t`$. Markov and a union bound over $`\exp(O(n^2))`$ choices give (2).

We can impose an additional tail condition needed for the opposing weight. For every disjoint $X,Y$ with $`|X|+|Y|\le n`$, $`|Y|\le m`$, the fraction of indices in $`I_{X\cup Y}`$ using more than $`J=\lceil 10R\rceil`$ new marks is at most $`e^{-R}`$ eventually. Indeed the expected number of these indices is at most

```math
 2^k(1+\theta)^{|X|}\sum_{t\gt J}\binom{|Y|}{t}\theta^t
 \le 2^k(1+\theta)^{|X|}\sum_{t\gt J}(e/10)^t .
```

Apply the same centered count bound with $`\mu`$ replaced by its maximum with one, at deviation $`2^k(1+\theta)^{|X|}e^{-2R}`$. Since $`R=o(k)`$ the union bound still succeeds.

## Low numbers of new marks

For $`m/4\le j=|Y|\le m`$, denote the part of a word's support in $Y$ by its new marks. Among active indices the fraction with at most $`a_0=\lfloor R/100\rfloor`$ new marks is at most $`e^{-cR}`$ for an absolute $`c\gt0`$. Thin $Y$ by independent fair bits to $`Y'`$. An index with $a$ new marks survives with probability $`2^{-a}`$. Therefore this fraction is at most

```math
 2^{a_0}\mathbb E\,\frac{N_{X\cup Y'}}{N_{X\cup Y}}
 \le 2^{a_0+1}\left(\frac{1+\theta/2}{1+\theta}\right)^j
 \le 2^{a_0+1}\exp(-R/32).
```

Fix the selection. For now use independent fair signs. At $`A=X\cup Y`$ expand $`Z_A^d`$ in square-free products of the signs. The constant term differs from $`\mathbb E G^d`$ by $`O_d(1/N_A)`$ by pairing. For even $d$ count pairings with distinct indices for a lower bound and allow coincidences for the upper bound. Odd constant terms are zero. The sum of squares of all coefficients is at most $`\mathbb E G^{2d}`$ by the same pairing upper bound. Within any fixed positive sign degree the coefficients are equal on all sets of that many indices in $`I_A`$, by permutation symmetry.

Split the nonconstant terms according to whether the **union** of new marks of the surviving sign indices has size at most $`a_0`$. Denote those with small union by $`L_A`$, the rest by $`H_A`$. In each positive degree the fraction of supports with small union is at most the single-index fraction above, by choosing a random member of a random support. Consequently $`\|L_A\|_{2,\sigma}^2\le C_d e^{-cR}`$. Its supremum over the allowed $X,Y$ will be small, even before averaging over $Y$.

## Large unions and all low degrees at once

Let $\pi$ be one of the laws above. For any fixed $v$ of layer norm $`\|v\|_{2,\pi}=1`$, consider $`\mathbb E_\pi v(Y)H_{X\cup Y}`$. For each set of sign indices in the expansion, its coefficient $`c(Y)`$ vanishes unless $Y$ contains its entire union of required new marks. This union is fixed before drawing $Y$, since $X$ is fixed. By Cauchy–Schwarz,

```math
 (\mathbb E_\pi v c)^2\le
 \Pr_\pi(c\ne0)\,\mathbb E_\pi(v^2c^2)
 \le B^{-a_0}\mathbb E_\pi(v^2c^2).
```

Summing over supports by orthogonality yields

```math
 \|\mathbb E_\pi v(Y)H_{X\cup Y}\|_{2,\sigma}^2
     \le C_d B^{-a_0}.                                      \qquad (3)
```

Take $`t=\lfloor\eta R\ln B/\ln n\rfloor`$ for sufficiently small absolute $`\eta\gt0`$. The space of polynomials of degree at most $t$ on the layer has dimension $`D\le\sum_{i\le t}\binom ni\le(2n)^t`$ for $`t\ge1`$. Fix any orthonormal basis of that space independent of the signs. Its sum of squared values at **each** layer point equals $D$. Indeed this sum is basis-independent and constant by transitivity of the layer permutations preserving the space, and its mean is $D$. For the grouped law these permutations include group permutations and permutations within each group.

To apply the estimates simultaneously, use the [Boolean moment inequality](https://arxiv.org/pdf/2105.10386#page=262) in the sign variables for degree at most sixteen. Its factor from second norm to $`p`$-norm is at most $`(p-1)^8`$. The moments are unchanged with $`16p`$-wise independent signs. Markov and a union bound give a single choice such that for every test,

```math
 |L_A|\le e^{-cR/4},\qquad
 |\mathbb E_\pi v H_{X\cup Y}|\le B^{-a_0/4}
```

for every basis element $v$. There are at most $`\exp(O(n^2))`$ tests, including the bases, address lists, groupings, layers, ordinary candidate cubes and basis elements. Each failure probability is at most $`e^{-\Omega(pR)}`$. The constant margin $`\delta`$ in case 1 can vary, since the argument even allows all $`b\ge2`$ and all $`q/m\ge2`$ in the respective tests.

Let $P$ be the orthogonal projection of $`H_{X\cup Y}`$ onto this polynomial space in the input law. By Cauchy–Schwarz and the constant sum of squares,

```math
 \|P\|_\infty\le D B^{-a_0/4}\le B^{-a_0/8}.
```

Choose $`\eta`$ small enough for the last inequality, for instance $`10^{-5}`$. This is why a small coefficient in sign space suffices even against ill-conditioned choices of weights in the input variables.

## From projection to price

For the degree alternative in (1), choose $`\gamma\le\eta`$. Then $`\mathbb E_\pi W H=\mathbb E_\pi W P=o(1)`$ because $W$ is nonnegative with mean one. For the coefficient alternative apply (3) to **every individual membership monomial** as an additional test, using its second norm at most one. There are at most $`2^n`$ such tests per family. This gives $`|\mathbb E_\pi u H|\le B^{-a_0/4}`$ for all monomials $u$. Multiplication by the norm budget still gives $o(1)$, since $`\gamma\le 10^{-5}`$. The pointwise bound on $L$ and (2) for the constant parts cost only $o(1)$ against the normalized weight itself. This proves (1) in both cases.

## Additional uniform bounds and implementation

Include the following conditions at sign selection. Everywhere $`|Z_A|\le n^2`$. Also, the signed sum over indices using more than $J$ new marks, divided by $`\sqrt{N_{X\cup Y}}`$, has magnitude at most $`e^{-R/4}`$ when $`|Y|\le m`$. Finally, the signed sum over active indices at $`X\cup T`$ whose new marks are **exactly** the specified set $T$, for $`|T|\le J`$, has magnitude at most $`n^2\sqrt{N_{X\cup T}}`$. These use the elementary order-$`p`$ bound $`\sqrt{pN'}`$ for the norm of a sum of $`N'`$ signs by pairing. Use the upper tail count bound for the second condition. The same union bound applies, the first and last failure probabilities being $`e^{-\Omega(p\ln n)}`$.

The [finite-field advice construction](https://github.com/amcnamara/research-complexity/blob/c90c8281339732e1b11b82a96e7ae47d4a240009/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/projection.md#polynomial-advice-and-simultaneous-control) applies with separate lists for selection and signs. A name of width $`O(nk)`$ suffices for the ordered mark list and tag. Evaluate low-degree polynomials over a binary extension field at distinct names and use sufficient coordinates for the dyadic selection test and a separate sign bit. Selection needs at most $`8k\log_2(1/\theta)`$ bits per name. The modulus and the coefficient lists have polynomial bit length. All tests have polynomial-size Boolean circuits and use at most $`8k`$ membership probes per word. Advice is common to all inputs. Its efficient uniform selection is not shown.

## Many further laws with limited descriptions

There is a useful additional simultaneous choice. Fix an integer $`C\ge 4`$ and, **before** choosing the signs, give each layer a list of at most $`2^{n^C}`$ further laws $\nu$ there satisfying

```math
 \mathbb E_\pi(d\nu/d\pi)^2\le e^{m/100}.                    \qquad (4)
```

The list can be given by a fixed interpretation of all strings of at most $`n^C-1`$ bits. It may depend on the selected unsigned tags. The same signed table can satisfy (1) under all these laws as well as the earlier conclusions. Selection **from** the list may depend on the entire result. The list itself cannot be chosen that way.

To prove this, conditional on one $Y$, the chance that an independent draw $`Y'`$ under $\pi$ misses fewer than $`m/1000`$ of its marks is at most $`e^{-m/25}`$. Exempt $`\lfloor m/1000\rfloor`$ elements and use the inclusion bound $`(3/4)^{j-\lfloor m/1000\rfloor}`$ on the rest. The logarithm of the number of choices is at most $`(m/1000)\ln(1000e)`$. Under $\nu$ the chance is thus at most $`e^{-3m/200}`$ by Cauchy–Schwarz. For other pairs, the normalized active-set overlap is at most

```math
 (1+O(n^{-8}))(1+\theta)^{-m/1000}\le e^{-\Omega(R)}
```

by (2), since the common active set is the set at the intersection. As in the [earlier layer calculation](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#a-single-sign-table-works-for-all-placements), the cross moment of two homogeneous parts of positive degree $a$ in the signs is bounded by $`C_d`$ times the normalized overlap to power $a$. Indeed the fraction of common supports relative to the geometric mean of the two numbers of supports is at most that power, by multiplying the ratios of falling factorials. This bounds the variance of the averaged nonconstant part under $\nu$ by $`e^{-\Omega(R)}`$.

Use $`p=2n^{C+3}`$ for the sign moments and $`16p`$-wise independence. The loss $`(p-1)^8`$ is still polynomial. Markov at a sufficiently small negative exponential in $R$ gives failure probability $`e^{-\Omega(pR)}`$ per test. This covers the enlarged list, and all prior sign estimates still hold for the larger $p$. For the two uniform bounds previously using $`n^2`$ as a multiplier from pairing, use the new multiplier $`p`$ instead, giving failure probability $`p^{-p/2}`$. The exponentially small tail estimate is unchanged. Equivalently one may retain the original multiplier $`n^2`$ and the original order $`2n^2`$ for just those two tests, since they do not involve the enlarged list. We use this latter choice.

The advice and print remain polynomial for each fixed $C$, with the exponent allowed to depend on $C$. This permits a different board size for each fixed description budget. It gives no single choice defeating descriptions of unbounded length.
