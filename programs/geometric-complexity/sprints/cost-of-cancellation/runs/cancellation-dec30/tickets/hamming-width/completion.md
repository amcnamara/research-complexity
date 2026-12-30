# Completing the supports and pricing their Boolean outputs

WILD · [Slack](../../../../../../OBLIGATIONS.md) · Author comparison

The cost of the exact distance equations in [the finite test (3)](../../reports/2026-12-30-075327-hamming.md) at `ff6899888e36814958d2dd2fe5b50cc579904cb4` can be isolated as the cost of **one** linear formulation computing an admissible vector of Boolean outputs. The outputs need only complete the support restrictions of the signed maps. Moreover, at most $2tp$ extra coordinates suffice to avoid every factor vanishing on both sides of any tuple. No symmetry, arithmetic grid or lower bound on the size of a positive entry is assumed.

## Three costs

Let $N=tp$ and identify binary $t$ by $p$ matrices with the $N$-cube. Write $`M_A X=AX`$ for $p$ by $q$ real matrices $X$. In common vector coordinates $`M_A`$ consists of $q$ copies of $A$. Put $`d(A,B)=\sum_i |A_i-B_i|`$ with $i$ now enumerating the $N$ bits. Let $s$ be the minimum number of slots in

```math
 \begin{aligned}
 f_A^\top g_B &=d(A,B), & V_B^\top U_A &= M_A-M_B,\\[0pt]
 f_{A\ell},g_{A\ell}&\ge0, &
 f_{A\ell}=0 &\ \Longrightarrow\ U_{A\ell}=0,\qquad
 g_{A\ell}=0\ \Longrightarrow\ V_{A\ell}=0 .
 \end{aligned}                                                     \qquad (6)
```

Here $`U_{A\ell},V_{A\ell}`$ are the rows in slot $`\ell`$, of lengths $pq,tq$. Every equality uses the same factors on **all ordered pairs**. Diagonal zeros imply $`f_{A\ell}g_{A\ell}=0`$. Call the supports complete if $`f_{A\ell}+g_{A\ell}\gt0`$ everywhere. Write $`s_c`$ for the minimum with this extra requirement.

Alternatively choose $m$ signed slots satisfying just the map equality and a Boolean vector $C(A)$ of length $m$ with

```math
 U_{A\ell}\ne0\ \Longrightarrow\ C_\ell(A)=1,\qquad
 V_{A\ell}\ne0\ \Longrightarrow\ C_\ell(A)=0 .                       \qquad (7)
```

Write $E(C)$ for the least number of inequalities of a real polyhedron projecting into the input-output box $`[0,1]^{N+m}`$ with **exactly** the singleton output $C(A)$ at each binary input $A$. Equations and extra dimensions are free. The auxiliary fiber need not be integral, bounded or unique. Charge any bounds used. Define also

```math
 W(C)=\min_{\delta\gt0}\ \mathrm{rank}_+
 \big(d(A,B)-\delta\,d(C(A),C(B))\big)_{A,B} ,
```

using only nonnegative matrices. This is finite by taking a small positive $`\delta`$. Put $`b=\min(m+E(C))`$ and $`w=\min(m+W(C))`$ over all data in (7). Then

```math
 \boxed{\quad s\le s_c\le s+2N,\qquad
 s\le b\le5s+4N,\qquad s\le 2w,\quad w\le5s+4N .\quad}              \qquad (8)
```

In particular these are constant-factor comparisons, since $`s\ge N+1`$ by ordinary rank of distance. In sign coding its pairings have the constant and the $N$ independent singleton characters with nonzero coefficients. Also $`s\ge q(t+p)`$ by ordinary rank of the block array $`M_A-M_B`$. Indeed the column inputs $`(X,M_A X)`$ span the whole direct sum by taking zero and single-bit matrices $A$, and similarly for $`(-M_B^\top Y,Y)`$ on the other side.

The [earlier comparison for a prescribed output](https://github.com/amcnamara/research-complexity/blob/4d94636c023e267f8c3f582a5a15621a51f85395/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-linear/result.md) proves $`W(C)\le E(C)\le W(C)+2(N+m)`$. The extra issue here is extracting an admissible output family jointly from *partial* supports, including when both maps vanish. Reading the arbitrary zeros in a given preimage as forced zeros would be invalid.

## A common choice at every tie

For a polyhedron with inequality slacks $`S_i`$ and a nonempty optimal face $F$ for an affine loss $L$ of minimum zero, one can choose a point in $F$ and a dual certificate $`L=\sum_i w_i S_i`$ modulo the equations such that each slack or its multiplier is positive. Moreover **every** optimal point and every such dual certificate are complementary. This is [LP strict complementarity, Theorem 1](https://web.stanford.edu/class/msande314/lecture05.pdf#page=3).

Here is a direct justification for this setting. Average points in $F$ witnessing positivity of each slack that can be positive there. For each other slack $`S_i`$, there is some $`\epsilon_i\gt0`$ with $`L\ge\epsilon_i S_i`$ throughout the polyhedron. In fact the projection onto $`(L,S_i)`$ is a polyhedron in the nonnegative quadrant with no point $(0,v)$ for $`v\gt0`$, contains the origin and has no vertical upward ray. Its finitely many vertex and ray slopes therefore give a finite upper bound on $`S_i/L`$ for $`L\gt0`$. Affine Farkas for $`L-\epsilon_i S_i`$ gives a nonnegative slack combination, the possible constant being zero by evaluation on $F$. Add back $`\epsilon_i S_i`$ and average these certificates. If none are needed just take any optimal certificate. Complementarity of any pair follows by evaluation of the nonnegative sum at a zero.

## From distance to one forced vector of bits

Start with (6). Introduce $`x\in[0,1]^N`$ and $`z\in\mathbb R_+^s`$ and impose the equations

```math
 g_B^\top z=h(x,B)\quad\text{for all binary }B,\qquad
 h(x,B)=\sum_{i:B_i=0}x_i+\sum_{i:B_i=1}(1-x_i).
```

This lift has $a=s+2N$ slacks $`S(x,z)=(z,x,{\bf1}-x)`$. At each $B$ the loss $h(x,B)$ has minimum zero and optimal face exactly the fiber over $B$. The original $`f_B`$ lifts $B$, and $`(g_B,0,0)`$ is a dual certificate. The preceding choice at every tuple yields $a$-vectors of primal slacks and dual multipliers, with complementary supports, giving **exact** Hamming distance by evaluation. Every positive entry of the old $f$ or $g$ stays positive on its own side. Indeed it forces the opposite entry to vanish for every certificate or every optimal point, respectively. Keep the old maps with zero rows appended. This proves the assertion about $`s_c`$.

For each original slot $`\ell`$, let $`C_\ell(B)`$ be one when its new primal slack is positive and zero otherwise. This completion satisfies (7). To force all those bits by one polyhedron, add $`w\ge0`$ of length $a$ with the affine identity

```math
 \sum_{i=1}^{a} w_i S_i(u,v)
   =\sum_j (x_j+u_j-2x_ju_j)
   \quad\text{on the affine space of the original equations in }(u,v).
                                                                    \qquad (9)
```

Use the $N$ input bits as the index range for $j$. These are **linear equations** in $(w,x)$ by matching a constant and direction coefficients on a fixed affine space. The test variables $(u,v)$ are not lift variables. At $x=B$ these are exactly the required dual identities.

Pick $`\gamma\gt0`$ below every positive entry in the finitely many chosen pairs. For each original slot require

```math
 0\le y_\ell\le1,\qquad z_\ell\ge\gamma y_\ell,\qquad
 w_\ell\ge\gamma(1-y_\ell).
```

At a binary input the chosen pair admits $y=C(B)$. Every other feasible pair forces the same output because one specified side vanishes for **all** optima there. Nonnegativity of $`z_\ell,w_\ell`$ is already implied. Thus $`E(C)\le4s+4N`$ with the original input bounds and the other dual coordinates. This proves the upper bounds in (8) using $`W(C)\le E(C)`$. It also directly explains which joint Boolean cost an attempted lower bound would have to charge.

## Returning from the Boolean output

Given (7) and a lift computing $C$, add $m$ redundant inequalities $`y_\ell\ge0`$. For each $B$ use the same strict choice for $h(x,B)$ on this lift. At $`C_\ell(B)=0`$ the added slack vanishes on the entire optimal face, hence its multiplier is positive. At $`C_\ell(A)=1`$ the added primal slack is one. Put the signed maps on just the added coordinates. Cross evaluation now gives (6), proving even $`s_c\le b`$.

Starting with $W(C)$, add the distance of the output bits times $`\delta`$ using $2m$ oriented products. At $`\ell`$ the orientation $`C_\ell(A)=1,C_\ell(B)=0`$ permits the original two signed rows, including their full dependence on their respective tuples. This proves $`s\le2w`$.

We record a useful strengthening. For any lift computing $C$ with $e$ inequalities, one may use **complete supports also in the remainder** after paying a sufficiently small common $`\delta`$ times output distance. Indeed the projected polytope is bounded. For every binary $B$ the loss

```math
 h(x,B)-\delta h(y,C(B))                                             \qquad (10)
```

is nonnegative and vanishes exactly on the $B$ fiber for all sufficiently small positive $`\delta`$. Check the finitely many projected vertices with positive denominator, choosing $`\delta`$ strictly below all positive ratios. The only vertices with zero numerator have zero denominator. Use the strict choice for (10) to obtain complete factors of width $e$ for this remainder. The argument also works for fixed nonnegative weights on the output bits. Neither the ratio nor a margin in (9) needs any uniform bound with size.

Thus at constant cost in width one can require **every map-carrying slot** to be a constant times a directed Boolean cut. All remaining slots give exact nonnegative products with complete supports. These bounds are stable under unrestricted rescaling of the original products. With the [finite kernel comparison](../../reports/2026-12-30-075327-hamming.md#what-a-factor-has-to-carry), taking the minimum over positive perturbations costs at most the stated factor two between $s$ and the finite kernel rank. Nothing assumes one fixed perturbation works for every size.

## An obstruction to prescribing arbitrary cuts

For any list of mandatory directed slots for Boolean functions $`C_\ell`$, suppose the row must be positive on the one-set and the column positive on its complement. Any distance factorization realizing this list forces those same bits in (9). Thus $`E(C)\le4s+4N`$ for such a list, by taking only these outputs. This is a genuine restriction. For example a single cut for a Boolean function with large separating extension complexity forces at least that complexity up to the stated factor and additive cost. Take the output-one face of the formulation to separate its two classes on the binary cube. One cannot infer this for an arbitrary completion of an unused slot. Even a used slot may admit a new completion where its original two maps were zero.

The [scalar separation theorem of Hrubeš, Theorem 2.5](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13) compares an accepting-by-rejecting Hamming shift with a separating polyhedron. [Avis, Bremner, Tiwary and Watanabe, v5, Definitions 1–2](https://arxiv.org/pdf/1408.0807v5#page=4) impose stronger conditions on the full extension at binary inputs. Here the result concerns the **joint** vector of completed masks for the maps. A lower bound for a manufactured hard cut has to survive the minimum over all admissible vector functions in (7).
