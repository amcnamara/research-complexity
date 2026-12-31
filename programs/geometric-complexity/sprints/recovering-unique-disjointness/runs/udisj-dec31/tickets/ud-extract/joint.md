# A test on both lifts allowing overlapping groups of inequalities

**EXTRACT · Consequence of the dimension theorem.** Suppose the positive cost is polynomial. On a single common face projecting to $`C_t`$, the negative lift has to supply all but $`O((\log n)^7\log\log n)`$ of the $`D_t=t(t+1)/2`$ target dimensions. We quantify this on the actual inequality coordinates of **both lifts**, allowing repeated use of the same tight coordinate. This yields one extraction criterion that can be tested after seeing the two lifts.

This combines [PAIR's partition argument (2)–(5)](../ud-pair/partition.md) at `d5fa0be8e661e9f8bea3fe5cf2e67dda1f708e2c` with [the sharper dimension theorem](orientation.md). The changes are the deficit on a correlation projection, allowing overlapping subspaces of motions, and identifying the term that pays for their cancellations. For the common face one can use [the signed blocks here](edges.md#3-avoidance-with-designated-representatives) or the stronger simultaneous avoidance of [GEOMETRY, Section 1](../ud-geometry/selection.md#1-selection-and-use) at `fbddb384f005e8feefaa83611ad14cb7a2d0e64c`. The second alternative takes that separate author result as a premise.

## 1. Common face

Fix the original real lifts of $`Q,R=C_n+Q`$, costing $`a,b`$. Fix a finite list of output subspaces $`V_1,\ldots,V_M`$ using both lifts if desired. Choose a face of $`C_n`$ projecting onto $`C_t`$ whose direction space $W$ meets each $`V_j`$ only at zero. Take one generic price exposing that face on the target. It ensures all directions in the corresponding negative and positive faces lie in $W$, by [finite tie avoidance](existence.md#2-reducing-exact-codimension-to-a-small-ground-set). Write $P$ for the projection onto the copy. One can identify that copy by an affine change with its translation assigned to the target and sum.

For clarity, the face exists under either sufficient test below with $`1\le t\le n`$, $`M\ge1`$.

* Put $`u=t+1`$, $`N=n+1`$. Take integers $`l_j\ge u`$ with $`\mathrm{codim}\, V_j\ge129N l_j`$ and $`\sum_j4u^2\exp(-l_j/(16u))\lt1`$. Use $u$ designated representatives including zero and [the avoidance proof](edges.md#3-avoidance-with-designated-representatives) with $u$ blocks. There is no determinant condition in this application. The signed cross vectors span the directions of the face enforcing those block assignments, and projection to the representatives gives exactly $`C_t`$.
* Under the cited GEOMETRY selection theorem it suffices that $`\lfloor \min_j\mathrm{codim}\,V_j/(4n)\rfloor\ge2^{34}(t+\log_2(2M))`$. This also allows a face larger than its projected copy.

## 2. A rank charge with repeated use

In either lift let $L$ be the direction space of its feasible slack vectors. Write $A$ for the linear output map on changes of slacks, which exists by boundedness as in [the edge test](edges.md#1-statement-and-consequences). Let $Z$ be the set of physical inequalities tight throughout the face preimage. Its slack direction space is

```math
                   L'=L\cap\ker R_Z,                                  \qquad (28)
```

where $`R_Z`$ restricts to coordinates in $Z$. Indeed every nonnegative vector in the affine hull of the feasible slacks is feasible, by lifting an affine combination through the equations. At a relative interior slack vector of the exposed preimage every coordinate outside $Z$ is positive. Small steps of both signs in the right side of (28) are feasible and hence must preserve optimality.

Consider **any finite family** of linear subspaces $`E_j\subseteq L`$, each with $`A E_j`$ contained in some one of the listed output spaces. They can be chosen after the face if the list was fixed before it. They can overlap. Put

```math
 E=\sum_j E_j,\qquad U_j=R_Z E_j,\qquad
 \gamma=\dim L-\dim E,\qquad
 \Delta_Z=\sum_j\dim U_j-\dim\left(\sum_j U_j\right).
```

Then

```math
 \dim PA L'\le\gamma+\Delta_Z
       \le\gamma+\sum_{i\in Z}(\nu_i-1)_+ ,                            \qquad (29)
```

where $`\nu_i`$ is the number of members with a nonzero reading on coordinate $i$.

**Proof.** Modulo $`L'\cap E`$, at most $`\gamma`$ dimensions of $`L'`$ remain. To bound the image of $`L'\cap E`$, represent a vector as a sum of elements of the $`E_j`$. Their restrictions to $Z$ form a tuple in the kernel of the addition map $`\bigoplus_j U_j\to\sum_j U_j`$. That kernel has dimension $`\Delta_Z`$. Each such tuple yields a well-defined output of the sum. Changing a representative changes its contribution by a vector of $`E_j\cap L'`$, whose output lies both in $W$ and in a listed space, hence vanishes. The resulting linear map surjects onto $`PA(L'\cap E)`$ after projection. Finally on any single tight coordinate at most $`\nu_i`$ slots can be present and they must sum to zero. Summing the resulting dimension bounds gives the last inequality. This last count can charge a physical inequality repeatedly.

For disjoint groups of physical coordinates take $`E_j`$ to be the motions in $L$ supported in that group. Then $`\Delta_Z=0`$ and $`\gamma`$ is PAIR's partition charge. For specified overlapping groups one may replace the final sum in (29) by the same sum over **all** physical coordinates for a test independent of the exposed preimage.

## 3. What a deficit buys

Use subscripts $R,Q$ on (29). Choose $`1\le r\le D_t`$ satisfying (22) at $`J(2r+1,r)`$ for the desired number $k$ of logical bits.

* On the positive side, $`\gamma_R+\Delta_{Z_R}\ge D_t`$, since the projected sum face contains a translate of $`C_t`$.
* On the negative side, **either** $`\gamma_Q+\Delta_{Z_Q}\gt D_t-r`$ **or** the projected negative face has codimension at least $r$. In the latter case apply [the exact alternative](orientation.md#1-finite-form) to this same projected pair. The projected positive lift costs at most $b$. It yields one table, one translation, all columns, residuals at most $`1/8`$ and $`b+1\ge2^{k/9}`$. The next exposure can be pulled back and combined with the first at sufficiently small positive weight on the three original bodies. The budget in (23) for this application uses $`D_t`$ and the projected presentation.

In particular for $`b+1\lt2^{k/9}`$ every family allowed by the fixed list on the negative side has to exceed the stated threshold. When $b$ is polynomial, take $`k=\lfloor9\log_2(b+1)\rfloor+1`$ and use [Section 7](orientation.md#7-asymptotic-consequence-and-reach). If $`D_t`$ is smaller than the sufficient $r$, the asymptotic deficit assertion is vacuous. Taking $`k=\lceil24\log_2 D\rceil`$ and any eligible negative family at or below the threshold gives the sprint bound even with the original $D$.

## 4. One tight inequality can pay repeatedly

For the simplex $`x\ge0,\ \sum_{i=1}^p x_i\le1`$ use its own slack coordinates $`(s_0,s_1,\ldots,s_p)=(1-\sum_i x_i,x_1,\ldots,x_p)`$ with $`p\ge2`$. Take $`E_i`$ spanned by $`e_i-e_0`$ and list all coordinate axes of the output. These spaces sum to $L$, so $`\gamma=0`$. On the exposed face $`\sum_i x_i=1`$ the output direction space meets each listed axis trivially. Only coordinate $0$ is tight throughout. Yet $`\Delta_Z=p-1`$, exactly the dimension of the face image. This is a sharp test of (29) without a correlation premise. Even with no unaccounted directions, counting each shared tight coordinate once can fail arbitrarily badly. The argument gives no general bound on this reuse and supplies no cheap pair for the correlation target.
