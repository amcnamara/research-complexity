# Which side pays for the selected gates

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author deduction from [the selector table](selectors.md) at `f0811a00c`. In the same direct known-winner geometry, the restriction to two selector bits can be eliminated by keeping the three arguments separate. There is also an equivalent matrix test with **arbitrary** nonnegative factors.

Use $`D(u,z,t)=(x(z,t)-c_u)^2`$ of [equation (1)](selectors.md#1-statement), with marked facet $u$, chosen winner pattern $z$ and gate selector $t$. Put $`f_u=\mathbf1_{F_u}`$, where $`F_u`$ is the set of gates forced at the facet. Let $a$ be the minimum intermediate lift cost, $g$ the number of gates and $`P=\binom g2`$. Use the same premise that every required pattern avoids every marked face.

For each of the following prices subtract one positive common constant from every entry, allowing any such constant leaving the array nonnegative. Minimize over this shift and use nonnegative factors throughout.

* $R$ is the nonnegative tensor rank, counting products $`A(u)B(z)C(t)`$.
* $`R_z`$ is the matrix width on rows $`(u,t)`$ against $z$.
* $`R_*`$ is the matrix width on just the rows $`(u,f_u)`$ against $z$.
* $`R_t`$ is the matrix width on rows $`(u,z)`$ against $t$.

Then

```math
 \begin{aligned}
       a-6g-4P&\le R_*\le R_z\le R\le a+12g+36P+1,\\[0pt]
       R_t&\le 1+6g+36P .
 \end{aligned}                                                       \qquad (1)
```

In particular the first line gives three equivalent polynomial decisions, including the restricted row list without any constraint on the functions in the factors. The second line holds even at shift one.

## Proof

In [the forward calculation](selectors.md#2-from-any-intermediate-body-to-the-table) the shifted mismatch matrix costs at most $a+6g+1$ products independent of $t$. For $D-M$, split the $3g$ single terms and $9P$ pair terms further according to the values of their one or two selector bits, respectively. This costs at most $6g+36P$ products of the three separate arguments. Equivalently, for a factor depending on $z$ and a local assignment $`t|_S`$, sum its value at each possible assignment times the indicator of that assignment in $t$. This proves the tensor upper bound. Joining the two row arguments and then restricting rows can only decrease width at the given shift.

Now use any shifted factorization of width $`R_*`$ as $`\sum_\nu A_\nu(u)B_\nu(z)`$. In [the reverse proof](selectors.md#3-from-the-table-to-one-common-lift) keep the fractional pattern $p$ and the same four inequalities per pair. Use **one** nonnegative variable $`v_\nu`$ per product. Impose one equation per marked facet,

```math
 Y_{f_u}-2c_u X_{f_u}+c_u^2-\epsilon
                        =\sum_\nu A_\nu(u)v_\nu .
```

Here $`X_t,Y_t`$ are the affine forms of that proof. Each required $z$ can use $`v_\nu=B_\nu(z)`$. At a contact the pair constraints force the two forms to be $`c_u,c_u^2`$. The contradiction needs only this single row for the mark. Thus the bill is $`R_*+2g+4P`$ in the cube and at most another $4g$ for the physical transfer. That transfer preserves a single dilation on all extra points, all words and the joint outer payment including every deficit.

Finally $`D-1=(D-M)+(M-1)`$ with $`M\ge1`$ integral. Against $t$ the last term costs one factor and the first already has the displayed tensor payment. This proves the second line.

The other grouping, **rows $u$ against $`(z,t)`$**, has ordinary rank at most three. Its shifted nonnegative rank is at most $R$. An unrestricted column function of $`(z,t)`$ need not come with a cheap simultaneous representation across selectors. The reverse proof uses the same column at $z$ for all facets. No converse for that grouping is proved. No bound here separates polynomial from superpolynomial cost for $a$.

## Checks and scope

[Tensor.lean](Tensor.lean) verifies the finite selector split, restriction to the indicated rows, the strict contact contradiction and the shift-one identity with signs. All four trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound` or a subset. [The expansion and exact checks](selectors.md#5-comparison-and-verification) apply unchanged, in particular the cases with fractional omitted gates. Rank assembly, incidence, counting and physical transfer remain hand arguments. This is a regrouping of those same finite factors on the assigned model. No independent review or priority claim.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/selectors.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Tensor.lean")
```
