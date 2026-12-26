# Reusing parity inputs and preserving the exceptional field

Use the $N$ logical bits of [the subcubic prefix graph](selectors.md) with label set $`\mathcal C`$ and odd prime $`p\ge17`$. We reduce the number of independent bits and amplify the degree at the same time. This is an XOR substitution with recycling in the sense of [Berkholz and Nordström, Definition 2.2](https://arxiv.org/pdf/1612.07162v1#page=6), following [Razborov](https://doi.org/10.1145/2858790). We keep the original clause as the output of the search problem, without requiring the values in the XORs.

## The base map

Set
```math
r=16\lceil\log_2 p\rceil,\qquad n=64rp,\qquad D=rp/8=n/512 .
\qquad (2)
```

The independent input here is $`z\in\{0,1\}^n`$. Fix $N$ public subsets $`A_i\subseteq[n]`$, each of size $r$. Logical bit $i$ is the parity of the bits in $`A_i`$. Write $`x=A^\top z`$ for this Boolean word, and for a set of logical indices $B$ let $AB$ denote the symmetric difference of their subsets. The linear map on masks is binary even though all design values below are in $`\mathbb F_p`$.

There are choices satisfying
```math
|AB|\ge r|B|/2\qquad(1\le |B|\le p).
\qquad (3)
```

Indeed, take independent uniform subsets of size $r$. For a fixed $B$ of size $b$ with at least $3rb/4$ distinct neighbors, at least $rb/2$ neighbors occur exactly once, by counting incidences. Otherwise all sets land in a common set of size $s=3rb/4$. The failure probability for this $B$ is at most

```math
\binom ns(s/n)^{rb}
\le (e^3s/n)^{rb/4}
\le (3e^3/256)^{rb/4}
\lt 2^{-rb/2}.
```

The sum over $`1\le b\le p`$ is at most $`\sum_b(30p^{-6})^b=o(1)`$ by (1) and (2). We can also require every seed coordinate to occur for large $p$, since the chance of any unused coordinate is at most $`n\exp(-Nr/n)=o(1)`$. Count all $n$ coordinates in either case. This is nonuniform existence. The list of subsets takes $`O(Nr\log n)`$ bits of public description and can be selected by finite enumeration. It is fixed before the two parties receive their inputs.

**What survives.** Any at most $p$ logical coordinates are jointly surjective, and jointly uniform for uniform $z$, by binary linear independence. Every single label is attainable, including every prefix inconsistency. Even any pattern of failures and successes of up to $`\lfloor p/3\rfloor`$ clauses attainable before substitution is still attainable, since their union uses at most $p$ bits. For **every** $z$ the actual answers are all and only the failed original clauses of its one decoded word. The logical words are globally restricted since $`n\lt N`$ eventually. The physical domain has no promise. Sparsity refers to the logical graph and prefix list. A physical bit can occur in many parities. Expanding the failures into ordinary CNF patterns on the seed would cost at most $`|\mathcal C|2^{3r}`$ labels and change the output convention.

Within binary linear encodings preserving surjectivity on every $p$ coordinates this input scale is optimal up to constants. The masks $AB$ must be distinct for all $B$ of size $`\lfloor p/2\rfloor`$, since a collision would give a nonempty kernel vector of weight at most $p$. Thus
```math
n\ge\log_2\binom{N}{\lfloor p/2\rfloor}=\Omega(p\log p).
```

## The Fourier calculation

Write $`a_C(x)`$ for the indicator that original clause $C$ fails. For either cube write $`\chi_B(x)=(-1)^{\sum_{i\in B}x_i}`$ for a Walsh character, and $`\triangle`$ for symmetric difference. The characters form a basis over $`\mathbb F_p`$ because two is invertible. If $P$ is the [logical functional](selectors.md), then

```math
P\!\left(a_C\chi_B\right)=0 \qquad (|B|+3\lt p).
```

Expand by patterns on the union of the clause and $B$. Each retained pattern is a literal refinement within the degree budget.

Define a functional $Y$ on seed characters by

```math
Y(\chi_T)=
\begin{cases}
P(\chi_B) & AB=T,\quad 2|B|\le p,\\[0pt]
0 & \text{if there is no such }B .
\end{cases}
\qquad (4)
```

There is at most one such $B$ by (3) on the difference of two candidates. In particular $Y(1)=1$. We claim
```math
Y\!\left(\chi_T(z)\,a_C(A^\top z)\right)=0\qquad(|T|\lt D).
\qquad (5)
```

Write $`a_C=\sum_S c_S\chi_S`$ using masks inside the clause, of size at most three. The left side of (5) equals $`\sum_S c_S Y(\chi_{T\triangle AS})`$. Any preimage $B$ of $T$ of size at most $p$ satisfies $`|B|\le2|T|/r\lt p/4`$ by (3).

* If $T$ has a preimage in (4), each $`B\triangle S`$ still has size at most $p/2$. All summands therefore use the same original $B$, translated by $S$. Their sum is $`P(a_C\chi_B)=0`$.
* If $T$ has no such preimage, none of the summands can use one either. A preimage $F$ of $`T\triangle AS`$ of size at most $p/2$ would give $`F\triangle S`$ of size at most $`p/2+3\le p`$ mapping to $T$. Its size would then be below $p/4$, a contradiction.

This proves (5). The gap between the two cutoffs prevents a large logical mask from contributing at a single translated frequency. [FieldDesign.lean](FieldDesign.lean) checks agreement, normalization and this two-case cancellation given linearity, the absence of short kernel vectors, the small-preimage bound and the logical cancellation.

**Consequence for rank.** Any sum equal to one of $`a_C(A^\top z)`$ multiplied by polynomials of degree below $D$ is impossible by (5), since low-degree monomials expand in low-weight characters. We also need a version for rectangles that certify a label without fixing any particular seed pattern. Let $`y_z=Y(1_{\{z\}})`$ and define
```math
h(z)=(-1)^{n-|z|}y_z .
```

Its multilinear full coefficient is $`\sum_z y_z=1`$. The polynomial representing $`h(z)a_C(A^\top z)`$ has degree at most $n-D$. Indeed the coefficient on a set $J$ of size greater than $n-D$ is, up to a constant sign, $Y$ of the failure indicator times the indicator fixing the coordinates outside $J$ to zero. Fewer than $D$ bits were fixed, so (5) makes this zero. This argument holds for the **entire** failure set of each label. It charges no conversion to an output specifying the parity inputs.

## Finite tests and the role of the margin

[The exact check](recycle.py) uses a smaller instance with its own parameters. At $p=11$ it substitutes 2,964 variables by distinct affine lines evaluated on twelve rows of 59 points. Two lines intersect at most once. The XOR of $b$ lines has weight at least $`b(13-b)`$, since each line retains at least $13-b$ private points. This gives weight at least 22 for $`2\le b\le11`$. A preimage of size at most eleven for a mask of weight below 22 thus has size at most one, so adding three leaves it inside the truncation at five. Each line inside a set of at most five still meets its XOR in at least eight points, while an outside line meets it in at most five. The test recovers the short preimage from these counts and checks by re-encoding. It tests (5) on each of the 7,095 clauses with four shifts, including a mask with no preimage. These are selected shifts and can coincide. The count of evaluations is 28,380.

Injectivity by itself would not justify (5) up to an arbitrary seed threshold. Take $p=17$, the identity on 17 bits and $P$ equal to evaluation at the all-ones word. It kills the indicator $`[x_1=0]`$ times every character. In (4) keep masks through eight. At $`T=\{1,\ldots,9\}`$, one of the two translated coefficients is dropped while the other is one. The resulting test has value $`1/2=9`$ in the field. This diagnoses the failed extension out to weight nine. The example only tests the functional construction.
