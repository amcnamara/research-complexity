# One correction space fixed before the mask

**MERGE · reuse · candidate.** At one actual block boundary there is a difference between a space chosen for a mask and one fixed for all masks. Even after quotienting by the kernel of a **single requested bit**, a common space of sender names chosen after the charts but before the mask can require $`\Omega(S)`$ dimensions. This happens with high probability for independent two-stage coarse mixers in two designated centers on one fixed good base sequence. Both centers may use independent fine projections. The same family has a cheap correlated control. This tests a particular attempt to extend [the shared calculation on a list of directions](https://github.com/amcnamara/research-complexity/blob/a52ebe6787c79d458c7eae40dbec684d1272c82b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-correction/batch.md). It does not charge every implementation of that calculation.

## Exact interface

Use $n=32P$, $`s=n^{1/3+o(1)}`$, $`S=s^2`$, $`p=s n^{o(1)}`$ as in [the physical instance](instance.md). The receiver and a sending center use different coarse projections. A center has $p$ lanes, including at least $s$ relevant senders. Work at the true old rank $r$ with ordinary base names zero and all units. A lane has leading equations
```math
                   T(Z+Ez+R)=0,\qquad T=(P_j A)_{[r]} .
```
Here $Z=CY$ is the common image, $A$ is the center mixer, $`P_j`$ its lane mixer, and $E$ an auxiliary list. The target is the next group of length $S$ after $r+8S$ in the base coordinates. Each lane is asked for its own linear character of the **same** receiving vector. Use the full [table contract](https://github.com/amcnamara/research-complexity/blob/a52ebe6787c79d458c7eae40dbec684d1272c82b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-correction/cut.md#operation-and-quantifiers), including labels, lists and signed flags. There is no marginalization.

For a complete genuine receiving row at $R,z$, write $B=R+Ez$. A translation to the sender with auxiliary zero corrects the baseline name $B$ by the boundary part of $Z+B$ to make the first $r$ sender equations agree with $TZ$. Call that correction $u$. In our test it suffices to keep the interval $(r-8S,r+8S]$, by the actual supports checked below. A fixed linear space $L$ of ambient names is asked to supply **only the requested effects** of these corrections. Allow arbitrary coefficients for each row, lane and mask, even chosen with full knowledge of the mask. If a lane's bit on its genuine solutions at name $D$ is a well-defined linear function $`\phi(D)`$, a necessary condition for this implementation is
```math
                     \phi(u)\in\phi(L).                         \qquad (1)
```
Indeed two lifts can differ arbitrarily in $`\ker\phi`$. This even permits replacing the lift separately at each lane. The space may depend on the matrix, all charts and lists, target, indices and the whole set of possible requests. It is shared across ordinary names. Requiring only (1) removes any extra test about equality of full vectors, label agreement, or validity of a chosen representative. The failure already occurs there. Arbitrary changes in the baseline or separately charged extra contributions are outside this condition.

## The two projected functionals

Fix the maps in the high-probability event of [the prefix proof](instance.md#goodness-on-the-needed-masks). Let $X$ be the first $r$ coordinate space and $U$ its specified set of $`t=\lfloor S/8\rfloor`$ switch positions. There is one remote position $O$ in the target group. The actual enabled images at the boundary are exactly
```math
                W_a=\{x+ a(x_U)e_O:x\in X\},\qquad a\in\mathbb F_2^t .
```
The coordinates of $a$ are switched by permissions on the fixed matrix. All leading equations at this rank ignore $O$. Every lane of center $c$ contains in its row span the same core $`D_c`$, the first $r-8s$ rows of $`A_c`$. These rows are independent even on $X$. The two cores are supported through $r+4S$. Restrict $a$ so that $`x\mapsto a(x_U)`$ on $X$ lies in the restrictions of **both** core row spaces. This imposes at most $16s$ linear conditions. There is then a unique row $`\lambda_c(a)`$ in each core extending this functional, depending linearly on $a$. Write $c=0$ for the receiver and $c=1$ for the sender.

For every auxiliary column $`E_i`$ in **either** center impose
```math
          a((E_i)_U)=0,\qquad \lambda_0(a)E_i=\lambda_1(a)E_i=0 .
```
There are $`m_E=O(p\log n\sqrt{\log n})=o(S)`$ columns across the two centers. The space $K$ of surviving parameters has dimension
```math
                     k\ge t-16s-3m_E=\Omega(S).                 \qquad (2)
```
The prefix guarantees hold for every $`a\in K`$. In particular all the relevant true indices are active, some list per lane is onto and a majority of the maps are good for each list. Nothing requires the same onto list on two lanes.

For a genuine pair at any name $D$ of center $c$, the $O$ bit is
```math
              a(x_U)=\lambda_c(a)Z=\lambda_c(a)(D+Ez)
                     =\lambda_c(a)D .                           \qquad (3)
```
This uses the actual equations, including the auxiliary coordinates. The character of any sending lane seeing $`e_O`$ with coefficient one is precisely this bit, since all other target entries vanish. Such lanes exist in the stated number by the assignment of the product code. Equation (3) holds even if several different pairs occupy the fiber. Thus a zero response on a space is a genuine invisibility statement for those lanes.

For the true row at any unit name $R$ in center zero, (3) gives the required answer $`\lambda_0(a)R`$. The sender at $B$ has baseline bit $`\lambda_1(a)R`$. Since the translated name has the same leading equations as $Z$, its required correction bit is exactly
```math
             \phi_a(u)=(\lambda_0(a)+\lambda_1(a))R,\qquad
             \phi_a=\lambda_1(a).                               \qquad (4)
```
In particular the test measures the translated correction after projecting to the sender **and** evaluating the requested bit. At true indices there is a complete receiving row for every $R$. On an onto list any requested name can be synthesized. Allowing arbitrary extra lifts within the sender kernel or arbitrary auxiliary choices cannot change (3).

## Rank test for independent mixing

Here $r$ is a multiple of $4S$. The first coarse stage acts independently by uniform invertible maps on consecutive $4S$ blocks. The second acts between their midpoints. Look at the adjacent left and right blocks at $r$. Modulo the earlier coordinates the first $r$ rows have the following row space.

* They contain the first $2S$ transformed rows of the left block.
* In the last $2S$ left and first $2S$ right transformed rows they contain a uniform $2S$-plane of the $4S$-space, independent of the two first-stage bases. There are no later coordinates.

The same description gives an upper bound for membership in the smaller core. For a fixed nonzero left part $a$ supported on $U$ and zero right part, the probability of membership in the larger space is at most $`2\cdot 2^{-2S}`$. Either the left part already belongs to the first half of its random basis, or a prescribed nonzero middle vector must belong to the random plane. For a specified nonzero right part $b$, membership costs at most $`2^{-4S}`$. First $b$ must lie in the first half on the right, and then the nonzero middle vector must be in the plane. Each test uses $`(2^{2S}-1)/(2^{4S}-1)\lt 2^{-2S}`$ by symmetry.

For independent centers the two probabilities multiply. Union over all $`2^t-1`$ nonzero left parts and at most $`2^{4S}`$ right parts bounds the probability of **any** common extension by
```math
                    5\cdot 2^{t-4S}.                             \qquad (5)
```
Thus, except on this event, $`a\mapsto\lambda_0(a)+\lambda_1(a)`$ is injective on $K$. This event is uniform over later choices of lists and the space $L$. We intersect it with the good event by a union bound, without assuming independence after conditioning.

## What the rank forces

The table of (4) on $`a\in K`$ and unit names has rank $k$. All differences are supported on the right block since the two extensions agree on $X$. In particular the distinguishing names can be **ordinary units to the right of the cut**. For any proposed $L$ of dimension $`d_L\lt k`$, the evaluation map
```math
           K\longrightarrow L^*,\qquad a\longmapsto\lambda_1(a)|_L
```
has a kernel of dimension at least $`k-d_L`$. On every nonzero member of this kernel the entire space gives zero on the requested character, while some genuine receiving unit forces one by (4). This contradicts (1). Equivalently a successful restriction map has to distinguish all $`2^k`$ masks. This is a **simultaneous** rank statement about a fixed space across masks. It does not add the dimensions of output quotients for a single mask. Even a dictionary of distinct allowed directions per sending lane must meet the lower bound at that lane if it must always answer that character. For a common space the same failing mask and name work on every lane seeing $`e_O`$. A decoder allowed to discard all those positions would need a separate analysis.

For a fixed choice of charts and $L$, a uniform $a$ on $K$ fails for some name with probability at least $`2^{-d_L}-2^{-k}`$. This is not a lower bound of constant order at $`d_L=O(s)`$. The [opposite order of choices](controls.md) matters. No lower bound on the total gates of a scan or on an arbitrary mask decision follows from (1).
