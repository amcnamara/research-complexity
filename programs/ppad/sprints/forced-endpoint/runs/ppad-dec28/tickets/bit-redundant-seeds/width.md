# Moving a union of short tests between two fillings

[Earlier printing](../bit-three-to-one/bits.md) · [Lean estimates](Width.lean) · [Lean cancellation](Cancellation.lean) · [Checks](check_width.py)

A test for one specified name can be replayed across a change to a row. Choosing the name after seeing the row raises a different problem, since the acceptable name sets on the two sides can have very different sizes. We compare the **existence** of an accepting transcript. This gives the following sufficient independence bound, with no term count in the hypothesis.

## Estimate

Let $`\mu,\nu`$ be probability laws on $`\{-1,1\}^m`$ whose marginals on each set of at most $2d$ sites are uniform. Let $F$ be a disjunction of conjunctions fixing at most $s$ bits each, with $`1\le s\lt d`$. Set

```math
H_s=\sum_{j=1}^s\frac1j,\qquad
\rho=\frac{2H_s\sqrt{sd}}{d-s}.
```

For $`\rho\lt1`$,

```math
|\mu(F)-\nu(F)|\le 2\sum_{j=1}^s \rho^j\le\frac{2\rho}{1-\rho}.\qquad (1)
```

In particular $`O(s\log^2(2s))`$-wise uniformity suffices for any fixed positive error, with a constant depending on that error. As usual, one can always take the full uniform distribution when the required independence exceeds the number of sites.

## A cutoff with bounded differences

Let $`L_i=\lceil(d-s)/(iH_s)\rceil`$ for $`1\le i\le s`$. Let $Z$ sum independent variables uniform on the integer intervals $`[0,L_i-1]`$. Define $`p(r)=\Pr[Z\ge r]`$ on **all integers**. Thus $p(0)=1$, $`0\le p\le1`$, and $p(r)=0$ for $r\gt d-s$ because $`\sum_i (L_i-1)\le d-s`$.

Write $`\nabla p(r)=p(r)-p(r-1)`$. The cutoff is the convolution of $`[r\le0]`$ with $s$ probability boxes. A single difference of the box of length $L_i$ is a pair of opposite atoms of magnitude $1/L_i$. Applying one difference to each of the first $j$ boxes and taking the supremum norm gives

```math
\|\nabla^j p\|_\infty
\le \frac{2^j}{L_1\cdots L_j}
\le j!\left(\frac{2H_s}{d-s}\right)^j
\quad(1\le j\le s).\qquad (2)
```

The support at nonnegative arguments of this difference ends by $d-s+j$, even if some boxes have length one. The harmonic sum in (2) will cost two logarithms in the required independence.

## Cancellation at a covered word

Let $A$ be the words satisfying $F$ and $B$ the other words. Use Walsh characters $`\chi_R(x)=\prod_{i\in R} x_i`$. Define

```math
b=\nu(B),\qquad
h_R=\mathbb E_\nu[1_B\chi_R],\qquad
P(x)=\sum_R p(|R|)h_R\chi_R(x).
```

The coefficients belong to the negative part of **the second law**. For either law the characters through degree $d$ form an orthonormal family, since two distinct ones multiply to a nonconstant character of degree at most $2d$. Applying Bessel under $`\nu`$, then orthogonality under $`\mu`$, gives

```math
\sum_{|R|\le d}h_R^2\le b,\qquad
\mathbb E_\mu P=b,\qquad \mathbb E_\mu P^2\le b.\qquad (3)
```

For every $`x\in A`$ take any satisfied conjunction, with set $T=T(x)$ of at most $s$ sites. Every $`y\in B`$ disagrees with $x$ on at least one of those sites. Consequently

```math
\sum_R p(|R\setminus T|)h_R\chi_R(x)=0.\qquad (4)
```

Indeed, substitute the expectation defining $h_R$ and fix the part of $R$ outside $T$. Summing over the part inside $T$ introduces the factor $`\prod_{i\in T}(1+x_i y_i)`$, which vanishes. The choice of $T$ may depend arbitrarily on the entire word. This cancellation needs only separation of the two sets by the chosen conjunctions.

## Bounding the cost of moving the cutoff

At $`x\in A`$, subtract (4) from $P(x)$. For $`r=|R|`$ and $`u=|R\cap T|`$, the shift operator $`1-\nabla`$ gives

```math
p(r)-p(r-u)=\sum_{j=1}^u(-1)^{j+1}\binom uj\nabla^j p(r).
```

Expand the binomial coefficient by choosing $`J\subseteq R\cap T`$ of size $j$. Writing

```math
W_J(x)=\sum_{R\supseteq J}(\nabla^{|J|}p)(|R|)h_R\chi_R(x),
```

we obtain

```math
P(x)=\sum_{j=1}^s(-1)^{j+1}
\sum_{\substack{J\subseteq T(x)\\ |J|=j}}W_J(x).\qquad (5)
```

Every $W_J$ used here has degree at most $d$ by (2) and its support bound. The functions $W_J$ do **not** depend on the selected conjunction. For a fixed order $j$, Cauchy–Schwarz first over the chosen sets and then over the input, enlarging a sum of squares to all sets, gives

```math
\mathbb E_\mu\!\left[1_A
  \left|\sum_{\substack{J\subseteq T(x)\\ |J|=j}}W_J(x)\right|\right]
\le \left(\binom sj \sum_{|J|=j}\mathbb E_\mu W_J^2\right)^{1/2}.
```

We can set $T$ empty off $A$. Orthogonality yields

```math
\sum_{|J|=j}\mathbb E_\mu W_J^2
=\sum_{|R|\le d}\binom{|R|}j(\nabla^j p)(|R|)^2h_R^2
\le b\binom dj\|\nabla^j p\|_\infty^2 .
```

Since $`\sqrt{\binom sj\binom dj}\le (sd)^{j/2}/j!`$, (2) cancels the factorial. Thus $`\mathbb E_\mu[1_A |P|]\le \sqrt b\sum_{j=1}^s\rho^j`$. By (3) and Cauchy–Schwarz on $B$,

```math
b\le\sqrt b\left(\sum_{j=1}^s\rho^j+\sqrt{\mu(B)}\right).
```

For $b\gt0$ divide by $`\sqrt b`$. Multiplying the resulting bound on the difference of square roots by their sum, which is at most two, gives $`\mu(A)-\nu(A)\le2\sum_{j=1}^s\rho^j`$. This direction is immediate for $b=0$. Interchanging the laws proves (1).

## Consequence for size and limits

For a DNF with $M$ terms and desired error $`0\lt\eta\lt1`$, delete terms of width greater than $`s=\lceil\log_2(4M/\eta)\rceil`$ after simplifying duplicates and contradictions within a term. Each discarded term has probability at most $`2^{-s}`$ under either law when $2d\ge s$. The loss on the difference is at most $`2M2^{-s}\le\eta/2`$. Taking $`d\ge C\eta^{-2}s H_s^2`$ for a large absolute $C$ gives error at most $`\eta/2`$ in (1). At fixed error the resulting degree of independence is $`O(\log(2M)\log^2(2+\log(2M)))`$.

Compare [Bazzi, SIAM J. Comput.](https://doi.org/10.1137/070691954) and [Razborov, Theorem 1, Lemma 6 and Theorem 7](https://people.cs.uchicago.edu/~razborov/files/bazzi.pdf#page=2). Their size-based bound gives a sufficient order of $`\log^2(2M)`$ at fixed error and much better error dependence at small error. The calculation here uses orthogonality under both laws and cancellation at one selected conjunction. No external approximation estimate enters (1). This is an author derivation with priority and independent verification open.

In particular, (1) does not supply a constant discrepancy bound for $s$ a small fixed fraction of $d$. A proof at that scale by this method would need more than replacing the harmonic box lengths by a better absolute constant.

## Checks and proof boundary

[Width.lean](Width.lean) checks the orthogonal expansion, energy, Bessel inequality, selected-set estimate and final probability comparison. Its last step uses $`2P-P^2\le1`$ on $B$ and $`2P-P^2\le2|P|`$ on $A$. [Cancellation.lean](Cancellation.lean) pairs subsets on a disagreeing site for (4), expands the shift, and reorders the sum in (5). [Boxes.lean](Boxes.lean) proves the cutoff support and difference bounds by telescoping. The signed difference in the code equals $`(-1)^j\nabla^j`$.

[Assembly.lean](Assembly.lean) connects these lemmas. In `Assembly.discrepancy` the inputs are two probability laws on a finite space of sign words. It assumes vanishing nonempty Walsh moments through order $2d$ in each law and, at each covered word, a set of at most $s$ sites distinguishing it from every uncovered word. The conclusion is the first inequality in (1), including the rounded box lengths and the grouping by order in the proof. The lemma `Assembly.small_error` gives the numerical error $`1/48`$ for $`0\le\rho\le1/100`$. All 27 printed axiom reports use only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 at trust zero. [The replay script](check_assembly.py) builds the imports in a new temporary directory.

Uniform marginals give the stated vanishing moments by pairing opposite signs, and a satisfied term supplies the separating set. These interpretations, the general geometric series estimate, the asymptotic and size consequences and the application to [printed fibres](exchange.md) are hand deductions.

[check_width.py](check_width.py) checks the exact rescaled sums on 340 ordered examples with 89,216 words, of which 44 examples have unequal coverage. It checks 88 cutoffs including the shift identity and support at the two ends. Small dimensions test the proof identities, even where the numerical bound itself is vacuous.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds
python3 -B "$d/check_width.py"
python3 -B "$d/check_assembly.py"
```
