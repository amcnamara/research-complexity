# Uniform completions with an ordered list independent of the hidden set

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author construction for the [ordered support lift](../cc-rational/support.md#an-explicit-joint-lift) at `e164d7cda9791564bddd32837af59085c47966dd`. This is a lemma about whole masks. The lift uses only the list of supports. The changes of law below are witnesses in the completeness proof.

## One list for all exclusions

Let $R$ have $v$ ordered labels. Let $`a=2l`$, $`v\ge 2a`$, $`0\le h\le l`$, $`l\ge1`$. Let a hidden $h$-set $H$ be completed by adjoining a uniformly random $l$-set of $`R\setminus H`$. We only want the resulting singleton and pair probabilities.

**Claim.** There is a polynomial list of $a$-sets $T$ with positive rational weights adding to one, chosen from $`v,l`$ alone. For **each** $H$, draw $T$ from these same weights independently of $H$. There exist conditional laws on $l$-sets inside $`T\setminus H`$ such that

1. after averaging over $T$, the added labels have precisely the uniform singleton and pair probabilities on $`R\setminus H`$,
2. for each $T$, **every** label of $`T\setminus H`$ is added with probability at least $`1/2`$.

The second property prevents a loss of density when using the list repeatedly. For a hidden law with positive singleton probabilities at least $`1/b`$ on its support $U$, $`b\ge2`$, this gives a mixture of genuine components on the known sets $`U\cup T`$, each with the same lower bound. A label outside $T$ keeps its former frequency by independence. Every label in $T$ either belonged to $H$ or has conditional probability at least half. Conditioning on $H$ verifies the mixed pairs with one old and one new label. The added law may depend on $H$ even though the choice of pool does not.

For $`a\ge 2^{96}`$ **any** weighted design of strength eight on the $a$-sets works. This means it matches uniform sampling for containment of each set of at most eight labels. At most $`\sum_{i=0}^8\binom vi`$ pools suffice. The threshold is deliberately loose. For smaller $a$ the full uniform list works by symmetry, using uniform choices from $`T\setminus H`$. This is a polynomial fallback with a very large constant degree. When $`h=0`$, the uniform conditional choice works directly with any strength-two design for $`l\ge2`$ and its singleton version for $`l=1`$.

**Why corrections are needed.** At variable overlap $`X=|T\cap H|`$, the chance of a given pair from $`T\setminus H`$ under the uniform conditional choice contains a factor $`1/((a-X)(a-X-1))`$. Even strength eight can leave a nonzero bias. Tilting the pool weights by the reciprocal of this factor would remove the bias but could change the hidden singleton frequencies inside every component. We keep those weights fixed and transfer small amounts between added pair coordinates instead.

## Overlap estimates

Assume $`a\ge 2^{96}`$ and $`h\ge1`$. Put $`p=h/v\le1/4`$, $`C=R\setminus H`$, $`m=|C|`$, $`d=a-X`$, $`\mu=a(1-p)`$. Thus $`l\le d\le a`$. Write $`(u)_j=u(u-1)\cdots(u-j+1)`$ with $`(u)_0=1`$. All expectations below are under the fixed weighted design. For any specified set $`B\subseteq C`$ with $`u=|B|\le4`$ the probability of inclusion is $`(a)_u/(v)_u`$. We use

```math
 \mathbb E[(X-ap)^6\mid B\subseteq T]\le 2^{52}a^3p\quad (u\le2),\qquad
 \mathbb E[(X/a)\mathbf1_{X\le3a/8}\mid B\subseteq T]\ge p/2\quad (u\le4). \qquad (1)
```

For the first estimate, conditional moments through degree six agree with sampling $`a-u`$ labels without replacement from $`v-u`$ with $h$ marked. For the second we will need only degree four with $`u\le4`$. Here are details for both. For $`j=4,6`$ with $`u+j\le8`$, set $`M=v-u`$, $`p'=h/M`$, and center the population indicators by $`p'`$. They have sum zero, absolute values at most one and sums of absolute powers of order at least two at most $`Mp'`$.

Expand the $j$th moment of the sum of the centered draws. Group the $j$ factors by their $q$ distinct draw positions. For each partition there are at most $`a^q`$ position choices. The expectation for those positions is the sum over distinct population indices of the products with those multiplicities, divided by $`(M)_q`$. Expand the distinctness condition by inclusion-exclusion on the at most fifteen index equalities. A term factors over identified indices. Any factor of total degree one kills it. At most $`\min(q,j/2)`$ factors remain, giving absolute value at most $`M^{\min(q,j/2)}p'`$. Since $`(M)_q\ge(M/2)^q`$ and $`M\ge a`$, this contributes at most $`2^q a^{j/2}p'`$ per partition and inclusion-exclusion term. There are at most $`6^6`$ partitions and $`2^{15}`$ terms per partition. Finally $`p'\le2p`$ and the mean $`(a-u)p'`$ differs from $`ap`$ by at most $`8p`$. Using $`|x+y|^j\le 2^{j-1}(|x|^j+|y|^j)`$ gives the stated constant $`2^{52}`$ for both orders, with $`a^{j/2}`$.

For $`u\le4`$ the conditional mean of $`X/a`$ is at least $`3p/4`$. The fourth moment just proved bounds the probability of $`X\gt3a/8`$ by $`2^{64}p/a^2`$ since $`ap\le a/4`$. This proves (1). The factor $p$ in both estimates matters even when $v$ is arbitrarily large compared with $a$.

## Bias after the uniform choice

For $`e\in\binom C2`$, let

```math
 A_{Te}=\mathbf1_{e\subseteq T}\frac{(l)_2}{(d)_2},\qquad
 b_e=\mathbb E A_{Te}-\frac{(l)_2}{(m)_2}.
```

These errors sum to zero. To bound each, put

```math
 \rho(d)=(d-\mu)^6\left(\mu^{-6}+d\big((\mu-1)^{-6}-\mu^{-6}\big)\right),
 \qquad P(d)=\frac{1-\rho(d)}{d(d-1)} .
```

Since $`\rho(0)=\rho(1)=1`$, $P$ is a polynomial of degree at most five. On our interval $`0\le\rho(d)\le 2^{11}|d-\mu|^6/a^6`$ by the mean value bound and $`\mu-1\ge a/2`$. Therefore $`\mathbb E[\mathbf1_{e\subseteq T}(l)_2 P(d)]`$ is the same for all $e$, by strength seven and symmetry of the uniform list. The remaining contribution is nonnegative, at most

```math
 \frac{(a)_2}{(v)_2}\,\mathbb E[\rho(d)\mid e\subseteq T]\le
 \frac{2^{63}p}{a v^2}.
```

Here $`(l)_2/(d)_2\le1`$. Subtract the average over all edges. In particular $`|b_e|\le 2^{66}p/(a v^2)`$, with room in the constant.

## Correct one pair at a time

Call a pool good when $`X\le3a/8`$. Let $`\nu_T`$ be the uniform law on $l$-sets of $`T\setminus H`$. In a good pool, $`d\ge5a/8`$. For two edges $`e,f`$ of $`T\setminus H`$, there is a signed change of total mass zero to $`\nu_T`$ whose effect on the unordered pair readings is exactly the unit vector of $e$ minus that of $f$. Its absolute density relative to $`\nu_T`$ is at most $`2^{15}`$.

For $`e=ij,f=ik`$ let $`D_1`$ be the uniform law conditional on including $j$, omitting $k$ and including $i$, minus its image under the interchange of $`j,k`$. Let $`D_0`$ be the same difference conditional on omitting $i$. Use

```math
 D_1-\frac{l-2}{l-1}D_0 .
```

Indeed the change at $`ij,ik`$ is $`1,-1`$ respectively. Each other common label has probability $`(l-2)/(d-3)`$ or $`(l-1)/(d-3)`$ of selection in the two cases, so its two incident changes cancel. All other pairs are unchanged. Each conditioning has probability at least $`16^{-3}`$ by exposing the three bits, since $`l=a/2`$ and $`d-l\ge a/8`$. For disjoint edges use a connecting edge and add two such changes. For equal edges use zero.

Write $`J=\binom m2`$ and let $`D_{Tef}`$ denote these signed changes. Use zero when $T$ is bad or misses an endpoint. For distinct $`e,f`$ put

```math
 W_{Tef}=(X/a)\mathbf1_{\text{good }T}\mathbf1_{e\cup f\subseteq T},\qquad
 Z_{ef}=\mathbb E W_{Tef},\qquad
 Z_{ef}\ge \frac p{32}\left(\frac a v\right)^4 .
```

This follows from (1) and $`(a)_u/(v)_u\ge(a/(2v))^4`$ for $`u\le4`$. Change each conditional law to

```math
 \nu'_T=\nu_T-\sum_{e\ne f}\frac{b_e W_{Tef}}{J Z_{ef}}D_{Tef}, \qquad (2)
```

summing over ordered pairs of edges in $C$. The expected change at $e$ is $`-\sum_{f\ne e}(b_e-b_f)/J=-b_e`$. Thus all pair probabilities are exact, and so are the singleton probabilities by the fixed set size $`l\ge2`$.

At most $`a^4`$ ordered pairs contribute in a given pool. Using $`J\ge v^2/8`$, the total absolute density of the changes is at most

```math
 a^4\frac{2^{66}p}{a v^2}\frac{8}{v^2}\frac{32}{p}
 \left(\frac v a\right)^4 2^{15}\frac Xa
 = \frac{2^{89}}a\frac Xa\le\frac Xa.
```

Consequently (2) remains a probability law. Each available label has probability at least $`(1-X/a)l/d=1/2`$. This proves the claim with the same pool weights for every $H$. No compatibility with a specified allocation of the original completions is imposed.

## Producing the list

Use lexicographic choices in [the earlier compression](../cc-rational/counts.md#price-and-explicit-separate-certificates) at `e164d7cda9791564bddd32837af59085c47966dd`, retaining all containment coordinates through size eight, including the constant. At layer size $j$ adjoin a uniform unused label to each mask on the current list. If $`p_B`$ denotes the inclusion probability of $B$, the new value is

```math
 p'_B=p_B+\frac{\sum_{i\in B}(p_{B\setminus\{i\}}-p_B)}{v-j}.
```

Thus compression after each step keeps the uniform moments exactly. Whenever the number of columns exceeds the number $`M_8`$ of coordinates, use a nonzero integral dependence of at most $`M_8+1`$ columns obtained from minors. The constant coordinate forces both signs. Subtract the largest multiple that preserves nonnegativity, using the minimum of weight divided by positive dependence entry, then drop zeros. The positions of the retained masks can depend on the order of labels.

This takes polynomial time and bits. Before compression there are at most $`vM_8`$ columns. The common denominator grows by a factor at most $v$ at expansion, and at most the absolute departing dependence entry per deletion. Each such entry has $`O(M_8\log M_8)`$ bits by determinant expansion. Exact elimination with reduced fractions uses polynomial-bit minors. The polynomial number of steps gives a deterministic Boolean generator of polynomial size. In the finite fallback use the full list generated in lexical order. This argument charges every output. The conditional laws in (2) are used only to prove existence of components. The lift never enumerates $H$ or its completions.

For comparison, [Bayer and Teichmann, Theorem 2](https://arxiv.org/pdf/math/0502473#page=5) gives the positive cubature principle. [Kuperberg, Lovett and Peled, Theorem 1.3](https://arxiv.org/pdf/1302.4295#page=5) concerns existence of small unweighted designs. We use the elementary weighted construction above. The additional claim is the simultaneous conditional completion for every hidden set with a uniform lower frequency in each fixed pool.

## Coverage

Run `python3 -B pools.py`. The [script](pools.py) checks exact swap readings, 20,241 inverse-polynomial readings and 459 conditional count estimates. A signed trade across nine binary choices changes the full uniform design while preserving strength eight because every eight-label inclusion misses some choice. On 28 and 32 labels the uncorrected maximum biases are $`1/17210021400`$ and $`7/7735904619300`$, respectively. The script checks a conservative bound on the fraction of the reserve used in both instances. These test the correction on small examples directly.

[Trade.lean](Trade.lean) verifies the swap cancellation algebra, the exact correction of each coordinate from symmetric normalized routes, and the singleton guarantee from the density bound. For `correct` use $`W_{Tef}/(JZ_{ef})`$ off the diagonal and $`1/J`$ on it. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` on all three declarations. The design, moment bounds, conditional construction and cost are hand proofs. This is an author result with priority and independent review open.
