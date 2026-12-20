# Independent check of linear supports by dyadic powers

CHECK · `j20-check-linear-support` · start `4efc4f67e` · 20 December 2026. [DEPEND](j20-depend-linear-support.md) `b9ff2916a` (3)–(6). Earlier exposure to [the triple calculation](j20-check-parity-rate.md) `ceda5fc9f` on `a55a81045`. I froze projected-coset conditioning, leakage and the order of torus limits before reading.

**Confirmed.** Take a binary linear subspace $C$ and target uniform on $`C^n`$. For the augmented totally unimodular presentations in (5), the limiting private fixed-message cost per copy at every fixed TV tolerance in $`(0,1)`$ is $`\log_2(|C|/U(C))`$ bits. The decoder given its label can use one visible quadratic component in closure, with arbitrary couplings including across all copies. Private randomness, exact specification and computation are free. No seed or auxiliary site is used. The verification below also gives the stated single growing torus limit. The assertion $`F(C)\le U(C)`$ for the square-root test fails already for ten-bit even parity.

## A direct power inequality

Write $`C[s]`$ for the shortened space on the support of a mask $s$, keeping only words supported there. Use the recursion of the parent, including both constant masks whenever legal. Set $`V_0(C)=|C|`$ and

```math
 V_{k+1}(C)^2=\sum_{s\in C} V_k(C[s])V_k(C[\bar s]).
```

Here $`\bar s`$ is the complementary coordinate set. Starting values multiply on direct sums and so does each iterate by factoring the sum. Both shortened spaces jointly inject into the parent by disjoint addition. This proves $`V_1\le V_0`$, and order preservation proves monotonicity in depth. The empty mask keeps every iterate at least one. At a fixed space, continuity gives a positive limit $U$. The empty ground set stays at one. On other ground sets only the empty and possibly full masks use the original space again. The equation for its limit is $`u^2=\beta u+c`$ with $`\beta\in\{1,2\}`$ and $`c\ge0`$ determined by smaller sets. The positive root is unique. This argument has no uniform convergence assertion.

For every positive quadratic law $q$, and $`t=2^{-k}`$, I get

```math
 Z_t(C,q)=\sum_{x\in C}q(x)^{1-t}\le V_k(C)^t . \qquad (A)
```

The same estimate applies to any affine translate by flipping the coordinates of the law. At $`t=1`$ it is equality. For the next step put $`u=t/2`$. Squaring $`Z_u`$ and grouping ordered pairs by their difference $s$ gives

```math
 Z_u(C,q)^2=\sum_{s\in C} p_s^{1-u} Z_u(C,q_s),
 \qquad p_s=\sum_x q(x)q(x\oplus s),\qquad  q_s(x)=q(x)q(x\oplus s)/p_s.
```

The sum for $`p_s`$ is over **every** word. The spin expansion cancels pairs joining the two sides of the mask, so $`q_s=q_L q_R`$ with quadratic factors. Cosets of $`C[s]\oplus C[\bar s]`$ within $C$ are Cartesian products $`L_j\times R_j`$. Both projection lists are disjoint since coinciding on one side leaves a legal difference supported on the other.

On each left class Cauchy gives

```math
 \left(\sum_{x\in L_j}q_L(x)^{1-u}\right)^2
 \le q_L(L_j)\sum_{x\in L_j}q_L(x)^{1-t}
 \le q_L(L_j)V_k(C[s])^t.
```

Here the induction uses the **original** factor $`q_L`$ on a translated legal set. Conditioning it on $`L_j`$ could destroy its degree bound. Multiply by the analogous right estimate and sum the unsquared products. The sum of $`\sqrt{q_L(L_j)q_R(R_j)}`$ is at most one by disjointness. Thus $`Z_u(C,q_s)\le[V_k(C[s])V_k(C[\bar s])]^u`$. Hölder on the masks using $`\sum_{s\in C}p_s\le1`$ gives $`Z_u(C,q)^2\le V_{k+1}(C)^{2u}`$, proving (A). Continuity handles limit laws for $`k\ge1`$.

For a law $R$ supported in $C$, Jensen applied to $`q^{1-t}/R`$ on positive cells of $R$ now gives, with base-two logs,

```math
 tH(R)-(1-t)D(R\Vert q)\le\log_2 Z_t(C,q)\le t\log_2 V_k(C).
```

Use this for finite divergence, and use cardinality at depth zero. This recovers exactly the entropy penalty in (3). For a uniform legal maximizer set the scaled-score limit law has zero divergence to itself, so its size is at most $`U(C)`$.

## Whole-law overlap

Let the output be a mixture of $M$ allowed components. Fixed messages implement any such weights and select at most one component per label. Bound each pointwise minimum by the target probability to power $t$ times the output probability to power $`1-t`$. Subadditivity, (A) on the whole space of copies, and concavity on the weights give directly

```math
 1-\mathrm{TV}\le \left[M (V_k(C)/|C|)^n\right]^t .
```

This also bypasses possible zero posterior weights. Choose depth after the rate gap and **before** growing the number of copies. A rate strictly below $`\log_2(|C|/U(C))`$ forces exponential overlap decay. The upper uses a maximal legal quadratic face of size $f$. Its product translates uniformly by elements of $`C^n`$ are still components. At a legal word the likelihood ratio to uniform is either zero or $`(|C|/f)^n`$ with mean one. Averaging $M$ independent translations gives expected TV at most $`\tfrac12\sqrt{((|C|/f)^n-1)/M}`$. Fix the list. Thus $`f=U(C)`$ suffices for equality at fixed TV.

## Balance check and the failed shortcut

In the parent's presentation append to the binary constraint matrix its column sum modulo two. For any column subset of the totally unimodular lift with even row sums, its half-sum is integral. The box-constrained preimage of this vector contains the half vector. Fractional coordinates at any vertex would correspond to independent columns, for a dependence allows two opposite perturbations. An invertible minor on those columns then forces integrality after subtracting the integral coordinates. This gives a balanced signing and global reversal permits fixing the boundary sign.

Record changes from one such signing on the free columns. Subtracting the balance equations and dividing by two before reducing modulo two proves legality. Every balanced signing occurs as a maximizer of the negative squared norm of the signed sum, a quadratic score. In any ordered pair the restrictions to the changed and unchanged columns both balance by subtraction and addition. Conversely independently balanced restrictions give exactly one ordered pair by reversal on the changed columns. Thus the count obeys the same square recursion. The fixed boundary belongs to the unchanged side, and if all free columns can change then this boundary alone is even, hence zero by the minor condition. With no free columns the count is one. This proves the positive-root identification in (5).

[Csikvári and Imolay v5, Theorem 1.1](https://arxiv.org/pdf/1905.06678v5#page=2) already give the graph convolution for Eulerian orientations. The transfer here charges arbitrary quadratic mixtures including leakage. On ten parity bits the balanced count is $`\binom{10}{5}=252`$, while full-cube uniform gives squared legal amplitude sum $`512^2/1024=256`$. At depth one (A) uses $`V_1`$. Substituting the limiting $U$ there would be false.

## Growing torus

For the even square torus of side $L$, free bits off a spanning tree count $`2^{L^2+1}`$ legal sets. Its oriented incidence matrix is totally unimodular by expanding a sparse column or using the zero row sum of column entries, with zero boundary column. The balanced count is the Eulerian orientation count $`N_L`$.

[Gangloff v5, Theorem 1 and Definition 1](https://arxiv.org/pdf/1902.09274v5#page=2) give the base-two entropy $`h=\tfrac32\log_2(4/3)`$ of square ice. The periodic count is bounded above by the globally admissible pattern count. In side $m$ squares pin all $`4m`$ boundary incidences to the most frequent pattern. Four independent squares in this class glue into a periodic square of side $`2m`$ after reflecting the right and bottom copies in the corresponding axes and reversing all arrows once per reflection. Indeed a reflection exchanges the two boundary sides, and reversal complements the incidence bit, so opposite stubs agree as one oriented edge. This works at both periodic seams and is reversible. The log loss is at most $`16m`$ before division by $`4m^2`$. Thus $`\log_2 N_L/L^2\to h`$ for even sides. The translation construction gives the upper rate.

For the lower keep an even tile side $`m\ge4`$ fixed. Leave only internal edges of $`a=\lfloor L/m\rfloor^2`$ disjoint tiles free. There are $`p=2L^2-2m(m-1)a`$ pinned bits. Conditional on each pin assignment the proposal remains quadratic because actual coordinates are fixed. Every nonempty legal section translates to a product of open tile cycle spaces, each embeddable into the torus of side $m$ with wrap bits pinned to zero in closure. Apply (A) on that ambient product and sum over assignments of mass $`u_j`$ using $`\sum_j u_j^{1-t}\le 2^{pt}`$. The per-component power sum is at most $`2^{pt}V_k(C_m)^{at}`$. The same overlap argument therefore charges at least

```math
 \log_2 M\ge L^2+1-p-a\log_2 V_k(C_m)-2^k\log_2(1/(1-\epsilon))
```

at any fixed error $`\epsilon\in(0,1)`$. Divide by $`L^2`$ and send $L$ to infinity first, then $k$, then $m$. The pin cost per vertex first tends to $`2/m`$. This gives $`1-h`$ bits per vertex as claimed. No statement about arbitrary growing spaces follows.

## Checks

[Python](j20-check-linear-support.py) checks 36 dyadic inequalities by integers against a downward-rounded recursion at depths one through four, and 306 distinct periodic assemblies from side-two squares. [Lean](j20-check-linear-support.lean) checks the class Cauchy step, entropy arithmetic and the length-ten test. Run `python3.13 -B metrics/information-dec20b/j20-check-linear-support.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute file. Only standard axioms occur. Parent checks replayed. Dyadic induction, geometry of the support, the external entropy input and limiting transfers are hand arguments. No weighted or priority claim.
