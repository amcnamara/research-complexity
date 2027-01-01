# Signed contributions at the losing branches

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author criterion and obstruction for one choice of margin. Same [fixed outer geometry and direct model](menu.md#model-and-first-adverse-tests) at `e9ff5e8c031554319fbde7f3814c1784cfe371fa`. The algebraic criterion is exact. The obstruction **only** concerns the single-reading rule in section 2. It does not bound the cost of arbitrary intermediate bodies.

## 1. An equivalent test

Use the [chosen binary gate patterns](gates.md#1-exact-cost-on-gate-choices) of all open winners. Each marked facet $u$ gives the subset $`I_u`$ of losing branches. Let $`J_z`$ be the chosen branches at a required vertex $z$. There are $2g$ slots. Write $`A_i`$ for the rectangle indicator of $`i\in I_u\cap J_z`$, and $`A=\sum_i A_i`$. Entries of $A$ are positive.

A polynomial-cost shrink is equivalent to the following data with polynomial $a+b$.

* Real matrices $`D_i`$ supported on the respective rectangles, with $`a=\sum_i\mathrm{rank}(D_i)`$. Entries can have either sign.
* A nonnegative matrix $R$ of nonnegative rank $b$, and positive constants $`\delta_u`$, satisfying
  $`\sum_i D_i(u,z)=\delta_u+R(u,z)`$.

Indeed, a lift of cost $c$ in the gate cube gives $`A-\epsilon\mathbf1`$ of nonnegative rank at most $c+1$ for some $`\epsilon\gt0`$ by the [shifted intersection test](../../reports/2027-01-01-facet-shrink.md#how-much-depends-on-the-supports-alone). Use $`D_i=A_i`$ and this remainder. In reverse, divide rows by $`\delta_u`$ so that the constants are one. On its rectangle write each $`D_i`$ of rank $t$ as $`\sum_{j=1}^t c_j f_j(u)h_j(z)`$ with $`c_j\ge0`$, $`|f_j|,|h_j|\le1`$ by rescaling a signed rank decomposition. Choose one $`\epsilon\gt0`$ with $`\epsilon\sum_j c_j\le1`$ at every slot. On the rectangle

```math
  1-\epsilon D_i=1-\epsilon\sum_j c_j+
                     \epsilon\sum_j c_j(1-f_jh_j),\qquad
  1-fh=\tfrac12(1-f)(1+h)+\tfrac12(1+f)(1-h).
```

Extend both sides by zero off the rectangle. Thus $`A_i-\epsilon D_i`$ costs at most $1+2t$ nonnegative products. Adding $`\epsilon R`$ to their sum gives $`A-\epsilon\mathbf1`$ of width at most $`2g+2a+b`$. The reverse support construction keeps the cube and imposes the row equations with one common vector of nonnegative coordinates. It costs at most $`4g+2a+b`$. The [gate transfer](gates.md) then costs at most another $4g$. Common dilation and the payment for every extra point follow there. Internal fibers and ties are unrestricted.

The advantage of the criterion is that each local contribution can use ordinary rank. For instance a polynomial difference in two readings has a signed expansion by differences of inputs if the readings come from two fully specified strings of digits. The obstacle below already applies **before** asking whether the expansion can be placed on the right branch rectangles.

## 2. A single-reading rule

At a facet with only one outward word $X$, write $`F_X`$ for its mode $01$ linear loss. Normalize the outward normal by $`F_X(u)=-1`$. At the tested true prices $w$ with strict winner $z$ require

```math
                \sum_i D_i(u,z)=P_u(F_X(w)),\qquad P_u(-1)=0.         \qquad (1)
```

The polynomial may be different on every facet and have arbitrary real coefficients. For example the direct difference $`F_X(w)-F_X(u)`$ satisfies the normalization. Only facets specified below need follow this rule. The row margins can still vary arbitrarily. Let $D$ bound the degrees on those facets.

**Claim.** For all sufficiently large $r$ there is a finite list of genuine strict exposures, at most one per vertex, on which (1) with $`1\le D\le\lfloor r/10\rfloor`$ forces

```math
       2D^2\binom{b+512D-1}{512D}\ge\exp(\Omega(r)).             \qquad (2)
```

In particular a polynomial price under this rule requires $`D=\Omega(r/\log r)`$. At any fixed degree the remainder alone has exponential width. The proof allows a separate set of factors at each size, subject only to the joint remainder requirement in section 1. The choice of normal scale and the specified exposures in (1) matter. This says nothing against a different normalization chosen to change the extrapolation distance, a different choice of representative prices, or dependence on other readings.

## 3. Facets with only one outward word

Fix disjoint sets $S,L$ of labels with $`p=|S|=\lfloor r/2\rfloor`$ and $`|L|=r`$. Use $`X=S\cup W`$ for every $`W\subseteq L`$. Write $`g_0(j)=1-j+\binom j2`$. At the uniform law on all masks meeting $X$ in one or two labels, $`F_X=0`$. Every pair reading is positive. Every other nonzero direct word form is strictly positive.

To see the last assertion, the modes with no subtraction follow from the pairs and singletons. Any proper subset of $X$ can be missed by taking just one label from the rest of $X$. For a set $V$ containing an outside label, if $`|V|\le2`$ take one label of $`X\setminus V`$ and avoid the others. If $`|V|\ge3`$ take three labels of $V$, at most two from $X$. If necessary add a label of $X$. Complete the mask from outside $X$ in every case. The complement has at least $`3r/2`$ labels. These witnesses have zero or at least three hits on $V$.

We use the [retained comparisons](../om-switch-local/checks.md) under V4 on the supplied zero-function graph. On every full-dimensional vertex normal cone, every direct loss has constant weak sign. More generally this holds for every integer reading of one-norm less than $C$. At an interior point take the guaranteed copy. Affinity and nonnegative endpoint and guard gaps fix its integers on the closed cone and force the terminal residual to vanish. At each live step the residual pairing after that step has absolute value less than the incoming scale, so the first nonzero integer pairing fixes the sign. Termination before it gives zero. This is [the normal-cone argument](../../reports/2027-01-01-exposed-list.md#why-the-normal-cone-satisfies-all-word-signs), including its use on the boundary of a cone.

The tight barycenter therefore has an adjacent open normal region on the $`F_X\lt0`$ side where all the other nonzero readings remain positive. Indeed it has positive pair coordinates and the nonzero form $`F_X`$ has points of either sign arbitrarily close. Avoid the finitely many walls. The normal cone there is generated by incident facet normals of the full-dimensional $H$. One generator must be negative on $X$, and none is negative on any other word. This gives the desired distinct marked facets. This is a local incidence argument at the tight law.

## 4. Two families of actual exposures

Take $a$ between one and $r/2$, to be specified below. Set $`B=g_0(p)`$. For $`0\le l\lt\lfloor r/10\rfloor^2\le B`$ let $`v_l`$ be the law mixing two fixed masks avoiding $L$, one containing only the first label of $S$ from $S$, the other containing all of $S$. Give the latter weight $l/B$. This gives loss $l$ for every tested $X$.

Use every $a$-set $`I\subseteq L`$ and also $`I=\varnothing`$. For each $I$ and $`e\in\{0,2\}`$, take a mask meeting $L$ exactly in $I$ and $S$ exactly in its first $e$ labels, filling from the complement of both. Denote its pair array by $`v_{I,e}`$. Choose $`0\lt\epsilon\le1/8`$ sufficiently small and one common generic full-support actual price $v$. Use

```math
 w_{I,l,e}=\epsilon v+\alpha(v_l+v_{I,e}),\qquad
 \alpha=(1-\epsilon)/2,\qquad \eta_X=\epsilon F_X(v)\le1/4 .
```

For example take $`\epsilon=1/(16r^2)`$ and avoid finitely many proper exposure ties in $v$. These are all actual laws with the same known winner. Their loss at $X$ is

```math
                        \eta_X+\alpha(l+g_0(|I\cap W|+e)).
```

They also have distinct strict vertices. A change of $I$ changes a singleton on $L$ by $`\alpha`$. A change of $l$ changes the third singleton on $S$ by at least $`\alpha/B`$. At fixed $I,l$ a change of $e$ changes the second singleton on $S$ by $`\alpha`$. Two distinct prices thus have some singleton values separated by more than $`1/(4B)`$. An intermediate grid point gives opposite strict signs for $`4B P_i-jM`$ at an integer $`0\le j\le4B`$. Multiplying by $`r(r-1)`$ makes this integral with one-norm at most $`64Br(r-1)\lt C`$, so section 3 excludes a common vertex.

On any fixed tested facet write $`R_X(t)=P_u(\eta_X+\alpha t)-\delta_u`$. Then $`R_X(j)\ge0`$ for integers from zero to $D^2$, while

```math
 R_X(-\tau)=-\delta_u\lt0,\qquad
                       \tau=(1+\eta_X)/\alpha\in(0,3].
```

Indeed the two choices of $e$ at $`I=\varnothing`$ give both $l$ and $l+1$ for every $W$.

## 5. A relative gap from the values on a grid

Here is the interpolation step. Let $R$ be any real polynomial of degree at most $D$, nonnegative at the integers from zero to $D^2$ and negative at $`-\tau`$ for $`0\lt\tau\le3`$. Some adjacent pair of grid values has larger member $`H\gt0`$ and smaller member at most $`(1-\rho)H`$, with $`\rho=1/(512D)`$.

Suppose otherwise. All grid values must be positive since an isolated change from zero would give the conclusion, and the polynomial cannot vanish on the whole grid. Put $`q=1-\rho`$. Iterating the two neighbor bounds gives $`q^m R(0)\le R(m)`$ and $`q^m R(m)\le R(0)`$. By these bounds and Bernoulli's inequality,

```math
          q^m |R(m)-R(0)|\le (1-q^m)R(0)\le m\rho R(0).
```

Interpolate $`R-R(0)`$ at the nodes $`0,1^2,\ldots,D^2`$. For $`1\le i\le D`$ the absolute Lagrange coefficient at $`-\tau`$ is

```math
 \begin{aligned}
 |L_i(-\tau)|
 &=\frac{2\tau}{i^2+\tau}
       \prod_{j=1}^D (1+\tau/j^2)
       \frac{D!^2}{(D-i)!(D+i)!}\\[0pt]
 &\le \frac{192}{i^2}q^{i^2}.
 \end{aligned}
```

For the equality, the product of the absolute differences of node $`i^2`$ from the other nodes is $`(D-i)!(D+i)!/2`$ by factoring the differences of squares. The product of the $`1+\tau/j^2`$ terms is at most 32. The first factor is at most four. For $`j\ge2`$ each is at most $`(1+1/j^2)^3\le(j^2/(j^2-1))^3`$, and the product of the bases telescopes to $`2D/(D+1)`$. The factorial ratio is the product of $`1-(2j-1)/(D+j)`$ for $`1\le j\le i`$. Each such factor is at most $`1-(2j-1)\rho\le q^{2j-1}`$. The odd exponents sum to $`i^2`$. The contribution of the zero node vanishes. Summing the absolute bounds at the other nodes gives

```math
               |R(-\tau)-R(0)|\le192\rho D R(0)\lt R(0),
```

a contradiction. The larger grid out to $D^2$ is essential for this argument. Just interpolating on $D+1$ equally spaced nodes in a fixed interval would lose an exponential factor.

## 6. One rank bound for all the polynomials

For each $W$ choose the adjacent pair for $`R_X`$ and its starting index $l$. If the larger value is at $l+1$, use $e=0$. Otherwise use $e=2$. This is the reason for both orientations,

```math
 \begin{array}{c|cc}
      & |I\cap W|=0 & |I\cap W|=1\\ \hline
  g_0(|I\cap W|) & 1 & 0\\[0pt]
  g_0(|I\cap W|+2) & 0 & 1
 \end{array}
```

Take $`h=512D`$. The entrywise $h$-th power of the common nonnegative remainder has width at most $`\binom{b+h-1}{h}`$ by the multinomial expansion. Transpose, restricting to the tested facets. On the rows indexed by $a$-sets $I$ and columns indexed by all subsets $W$, use the chosen $l,e$ per column and divide by the corresponding larger value to the power $h$. This costs at most $2D^2$ copies of the powered factors. In copy $`(l,e)`$ the row at $I$ is fixed at the vertex from $`w_{I,l,e}`$, and all columns choosing a different copy are zeroed. There is no dependence on $I$ when choosing the copy for a column.

The resulting nonnegative table is one at disjoint pairs and at most $`(1-\rho)^h\le(1+h\rho)^{-1}=1/2`$ at single hits. Apply [Sinha, (1.1) and Theorem 1.3](https://eccc.weizmann.ac.il/report/2017/185/download/#page=4) with universe size $r$ and fixed gap $1/2$. Take $`a=\lfloor\theta r\rfloor`$ with an absolute positive $`\theta\lt1/2`$ sufficiently small that $`3\cdot1000^8/\log(1/\theta)\le(1/2)^8`$. The theorem gives a binomial lower bound with lower index proportional to $a$ up to rounding. Its logarithm is $`\Omega(r)`$. This proves (2), even if different facets have unrelated polynomials and margins. For $b$ at most polynomial in $r$, the logarithm of the left side is at most $`O(D\log r)`$.

The [previous use of the lopsided estimate](leaves.md#one-polyhedron-has-a-large-slack-table) required admission by a leaf polyhedron. Here the rows are actual strict exposures, and the restriction is on the functional dependence of a **signed sum**. [GROUP's separate sparse result](../om-group/sparse.md) deals with an average gap. Only the published fixed-gap theorem is used here. The local comparison premise supplies the sign refinement, not the rank bound. In the exact criterion of section 1 the sum can depend arbitrarily on both indices, so this argument cannot rule out a polynomial shrink.

## Checked scope

[Exact arithmetic](signed.py) checks 195,320 possible profiles of the other word against the tight layer, 552 distinct singleton rows before the generic perturbation and 565,248 of their readings. It also checks 128 rational interpolation grids through degree 32, and 1,083 signed rectangle identities. [Signed.lean](Signed.lean) checks the local rectangle calculation, summing the corrections, Bernoulli estimates, the neighbor iteration, the existence of an oriented adjacent gap **given** the interpolation identity and coefficient bound, and amplification to a half. Seven trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound`. Lagrange interpolation, incidence of the marked facets, transfer, multinomial count and table assembly are hand arguments. Sinha's theorem and the comparison premise are external. No independent verdict or priority claim.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/signed.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Signed.lean")
```
