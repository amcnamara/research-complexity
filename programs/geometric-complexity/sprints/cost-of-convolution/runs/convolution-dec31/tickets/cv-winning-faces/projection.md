# Moving every winning translate to one face

**Structural bound for [faces](../../../../../../OBLIGATIONS.md).** For each individual actual facet in the [two-part family](../cv-target-rows/rows.md#a-single-face-with-two-families-of-tests), a fixed visible space of displacements must have dimension $`\Theta(D)`$ to work on all target vertices and all negative winners. The lower bound already grows linearly in $n$ on the displayed list. It allows different moves at different points, with destinations anywhere in the ambient winning face. A charge to physical inequality rows requires a separate argument.

## What the full winning face buys

Let $`R=C+Q`$ be a Minkowski sum of nonempty real polytopes. The same pair works for every signed real price, with all ties. Both lifts count, equations are free and the fibers in either lift can be unbounded. Fix a price $u$ with $`f=C^u`$, write $`B=Q^u`$, and take any fixed linear space $S$ in the visible ambient space. Let $`\pi`$ be the quotient by $S$ and $`A=\mathrm{conv}(X)`$ for a nonempty finite list $`X\subseteq C`$. We will use the following equivalence.

```math
\begin{aligned}
 &\forall x\in X,\ q\in\mathrm{vert}(B),\quad
                      (x+q+S)\cap R^u\ne\varnothing\\[0pt]
 &\quad\iff\ \pi A+\pi B\subseteq \pi f+\pi B\\[0pt]
 &\quad\iff\ h_A(w)\le h_f(w)\quad\text{for all }w\in S^\perp\\[0pt]
 &\quad\iff\ \pi A\subseteq\pi f\\[0pt]
 &\quad\iff\ \forall x\in X,\ \exists y_x\in f,\quad x-y_x\in S .
                                                        \qquad (1)
\end{aligned}
```

Indeed $`R^u=f+B`$ by equality of both summand supports. Taking convex hulls of the tested sums fills $`A+B`$. A price in the quotient is a linear functional vanishing on $S$. Supports add and the identical finite term $`h_B(w)`$ cancels for each such price. Compact convex sets are ordered by all their supports by separation. Finally, membership in a quotient image means exactly membership modulo $S$. With the last condition we may take $`y_x+q`$ as destination for **every** $`q\in B`$ at once.

For the full vertex list we have equality of images and of both supports on the indicated subspace, since $`f\subseteq C`$. For a smaller list the stated inclusion is precise. The space $S$ may depend on the one facet and on the entire pair. Neither its required dimension nor feasibility for a given $S$ depends on $Q$. Every common addition or full redesign satisfies (1) afresh. Selecting a single $q$ would leave $`w(q)`$ on the left in place of $`h_B(w)`$ and would break this calculation.

## A dimension inequality in signed coordinates

Use $`C=C_n=\mathrm{conv}\{p(x):x\in\{0,1\}^n\}`$ with singles and all distinct pair products, $`D=n(n+1)/2`$. Every word gives a vertex by its singles. Write $`s_0=1`$, $`s_i=2x_i-1`$ and

```math
                v(x)=(s_i s_j)_{0\le i\lt j\le n}.
```

This is a reversible affine change of the display, first reading the signed singles, then the pairs. It is the usual cut representation in sign coordinates. Apply just its linear part to differences and to $S$, calling the transformed space $L$. Write $Y$ for the words of $f$ and $`d(x,y)`$ for ordinary Hamming distance. For each $x$ take **any** lower estimate $`b(x)`$ satisfying

```math
       b(x)\le d(x,y)\big(n+1-d(x,y)\big)\qquad(y\in Y).
```

If (1) holds for all vertices, then

```math
                       \dim S\ \ge\ 2^{-n}\sum_x b(x).                \qquad (2)
```

**Proof.** The two signed displays disagree precisely on pairs crossing the set of changed signs. The anchor $0$ does not change. Thus their squared distance is $`4d(x,y)(n+1-d(x,y))`$ and each has squared norm $D$. Put $`v=v(x)`$. By (1) there is a mixture $z$ of the $`v(y)`$ with $`a=v-z\in L`$. Equal norms and the distance estimate give $`\langle v,v-v(y)\rangle\ge2b(x)`$. Averaging and using $`\|z\|\le\|v\|`$ give

```math
     2b(x)\le\langle v,a\rangle,\qquad
     \|a\|^2\le 2\langle v,a\rangle .
```

Let $P$ be orthogonal projection **onto** $L$. Since $`a\in L`$,

```math
       0\le\|2Pv-a\|^2
         =4\|Pv\|^2-4\langle v,a\rangle+\|a\|^2
         \le4\|Pv\|^2-4b(x).
```

Under uniform counting of all $x$, the entries of $`v(x)`$ have identity second moment matrix. Each is a product on a distinct nonempty subset of one or two independent signs. The product for two unequal coordinates has a sign occurring exactly once, giving average zero. Thus the mean squared projection is $`\dim L`$ by summing over an orthonormal basis of $L$. This proves (2). Uniform counting here is an identity over the entire vertex list. No errors or random choices in the representation are permitted.

[Lean](Shadow.lean) checks the support inequality in (1) given a maximizer in $B$ for the quotient price. It also proves the pointwise inequality and the finite sum bound from equal norms, the pointwise distance estimates, isotropy and the convex hull condition. In particular it does not require the chosen $z$ to be a vertex.

## A single prescribed ambient facet

Fix the edge and any one label, with any actual facet extension from [the published family](../cv-target-rows/rows.md) at `75ff62e00cfef754f903a8a77798960d42293bf3`. Use the bit coordinates after [edge normalization](../cv-target-rows/facets.md#extension-at-the-prescribed-edge). The change permutes the words by an affine automorphism of the display. Transport $S$ by its linear part. In these coordinates write a word as $`(a,w)`$, with the $m$ payload bits in $a$, and **all** remaining bits in $w$. The hypotheses used below are the following.

* In one ordinary mode with everything outside the payload fixed, the payload cube is free. The support slack restricts up to a positive multiplier to $`\sum_i(2\pi(i)-1)a_i-(\sum_i a_i)^2`$. Its zeros are the prefixes of the displayed order. Indeed the first $j$ odd numbers sum to $`j^2`$, and any other choice of $j$ positions costs more.
* For the second list $`X_2`$ only, the free $k$ bits form a subset $U$ and the slack is proportional to $`(\lvert A_0\cap U\rvert-1)(\lvert A_0\cap U\rvert-2)`$, with $`\lvert A_0\rvert=k/3`$. The two common bits are fixed to zero and one.

These statements use the actual face traces from [the earlier review](../cv-check-target/review.md) at `495474b10c2286363154359abe58c33057adac47`. The proof needs no assumption that tight words outside those traces follow the displayed orders.

**Sparsity even outside the legal modes.** Normalize by the first multiplier. The entire slack is a multilinear quadratic on the words. Its coefficient of every payload pair is $`-2`$, determined by a two-bit alternating difference in the free cube. No third bit can modify a pair coefficient. Thus even for an arbitrary fixed $w$ the slack on payload subsets $I$ has form

```math
             g_w(I)=c_w+\sum_{i\in I}\ell_{wi}-2\binom{\lvert I\rvert}{2}
                  \ \ge\ 0 .
```

For two subsets $I$ and $J$,

```math
     g_w(I)+g_w(J)-g_w(I\cup J)-g_w(I\cap J)
              =2\lvert I\setminus J\rvert\,\lvert J\setminus I\rvert .
```

If both were tight and incomparable, the left side would be nonpositive and the right side positive. The tight subsets therefore form a chain of length at most $`m+1`$ for each $w$. In particular $`\lvert Y\rvert\le(m+1)2^{n-m}`$. This is the step controlling destinations that change the mode or leave the displayed face altogether.

**Two tails.** For $`0\lt\delta\lt1/2`$ put $`r=\lfloor\delta n\rfloor`$. Exclude the Hamming balls of radius $r$ about every tight word and its bitwise complement. The discarded fraction is at most

```math
          \eta=2(m+1)2^{-m}\sum_{j=0}^{r}\binom nj .
```

On surviving words $`\delta n\lt d(x,y)\lt(1-\delta)n`$ for every tight $y$, so $`d(x,y)(n+1-d(x,y))\ge\delta(1-\delta)n^2`$ by concavity. Use that lower estimate there and zero elsewhere in (2). This proves the finite bound

```math
      \dim S\ \ge\ \max\{0,1-\eta\}\,\delta(1-\delta)n^2 .            \qquad (3)
```

For $`m\ge c n`$ at fixed $`c\gt0`$, take $`0\lt t\lt1`$ with $`\log_2(1+t)\lt c/2`$ and then $`\delta`$ small enough that $`\delta\log_2(1/t)\lt c/2`$. The binomial sum is at most $`t^{-r}(1+t)^n`$ by expansion. Hence $`\eta`$ decays exponentially. For example, $`m=\lfloor n/16\rfloor`$ permits $`t=1/256`$ and $`\delta=1/512`$ since $`\log_2(1+t)\le2t`$. The upper bound $D$ holds by taking the entire visible space. Thus **the least possible dimension has order $D$ at every sufficiently large size**, separately for each prescribed facet. There is no exceptional fraction of labels and no hypothesis on lift size.

## What remains if only the displayed vertices are tested

A separate argument avoids counting any untested words as inputs. Suppose the list includes an entire subcube with $b$ free bits, and **every** vertex of that subcube loses. Then (1) implies $`\dim S\ge b`$. Let $J$ be the free bits and $I$ the complementary indices **including** $0$. The common fixed signs are $`\sigma_i`$ for $`i\in I`$. On pair coordinates, interpreted symmetrically, take the linear map

```math
                   T_j(v)=\sum_{i\in I}\sigma_i v_{ij}
                               \quad(j\in J).
```

At a subcube input $x$ this reads $`\lvert I\rvert s_j(x)`$. Every tight word $y$ must differ on some fixed bit, while agreeing on the anchor $0$. Thus $`\lvert\sum_{i\in I}\sigma_i s_i(y)\rvert\le\lvert I\rvert-2`$. This also bounds $`\lvert T_j(z)\rvert`$ for every convex mixture $z$ on the face. Hence $`T(v(x)-z)`$ lies strictly in the orthant of the free signs of $x$. By (1) the linear image $`T(L)`$ meets every open orthant of $`\mathbb R^b`$. A proper subspace has a nonzero annihilator and misses the orthant agreeing with its nonzero coordinates. This proves the claim.

* On the first part of $X$, fix one ordinary mode, omit its first payload position and include its last. Every completion loses, giving $`b=m-2`$.
* On $`X_2`$ set three prescribed bits of $`A_0`$ to one, possible for $`k\ge9`$. All completions lose, giving $`b=k-3`$. For smaller $k$ one may instead turn off all $`A_0`$ bits and use $`b=2k/3`$.

Consequently $`\dim S\ge\max\{m-2,k-3\}`$ on $X$ for $`k\ge9`$. This is a lower bound only. Uniform averaging on the restricted inputs need not give the identity second moment used in (2).

## Restricted consequence

If feasible corrections on all tested columns are sums of vectors from $r$ fixed visible directions with arbitrary coefficients, their span gives $`\dim S\le r`$. The same conclusion holds for independent lift factors that can actually be returned to their winning faces while all other coordinates stay fixed, with $r$ the sum of the dimensions of their visible direction spaces. Thus (3) prices this restricted mechanism on all vertices, and the losing subcubes already exclude one interval on $X$. The argument concerns the dimension of the span. It neither counts generators of a cone nor asserts that every paying inequality can be changed independently.
