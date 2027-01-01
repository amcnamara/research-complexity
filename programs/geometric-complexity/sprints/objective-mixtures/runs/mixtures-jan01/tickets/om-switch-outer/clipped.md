# A clipped disjoint-layer bound and the cost of affine margins

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author obstruction on [the direct table with fixed zero winner](menu.md#model-and-first-adverse-tests). No limitation on precision. Under the same comparison premise, the [signed test](signed.md#1-an-equivalent-test) cannot use margins close on average to arbitrary affine functions of **all** the pair readings that vanish at the marked normal. The allowed error is independent of the smallest positive margin. The unrestricted test allows other functions.

## 1. A bound for the direct layers

Let $A,V$ be $r$-sets of $[3r]$, and write $`\mathbb E_j`$ for uniform averages at $`|A\cap V|=j`$. For any nonnegative matrix $N$ on these rows and columns, with nonnegative rank $b$, we have

```math
        \tfrac12\mathbb E_0\min(N,1)-\mathbb E_1 N
                            \ \le\ b\exp(-\Omega(r)).                 \qquad (1)
```

There is no pointwise condition on misses or single hits. Larger intersections do not enter the estimate. The left expectation clips the **sum** at one. The right expectation uses the actual entries.

### Small rectangles under the disjoint law

Write $p$ and $q$ for the row and column fractions of a rectangle. Its disjoint-layer probability is at most

```math
                         (3r+1)^2(pq)^{2/3}.                          \qquad (2)
```

On one coordinate take $(X,Y)$ uniform on $00,01,10$. For nonnegative functions $f,g$,

```math
    \mathbb E f(X)g(Y)\le
              (\mathbb E f(X)^{3/2})^{2/3}(\mathbb E g(Y)^{3/2})^{2/3}.
```

Indeed, for $`g(0)=a^2,g(1)=b^2`$ with $`a,b\ge0`$, the conditional mean given $X$ has values $`(a^2+b^2)/2,a^2`$. The difference between $`(\mathbb E g^{3/2})^2`$ and the third moment of the conditional mean, multiplied by 36, is

```math
                        (a-b)^4(a^2+4ab+b^2)\ge0 .
```

Apply Hölder. The inequality extends to independent copies by conditioning on the first coordinates, applying induction on the remaining coordinates, then the one-coordinate bound to the two conditional norms. Take indicators of the two families, both supported on $r$-sets. Their probabilities are at most $p,q$. Conditioning on exactly $r$ occurrences of each outcome gives the uniform disjoint layer. This event has probability at least $`1/(3r+1)^2`$ since equal counts maximize the multinomial coefficient and there are at most $`(3r+1)^2`$ count triples. This proves (2).

### Bounded pieces of one arbitrary product

Use [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10) with parameter $1/2$. As in [the padded layer calculation](menu.md#charging-the-common-lift), each nonnegative product $Z$ bounded by one satisfies

```math
                  \tfrac12\mathbb E_0 Z-\mathbb E_1 Z
                   \le e^{-cr}
```

for an absolute $c\gt0$ and all sufficiently large $r$. Indeed use $`\ell=\lfloor r/2\rfloor`$, $`4\ell-1`$ common positions and two disjoint private pads of size $`r-\ell`$, and average over injections. Reduce $c$ if necessary so $`0\lt c\lt1`$.

For one product $`P(A,V)=x_A y_V`$ with arbitrary nonnegative factors, sort the rows by $`x_A`$. Make $`m=\lceil e^{cr/2}\rceil`$ consecutive buckets differing in size by at most one. There are enough rows since $`\binom{3r}r\ge3^r`$. Each bucket has row fraction at most $2/m$.

In bucket $I$ retain $P$ on columns with $`y_V\max_{A\in I}x_A\le1`$. Of the remaining columns retain the constant one wherever $`y_V\min_{A\in I}x_A\ge1`$. Set the rest to zero. This makes a matrix $Z$ using at most $2m$ products bounded by one, with $`0\le Z\le\min(P,1)`$. The retained values are exactly the clipped values. For each column, at most one bucket was missed, since a missed bucket has values strictly on both sides of one. Ties and zero factors cause no problem.

Write $`q_I`$ for the fraction of columns missed in bucket $I$. Since $`\sum_I q_I\le1`$, (2) bounds the disjoint mass missed by

```math
             (3r+1)^2(2/m)^{2/3}\sum_I q_I^{2/3}
                           \le (3r+1)^2\,2^{2/3}m^{-1/3}.
```

Every clipped value is at most one. Apply the bounded-product inequality to the retained pieces and add half this error. This proves (1) for one product, since $`2m e^{-cr}`$ is also exponentially small. Finally $`\min(\sum_i P_i,1)\le\sum_i\min(P_i,1)`$ and the single-hit term is additive.

[GROUP's sparse cap estimate](../om-group/cap.md) treats an asymmetric law, with a pointwise floor on misses. Here even that floor is replaced by a clipped mean on the two equal layers. The external bounded-product inequality alone uses a maximum over misses and single hits. No comparison of the two estimates on the same distribution or priority claim is intended.

## 2. A three-layer test for the signed sum

Let $`d=\binom{3r}2`$ and $`C=32dU+2`$ with $`U\ge(12r+2)^2`$. For each $V$ take [the tight average and its marked facet ray](menu.md#a-marked-ray-close-to-each-tight-average), writing $`y_V`$ for the ray and $`w_V^*`$ for the equal mixture of the one- and two-hit laws. The normal-cone diameter bound $2/C$ in that argument is the V4 use here. For each $A$ choose a required vertex $`z_A`$ incident at its pure price $`w_A`$ by closure. In the signed criterion put

```math
               B_{AV}=\delta_{y_V}+R(y_V,z_A).
```

This is the transpose of the signed sum on the selected entries. It is nonnegative of width at most $b+1$ with $b$ the remainder width. Repeated rows or columns are harmless.

Take any nonempty family of tested $V$ of fraction $`\theta`$. For each tested $V$ allow an arbitrary pair vector $`u_V`$ with $`\|u_V\|_1=1`$, $`y_V^\top u_V\le0`$, and an arbitrary positive column scale $`\lambda_V`$. Define $`f_V(A)=w_A^\top u_V`$. Suppose on each of the three layers, averaging **both** $V$ over the tested family and $A$ conditional on $V$,

```math
         \mathbb E_j^{\rm test}|\lambda_V B_{AV}-f_V(A)|
                    \le \eta=\frac1{2000d},\qquad j=0,1,2 .           \qquad (3)
```

Then

```math
                           b+1\ge \theta\exp(\Omega(r)).              \qquad (4)
```

The entries of $B$ may be unbounded on any exceptional set, subject only to (3). The signs of $f_V$ on masks need not be known.

**Proof.** Let $`N_{AV}=\lambda_V B_{AV}`$ on the tested family and zero elsewhere. Write $`m_j=\mathbb E_j^{\rm test}|f_V(A)|`$ and $`n_j=\mathbb E_j^{\rm test}N`$. We have

```math
 \begin{aligned}
    m_0+m_1+m_2&\ge 1/(43d),\\[0pt]
    n_1+n_2&\le 4/C+2\eta,\\[0pt]
    m_1+m_2&\le 4/C+4\eta .
 \end{aligned}                                                       \qquad (5)
```

For the first line apply [the exchange calculation](menu.md#controlling-all-coefficients-by-three-layers) before averaging in $V$, using layer means of **absolute** evaluations. The calculation still works for signed evaluations. The two differences are bounded by the sums of the absolute terms, and the outside mean coefficient in absolute value is at most its absolute evaluation mean divided by $`\binom r2`$. Thus the bounds $11,14,43$ there still hold. For the second line, $`(w_V^*)^\top u_V\le2/C`$ by the normalized diameter and the nonpositive pairing at $`y_V`$. This bounds the signed average of layers one and two from above. Then use (3). The third line uses (3) again and $`N\ge0`$.

Since $`|f_V(A)|\le1`$, clipping $N$ to one cannot increase the error from $`|f_V(A)|`$. Consequently

```math
 \begin{aligned}
 \tfrac12\mathbb E_0^{\rm test}\min(N,1)-n_1
       &\ge \tfrac12(m_0-\eta)-n_1\\[0pt]
       &\ge 1/(86d)-6/C-\tfrac92\eta\ \ge\ 1/(200d)
 \end{aligned}
```

for sufficiently large $r$. The left side of (1) is $`\theta`$ times this expression because $V$ is uniform on each layer. This gives (4).

## 3. Arbitrary representative prices

In particular, choose **any** one actual exposing price $`w_z`$ for each required vertex. Suppose at the tested facets the signed sum is an affine function of the full array $`w_z`$ which is nonpositive at the marked ray normalized by $M=1$. The normalization is possible since the ray is within $2/C$ of the tight average after both are normalized in maximum norm and the one-norm of $M$ is at most 12. Absorb the affine constant using $M$. The resulting linear form is nonzero by strict positivity of $B$. Divide by its one-norm to get $`u_V`$ and $`\lambda_V`$ in section 2.

To see (3) note that $`w_{z_A}`$ and $`w_A`$ share a vertex normal cone. The former divided by its maximum norm differs from the latter by at most $2/C$ per entry. Its mass is at least one and differs from one by at most $24/C$. Rescaling back to mass one changes each entry by at most $24/C$. Thus the error is at most $`26/C\le1/(2000d)`$ eventually. Polynomial width consequently allows the affine rule on only an exponentially small fraction of the indexed facets. This applies to any new lift inducing that rule. It requires no common choice of relative interior points.

The [single-reading obstruction](signed.md) used higher degree but specified the exposures and a different normal scale. Here a facet may use all pair readings, a different affine form from every other facet and mean errors. These restrictions still go beyond the exact criterion. In particular the criterion permits a row to use wholly different values at nearby vertices, with no underlying affine form or three-layer error control.

## Checks

[Exact controls](clipped.py) cover 1,024 one-coordinate pairs, all 65,536 rectangle choices on the three-bit product space, 110 bucket controls including ties, zeros and factors with ratios up to $`10^{240}`$, and the numerical estimates on 1,024 sizes. [Clipped.lean](Clipped.lean) checks the one-coordinate contraction polynomial, one crossing and both retained cases, the sum of the two-thirds powers by a cubic inequality, the clipped value bound and the final gap. Six trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound`. Tensorization, conditioning, use of the external rectangle inequality, assembly and comparison geometry remain hand arguments. No independent verdict. The [information-theoretic comparison](https://eccc.weizmann.ac.il/report/2013/158/) and internal rank notes were checked for overlap. The clipped estimate here is a derived tool for the stated layers.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/clipped.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Clipped.lean")
```
