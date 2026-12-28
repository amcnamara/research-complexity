# Restricting and normalizing the retained tables

Let $`\mathcal C`$ be the [deletion-closed list](growth.md#the-list), and take the [ordered approximate laws](paths.md) invariant under all permutations fixing one and separately permuting the two remaining vote classes. For each prescribed set $S$ let
```math
 \delta_S=p_S(\mathcal C^{\mathrm c}),\qquad
 \delta_S\le \min(1,n^{10L}\epsilon).
```
Membership refers to the orbit of the whole reading. When $`\delta_S\lt1`$ discard the omitted entries and divide the retained entries by $`1-\delta_S`$. Call the new table $`q_S`$. The total variation cost on $S$ is exactly $`\delta_S`$. The new family is invariant because the denominator depends only on the numbers of centres of each class. It preserves the exact local tests.

## Cost per deletion

Write $`T=S\cup\{x\}`$ for one extra specified name, and $`\pi`$ for forgetting its answer and restricting comparisons. Put $`a=1-\delta_S`$, $`b'=1-\delta_T`$. For positive retained masses, let $u$ and $v$ be the unnormalized retained parent and the projection of the unnormalized retained child. By closure $v$ lies on listed parents. For any set of listed parent answers $E$,
```math
 v(E)\le (\pi p_T)(E)\le u(E)+\epsilon .
```
The mass common to $u,v$ is therefore at least $`b'-\epsilon`$, by taking the set of positive differences. After normalization common mass is at least $`(b'-\epsilon)/\max(a,b')`$ if the numerator is positive. Thus
```math
 \begin{aligned}
 d_{\rm TV}(\pi q_T,q_S)
 &\le\min\left(1,
 \frac{\epsilon+(\delta_T-\delta_S)_+}{1-\min(\delta_S,\delta_T)}\right)\\[0pt]
 &\le\min(1,\epsilon+\delta_T)
 \le\min(1,(1+n^{10L})\epsilon).
 \end{aligned} \qquad (6)
```
In the second inequality the unnormalized common mass already suffices, since division only increases entries. No inverse of an individual parent probability occurs.

If the parent loses everything, closure implies $`1-\delta_T\le\epsilon`$, and if the child loses everything the last bound is trivial as well. To define normalized tables even then, add a fallback orbit for each set profile and all its restrictions before computing the losses. For large schedules take disjoint copies of one true ball about a nonisolated winner and one about an off-tail **nonroot** loser, as many of each as prescribed, and the singleton if requested. A fixed accepting square gives both templates. For example use the initially accepting one-state frame, or the odd waiting control for its compiler. Relabel by the three classes. There is room since $`bk=o(n)`$. Disjoint copies pass the centre and extension tests, and the queried preorder is empty. Use uniform mass within the fallback orbit over the prescribed set if its retained mass is zero. With the full local list on bounded exceptions, zero retained mass is impossible. Formula (6)'s bound $`\min(1,\epsilon+\delta_T)`$ continues to hold in these exceptional normalization cases. Only existence of the prescribed fallback matters when the estimate is vacuous.

## Counting the parent events for a specified name

Store one variable for the probability of **one fully named answer** in each listed orbit. Write $`N_i`$ for the three class sizes, $`a_i`$ for the numbers queried in $S$ and $`v_i`$ for the numbers of distinct visible names of the classes in a parent code $E$, including centres. Let $`H_E`$ be its automorphism group on visible sites preserving all marks, classes, balls and ranks. For a fixed set $S$ of this profile the number of its concrete events of this orbit is
```math
 M_E=\frac{\prod_i a_i!(N_i-a_i)_{\underline{v_i-a_i}}}{|H_E|}.
 \qquad (7)
```
The lower underline means a falling factorial. Assign the $`a_i`$ centres bijectively first, then inject the other sites into the remaining names. Quotient the assignments by precomposition, a free action. A different centre profile gives zero events. Summing $`M_E p_E`$ on listed parents gives the retained mass from listed coordinates alone.

Fix $`x\notin S`$ in class $d$. The parent events of one orbit split further under permutations preserving $S$ setwise and fixing $x$. The multiplicities are
```math
 \begin{array}{ll}
 M_{E,\rm fresh}=M_E (N_d-v_d)/(N_d-a_d)
      &\text{if }x\text{ is not visible},\\[0pt]
 M_{E,O}=M_E |O|/(N_d-a_d)
      &\text{for each }H_E\text{-orbit }O\text{ of visible unqueried sites in class }d.
 \end{array} \qquad (8)
```
Indeed among the unused centre labels the position of this particular label is uniform. Two visible placements give equivalent events with $x$ fixed exactly when their sites correspond by such an automorphism. Permutations extend freely over all unused names of each class. Skip zero multiplicities. Even with the same parent probability, its **extension sum** can depend on the position of $x$.

One need not enumerate factorially many symmetries of disconnected copies. In a connected component count maps to itself by the start and neighbour trials of [the graph code](growth.md#the-list), using one fixed traversal of the domain and generating bijections on neighbour sets with consistency checks. Each isomorphism fixes the images of all those neighbours and hence gives one complete choice. Alternatively deduplicate the successful maps. For $u$ equal components with internal group size $z$, multiply by $`z^u u!`$. For site orbits one can simply recanonicalize with a single additional mark. The visible union colours and ranks suffice because every ball is recovered from that union.

## Extension sums and variation in the quotient

For each nonempty case $h$ of (8) choose one concrete parent and the indicated $x$. Fix its visible names and $x$ pointwise. Choose the subset of fixed names to appear in the new ball, including $x$. For each class $i$ let $`m_i`$ count the names still unused after that **reservation**, whether $x$ was already visible or fresh. Choose $`f_i`$ further sites in that class. Enumerate every possible ball on the chosen fixed names and these ordered placeholders, retaining its rim. Enumerate the new queried-root rank if present, at a tie or a gap, restrict to the old comparisons and retest all local conditions. If the child code $F$ is listed, add
```math
 \prod_i {m_i\choose f_i}
```
to $`c_{E,h,F}`$. This is [the exact named extension count](https://github.com/amcnamara/research-complexity/blob/de79836ba4a894ce417ba13e5aaa143cc7e63e4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-free/cost.md#multiplicities-without-permutations-of-all-names). Sort the actual fresh names of each class to fill the placeholders. Each labelled child appears once, even for interchangeable positions. Coefficients of identical orbits add across patterns. The new centre has been specified throughout, so there is no factor for choosing it.

The normalized deletion error for that pair of sets is exactly
```math
 \frac12 \sum_{E,h} M_{E,h}
 \left|q_E-\sum_F c_{E,h,F}q_F\right| . \qquad (9)
```
Take the absolute value **before** combining the fresh and visible cases. Unlisted parents have no listed children. Class symmetry reduces the choices of $`S,x`$ to the parent profile and the new class. Normalization and nonnegativity are separate conditions. Equation (9) is a linear-size sum in the number of cases, with an absolute value per case. It can be tested with auxiliary upper bounds for the two signs of each difference. This statement concerns description cost only.

The counts in (7) and (8) have $`O_R(k\log(n+2))`$ bits. A coefficient for one specified new name counts at most $`O_R((2k+1)n^{b-1})`$ extensions. There are $`O_R(k+1)`$ placement cases per parent over all new classes. Enumerating at most $b$ sites from $`O_R(k+1)`$ fixed names, all finite ball records and rank insertions and canonically testing children keeps total construction within $`2^{O_R(k)}\mathrm{poly}(\log(n+2))`$ bit operations. This also allows dense storage. With listed probabilities supplied as rationals of at most $z$ bits each, use a product of their denominators for the sums. It has at most $`2^{O_R(k)}z`$ bits. All normalization and variation computations take $`2^{O_R(k)}\mathrm{poly}(z,\log(n+2))`$ bit operations. No scan of probabilities on an unprovided full factorial list is included or needed.
