# How a common summand pays for a row test

**SLACK · author argument.** There is an exact criterion for when a prescribed summand, with freedom to increase its scale, can make a restricted numerical slack table cheap. It applies to all columns at once. The useful direction turns a linear relaxation of a set of **prices** into a nonnegative factorization. It only requires the relaxation to give valid bounds where a particular support graph is met exactly.

## The criterion

Let $P,H$ be nonempty real polytopes in the same $d$ coordinates. A test is any family of pairs $(w,t)$ with $t\ge h_P(w)$. Retain the given right sides even when loose. Put $Q=M H$ for a common $M\gt0$. The table of interest is

```math
 S_M((w,t),(p,q))=t-w\cdot p+M h_H(w)-w\cdot q,
 \qquad p\in P,\quad q\in Q.                                      \qquad (1)
```

Call a polyhedral cone in variables $(w,t,z,v)$ admissible if the following hold, with $v$ any auxiliary variables.

* Every test has a witness in the cone at $z=h_H(w)$.
* Everywhere in the cone, $z\ge h_H(w)$.
* Everywhere in the cone **at equality** $z=h_H(w)$, we have $t\ge h_P(w)$.

Then the least inequality count of an admissible cone with equations free equals the least width of a single nonnegative factorization of (1) over positive scales, **up to at most the inequality count of a lift of** $H$. More precisely, a cone with $b$ inequalities gives width at most $b$ for every sufficiently large $M$. A width $r$ at even one positive scale gives such a cone with at most $r+\mathrm{xc}(H)$ inequalities. It suffices to include all pairs of vertices as columns in the converse. For an infinite table width means a common finite list of nonnegative product functions.

### Proof, from prices to factors

Take a finite conical generating set, including both signs of a basis of lineality if needed. For each generator let $e=z-h_H(w)\ge0$ and $f=t-h_P(w)$. If $e=0$ then $f\ge0$. Take $M$ larger than zero and every $-f/e$ for $e\gt0$. For every $p\in P$ and $q\in M H$, the linear form

```math
 (w,t,z,v)\longmapsto t+Mz-w\cdot(p+q)                              \qquad (2)
```

is nonnegative on each generator, hence on the cone. This uses a finite list of ratios even when the test has a continuum of prices. By homogeneous Farkas, (2) is a nonnegative combination of the cone inequalities modulo equations. Fix such coefficients once per column. For each test fix one equality witness once for the row. Evaluate each cone inequality there. These $b$ nonnegative row functions with the chosen column coefficients give exactly (1). No coefficient or column changes when comparing adjacent rows. The choice of a witnessing point at a tie is unrestricted.

Equivalently put $`T=\{y:w\cdot y\le t+Mz\text{ throughout the cone}\}`$. Farkas gives the same $b$ inequalities on its multipliers, with one fixed lifted point for each $y=p+q$. We have

```math
 P+M H\subseteq T,\qquad h_T(w)\le t+M h_H(w)\quad\text{on tests}.      \qquad (3)
```

The polyhedron $T$ may be unbounded. Intersecting with a sufficiently large coordinate box costs $2d$ more inequalities if a polytope is desired. The identity $R=P+M H$ is always exact for the underlying table. The small lift here is for an **outer** set $T$.

For a rational cone, $P$ and $H$ of polynomial description dimension and polynomial coefficient or vertex bit lengths as applicable, $M$ may be an integer with polynomially many bits. To see this, intersect the cone with the unit infinity box. Its vertices generate the cone by scaling and have polynomial bit lengths by clearing denominators and Cramer's rule. Evaluate at vertices of $P,H$ to bound the bit lengths of the finitely many ratios. This is a size estimate. The count argument does not need to find generators or support values.

### Proof, from factors to prices

Write a given factorization as $U V$. Use variables $u\ge0$ of length $r$. For each vertex pair $(p,q)$ impose the equation

```math
 t+Mz-w\cdot(p+q)=u^\top V_{\cdot,(p,q)}.
```

The condition $z\ge h_H(w)$ has a homogeneous description by LP duality with one nonnegative multiplier per defining inequality of a lift of $H$. Equality multipliers are free. We justify the count including the singleton convention.

For non-singleton $H$ choose a price with strictly positive width. Add optimal dual certificates for the price and its opposite. This gives zero objective coefficients and strictly positive dual value. Rescale and add to any optimal certificate to realize arbitrary larger $z$. Thus equality to the dual value suffices with exactly the claimed count. For a singleton with sole point $a$, simply impose $z=w\cdot a$. For each test use the row of $U$ and an optimal certificate. At exact $z$ the equations give $t\ge w\cdot p$ by choosing a maximizing $q$. This proves admissibility. Only counts of inequalities are claimed, and a basis suffices for the equations.

## Using several absolute values

For $H=A^\top[-1,1]^k$ take variables $z_i\ge\pm(Aw)_i$ and set $z=\sum_i z_i$. At equality every one of the $k$ absolute values is exact, including zeros. This permits linear constraints which enforce a different relaxation for each sign pattern. The negative lift costs $2k$. It is the image of $k$ independent two-choice matching segments. In particular one can use many sign patterns with a single cheap negative summand.

For several families with cones of costs $b_j$ and separate summands $H_j$, use their sum $H$ and the same large $M$. In cone $j$ append the support epigraphs for the other terms and sum their heights. At equality all heights are exact. Alternatively stack the row functions for the own terms and use **one** slack factorization per other summand, zeroed on its own family. The latter costs at most

```math
 \sum_j b_j+\sum_j \mathrm{xc}(H_j).
```

Indeed fix one decomposition of each $q$ into summand points for all rows. For each additional support slack, evaluate optimal dual certificates against fixed feasible lift slacks. This costs no extra constant because the support is attained. In the presence of overlapping tests one may assign a common row to either family. The corresponding outer sets in (3), each enlarged by the other summands, may also be intersected. For a bounded number of families this has the same asymptotic cost. Any further common polytope with an $a$-inequality lift adds at most $a$ factors.

## Scope and closest comparisons

This is a structural obstruction to lower bounds on the **entries of a restricted table**. For every choice of the points $q_x$, even all of them simultaneously, a common lift of the outer set supplies the columns. A lower bound exploiting feasibility on other objectives, or demanding a lift with no extra projected points, is different. If the tests include exact support at every price then (3) forces equality. Equality of support at just one price need not match the entire winning face. Equality on a neighborhood does match it, by directional derivatives of support.

[Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957#page=7) give the sandwich interpretation of nonnegative rank up to one. Ordinary slack factorization and Farkas are standard. [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) charge at most four times network complexity for a virtual formulation from an exact support network. The argument above uses no such network. The added step here is to certify validity only on the exact part of a **lifted price cone** and absorb all other violations into the scale of a prescribed summand. The scale argument itself is elementary polyhedral penalization. Priority is open.

[Scale.lean](Scale.lean) checks a uniform scale from finite worst deficits, extension to nonnegative combinations and a sign selection rule. The three axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. Run from the root with `d` set to the repository-relative directory of this file.

```sh
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Scale.lean")
```

The polyhedral statements and their applications are hand proofs.
