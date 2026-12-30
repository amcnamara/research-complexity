# Statement for an independent test

For positive $m$ divisible by four put $s=9m/2$. Use $m$ independent bits $`x_i`$, a partial matching on $s$ rows with pair indicators $`E_{ab}`$ and, at every unmatched row $a$, exactly one choice of label $\alpha\in[m]$ with indicator $`Y_{a\alpha}`$. Matched rows have zero exit indicators. Labels may repeat. Fix $3m$ distinct designated rows $j(i,t)$ for $`t\in\{1,2,3\}`$ and a set $T$ of $k$ bit labels. Put $`z_{it}=x_i Y_{j(i,t),i}`$.

For $w=1$ or $w=2$, let $P$ be the convex hull in $`\mathbb R^D`$ with coordinates all bits, all pair indicators, all exits, all $`z_{it}`$ with $t\le w$ and one last coordinate

```math
 U=\sum_{i\in T}\sum_{w\lt t\le3} z_{it},
 \qquad D=(1+w)m+\binom{s}{2}+sm+1.
```

Let $P+Q=R$ be a Minkowski sum identity of nonempty real polytopes. Suppose a polyhedron with $b$ inequalities and any number of equations projects affinely onto $R$. Coefficients and dimension are unrestricted, and the polyhedron need not be bounded. Write $`F_A(u)`$ for the entire maximizing face of a polytope $A$ at $u$ and $`L_A(u)=\mathrm{span}(F_A(u)-F_A(u))`$. Define

```math
 W=\sum_{u\in\mathbb Z^D,\ \lVert u\rVert_\infty\le10,\ u_U=4}
       \bigl(L_P(u)\cap L_Q(u)\bigr).
```

For integer $n\ge3$ put $q=\binom{n+1}{2}$, $h=s-2(q-1)$. Suppose $k\ge2(n+1)(n-1)+2q$ and $`b\lt(3/2)^n`$. For any $q$ disjoint row pairs and arbitrary fallback labels $\alpha,\beta$ at their endpoints, must the $q$ vectors

```math
 \mathbf e_{E_{ab}}-\mathbf e_{Y_{a\alpha}}-\mathbf e_{Y_{b\beta}}
```

be linearly dependent modulo $W$? Must

```math
 \dim Q\ge\dim W\ge\binom h2+h(m-1)-(q-1)
```

hold for every such choice of data?
