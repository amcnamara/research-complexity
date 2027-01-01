# A fixed scalar cover when the rare part has diffuse conditional marginals

ESCAPE · [slack](../../../../../../OBLIGATIONS.md) · author result. This addresses a different limit from [the large layer](scalar.md). All the low marginals may tend to zero arbitrarily fast subject to the grid. Neither lower bounds on those marginals nor any concentration hypothesis on the pair costs inside the rare part are required.

Use the [collective interval model](profile.md) with $`k=3r`$ and $`r\ge20`$. Fix an $r$-set $H$ and put $`E=[k]\setminus H`$. On the intended law of a mask $A$ require

* $`\mathbb E|A\cap E|\le1`$,
* for each $`i\in H`$ missed with positive probability, **conditional on missing that label**, every label of $E$ has inclusion probability between $`9/20`$ and $`11/20`$, and the expected number in $H$ is at most $`9/20`$.

There is one cover with $`O(k^{22})`$ intervals and only the constant square base. It admits all these required inputs at zero allowance. All nonnegative grid inputs simultaneously feasible at zero allowance have every word loss nonnegative. Selecting and evaluating the appropriate member across permutations has polynomial cost at the endpoints.

For example put weight $`1-\varepsilon`$ on $H$, and on the complementary event use a uniform $r$-subset of $E$ with probability $`1-\gamma`$ and **any** law with probability $`\gamma`$, for

```math
               0\le\varepsilon\le1/r,\qquad 0\le\gamma\le1/(10r).
```

Conditional on each positive miss, the weight of the arbitrary part is still at most $`\gamma`$, since the uniform part always misses. Thus the hypotheses hold, including for full support and for distinct tiny marginals. Positive rational examples give grid points on clearing denominators whenever the resulting entries fit. For instance one can use $`\varepsilon=2^{-k}`$, $`\gamma=1/(10r)`$ and uniform contamination on all masks. One can also give the contamination law weights proportional to $`1+\sum_{i\in A}i`$. All singleton probabilities then differ within $E$ by exchanging any two labels, with total clearing size still $`2^{O(k)}`$.

## Tests

Use positive-mass normalization as in [the scalar systems](scalar.md#tests-and-their-margins). The zero array passes trivially. Include the full interval with cap $r$, and the empty-mandatory scalar caps giving $`u(E)\le1`$ and $`u(T)\ge2`$ for every triple $T$ from $H$. The latter uses complementary cap $`r-2`$. Each passes since the expected number missed in $H$ is at most one. Write

```math
       a_i=1-u_i,\qquad d_{iv}=u_v-Y_{iv},\qquad Y_{ii}=u_i .
```

For $`i\in H`$ use mandatory singleton $i$ with all others optional at cap $r$. Then $`a_i\ge0`$ and every $`d_{iv}\ge0`$, because their sum is $`ra_i`$ and positive parts already sum to at most that. At genuine inputs these are the miss probability and the joint probabilities of a miss at $i$ and presence at $v$.

For the same mandatory singleton use each $20$-subset $`T\subseteq E`$ with cap 11 and its complement outside $i$ with cap $`r-9`$. Use also $`(H\setminus\{i\})\cup\{v\}`$ for each $`v\in E`$ with cap one. Thus with $`d_i(S)=\sum_{v\in S}d_{iv}`$,

```math
          9a_i\le d_i(T)\le11a_i,\qquad
          d_i(H)+d_{iv}\le a_i .                                     \qquad (1)
```

The conditional hypotheses give both bounds including $`a_i=0`$. Finally impose every individual sign $`F_{U\cup T}\ge0`$ for $`U\subseteq H`$ of size one or two and $`T\subseteq E`$ of size at most 20. Use mandatory set $`U\cup T`$, empty optional set and cap one. This includes the bare high pairs. The systems above all use just the scalar test. At required points the mass and positive singleton demands after scaling, with all other moments zero, suffice.

## Two misses can overlap

Work now on any simultaneously admitted point. Fix $`m\in H`$ with $`a_m=a=\max_{i\in H}a_i`$. By (1) one label in a $20$-set has $`d_{mv}\ge0.45a`$. It follows that

```math
               d_m(H)\le0.55a,\qquad a_i+a_j\ge1.45a
                      \quad(i,j\in H,\ i\ne j).                      \qquad (2)
```

Indeed $`d_{mi}\ge a-a_i`$ because $`Y_{mi}\le u_m`$ follows from $`d_{im}\ge0`$. This holds at $`i=m`$ as equality. Subtract at most the entire high demand for the two indices together.

Since $`u(E)=\sum_{i\in H}a_i\le ra`$ and $`d_m(E)=ra-d_m(H)`$, the nonnegative pair readings obey

```math
          \sum_{v\in E}Y_{mv}=u(E)-d_m(E)\le0.55a .
```

Thus $`u(T)\le 11.55a`$ for every $20$-subset of $E$. For a mandatory high pair $`U=\{i,j\}`$, write $`c=F_U`$. We have $`0\le c\le\min(a_i,a_j)`$ by the bare pair sign and $`Y_{ij}\le\min(u_i,u_j)`$. Write $`D(S)=\sum_{v\in S}(u_v-\sum_{i\in U}Y_{iv})`$. On every such $T$,

```math
 \begin{aligned}
    D(T)-2c
      &=d_i(T)+d_j(T)-u(T)-2c\\[0pt]
      &\ge8(a_i+a_j)-11.55a\\[0pt]
      &\ge(8\cdot1.45-11.55)a\ge0 .
 \end{aligned}
```

For a single mandatory high label the same $`D(T)\ge2c`$ holds directly from (1). This includes zero maximum miss and all boundary equalities.

## Extending the finite signs

Fix either of these mandatory choices and $`W\subseteq E`$ with $`w=|W|\ge20`$. Write $`P(W)`$ for the sum of pair entries inside $W$. Averaging the $20$-subset demand inequality and the individual imposed signs gives

```math
    D(W)\ge\frac{2w}{20}c,\qquad
    c-\frac{20}{w}D(W)+\frac{20\cdot19}{w(w-1)}P(W)\ge0 .
```

Therefore

```math
    F_{U\cup W}=c-D(W)+P(W)
      \ge\frac{w-20}{19}\left(D(W)-\frac{w+19}{20}c\right)\ge0 .
```

This calculation needs no semidefinite test or sign assumption on individual two-miss demands. Smaller words were tested explicitly. With no high labels use $`u(E)\le1`$. After two high labels, adding a third $h$ increases loss by at least

```math
    -u_h+Y_{hi}+Y_{hj}\ge u_h+u_i+u_j-2\ge0
```

by the bare pair and triple tests. The same argument applies at every later step. The other modes are safe by pair nonnegativity.

## Cost and scope

At most $`O(k^2)\sum_{t=0}^{20}\binom{2r}{t}`$ individual signs are used. The conditional tests use $`O(k^{21})`$ systems. Each expanded square list has size one. At intended nonzero inputs $`0.9r a_i\le u(E)\le1`$ for every high label by conditional incidence. On each low label $`u_v\le a+0.55a`$ by the maximal-miss argument. Thus threshold $`1/2`$ identifies $H$. As in [the permutation charge](scalar.md#every-word-and-every-permutation), after rejecting negatives and accepting zero one can check the cardinality and perform the tests in this inferred order. This pays polynomial Boolean size in the grid length even though literal listing could use $`\binom kr`$ covers.

The result permits many distinct rare coordinates whose entire normalized sum is at most one. It uses their spread under each miss. If the rare contribution under misses is itself concentrated on very few of these coordinates, (1) can fail. The theorem supplies no coverage claim on all such remaining laws and no general upper bound improvement for $B$.
