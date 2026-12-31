# Independent bound for the grouped slacks

Assume the statement of `ud-check`. With natural logarithms I obtain

```math
\boxed{\ln(Lb+1)\ \ge\ \frac{k}{8\rho}.}                                      \qquad (1)
```

In particular $`Lb+1\ge2^{k/(8\rho)}`$. The following proof was derived before reading the parent. It uses the disjointness pattern and the information method of [Braun and Pokutta, ECCC TR13-056 revision 5, Theorems 4.1 and 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14). Their Theorem 4.4 gives the requested base-two inequality for a uniform shift. I use an entropy estimate on four entries and induction on the number of coordinates. This gives (1) without a uniform shift or any appeal to a rank lower bound. I make no priority claim.

## From supports to products

In a group write the lift as $`Fy\le g`$, $`Hy=d`$ with affine output $`Py+p`$. Pick a feasible preimage $`y_B`$ of each given point once for the whole group. For a row of price $w$, support $h$ and scale $`\lambda\gt0`$, the lifted objective is bounded and attains $h$, even with unbounded fibers. Finite-dimensional LP duality gives $`u\ge0`$ and unrestricted $v$ with

```math
F^\top u+H^\top v=P^\top w,\qquad
g^\top u+d^\top v+w^\top p=h.
```

The normalized support slack is $`(u/\lambda)^\top(g-Fy_B)`$. Equality multipliers disappear, and tightness leaves no additive constant. The maximizer used to justify tightness may be elsewhere in the lift. Pad the factors with zeros up to width $b$.

Use a separate block of $b$ slots for each group, setting the row vector to zero in other blocks. The column vector at $B$ holds all groups' factors for that label. Divide each nonempty row vector by $`1+\delta_A`$. Adjoin one slot with column value one and row value one exactly at the empty row. Set the empty row to zero in all other slots. For $`r=Lb+1`$ the resulting vectors

```math
P(A,B)_i=f_i(A)g_i(B)\ge0,\qquad i\in[r],
```

have total mass one at disjoint pairs. At singleton intersections the mass is

```math
\frac{\delta_A}{1+\delta_A}=1-\frac{1}{1+\delta_A}\le1-\frac1\rho.
```

All other masses may be any nonnegative numbers. This remains valid for $`\rho=1`$ and for a different polytope in each group. For $`k=0`$ (1) is immediate. Otherwise $`L\ge1`$.

### Direct check of the support step

[Support.lean](Support.lean) avoids invoking duality. Fix a maximizer $z$ of the composed linear objective, with the positive row scale already divided out. Write $s$ for its vector of objective slacks on the columns. Retain only the inequalities tight at $z$ for which the vector $`p_i=(g_i-F_i y_B)_B`$ is nonzero. For every signed vector $v$,

```math
\big(\forall i,\ v\cdot p_i\ge0\big)\ \Longrightarrow\ v\cdot s\ge0.
```

Indeed $`\sum_B v_B(y_B-z)`$ is a feasible direction for a sufficiently small positive step. All equations persist. Tight inequalities omitted above have zero change, and the finitely many other inequalities have room at $z$. Optimality gives the implication.

To see why it suffices, remove one retained vector $p$ and let $C$ be the cone of tests passing the others. Take

```math
\mu=\inf_{v\in C,\ v\cdot p\gt0}\frac{v\cdot s}{v\cdot p}.
```

The all-ones vector qualifies and all ratios are nonnegative. Then $`u\cdot(s-\mu p)\ge0`$ for every $`u\in C`$. Only $`u\cdot p\lt0`$ needs checking. For any eligible $v$ use the test $`(v\cdot p)u-(u\cdot p)v`$, which pairs to zero with $p$. It forces $`(u\cdot s)/(u\cdot p)`$ below every defining ratio. Induction gives a nonnegative expansion of $`s-\mu p`$ on the remaining vectors. With no vectors, both signs of each coordinate test force zero. This proves the factor count on all selected columns at once.

## One product and four entries

Write $`h(p)=-p\ln p`$ with $`h(0)=0`$, and $`J(p,q)=h((p+q)/2)-(h(p)+h(q))/2`$. For four nonnegative numbers with $`xy=az`$ I claim

```math
4\big(J(a,x)+J(a,y)\big)\ \ge\ x+y-a-z.                                  \qquad (2)
```

The key estimate, for $`t=(p-q)/(p+q)`$ when the denominator is positive, is

```math
J(p,q)\ \ge\ \frac{p+q}{24}(6t^2+t^4).                                  \qquad (3)
```

Subtract $`t+t^2/2-t^3/6+t^4/12-t^5/20`$ from $`(1+t)\ln(1+t)`$. The difference and its first derivative vanish at zero and its second derivative is $`t^4/(1+t)\ge0`$ for $`t\gt-1`$. At $`t=-1`$ the inequality follows directly. Apply it at $t$ and $`-t`$, add, and multiply by $`(p+q)/4`$. This proves (3), with zero contribution at a double zero.

If $`a=0`$ then $`J(0,x)\ge7x/24`$ and likewise for $y$. If $`a\gt0`$ and $`(x-a)(y-a)\ge0`$, then $`a(x+y-a-z)\le0`$. In the remaining case exchange $x$ and $y$ if needed so $`x\ge a\ge y`$. Put

```math
u=\frac{x-a}{x+a},\quad v=\frac{a-y}{a+y},\quad d=(1-u)(1+v).
```

Here $`0\le u\lt1`$, $`0\le v\le1`$ and $`d(x+y-a-z)=4auv`$. Multiply (2) by $d$ and use (3). It suffices to show

```math
\begin{aligned}
S&=(1+v)(6u^2+u^4)+(1-u)(6v^2+v^4)-12uv\\[0pt]
 &=6(u-v)^2+6uv(u-v)+(1+v)u^4+(1-u)v^4\ge0.
\end{aligned}
```

For $`u\ge v`$ all terms on the second line are nonnegative. For $`u\le v`$ use

```math
S=\frac32(2(u-v)+uv)^2+\frac12(2u^2-v^2)^2+
\frac12v^2(u-v)^2+(1-v)u(v^3-u^3).
```

## Eliminate one coordinate

For a probability vector $p$ write $`H(p)=\sum_i h(p_i)`$. Let $`V(P)`$ be the mean of $`H(P(A,B))`$ when each coordinate independently takes values $`00,10,01`$ with probabilities $`1/2,1/4,1/4`$. This auxiliary averaging makes no random choices in the lift.

Fix the other coordinates at a disjoint input. Write $`a,x,y,z`$ for the vectors at $`00,10,01,11`$ in the first coordinate. Each slot satisfies (2). The masses are $`1,1,1`$ and at most $`1-\epsilon`$ respectively, with $`\epsilon=1/\rho`$. Summing (2) gives

```math
\frac{H((a+x)/2)+H((a+y)/2)}{2}
\ \ge\ \frac{2H(a)+H(x)+H(y)}4+\frac{\epsilon}{8}.
```

On **all** remaining inputs form two smaller tables with entries $`(a+x)/2`$ and $`(a+y)/2`$. Each averages just one side of each product, fixing the opposite bit at zero. Thus the product property, width and both mass conditions survive. A remaining singleton gets averaged with another singleton. No entry with two hits enters that average. Consequently

```math
V(P)+\epsilon/8\le\big(V(P_{\rm left})+V(P_{\rm right})\big)/2 .
```

At zero coordinates the entropy is at most $`\ln r`$. Induction gives $`V(P)+k\epsilon/8\le\ln r`$, proving (1) since $`V(P)\ge0`$.

## What this proves

For $`D=n(n+1)/2`$, it suffices to have the grouped witness with $`k\ge8\rho\ln(LD^{3/2})`$. Then $`L(b+1)\ge Lb+1\ge LD^{3/2}`$. With $`\rho=2`$ this needs $`\lceil24\ln D\rceil`$ coordinates for one group, or $`\lceil40\ln D\rceil`$ for up to $D$ groups. The original base-two choices also suffice. The computation does not use $Q$ or its inequality count. Obtaining that witness is a separate requirement.

[Entropy.lean](Entropy.lean) proves (3), (2), the vector inequality, the entropy bound and the induction. `Groups.combined` implements the row scaling, block assignment and one extra slot. `Groups.log_width` and `Groups.grouped` give (1) and the requested exponential bound.

[Support.lean](Support.lean) proves the direct support argument and combines both results in `DisjointCheck.lifted`. Its input has one real vector space per group, $b$ linear inequalities, feasible columns, attained maxima, normalized linear prices, and the stated values at zero and one hit. To instantiate it, parametrize the free equations by translating their solution space to a vector space. Drop the constant from each affine objective, divide its linear part by the row scale, choose lifts of projected maximizers, and pad with trivial inequalities. Use any group, zero price, zero shift and a feasible point for the unused empty mask. This translation, the numerical thresholds and the existence of any proposed geometric witness are outside the theorem. No external rank formalization is imported.

Replay from the checkout root with the adjacent math build.

```sh
d=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check
(
  set -eu
  d="$PWD/$d"
  cd lean
  out=$(mktemp -d)
  trap 'if test -f "$out/Entropy.olean"; then unlink "$out/Entropy.olean"; fi; rmdir "$out"' EXIT
  export LEAN_PATH="$out:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  check_lean() {
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$d" "$@"
  }
  check_lean -o "$out/Entropy.olean" "$d/Entropy.lean"
  check_lean "$d/Support.lean"
  check_lean "$d/Segments.lean"
)
```

All eleven `#print axioms` outputs for the bound and all three for the [adverse control](control.md) listed only `propext`, `Classical.choice` and `Quot.sound`.
