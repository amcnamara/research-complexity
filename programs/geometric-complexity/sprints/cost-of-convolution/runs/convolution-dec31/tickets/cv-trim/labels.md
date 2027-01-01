# One row survives on the retained tests

In the exact [real model](trim.md#claim-on-a-supplied-pair), fix the [marked edges, first order and remaining choices](../cv-target-rows/sharing.md#what-can-be-chosen-first) at `75ff62e00cfef754f903a8a77798960d42293bf3`. The claims here use the supplied facet family with its [two-part tight sets](../cv-target-rows/rows.md#a-single-face-with-two-families-of-tests). They do not review its construction.

## Scope and result

There are $`M=\binom{m-1}{\lfloor(m-1)/2\rfloor}`$ markers, $`N=(m!)^{t-1}`$ remaining order arrays per marker, and $`H=\binom{k}{k/3}`$ subset labels per order, with $`m,t,k=\Theta(n)`$ and $`3\mid k`$. Write $`f=(S,\pi',A)`$ for a test, where $`A\subseteq[k]`$ has size $`k/3`$. The first order puts $S$ first and then label $m$. Its two consecutive prefixes give the marked edge. Every other marked edge has both endpoints strictly losing. Write $`D=n(n+1)/2`$.

Use **any** one price per test having the supplied slack on the displayed face up to positive scale. For each test fix **any** one winning negative point $`q_f`$ and **any** supporting certificate. For each marker use any one simultaneous positive table above the pairs $`(x,q_f)`$. Even different markers may use different tables. The mixed differences will use only the target vertices $`X_2=\{x_B:B\subseteq[k]\}`$ in the second part with the two common payload bits fixed at zero and one, respectively. The relevant slack there is a positive multiple of

```math
                 J_A(B)=(\lvert A\cap B\rvert-1)(\lvert A\cap B\rvert-2).
                                                                       \qquad (8)
```

For any fixed polynomial cap $`a+b\le n^p`$ one **original positive row index** is active on retained tests with at least

```math
                      M/b\ \text{markers},\qquad
                      N/b\ \text{orders per marker},\qquad
                      H/b\ \text{sets per order}.                     \qquad (9)
```

At **each** retained marker, even for **each** retained order separately, this row is nonzero on mixed differences using only the negative points of its retained tests. In fact the row remains nonzero after any further restriction at the marker retaining more than $`b\,2^{k/3}`$ distinct sets $A$. Its singleton is therefore independent after the required trimming. The counts in (9) give $`2^{\Omega(n)}`$, $`2^{\Omega(D\log D)}`$ and $`2^{\Omega(n)}`$ respectively. We need the positive cap alone for this implication.

## Proof of survival

For a fixed marker let $`Y_i(B,f)`$ be slack $i$ on the chosen preimage of $`x_B+q_f`$. At each test the negative deficit at its own point is zero. Consequently (8), multiplied by its positive scale, is $`\sum_i\lambda_{fi} Y_i(B,f)`$ with $`\lambda_{fi}\ge0`$. In particular every active row vanishes at every one-hit and two-hit column. At every disjoint column some active row has strictly positive slack. Among the $b$ indices designate one active row for the test with strictly positive slack on at least $`2^{2k/3}/b`$ of its disjoint columns. This uses only nonnegativity and the number of disjoint columns.

At each order keep a most frequent designation among the $H$ sets. At each marker keep a most frequent such index among the orders. Finally keep a most frequent such index among the markers. This gives (9) with one common index $i$. All retained tests have the stated disjoint-column guarantee for this index.

Take any sublist of its retained tests at a fixed marker. Suppose the restriction of row $i$ to the corresponding mixed differences vanishes. For any two tests $f,g$ on this sublist, $`Y_i(B,f)-Y_i(B,g)`$ is independent of $B$. Each of the two profiles is nonnegative and has a zero, by taking a singleton hit at its own test. Evaluating at their respective zeros gives both signs for the constant, so it is zero. There is one common profile on the sublist.

Use the rectangle of its distinct sets $A$ against the support of that profile. It has no singleton intersection. Its disjoint pairs form a valid set in [Kaibel and Weltge, corrected v6, proof of Theorem 1, pp. 2–3](https://arxiv.org/pdf/1307.3543v6#page=2), since crossed entries remain in the rectangle. There are at most $`2^k`$ such pairs. If the sublist has $h$ distinct sets this implies

```math
                      h\,2^{2k/3}/b\le2^k,\qquad h\le b\,2^{k/3}.
                                                                       \qquad (10)
```

For all sufficiently large $n$, $`H/b\gt b\,2^{k/3}`$. Indeed the modal term of the binomial distribution with parameter one third gives $`H\ge 2^{k(\log_2 3-2/3)}/(k+1)`$, so the ratio is at least $`(3/2)^k/((k+1)b^2)`$. This proves the claim. Repeated negative points introduce no new mixed directions because the table is fixed at each marker. In particular the argument cannot silently use a point outside the retained sublist.

## Sharpness for these labels

Apply [the obstruction](trim.md) with $F$ the supplied two-part face and $f$ its distinct labeled facets. The transversality can be made explicit. Let $`x_\varnothing`$ be the empty subset column in $`X_2`$ and let $y$ be the empty payload of the first ordinary mode. All tests tie at $y$ and lose at $`x_\varnothing`$ by twice their scale. Take $`v=x_\varnothing-y`$. Thus $`\sigma_f=-1`$ in every test and on $`X_2`$

```math
                          \delta_f(x_B)=J_A(B)/2 .
```

The same lower interval bound is active for every certificate. Its self slack is this displayed function. Two different subset labels give different profiles even modulo constants. They agree at the empty set and differ on a singleton of the symmetric difference. So its rank is exactly one on every subfamily containing two different subset labels. Every other jointly active index vanishes on the subfamily. This works simultaneously at all markers and all their orders even before thinning. Any stronger choice requiring just some special positive dependence must also obey the rank ceiling.

For actual ambient facets one may take $`F=C_n`$ instead, using the same $v$. This gives the upper bound even on **all** target vertices. For prices exposing only a specified relative facet in the two-part face, the assertion uses its vertices, hence in particular $`X_2`$. No bound for arbitrary additional target columns outside that face is needed for the relative test.

## Ambient facets without adding any positive index

An independent check on the meaning of original rows uses only scalar padding. For any full-dimensional target $C$ take distinct ambient target facets and their prices. Each $`R^{u_f}`$ is a facet since it contains the translated target facet and is in a supporting hyperplane. Keep the positive lift $Y$ with its **identical inequalities** and output scaled by $`1+\alpha`$. Add $`\alpha R`$ to the supplied negative body. The counts are now $`a+b`$ negative and $b$ positive.

Fix one interior point $`r_*\in R`$ and any preimage $`y_*`$ of it. For each facet choose $`r_f\in\mathrm{relint}(R^{u_f})`$ and $`q_f\in Q^{u_f}`$. Use $`q'_f=q_f+\alpha r_f`$. At any target vertex $x$ put

```math
 \begin{aligned}
      \beta_f(x)&=\frac{u_f(r_f-x-q_f)}{u_f(r_f-r_*)}\ge0,\\[0pt]
      p_f(x)&=r_f+
         \frac{x+q_f-r_f-\beta_f(x)(r_*-r_f)}{1+\alpha-\beta_f(x)} .
 \end{aligned}
```

The denominator of the first fraction is positive. The numerator of the displacement in the second line is tangent to the facet. For a large enough common $`\alpha`$ all second denominators are positive and all $`p_f(x)\in R^{u_f}`$ by relative interior and finiteness. Distinct centers permit disjoint translated vertex lists by increasing $`\alpha`$ if necessary.

The convex combination of a preimage of $`p_f(x)`$ with $`y_*`$ at weight $`\beta_f(x)/(1+\alpha)`$ on the latter projects under the scaled output to $`x+q'_f`$. Every old active row vanishes at the first preimage. Its slack at this column is therefore

```math
                    s_i(y_*)\,\frac{\beta_f(x)}{1+\alpha}.
```

On any retained subfamily, all jointly active slack arrays are proportional to one array. Taking four-corner differences preserves this upper bound of one on rank. Here the obstruction is present with the exact old positive indices, without new positive rows. Unlike the interval argument this check uses codimension one of the positive face.
