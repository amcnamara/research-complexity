# Making different retractions agree

**VECTOR · [slack](../../../../../../OBLIGATIONS.md) · author compatibility bound.** Take finitely many spaces $`V_i`$ of vector functions on the same uniform sign cube, each containing the space $`\mathcal H`$ of all homogeneous linear functions. Let $`V=\sum_i V_i`$. Suppose every finite family in each $`V_i`$ admits a common retraction with factor $`C\ge1`$ as in [the first note](retention.md). Write

```math
   E=\bigoplus_i (V_i/\mathcal H),\qquad
   R=\ker\left(E\xrightarrow{\;\mathrm{sum}\;} V/\mathcal H\right),
   \qquad k=\dim R.
```

Then **one** random retraction on $V$ serves any finite list in $`\bigcup_i V_i`$ with factor

```math
                              O((1+k)C).                         \qquad (1)
```

The list can be dependent and the different local distributions need not agree initially. The dimension count is for joint relations, including relations across three or more spaces with no pairwise overlap outside $`\mathcal H`$. It concerns constraints among function spaces and is separate from any change to the output space.

When all the spaces meet along the same core, a useful improvement replaces $k$ by the dimension of that core modulo $`\mathcal H`$, independent of the number of spaces. More precisely, let $`V_0`$ be a reference space with the same local guarantee and suppose $`\mathcal H\subseteq V_0\subseteq V_i`$ for every $i$. If the images of the $`V_i`$ in $`V/V_0`$ are in direct sum, the factor for the union is $`O((1+\dim(V_0/\mathcal H))C)`$.

Neither conclusion bounds the cost on arbitrary sums across spaces. Such sums can have many cancellations. The local guarantee on all finite tests is used to include extra functions in the individual spaces.

## A random linear map detecting deviation from a linear function

For a class $`z=f+\mathcal H`$, set $`d(z)=\min_{h\in\mathcal H}p(f-h)`$, where $p$ is whole-vector activity. The minimum is attained since there are only finitely many possible masses. The following test $`\Lambda`$ is a linear map on classes for each outcome.

* With probability one half, return $`f(x)+f(-x)`$ for a uniform word.
* Otherwise take independent uniform words $`x,y`$. Independently swap each coordinate between them with probability one half, producing $`x',y'`$. Return $`f(x)+f(y)-f(x')-f(y')`$.

Each outcome kills $`\mathcal H`$. There is an absolute $`0\lt c\le1`$ such that

```math
                  c\,d(z)\le\Pr[\Lambda z\ne0]\le 3d(z).          \qquad (2)
```

All words in either branch are marginally uniform, proving the upper bound by applying the test to a minimizing representative. For the lower bound use [Bogdanov and Prakriya, ICALP 2021, Theorem 1, page 33:3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol198-icalp2021/LIPIcs.ICALP.2021.33/LIPIcs.ICALP.2021.33.pdf#page=3). On a product distribution for finite input sets, with values in any abelian group, the second branch rejects with probability at least an absolute constant times the distance to an additive sum of one-coordinate functions. On signs with real vector outputs these are exactly affine functions.

Writing the mixed rejection probability as $`z_0`$, some affine function agrees off a set of mass $`\delta\le O(z_0)`$. If its constant term is zero we are done. Otherwise the oddness branch rejects with probability at least $`1-2\delta`$, so $`1\le 2z_0+2\delta`$ and $`d(z)\le1=O(z_0)`$. This proves (2) with no coordinatewise union bound on outputs.

## The disagreement to be corrected

Sample local retractions $`P_i`$ independently, after adding the finitely many tests specified below. For $`z=(z_i)\in R`$ choose representatives $`f_i`$. Their sum is linear. Define

```math
             D(z)=\sum_i P_i f_i-\sum_i f_i\in\mathcal H .
```

The value is independent of representatives because the local maps fix $`\mathcal H`$. It is linear on $R$. To get a map on the sum it suffices to subtract a correction on $E$ agreeing with $D$ on $R$.

One round of probes is a block diagonal map $A$ on $E$ with independent copies of $`\Lambda`$ on the separate summands. Draw an unlimited sequence of independent rounds, also independent of the local choices. All possible outcome maps in one round form a finite set. Therefore there are only finitely many possible subspaces $K$ obtained by intersecting $R$ with kernels of any number of rounds.

For each such nonzero $K$ of dimension $l$ fix $`2l`$ vectors in $K$ any $l$ of which are independent, for instance using distinct points on a Vandermonde curve in a basis. For each fixed vector add its minimum-activity representatives $`f_i`$ to the respective local tests. Include all originally assigned list members in their groups as well. This fixes the local requirements **before** drawing any maps.

For any one of those vectors, put $`s=\sum_i d(z_i)`$. If the sum of its chosen representatives is a nonzero linear function then $`s\ge1/2`$, by a union bound and conditioning on one sign with nonzero coefficient. If the sum is zero, disagreement requires some local nonzero image. Thus

```math
     \Pr[D(z)\ne0]\le \min(1,(C+2)s),\qquad
     \Pr[Az\ne0]\ge1-\exp(-cs)\ge(1-e^{-c})\min(1,s).
```

The second estimate uses independence across groups and (2). For a nonzero restriction $`D|_K`$ at least half the chosen vectors must have nonzero image. Average over them to get, including the trivial case $`K=0`$,

```math
          \Pr[D|_K\ne0]\le L\Pr[A|_K\ne0],\qquad
          L=\frac{2(C+2)}{1-e^{-c}} .                            \qquad (3)
```

## Expected number of rounds

Let $`K_t=R\cap\bigcap_{j=1}^t\ker A_j`$ using the full independent sequence, and stop at the first $t$ with $`D|_{K_t}=0`$. Call this time $T$. A round nonzero on $`K_t`$ lowers dimension by at least one. Use (3) conditional on $`K_t`$. Both $D$ and the fresh round are independent of that subspace, since we define the sequence even past stopping. Therefore

```math
   \Pr[T\gt t]\le L\big(\mathbb E\dim K_t-\mathbb E\dim K_{t+1}\big),
   \qquad \mathbb E T\le Lk.                                    \qquad (4)
```

Here $`T\gt t`$ is equivalent to nonzero restriction at time $t$ by nesting. Summing finite prefixes and taking the limit proves (4) and almost sure termination.

Stack the first $T$ probes in a map $S$ on $E$. The map $`Sz\mapsto D(z)`$ is well-defined on $`S(R)`$ by stopping. Extend it linearly to the whole probe output as $B$. On $`V_i`$ use

```math
                     P_i f-B S\iota_i(f+\mathcal H),
```

where $`\iota_i`$ inserts the class in $E$. Summing these prescriptions across any decomposition agrees with the original sum whenever it is linear, by definition of $D$. In particular decompositions of zero give zero, so this defines one retraction.

For $`f\in V_i`$ on the list the first term costs at most $`C p(f)`$ in probability. The correction requires a round seeing its class. For round $j$, the event $`T\ge j`$ uses only earlier rounds and $D$. Thus summing over rounds costs at most $`3p(f)\mathbb E T`$. This proves (1). All probes concern auxiliary functions on signs. They require no new readings of the unknown measurement input. If a finite distribution is desired, keep a single representative per hit pattern on the finite list with the pattern's probability.

## A repeated core and the scope of the improvement

Use one reference draw $`P_0`$, adding the union of all required core tests to its list. In each group separately use $`R_i=V_0/\mathcal H\subseteq V_i/\mathcal H`$ and $`D_i=P_i-P_0`$ on this core. In (3) the pointwise upper bound now follows from the two local guarantees on the same minimum representative. The probes in this correction need only act on the individual group. The proof of (4) applies to each group with $`k=\dim R_i`$. Each corrected local map agrees exactly with the unchanged $`P_0`$. By the direct-sum hypothesis modulo $`V_0`$ these maps determine a retraction on the whole sum. A list member can use its own group, so there is no sum over groups in its probability bound.

For instance, [separately freezable refinements](../ql-vector/layers.md) admitting local factors $`O(\log u)`$ still give the square-root conclusion for their combined lists when the total relation dimension or the common core dimension as applicable is $`O(\sqrt u/\log u)`$. The joint span must meet the ticket's cubic cap. This works after arbitrary mixing **inside** each local space because the hypothesis covers every finite list there. Cross-group mixing needs its own membership or decomposition argument. The scalar and grid controls of [the first note](retention.md) permit taking a single group with $`k=0`$, including after their stated basis changes. This argument does not bound the relation dimension for an arbitrary generating list.

## Verification and attribution

[Glue.lean](Glue.lean) checks the existence of the factored correction and the finite tail summation under the one-step comparison. Both reports contain only `propext`, `Classical.choice` and `Quot.sound`. The construction, probe probabilities and applications are hand proofs.

[glue.py](glue.py) uses four one-dimensional extensions of the linear functions by the tags $`x_1 x_2`$, $`x_1 x_3`$, their sum and their difference. The relation dimension is two. Local maps choose multiples of one linear function with multipliers in $`\{-1,0,1\}`$. These local distributions have a finite factor since the cube is finite. The exact mixed rejection probabilities are $`9/16,9/16,45/128,45/128`$. The script checks 968 repairs indexed by a set of observed groups and an assignment of local images, and evaluates the expected number of rounds as a rational number against (4) using the actual worst ratio in (3).

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract
python3 -B "$D/glue.py"
node graph/github_math.cjs "$D/glue.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Glue.lean")
```

The four-word estimate is credited to Bogdanov and Prakriya above, also [ECCC 2020/164](https://eccc.weizmann.ac.il/report/2020/164/). Its role is to detect the distance of one function to affine functions over an abelian group. The retraction statement uses a separate disagreement map and dimension argument. The published program index was searched for compatibility, linear relations and direct sum testing. The offline graph described in [the family-size note](prefixes.md) resolved the ICALP DOI for reference and citation checks, with a 2020 record date. The arXiv title search did not resolve a separate preprint ID. The ICALP text was used for the theorem. This additional comparison on 1 January 2027 UTC leaves priority open.
