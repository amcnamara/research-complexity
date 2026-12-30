# Distinct inequalities across restricted walls

Fix the **final** pair $`C_n+Q=R`$ and one positive lift $Z$ of $R$. Work in its affine hull, allow unbounded fibers and free equations, and index the $b$ original inequalities once. A redesign may change all the data below. Use the cost of its actual residual description. Write $D=n(n+1)/2$, $`L=D\log D`$, with binary logs. The conclusions apply to arbitrary real coefficients and exact identities on all prices.

There are two different joint tests. The first gives a gain in **distinct inequalities** under a condition on the reused rows in addition to a bound on negative winners. The second forces simultaneous variation of **bases** even when that condition fails. Neither requires selecting a single preimage point at a tie.

## Faces and row labels

Write $`P=C_n`$ and let $`F_R(u)`$ denote the full face maximizing $u$, with the same notation on the other terms. For each of $k$ tests expose by $`u_i`$ and map by $`M_i`$ on all three terms, putting primes on the resulting polytopes. Use full-dimensional coordinates for the target, with translations allocated consistently. Signed identification of bits and deletion by fixing bits are examples. Equality of two bits, equality after complement and prescribing one bit all have squared affine penalties on words, hence affine prices on singles and pairs. Keeping one representative for each free bit yields $`C_{m_i}`$ when the prescriptions are consistent and independent across classes. Assume $`m_i\ge\eta n`$ for fixed $`\eta\gt0`$. More generally require $`d_i=\dim P'_i\le D`$ and at least $`F_i`$ distinct faces containing a chosen edge $`e'_i`$, where $`\log F_i\ge c L`$ uniformly with $`c\gt0`$. For these correlation restrictions this follows from [the fixed-edge calculation, (5)](../wall-bases/walls.md#face-supply) at `a2a8a71b338d3bbf07d7e7921c1cef3a39d51ec0`. The half coefficient is unnecessary here.

In test $i$ let $`J_i`$ be the number of vertices of $`Q'_i`$ projected perpendicular to $`e'_i`$ that win uniquely somewhere on the relative open wall exposing exactly $`e'_i`$. Assume

```math
 \max_i \log J_i=o(L).                                             \qquad (1)
```

Choose a price for each of the $`F_i`$ faces. Approach it from the open wall, avoiding ties between distinct projected negative vertices, and assign it to the resulting positive edge $`f'_i`$. Keep the full optimizing fiber, including any segment parallel to the edge. The unperturbed price belongs to its closed cone by continuity. Use a most frequent witness in each test. It receives $`H_i\ge F_i/J_i`$ different target faces. Equivalently the argument allows any witness receiving $`2^{\Omega(L)}`$ faces uniformly. For example, discarding mass at most $1/D$ per test allows the threshold $`F_i/(D J_i)`$. These selections precede any choice of positive lift of the fixed pair.

Use [the original-edge selection, (10)](../wall-bases/restriction.md) at the same pin to choose $`f_i`$ in $`F_R(u_i)`$ mapping nontrivially into $`f'_i`$. In brief, choose a target edge over $`e'_i`$, expose $`f'_i`$ secondarily, then expose the chosen target edge generically within its price hyperplane to make the negative summand a point or parallel segment. The image of the sum edge meets the relative interior of $`f'_i`$. Thus a secondary price maximizes there throughout the image of $`f_i`$ precisely when it maximizes throughout $`f'_i`$.

Let $`A_i`$ index the rows tight on the **whole** inverse image $`Z_i`$ of $`F_R(u_i)`$ in $Z$. Let $`B_i`$ index the rows tight on the whole inverse image of $`f_i`$. Set

```math
 I_i=B_i\setminus A_i,\qquad V_i=\mathrm{span}(a_j:j\in B_i)/\mathrm{span}(a_j:j\in A_i),
```

where $`a_j`$ is the original outward row normal. Use the images of rows of $`I_i`$ in $`V_i`$. In particular a row erased from a restriction is still available in another restriction.

**Why this contraction is valid.** The affine direction space of $`Z_i`$ is the common kernel of the rows in $`A_i`$. Indeed at a relative interior point all other rows are strict, allowing a short step of either sign in any such direction. Restriction to this space therefore has exactly the indicated kernel on normals. At a relative interior point of the inverse image of $`f_i`$, the active inequalities in this restricted lift are the rows of $`I_i`$. By the polyhedral normal cone formula, their positive span, intersected with the pulled-back secondary price space perpendicular to $`e'_i`$, gives exactly the closed cone of $`f'_i`$ in those coordinates. This uses the relative interior intersection above. The price map is injective by full dimension of $`R'_i`$, and the perpendicular price space maps into $`V_i`$ because the closed cone spans that hyperplane. Thus the section has dimension $`d_i-1`$. This does not assume that a basis projects to a basis. Counting the active rows of the entire inverse image of $`f'_i`$ in $`Z_i`$ instead would give another valid test, with potentially fewer rows.

## Charge only the part left over from reuse

Designate $`P_i\subseteq I_i`$ as indices to charge to test $i$, with each original index designated at most $`\rho`$ times, $`\rho\ge1`$. On **just** $`I_i\setminus P_i`$ in $`V_i`$, set aside $`\ell_i`$ rows and quotient by a space of dimension $`q_i`$ so the remaining rows split into blocks of size at most $s$ whose spans are in direct sum. Dependencies within blocks and zero images are allowed. Choose these data separately after seeing the entire lift. In particular one can order the tests and designate precisely the indices absent from all earlier $`I_j`$. Then $`\rho=1`$ and the condition concerns the previously seen part alone.

Put $`\Delta=\sum_i(\ell_i+q_i)`$. The finite bound, with an absolute implied constant, is

```math
 \sum_i\log H_i\le O\left(Y\left[1+s+\log(1+kb/Y)\right]\right),\qquad Y=\sum_i d_i+\Delta+\rho b .                                     \qquad (2)
```

To prove it, set aside $`P_i`$ too. The [section bound, (1)](../wall-bases/cover.md) at the parent pin applies with $`X_i=d_i+\ell_i+q_i+|P_i|`$. The two sign arrangements there have dimensions totaling at most $`X_i`$ and at most $`b2^s`$ tests in all. An arrangement of $v$ tests in dimension $p$ has at most $`\sum_{j\le p}2^j\binom vj`$ records, with log at most $`O(p)+p\log(1+v/p)`$, interpreted as zero for $p=0$. Combine by concavity or pad to a single arrangement on the product space. Add the remaining $`q_i\log(s+1)`$ bits from the section bound. Each relative face interior of the closed cone specifies at most one of the target faces, since an additional tie is a supporting equality. Hence

```math
 \log H_i\le O\left(X_i[1+s+\log(1+b/X_i)]\right).                 \qquad (3)
```

Double counting labels gives $`\sum_i|P_i|\le\rho b`$. The function $`x\log(1+b/x)`$ is increasing and concave for positive $x$. Apply Jensen and monotonicity to obtain (2). Equivalently, allow distinct block bounds and retain $`\sum_i s_i X_i`$ separately. The finite label count is `countLabels` in [Simultaneous.lean](Simultaneous.lean).

**Consequences.** For bounded $s$ and $`k=D^{o(1)}`$,

```math
 \Delta=o\left(\frac{k L}{\log(2k)}\right)
 \quad\Longrightarrow\quad
 b=\Omega\left(\frac{k L}{\rho\log(2k)}\right).                    \qquad (4)
```

Indeed $`Y\ge b`$, so the bracket in (2) costs $`O(\log(2k))`$. By (1) the left side is $`\Omega(kL)`$, and $`kD=o(kL/\log(2k))`$. For $`\rho=1`$ even $`k=\lceil\log\log D\rceil`$ suffices for a diverging gain. Large overlap in the **number** of active rows is allowed.

There is also a converse at the counting scale without a growth restriction on $k$. Fix $`b\le C L`$ and bounded $s$. In (3), $`X_i=o(L)`$ would give $o(L)$ on the right. Thus $`X_i\ge c' L`$ uniformly for some $`c'\gt0`$. If $`k/\rho`$ diverges, $`\Delta=\Omega(kL)`$, and all but $`O(\rho)`$ tests need $`\ell_i+q_i\ge c' L/2`$ on their reused part, by the same count. In particular this holds for **every** ordering with the first-occurrence convention. Even rows shared by many tests cannot all be dismissed as small independent components. This gives the qualitative gain $`b=\omega(L)`$ by contradiction whenever $`k/\rho`$ diverges and the reused part can be separated with $`\Delta=o(kL)`$ in each putative bounded-ratio subsequence.

### A common list of exceptions and directions

Suppose a *single* original list $E$ and subspace $W$ of the original normal space are proposed. Write $`S_T=\mathrm{span}(a_j:j\in T)`$. If the required block separation in $`V_i`$ holds after using those data, substitute

```math
 \ell_i=|E\cap(I_i\setminus P_i)|,\qquad q_i=\dim(W\cap S_{B_i})-\dim(W\cap S_{A_i}) .                      \qquad (5)
```

Indeed the kernel induced on $`V_i`$ by quotienting also by $W$ is the image of $`W\cap S_{B_i}`$ modulo $`S_{A_i}`$. This tests the actual traces, even if most common directions disappear in a given exposure. One must check the block condition **after** contraction. Contracting an exceptional row can couple formerly independent blocks.

For example, if each exceptional index occurs in at most $h$ reused parts and each earlier $`W\cap S_{B_j}`$ lies in $`S_{A_i}`$ for $`j\lt i`$, then $`\Delta\le h|E|+\dim W`$. For the directions, take the increasing span of the intersections with $W$ in that order. Each dimension increment is at least $`q_i`$ because the previous span lies in $`S_{A_i}`$. Just pairwise small intersections would not justify this argument. Neither this sufficient condition nor the small value of $`\Delta`$ in (4) is proved for arbitrary correlation pairs.

## How far must the bases move?

Here use **original** bases as in [the parent, (11)](../wall-bases/restriction.md#accounting-without-changing-lifts). A basis at $`f_i`$ consists of as many independent rows of $`B_i`$ as its rank. It serves a secondary price if its nonnegative cone contains the pullback of $`u_i+\epsilon M_i^\top w`$ for all sufficiently small positive steps. The tangent cone of each such choice has at most $b$ inequalities in dimension at most $`d_i-1`$. It lies in the closed cone of $`f'_i`$. These cones cover by finiteness and closedness, including every boundary price. With $`b\le C L`$ one basis therefore serves at most $`2^{O(D\log\log D)}`$ of the $`H_i`$ test faces, by [the section face count](../wall-bases/walls.md#pullback-and-counting). Even the elementary active-set count $`\sum_{j=0}^{d_i}\binom bj`$ suffices, since the tight equations at a relative interior point have a spanning subset of size at most $`d_i`$ that recovers its face.

Fix any $k$ with $`\log k=o(L)`$. There is a simultaneous tuple of one price in each of the selected witness cones such that **every** Hamming ball of radius $`\epsilon_0 L`$ around any subset of the original $b$ indices meets the serving bases of at most a constant number of tuple entries. Constants depend on $C$ and the uniform lower coefficient of $`\log H_i/L`$. No independence of lift choices is assumed.

Indeed choose prices independently and uniformly among the $`H_i`$ selected tests per witness. If $`\log H_i\ge c_0 L`$, take $`\epsilon_0\gt0`$ small so a ball contains at most $`2^{c_0 L/4}`$ subsets, using the binomial bound for length $`\lceil C L\rceil`$. For large $D$ the probability a fixed ball works on a fixed test is at most $`2^{-c_0 L/2}`$. For some ball to work on at least $a$ tests the probability is at most

```math
 2^{C L}\binom ka\,2^{-a c_0 L/2}.
```

Take a fixed integer $`a\gt 2C/c_0`$. The bound is less than one eventually, proving the claim. Randomness here proves existence, with no randomization or approximation in the lift.

Consequently even allowing bases to be chosen **after** the tuple is known, $o(k)$ such centers cannot suffice as $k$ grows. There are no new charges for distinct subsets of the same inequalities. A single pool of bases can still serve the **union** of the tests by selecting a different member per price. The distinction matters even for one common witnessing edge.
