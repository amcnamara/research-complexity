# Coefficients shared by arbitrary subsets of queries

The [menu test](shared.md) charges a real parameter once for the entire dictionary or separately on each changed reading. There is a stronger accounting when intermediate bases or elimination coefficients are reused on some of the lists. A real may be used arbitrarily many times on each such list.

## A bound by frequencies

Fix the same finite rational formulas before choosing the masks. In each formula allow slots for named real constants, and as before up to $k$ additional free reals per **final** reading. After seeing the masks choose any pool of named reals and for each query an arbitrary set $`I_a`$ of the names available there. A name has the same value wherever used. Slots can use any available names in any order, including repetitions. Availability may be chosen just by looking at which constants the proposed changes actually use. Neither these sets nor their frequencies need be predicted in advance.

For the uniform grid and maximum available block frequency $`\pi`$ put

```math
 p_i=\Pr[i\in I_a],\qquad H=\sum_i\min(p_i,\pi).
```

Replace the extra term (23) in the [overlap bound](obstruction.md) and the last term in [the simultaneous conclusion (27)](escape.md) by

```math
                    16H\left(\frac1r+\frac1{3h}\right).           \qquad (29)
```

This applies even if one coefficient controls every operation in a dense sequence of changes on all lists where it occurs. In (27) the sets of allowed lines use the chosen pools, and the supremum over subspaces is taken **after** these choices. The estimate is uniform over the choices. The number of names may be arbitrary and finite. The formulas, including the finite bound on their number of slots at this size, still precede mask choice.

For example the earlier shared tuple costs at most $`\pi g`$, even if every parameter is used everywhere. A new tuple of $`f_a`$ arbitrary reals on each query costs at most $`\mathbb E f_a`$, irrespective of the number of changed readings using it. One can use both resources and split others across intermediate frequencies. On the [cubic example](addresses.md), (29) is $`o(u)`$ for $`H=o(uh)`$ with $`r\ge2h`$. This permits even $`o(u^2/\log_2^8 u)`$ extra real parameters per query on average.

## Proof

In the limiting contradiction from [the dense proof](shared.md), discard unused names. The right sides are already sufficient when (29) is at least $u$. Otherwise the number of used names is bounded at fixed size, since each contributes at least $`K^{-u}`$ to $H$. Indeed at least one block is used on at least one query. Relabel and pass to a subsequence fixing the incidence sets, the available blocks and all discrete choices for the independent columns used in the proof. The subsets may vary arbitrarily before passage to this subsequence.

Call the $g$ names with $`p_i\ge\pi`$ common. Write $`f_a`$ for the number of other names in $`I_a`$. Then

```math
                      \pi g+\mathbb E f_a=H .
```

Use the field of finite limits (25) **only** for the common names. For the $b$ diverging columns of one query, the projector onto their coefficient span before the common map is rational in the common tuple and at most $`kb+f_a`$ local variables. This counts each other available name once, even if it occurs in every column. By the bounded-degree dependence argument following (25), the limiting plane has a basis costing at most $`kb+f_a`$ parameters over that field. This allows duplicating the same less frequent parameter as a new variable on each of its queries. It does not require independence of those variables.

With $`p=\mathrm{rank}(W_A X)`$ and $`\ell_a\le r/4`$, the two rank counts following (26) now give

```math
 \begin{aligned}\space
 p&\ge b/4-(\Delta_W(A)+f_a)/(3h),\\[0pt]\space
 \Delta_M(A)&\ge rb/16-r\ell_a-r(\Delta_W(A)+f_a)/(3h)-f_a .\space
 \end{aligned}
```

Thus by (26) the increase in (7) is at most (29). All other arguments of (2) and (27) are unchanged. In particular the volume basis in (27) may use the same names in different slots on each basis vector.

## A cost even with unrestricted extra readings

Take any $`V_a`$ and any positive weighted sum $`G_a`$ of unit line projectors inside $`V_a`$, with mean squared Frobenius distance $`o(u)`$ to $`P_{V_a}`$. Split the sum into lines allowed with the chosen pools and all other lines, of total weight $`w_a`$ for the latter. Use $`\eta=u^{-6}`$. On the cubic example with $`\dim\ker T=o(D)`$, $`L=o(u)`$, $`\pi=o(1/u)`$ and $`r=\max(2h,\lceil\sqrt{u(L+1)}\rceil)`$, we obtain

```math
 \mathbb E w_a +16H\left(\frac1r+\frac1{3h}\right)\space
       \ \ge\ \mathbb E d_a(V_a)-o(u).                            \qquad (30)
```

In fact take a subspace of the witness in (27) of dimension $`l=\min(j_a(V_a),d_a(V_a))`$ with projector $Q$. With $`e_a=\|P_{V_a}-G_a\|_F^2`$, Cauchy–Schwarz and the definition of the witness give

```math
        l-\sqrt{u e_a}\le\mathrm{tr}(QG_a)\space
                   \le w_a+\eta^2\mathrm{tr}(G_a).
```

The mean trace is at most $`D+\sqrt{D\,\mathbb E e_a}`$. Average, using (27) with (29), to prove (30). Thus a positive mean output fraction needs either order $`uh`$ in the frequency charge or order $u$ in weight on other lines, in the sense of the sum (30). Unequal weights and an arbitrary number of exceptions of small total weight do not remove the obstruction.

There is no charge for coefficients in the sprint model. For example a full inverse for the auxiliary block and the signal mask coefficients can be shared by all users of that block. Charging $`O(h^2)`$ numbers per active block gives an upper estimate $`O(sh)`$ on $H$ at signal cost $s$. This exceeds the tested scale when $`s/u`$ grows. The exact change in [the address proof](addresses.md#exact-escape-and-scope) remains available without any change of joint cost. Equations (29) and (30) are hand deductions with no new formal premises.
