# On the retained witnesses only one active row need vary

**Negative test for [faces](../../../../../../OBLIGATIONS.md).** The test starts with an arbitrary supplied pair. It does not assume the availability of a small pair for the correlation target. Under a paid common addition, one fixed choice of negative points and positive preimages makes **every** jointly active set have mixed rank at most one on its own witnesses. The conclusion holds simultaneously for every subset of the tests, before anyone chooses which indices to keep.

## Claim on a supplied pair

Let $C,Q,R$ be nonempty real polytopes with $`R=C+Q`$. Charge $a$ inequalities in a lift of $Q$ and $b$ in a lift $Y$ of $R$ with affine output $P$. All equations are free and fibers may be unbounded. At any real price $u$ write $`C^u`$ for the whole maximizing face and $`h_C(u)`$ for its support value. The identity holds at both signs and includes ties. A supporting certificate represents the nonnegative slack in the output support inequality by a nonnegative combination of the physical inequality slacks on the lift. Equation terms vanish there. The active indices have **strictly positive coefficients**. Finite-dimensional LP duality gives these certificates because the images are polytopes and the exposed faces have preimages.

Fix a positive-dimensional subpolytope $`F\subseteq C`$ and a finite list of its distinct relative facets $f$. The permitted prices $`u_f`$ must satisfy

```math
                         F\cap C^{u_f}=f .
```

In particular the tested tie on $F$ is also globally tight. Nothing requires $`R^{u_f}`$ to be a facet. One can take $`F=C`$ for ambient facet tests. Fix a list $X$ of points in $F$ for the mixed differences, for instance all vertices. There is a single paid redesign of widths at most

```math
                    a'=a+b+2,\qquad b'=b+2                         \qquad (1)
```

with the following property. For any one allowed price per label, choose one negative winning point $`q'_f`$ per test and one common table $`z(x,f)`$ of positive preimages of $`x+q'_f`$. These choices can be made **before** choosing any supporting certificates. Write $`I_f`$ for their active sets. For every nonempty subfamily $E$, let

```math
 \begin{aligned}
 W_E&=\mathrm{span}\{z(x,f)-z(y,f)-z(x,g)+z(y,g):
                     x,y\in X,\ f,g\in E\},\\[0pt]
 J&\subseteq\bigcap_{f\in E} I_f .
 \end{aligned}
```

If $`M_i`$ is the linear part of physical slack $i$ in the redesigned positive lift, then

```math
              \mathrm{rank}\{M_i|_{W_E}:i\in J\}\le1 .               \qquad (2)
```

Every inherited active row in $J$ has **zero** restriction. We count the two new interval bounds among the actual rows of the given redesigned lift. The same conclusion holds if a different certificate is chosen separately in each subfamily.

## The one interval and the charge

Use a vector $v$ in the direction space of $F$ transverse to each of its listed facets. The forbidden directions lie in finitely many proper hyperplanes. When the facets have a common point, take $v$ from that point to a relative interior point of $F$. In this case every $`u_f(v)\lt0`$. In general put $`\sigma_f=\mathrm{sign}(u_f(v))`$ and let $`c_f`$ lie in the relative interior of $f$. Define on $F$

```math
          \delta_f(x)=\frac{u_f(c_f-x)}{\lvert u_f(v)\rvert}\ge0,
          \qquad d_f(x)=x-c_f+\sigma_f\delta_f(x)v .                 \qquad (3)
```

These data depend only on the relative facet, since its nonconstant exposing functionals agree on the direction space of $F$ up to positive scale. In particular $`u_f(d_f(x))=0`$ and $`d_f(x)`$ is in the direction space of $f$, by codimension one. It need not lie along the exposed face of a different test.

Take a single $`L\gt0`$ large enough that $`\delta_f(x)\lt 2L`$ for all $f,x$. Use the interval $`T=[-L,L]v`$. Take a single real $`\alpha\gt0`$ large enough that

```math
                 c_f+\frac{d_f(x)}{1+\alpha}\in f                   \qquad (4)
```

for every $f,x$. Indeed the displacement in (3) is bounded on the compact $F$, and each center has a relative neighborhood in its facet. For zero-dimensional facets the displacement is zero. All these choices can be made simultaneously for **all** of $F$, independently of extensions of the prices. No effective bound on coefficients or bit length is used.

Audit the common addition $`\alpha R+T`$ to the supplied pair. Convexity gives

```math
            Q'=Q+\alpha R+T,\qquad
            R'=(1+\alpha)R+T=C+Q'.                                  \qquad (5)
```

The negative lift is the product of the original two lifts and an interval. The positive lift is $`Y\times[-L,L]`$ with affine output $`(y,s)\mapsto(1+\alpha)P(y)+sv`$. This proves (1), including the extra negative copy of the positive lift, with total $`a+2b+4`$. No new row is introduced per test, price, witness or column. All support equalities and full ties at every real price follow from (5), even away from the tested list. This is the [earlier scalar padding](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/outside-switches/absorption.md#1-why-the-earlier-controls-matter) with one additional paid interval.

## Self columns

Take **any** original $`q_f\in Q^{u_f}`$. Since $`q_f+c_f\in R^{u_f}`$, the following is a winning point of $Q'$:

```math
                 q'_f=(1+\alpha)q_f+\alpha c_f+\sigma_f L v .       \qquad (6)
```

For the positive column above $`x+q'_f`$ take the interval coordinate and old output

```math
       s(x,f)=\sigma_f(L-\delta_f(x)),\qquad
       P(y(x,f))=q_f+c_f+\frac{d_f(x)}{1+\alpha}.                    \qquad (7)
```

The coordinate lies in the interval. By (4) the old output is in $`R^{u_f}`$ for **every** $x$, including all losing points. Fix any of its preimages. Direct substitution gives
```math
            (1+\alpha)P(y(x,f))+s(x,f)v=x+q'_f .
```
Thus the table is feasible. At the other prices exactly these same preimages have to be used.

Even a convention of one preimage per distinct sum is possible. For $`f\ne g`$ the center $`c_g`$ is strictly outside $f$, so $`\delta_f(c_g)\gt0`$. By (6), the original negative optimality and the sign of the interval endpoint,

```math
          u_f(q'_f-q'_g)\ge
                    \alpha\lvert u_f(v)\rvert\,\delta_f(c_g).
```

Make $`\alpha\delta_f(c_g)`$ strictly greater than every $`\delta_f(x)`$ on $F$ for each such ordered pair. Then even the translates of $F$ at $`q'_f`$ and $`q'_g`$ are disjoint by the displayed inequality. This also proves that the selected negative points are private among the tests. The table can be completed arbitrarily on any other required sums, keeping the already assigned columns. The estimate on $W_E$ uses the stated $X$. No assumption that the chosen negative points are vertices is valid here.

## Why all certificates obey the bound

Write $`s_i(y)`$ for the old nonnegative slacks. At $`u_f`$ the positive support deficit on the product is

```math
 (1+\alpha)\big(h_R(u_f)-u_f(P(y))\big)
            +\lvert u_f(v)\rvert(L-\sigma_f s).
```

For **any** supporting certificate the interval bound $`L-\sigma_f s`$ has positive coefficient $`\lvert u_f(v)\rvert`$, and the opposite bound has coefficient zero. Indeed set $`P(y)`$ to a winning point and $`s=\sigma_f L`$. All terms in the certificate are nonnegative, so the opposite bound cannot occur. Varying $s$ now gives the coefficient. At that same endpoint **every** old row with positive coefficient vanishes at **every** preimage over $`R^{u_f}`$. Its slack is independent of $s$. Thus at (7) every old active row vanishes at every $x$ in its own column. The one active interval slack equals $`\delta_f(x)`$ there.

An old row belonging to $J$ is consequently identically zero on $`X\times E`$. It vanishes on $W_E$ by taking differences. There is at most one interval index in $J$, and none if the signs differ. This proves (2). For a common sign and all vertices of $F$, two distinct facets give rank exactly one on the interval row. Otherwise the two functions $`\delta_f,\delta_g`$ would differ by a constant on the vertices and hence on $F$. Both have a zero and are nonnegative there, so their zero facets would coincide.

**Why restricting again fails.** At a fixed $E$ a certificate at $f$ can still have high mixed rank on $W_E$. Its old rows may vary on columns indexed by $`g\in E`$ where they are **inactive**. Keeping just the tests that activate some of those same rows makes those rows zero throughout the new rectangle. This argument applies afresh to every subset, including subsets selected after seeing all the rows, all mixed differences and all certificates.
