# Full faces, projections and all their scores

For the [ordered host](routing.md) let $`H_n`$ be the hull in singleton and product coordinates. It is the Boolean quadric polytope of its measurement graph. The common host realizes both endpoint faces of [EXPERIMENT](../../../../EXPERIMENT.md) **up to affine isomorphism on the full faces**. For mixed rows it gives an affine isomorphism after the indicated deletion to exactly the reduced configuration hull with the listed interactions. All these maps are simultaneous, deterministic, score independent and exact.

## One energy on any specified partition

Let $I$ be the bit rows and $J$ the complement. Use $`p=n-1`$ and suppress the row subscript in a row sum. In evaluating squares on $`H_n`$, reduce the square of a bit to the singleton and read a product of distinct bits as its own coordinate. Write the sum of the following contributions as $`P=P_0+b\cdot h`$ on a reading $h$.

* For each $`i\in I`$ use $`\sum_{t=0}^p s_t+\sum_{t=2}^p(a_t-a_{t-1})^2`$.
* For each $`j\in J`$ use $`s_0+1-s_p+\sum_{t=1}^p(s_t-s_{t-1}-a_t)^2`$.
* For each unordered pair in $J$ use $`(a_{jk}-a_{kj})^2`$.

In particular the step adds $`s_t+s_{t-1}+a_t-2s_{t-1}s_t-2a_ts_t+2s_{t-1}a_t`$. Every term exists even after the mixed projection. Here $`P_0=|J|`$ and $`\|b\|_\infty\le2`$ by collecting appearances. Every binary generator gives a nonnegative integer. A convex combination has zero energy exactly when every term of positive mass has zero energy. Thus minimizing $P$ exposes precisely their hull, provided zero is attained.

In a zero generator the bit row has all prefixes zero and a constant bit $`x_i`$. A matching row starts at zero, has increment exactly $`a_t`$ at each step and ends at one. Hence exactly one increment is one, with a binary prefix throughout. If this chooses another matching row, reciprocity forces the reverse choice, and these pairs form a partial matching of $J$. All unmatched rows choose an exit in $I$, with repetitions permitted. The bit of that row in $I$ is unrestricted. Conversely choose any such matching, exits and bits. Populate each row by its prescribed constant or its one chosen neighbor, and give each matching row the prefix sums. They satisfy every equation. With $I$ empty use a perfect matching (possible since $n$ is even), otherwise one may use only exits. This proves nonemptiness, both directions and uniqueness of the **binary assignment** given a configuration.

## Forward dictionary and coordinate selectors

Write $`e_{jk}=e_{kj}`$ for a matching indicator within $J$ and $`y_{ji}`$ for exit $i$ at $j$. Keep the bits $x$, all $`e,y`$, and the following additional reduced coordinates.

* For the whole mixed face keep $`c_{ik}=x_ix_k`$ on all unordered pairs in $I$ and $`w_{ij}=x_i y_{ji}`$ for all $`(i,j)\in I\times J`$.
* For the mixed projection drop all $c$ and retain $w$ only on $`D\subseteq I\times J`$. On the host delete the reciprocal products for exactly the same omitted pairs. Keep every single and every within-row product.

Here and below equalities defining products apply on configurations. On the hull they denote separate coordinates. Put $`A_t=e_{jk}`$ if matching row $j$ sees $`k\in J`$ at position $t$, or $`A_t=y_{ji}`$ if it sees $`i\in I`$. Set $`S_0=0`$ and $`S_t=\sum_{l=1}^t A_l`$. The linear expansion $E$ from reduced coordinates is as follows.

| Host coordinate | Bit row $i$ | Matching row $j$ |
|---|---|---|
| $`a_t`$ | $`x_i`$ | $`A_t`$ |
| $`s_t`$ including time zero | $0$ | $`S_t`$ |
| $`a_{t-1}a_t`$ for $`t\ge2`$ | $`x_i`$ | $0$ |
| $`s_{t-1}a_t`$ | $0$ | $0$ |
| $`s_{t-1}s_t`$ | $0$ | $`S_{t-1}`$ |
| $`a_ts_t`$ | $0$ | $`A_t`$ |

At a reciprocal product use $`c_{ik}`$ for two bit rows, $`e_{jk}`$ for two matching rows, and $`w_{ij}`$ for a bit row and a matching row, whenever retained. The table follows on generators from one choice per matching row, since a previous prefix and the current increment cannot both be one. For example the first prefix pair is zero, the last equals the penultimate prefix on matching rows, and the product with the current prefix already equals the increment at the first step.

For the inverse $U$, take $`x_i`$ from the first directed singleton in row $i$, $`e_{jk}`$ from $`a_{jk}`$ with $`j\lt k`$, $`y_{ji}`$ from $`a_{ji}`$, and each surviving $c$ or $w$ from its reciprocal product. Thus $UE$ is the identity even on formal reduced input vectors. Conversely $EU$ gives every retained coordinate back on every zero generator by the table, hence throughout the corresponding displayed hull. Both maps commute with dropping the specified reciprocal products. No products of marginals are taken when evaluating either map on a convex combination.

* If $I$ is all rows, use the whole face. The reduced hull is $`C_n`$ in its single and unordered-pair convention. In particular the repeated directed singles and successive products give no new freedoms.
* If $J$ is all rows, use the whole face. The reduced hull is the complete-graph perfect matching polytope. Every reciprocal product agrees with its directed copies. Every prefix contribution is accounted for by the table. For $`n=4`$ the score $`-s_{1,1}s_{1,2}`$ equals $`-e_{12}`$. It leaves precisely the two matchings avoiding that edge tied. Ignoring the auxiliary weight would tie all three.
* For $m$ a positive multiple of four use $`|I|=m`$, $`|J|=9m/2`$ and $`n=11m/2`$. For example, label $I$ first, and take distinct $`j(i,t)=m+3(i-1)+t`$ for $`t=1,2,3`$. Let $`D_d`$ contain the first $d$ per bit. Any fixed disjoint relabeling works. With $`M=13\binom n2`$ the retained host list has $`M-\binom m2-m|J|+dm`$ entries. The reduced list has $`m+\binom{|J|}2+m|J|+dm`$. All unpaired rows, including each of the last $`3m/2`$ rows, have every exit in both projections. Only $m$ weights become available on going from two to three. Deleting entries of the three-port list yields the two-port list. The energy uses none of them, so its face commutes with projection as well.

Each binary reading is extreme among distinct binary readings, since a convex average giving a zero or one in a coordinate forces that same value in every summand of positive mass. Keeping all singles separates the original assignments. Projection therefore preserves the labeled vertices bijectively. It need not preserve mixtures injectively. At a newly visible port vary its bit and use of its own exit independently, switching this row to another exit when inactive. Fix the other choices with no matching edges. The equally weighted diagonal and off-diagonal mixtures on that square agree on all old entries and differ on the new product. The map $E$ inverts the compression **within each retained hull**, without claiming an affine inverse to deletion from the larger hull.

## Objectives and ties

For any signed direction $v$ on the retained list, score the reduced list by $`E^\top v`$. Conversely a direction $u$ on the reduced list becomes $`U^\top u`$. These are exact equalities of scores on the respective hulls. Pull back a projection direction by zero extension. The face of maximizers in the larger face is exactly its preimage there, by equality at every point. The images of its maximizers exhaust the smaller maximizing face by surjectivity. Every cover with one of the winning readings ties, including repeated classes over the same assignment. No multiplicity or selection of a particular optimum is required.

For signed integer weights $`\alpha`$ on singles and $`\beta`$ on retained products the normalized XOR weights giving **twice** the score are

```math
\alpha'_u=2\alpha_u+\sum_{e\ni u}\beta_e,\qquad
\beta'_e=-\beta_e .
```

Double the threshold too. From XOR weights $`\gamma,\delta`$ to products at scale one use $`\alpha_u=\gamma_u+\sum_{e\ni u}\delta_e`$ and $`\beta_e=-2\delta_e`$. This follows by substitution in the two linear maps of [the host proof](routing.md). Raw moved-sheet integers instead of normalized XOR counts multiply that score and threshold by a further four. All changes of scale here are positive.

There is no need to mix the energy into the secondary direction on an already fixed face. To expose and score on the entire $`H_n`$ in a single direction, zero-extend the integer product score $v$, let $`W=\|v\|_1`$ and put $`\lambda=W+1`$. Use direction $`v-\lambda b`$ and threshold $`B+\lambda P_0`$ for original threshold $B$. Indeed the absolute difference of any two scores on binary generators is at most $W$. One unit of penalty beats it strictly. Every optimal generator is feasible, and the objective there increases by the constant $`\lambda P_0`$. The same holds for the maximizing hull by linearity. A fixed penalty one fails even on the bit face. Starting at all zeros, changing one initial prefix to one pays one unit, tying under weight one on that prefix and winning against all feasible readings under weight two.

The ordered host lists use $`O(n^2)`$ entries. Implement $E$ by shared forward prefix sums and its transpose by accumulating in reverse order, so a sum over one prefix never needs to be copied to all its positions separately. These maps use $`O(n^2)`$ additions and copies, or $`O(n^2\log n)`$ bits for an indexed list of instructions. A dense expansion of the prefix rows could take cubic space. Each coefficient of a reduced direction is bounded by $W$ in absolute value since every expanded coordinate has coefficients zero or one. The same bound holds at intermediate accumulations in this recurrence since a variable contributes at most once to any given row output. The single-direction penalty changes the coefficient bound to $`3W+2`$ and the threshold magnitude to at most $`|B|+n(W+1)`$. At most five incident products per singleton make the XOR changes constant factors (at most seven times the input maximum in either direction). Thus for $`b_0`$-bit integer inputs per coefficient and threshold all intermediate and final integers use $`O(b_0+\log n)`$ bits. The dense score lists cost $`O(n^2(b_0+\log n))`$ bits, and these translations take deterministic polynomial bit time with no search for a maximizer.

## Checks and prior scope

[The dictionary](dictionary.py) constructs the maps with the exact order from [host.py](host.py). [The replay](test_dictionary.py) independently populates directed choices and prefixes, computes every measured product directly, tests both inverses, checks transposed signed scores and both XOR directions, and checks the penalty off the face. Run from the root with Python assertions on.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host
python3 -B "$d/test_dictionary.py"
```

It exhausts the endpoint configurations at orders four, six and eight, all 172 configurations of a six-row mixed example under each of three masks, and 20 configurations of a four-row example. The latter includes off-face checks on every assignment of Hamming weight at most two and 1000 further samples. At the first prescribed size it compares 48 coupled test configurations, with 2933 and 2937 displayed entries. Finite checks do not establish the construction for arbitrary size.

The dictionary and the two endpoint ideas were already proposed in [EXPERIMENT](../../../../EXPERIMENT.md). [De Simone, 1990](https://doi.org/10.1016/0012-365X(90)90056-N) gives the cut and Boolean quadric equivalence. [Aboulker et al., v2, Observation 5 and proof](https://arxiv.org/pdf/1806.00541v2#page=3) already give edge contraction by a face equality and deletion by projection. Contracting the row paths after setting prefixes to zero explains the correlation endpoint directly. [Maksimenko](https://arxiv.org/abs/1408.0948) treats affine reductions among families of binary polytopes. The application here checks the simultaneous sparse host, the full one-choice matching rows with every auxiliary coordinate, and the price of changing directions. Priority for the combination is open. No hardness, matching algorithm or cancellation separation follows merely from the common geometry.
