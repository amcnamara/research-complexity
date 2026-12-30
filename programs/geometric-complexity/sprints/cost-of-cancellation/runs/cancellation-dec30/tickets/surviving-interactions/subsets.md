# Surviving rank on every large part

Take $`t,p,q`$ proportional to $`n`$, $`a=tp`$, $`d=t(q-1)`$ and $`L=\lceil\log_2 n\rceil`$. Suppose $`G=O(D\log D)`$ and fix **any** set $`F`$ of at least $`(q+1)^{\epsilon a}`$ orders, $`0\lt\epsilon\lt1`$ fixed. Allow the choice of topological order, eliminations of signs constant on $`F`$, local partition and triangular subtractions in [equations (3)–(6)](transfer.md) to depend on $`F`$. Fix these throughout $`F`$. The signed graph itself still satisfies the original all-order test (2), including pairs outside $`F`$.

Put $`R_F=\mathbb E_{u\in F}\rho_u`$ under the uniform law on $`F`$ for the [tied interaction rank (16)](balance.md). This is rank on **any** choice of $`d`$ independent projected tie equations at each order. In particular it lower-bounds the joint coefficient rank required in (5). It is a different statistic from the affine dimension of incoming center values in the interval test.

**Theorem.** For $`0\lt\eta\lt\epsilon`$ fixed and maximum block size $`k\le n^{\epsilon-\eta}`$,

```math
 \begin{aligned}
 R_F & = \Omega_{\epsilon,\eta}(n^{1+\epsilon}/L),\\[0pt]
 R_F & = \Omega_{\epsilon,\eta}(n^{1+\epsilon})
                       &&\text{if also } k=O(n^{1-\epsilon}),\\[0pt]
 R_F & = \Omega_{\epsilon,\eta}(D)
                       &&\text{if every position has bounded multiplicity}.
 \end{aligned}                                                          \qquad (26)
```

In the last line each position occurs at most a fixed number of times **at each selector separately** in every order in $`F`$. Constants may also depend on the fixed bounds and the balance ratios. This includes arbitrary such large subsets of the independent selector permutations when $`p=q`$. That grid alone has $`(p!)^t=(q+1)^{(1-o(1))a}`$ members.

## Arbitrary concentration

Repeat the [sampling proof (9)–(14)](sampling.md) on $`F`$. Its only distribution-specific step was the sparse repair of the coordinates common to a batch in (14). Send each of those rows literally, one bit per left label of the batch. Still choose an independent random residue modulo $`b_*`$. Conditional on the point and permutation, each deficit appears at most twice if retained, with retention probability $`1/b_*`$. Thus the mean common repair cost is at most $`2p\,\mathbb E e_u/b_*`$. The batch sizes, rank-drop charges and all other coding steps are unchanged. In particular the initial prefix still costs $`O(a)`$ bits. For any $`1\le b_*\le q`$,

```math
 \log_2 |F|\le H_F(\mathcal H)+a\log_2(b_*+1)
       +O\left(a+\frac{p\,\mathbb E_F e_u}{b_*}
                   +\frac{(a+kG)L}{b_*}\right).                          \qquad (27)
```

Here the expectation and the information entropy refer to the uniform law on $`F`$. There is no charge for describing $`F`$ or any choices fixed across it.

Supply only the [selected pivots (18)](balance.md), at a cost of $`O((1+R_F)L+R_F/\tau)`$ bits, with mean missing rank at most $`R_F+\tau G`$. Optimizing $`\tau`$ now gives

```math
 \log_2 |F|-a\log_2(b_*+1)
 \le O\left(a+R_F L+\frac{p R_F}{b_*}
       +\sqrt{\frac{p G R_F}{b_*}}+\frac{(a+kG)L}{b_*}\right).             \qquad (28)
```

At zero rank (28) follows directly. Alternatively, using all the pivots of the chosen $`d`$ rows as in (7), the entire square-root term can be replaced by $`k R_F`$ on the right. For this alternative only the chosen rows are used in the last span argument of (8). They already have full projected rank.

Take $`b_*=\lfloor c(q+1)^\epsilon\rfloor`$ for a sufficiently small **constant** $`c\gt0`$. The left side of (28) is at least $`(\log_2(1/c)-o(1))a`$. The constants in (27)–(28) are independent of $`c`$, and $`(a+kG)L/b_*=o(a)`$. Thus after absorbing the $`O(a)`$ term, either

* $`R_F L+pR_F/b_*=\Omega(a)`$, hence $`R_F=\Omega(a b_*/p)`$ because $`p/b_*\gg L`$, or
* $`p G R_F/b_*=\Omega(a^2)`$, hence $`R_F=\Omega(a b_*/(pL))`$.

This proves the first line. In the alternative bound, $`k=O(n^{1-\epsilon})=O(p/b_*)`$ gives $`R_F=\Omega(a b_*/p)`$ directly. This includes every fixed polylogarithmic block bound.

## Bounded multiplicity

Now take $`b_*=\lceil n^{\epsilon-\eta/2}\rceil`$. Use (14) again. For any fixed order in $`F`$, a fixed selector has at most $`C(b_*+1)`$ labels in any such bin by hypothesis. A uniform batch of size $`m`$ contains at least $`z`$ of these with probability at most

```math
 \binom mz\left(\frac{C(b_*+1)}p\right)^z .
```

Indeed take a union bound over $`z`$ locations in the batch and expose those indices without replacement. Since $`m b_*/p=\Omega(b_*/L)`$, the same tail and union bound as in the sampling proof work uniformly, even for a single prescribed order. Hence (17) holds with left side $`\log_2|F|-a\log_2(b_*+1)`$ and no cost for the fixed description. That side is at least $`(\eta/2-o(1))a\log_2 n`$, whereas $`kGL/b_*=o(a)`$. Since $`G=O(aL)`$, the remaining rank terms force $`R_F=\Omega(a)`$. This proves (26).

## What the missing dimensions can hide

The second line is sharp **for the local equations (9) with missing dimensions**, even for singleton spaces. Let $`m=\lceil(q+1)^\epsilon\rceil`$ and take all $`m^a`$ orders with every position in $`\{0,\ldots,m-1\}`$. For every $`j\ge m`$ and selector $`i`$ use the single raw equation $`C_{ij}-\sum_l X_{lj}=0`$. This is true on all these orders. Its $`c`$ row is a standard unit. The adjacent-difference map $`J`$ is injective on the span of these units since a constant sequence supported only on that suffix is zero when $`m\ge2`$. Thus (9) holds with

```math
 G=t(q-m+1),\qquad k=1,\qquad e_u=d-t(q-m+1)=t(m-2).
```

The spaces use no record. All the remaining variation lies in the first $`m-1`$ columns. The example shows why one cannot uniformly price the missing coordinates at just $`O(e_u\log n)`$ bits over arbitrary large parts. It supplies no graph realizing the missing equations, no assertion of attainability in (16) and no counterexample for the full correlation target.

## Relation to the original question

With the same sign elimination on any $`F`$, the [earlier interval inequality (26)](../interval-entropy/condition.md#a-bound-on-every-subset) still forces observed rank $`\Omega_\epsilon(D\log n/\ell)`$ on every spanning family with selected local lengths $`\ell`$ and polylogarithmic omitted lengths. Thus for $`\ell=o(\log n)`$ the requested low rank would already contradict the counting budget. The new conclusions constrain **which interactions must also occur at the tied equations**, even though their values on the patch are identically zero. On the full grid one may charge the initial record as in (17). On one large part the quantitative guarantees are (26) above. No inference here forces the existence of a part with low observed rank.
