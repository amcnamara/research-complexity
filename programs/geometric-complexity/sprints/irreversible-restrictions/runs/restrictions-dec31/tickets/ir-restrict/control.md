# A limit on global readout identities, including large lists and fractional counting

**RESTRICT · author counterexample for supplied graphs · [signed](../../../../../../OBLIGATIONS.md)**
[Brief](../../../../SPRINT.md) · [Weighted test](weighted.md) at `8888f284e52ac3c059f1e6888d82d6133c423ac7`

## 1. Which assertion fails?

Use the weighted test with $`k=\lceil 2\log_2(m+1)\rceil`$, $`p=\lfloor(m-k)/2\rfloor`$, $`d=p^2`$, $`h=\lceil p/2\rceil`$, $`b=m+1`$ and mixed inclusion $`\iota:\mathbb R^d\to\mathbb R^{D_m}`$ on the pairs $`x_i y_j`$. A probe for $`a\in\{0,\ldots,m\}^p`$ is a generic price in the normal cone near the price $`-(a\cdot x-U)^2`$, as in [Section 1](weighted.md#1-which-directions-have-to-vanish-together). Write $g$ for the vector of actual homogeneous gaps of a supplied graph. Consider this sufficient condition for [weighted (6)](weighted.md#3-from-one-physical-graph-to-a-matrix).

* Choose at most $`b^{h/4}`$ entries. An entry gives a linear $X$ with $`X\iota`$ invertible, a subspace $`H\subseteq\mathbb R^d`$ of dimension at most $`d/4`$ and **any** global linear identity
```math
 Xw=\sum_i\sum_{\sigma\in\{1,-1\}} C_{i,\sigma}[\sigma g_i(w)]_+ \quad\text{for all real } w .       \qquad (1)
```
Here $i$ runs over gates. Coefficients may exploit all exact dependencies of these functions.
* After seeing the probe choose one entry. For each strict gate there its column for the actual sign must be a vector in $H$ plus a vector supported on at most $`b_i`$ coordinates. One budget per gate covers the list. The other sign has no requirement at that probe. The lists can depend on the graph and on the whole finite collection of probes.

**Claim.** For all sufficiently large $m$ and any exact graph of size $M$ there is an equivalent graph of size $`2M+O(m^2)`$ and a fixed subset $S$ of $`O(d)`$ additional maxima on which **every** such test covering all probes satisfies

```math
 \sum_{i\in S} b_i \ \ge\ d^2/16 .                            \qquad (2)
```

For each weight the probe can be anywhere sufficiently near its square within the stated generic set. If the old graph has $s$ strict gates there, the new one has $`2s+O(m^{4/3}\log m)`$. No condition on $s$ is needed. Even asking for small support only on the strict signs in $S$ suffices for (2).

Consequently any fractional packing of these tests with $`\sum_j\lambda_j b_{ji}\le 1`$ per gate has $`\sum_j\lambda_j\le16|S|/d^2=O(1/d)`$, by summing on this **same** set. The guaranteed loss $W$ of [weighted (8)](weighted.md#4-one-costed-child-and-the-growth-test) is at most $`O(1)`$ since each $`T_j\le d/8`$. This bounds the guarantee furnished by this particular method. The graph itself has many removable gates.

The difference between local and global matters. All changes of the input below vanish in open neighborhoods of these probes. Local representations in weighted (6) can use just one original copy there. Even (1) with a fresh choice of coefficients for every weight and only a shared $`X,H`$ goes beyond this list restriction. Complete redesign can restore the original supplied graph. The construction gives **no** counterexample for minima, other probes, all local representations or arbitrary lifts.

## 2. Many positions must be seen by one entry

If each weight is given one entry, some entry serves a set $A$ of size at least $`b^{p-h/4}`$. We construct a fixed family of maps to small integer positions for which this forces many distinct positions, counted separately per map.

Pair consecutive coordinates of $a$ disjointly. At least $`p/10`$ pairs have projection of $A$ of size at least $`b^{5/3}`$. Indeed $l$ smaller projections give the upper bound $`b^{p-l/3}`$ on $`|A|`$ by multiplying projection sizes, even allowing a free last coordinate. Hence $`l\le 3h/4`$.

By [Bertrand's postulate](https://www.ms.uky.edu/~sohum/ma330/files/manuscripts/bertrand.pdf#page=1) choose a prime $`8b^{2/3}\le q\le20 b^{2/3}`$. Set $`t=\lceil16 b^{1/3}\rceil`$. At large lengths $`t\lt q\lt b`$. For each pair $`(a_i,a_{i+1})`$ and each $`0\le\rho\lt t`$ use a separate map $u$ taking the value

```math
 j_u(a)=\min(z,q-z),\qquad z=(a_i+\rho a_{i+1})\bmod q .
```

A large pair projection has a reduction $E$ modulo $q$ of size $`n\ge q^2/(4b^{1/3})`$ because the number of representatives is at most $`(2b/q)^2`$. Among all $q$ slopes at most $`q^2/n\le4b^{1/3}`$ give an unfolded image of size at most $`q/2`$. This is [Murphy and Petridis, Corollary 1](https://arxiv.org/pdf/1601.03981#page=6) applied to the bad slopes. Directly, write $`c_\rho`$ for the sum of squared fiber sizes on $E$. Cauchy gives $`qc_\rho\ge n^2`$, doubled for bad slopes. The sum of $`c_\rho`$ over all slopes is at most $`qn+n(n-1)`$ since distinct ordered pairs collide at most once. Summing the excess $`qc_\rho-n^2`$ gives the bound.

At least $`t/2`$ of our slopes for each large pair thus see at least $`q/4`$ positions after folding. For each map use its **least seen position** as anchor $`j_0(u)`$. Even discarding one anchor per map, at least $`(p/10)(t/2)(q/5)\ge 2d`$ distinct pairs $`(u,j)`$ remain. All those used with a given map have $`j\gt j_0(u)`$. This conclusion holds for every set $A$ of the required size, regardless of the coefficient choices and the assignment of entries.

## 3. A physical graph realizing the positions

Use two raw linear forms $`\alpha_u,\beta_u`$ per map and one shared form $`\gamma`$, all supported outside the mixed coordinates. Their **reference** values as forms for the indicated pair and slope are

```math
 -w_{z_0},\qquad (w_{x_i z_0}+\rho w_{x_{i+1}z_0})/2,\qquad 0 ,
```

where $`z_0`$ denotes the low register bit. Perturb the forms slightly as specified below. With $`s_u=[\alpha_u]_+`$ use the triggers

```math
 c_{u,\pm}=[\pm\gamma-s_u]_+ .
```

All positive triggers belong to the same sign because $`\gamma`$ is shared. For each map first fold $`\beta_u`$ into $`[0,qs_u/2]`$ as follows. Choose the least power of two $P$ with $`Pq\ge tb`$. Clip to $`[0,Pqs_u]`$. Starting with $`L=Pqs_u`$, replace the clipped value $x$ by $`\min(x,L-x)`$ and halve $L$ successively, ending just after the step at $`L=qs_u`$. Denote the result by $`v_u`$. These $`O(\log m)`$ comparisons give distance from the clipped value to the nearest multiple of $`qs_u`$ when $`s_u\gt0`$. Indeed each reflection before the last preserves this distance and the last computes it. At zero scale the result is zero. Compare [Telgarsky, Corollary 3.9 and Lemma 3.10](https://proceedings.mlr.press/v49/telgarsky16.pdf#page=9) for iterated triangle functions. At the reference square prices $`s_u=1`$, $`v_u=j_u(a)`$ and both triggers vanish.

For the smallest power of two $`N\ge q`$ take the **three** lists of [dyadic hats](weighted.md#5-a-limitation-of-using-just-the-two-columns-in-4) at scale $`s_u`$ and inputs

```math
 v_u,\qquad v_u+c_{u,+},\qquad v_u+c_{u,-}.
```

Use distinct physical computations of the lists, in the same orientation throughout, $`\min(a',b')=a'-[a'-b']_+`$. Let $S$ consist of just their refinement minima. Each list has $`N-1`$ such minima and at most $`3\log_2 N`$ are strict at any price. With $`O(m^{4/3})`$ maps this gives $`|S|=O(d)`$ and at most $`O(m^{4/3}\log m)`$ strict. All other controls including the clips cost $`O(m^{4/3}\log m)=o(d)`$ comparisons altogether.

Write $`H_j(s,x)`$ for hat $j$ divided by $N$, so it takes value one at $`(1,j)`$ and zero at the other integer centers. The functions are $1$-Lipschitz in $x$ at fixed scale by the formula in the weighted test. Choose vectors $`D_{u,j}\in\mathbb R^d`$ for every map and every integer $`0\le j\le\lfloor q/2\rfloor`$ with all entries algebraically independent over the rationals. Use

```math
 \Delta_\pm=\iota\sum_{u,j}D_{u,j}
 \big(H_j(s_u,v_u+c_{u,\pm})-H_j(s_u,v_u)\big),\qquad
 \Lambda=\sum_{u,j}\|D_{u,j}\|_1 .
```

Take two physical copies of the old graph with displaced inputs. Return the minimum over the two signs of

```math
 h_m(w+\Delta_\pm)+\Lambda\sum_u c_{u,\pm}.
```

The final minimum costs one maximum. The support has Lipschitz constant at most one in the input $`\ell^1`$ norm because all vertex coordinates are in $`[0,1]`$. Each displacement has norm at most its added penalty, so both outputs dominate the target. One sign has no triggers, giving equality **for every real price**. At all probes both triggers stay off in a neighborhood, giving the claimed strict count including a tie at the last minimum.

There are $`O(m^{4/3})`$ raw control forms. Choose them independent and with joint span avoiding each nonzero formal resolved gap form of the old graph. This is possible by arbitrarily small perturbations within the space of nonmixed forms, which has dimension $`D_m-d=\Theta(m^2)`$. The excluded conditions are finitely many proper rank conditions. Require that every strict sign of every refinement minimum at each reference square price persist, and that $`|\gamma|\lt s_u`$ persist. These are finitely many open requirements. The same signs persist at sufficiently nearby generic probes. Thus every nonzero refinement gap at the integer position seen by $A$ has its sign actually tested in **each** list. Additional strict signs are harmless.

## 4. Why arbitrary global dependencies do not help

Fix the entry covering $A$. Let $L$ be a linear right inverse from tuples of raw control values to prices. In their joint kernel choose $`w_0`$ avoiding all kernels of nonzero formal resolved old gaps. The choice of control span ensures each forbidden kernel is proper there. All old signed positive parts are linear in an ambient neighborhood of $`w_0`$. Indeed along a compatible resolution each nonzero gap has stable sign, and any gap that vanishes there is the zero form in that resolution. Induction keeps this word valid nearby.

In (1) let $`K_+,K_-`$ denote the two linear maps from an **old input** to the respective copy's contribution in this neighborhood. The two copies have their own coefficients. Along small mixed displacements at $`w_0`$ every control is zero, the old inputs are identical, and the final minimum ties. Hence

```math
 J=X\iota=(K_++K_-)\iota
```

is invertible. This step would fail if the controller read the mixed coordinates directly.

Choose $`2d`$ of the nonanchor pairs in Section 2. Write $`D'_{u,j}=D_{u,j}-D_{u,j_0(u)}`$. For each chosen pair take two price directions $`l_\pm`$ given by $L$ on the following controls. Give map $u$ scale form one and second form $`j_0(u)`$, give every other map both forms zero and give the shared form value $`\pm(j-j_0(u)+1)`$. Along $`w_0+\eta l_\pm`$ for small positive $`\eta`$ the chosen arm displaces its input by exactly $`\eta\iota D'_{u,j}`$ and the other arm has zero displacement. All inactive maps have zero hats even with positive triggers. For the active map one list uses position $j$ and two use $`j_0(u)`$ after dividing by $`\eta`$. In particular **every** nonzero refinement contribution uses a sign covered by this entry at a probe for $A$. The corresponding scalar signed positive parts divided by $`\eta`$ are fixed integers, since all the refinement operations at those positions use integers.

Subtract (1) at $`w_0`$ from the identity at the displaced point and divide by $`\eta`$. Both old inputs are in the linear neighborhood for small enough $`\eta`$. Place in a common subspace the following vectors.

* All of $H$ and the image of $`(X-K_+-K_-)L`$.
* Both signed columns of every additional gate outside $S$, including the final minimum.

Its dimension $r$ is at most $`d/4+o(d)`$. In this quotient the equation says that $`K_\pm\iota D'_{u,j}`$ plus the refinement contributions vanishes. Add the two equations. Stacking all the chosen pairs gives

```math
 JD'=U V + C Z ,
```

where $`UV`$ has inner dimension $r$, $C$ consists of the residual sparse columns of the tested refinement signs and $Z$ is an integer matrix, including any minus signs. The total number of real entries needed for $C$ is at most $`2\sum_{i\in S} b_i`$. In particular we pay for each signed column **once** across all the directions. The coefficients of $Z$ need no real parameters.

The $`d\times 2d`$ matrix $`D'`$ still has algebraically independent entries, by an invertible rational change of coordinates keeping each anchor and then discarding unused entries. Yet $`D'=J^{-1}(UV+CZ)`$ gives the bound

```math
 2d^2 \le d^2+3dr+2\sum_{i\in S} b_i .
```

This uses just the number of real generators of a field containing every entry. Supports, signs and the chosen integer coefficients can be fixed after all choices. For large $m$ we have $`r\le7d/24`$, which proves (2).

## 5. The remaining minimum-graph question

In a minimum homogeneous graph the positive parts $`[g_i]_+`$ are linearly independent modulo raw forms. A dependence would express the latest participating gate by earlier outputs and raw forms, removing it at every consumer. Writing the gap system as $`g=B_0w+A_0[g]_+`$ and substituting $`[-g]_+=[g]_+-g`$ into (1) therefore forces

```math
 X=-C_- B_0,\qquad C_+=-C_-(I-A_0).
```

So on a minimum graph global identities are exactly premultiplications of [weighted (4)](weighted.md#3-from-one-physical-graph-to-a-matrix). The counterexample shows why deriving sparse ones from just correctness on all prices fails for arbitrary supplied graphs even with dependency removal **inside the identity**. Removing gates first, changing the full graph or deriving a representation after local restriction is a different operation. The open step is to establish the needed packed weight for some minimum at a record, or obtain savings from the failure of that representation on a minimum. No growth rate changes here.

## 6. Checks

[Control.lean](Control.lean) verifies the bad-slope inequality from the two moment bounds, the two-arm linear identity in the quotient and the fractional summation. Axioms are `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0. [control.py](control.py) checks the moment inequalities on 901 sets, the fold at 25,773 integer inputs and the sign coverage and displacements on 350 isolated probes. These checks leave the geometric realizations, counting of positions, genericity, dimension estimates, correspondence with (1) and asymptotic claims to the hand proof.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-restrict
python3 -B "$d/control.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Control.lean")
node graph/github_math.cjs "$d/control.md"
```
