# Which generators can carry a panel deficit?

**SHARE · Structural lower bounds · [slack](../../../../../../OBLIGATIONS.md).** The cubic decision stays open. Two ways of counting the failures in (3) have very different limitations.

* Counting every generator used by a split allows total panel weight at most $`\binom n2/m`$. This applies to every optimizer.
* Taking positive parts of signed contributions and dividing by their sum has an **exact** packing value. It counts every used generator whose coefficient can vary in the kernel, including ones that contribute no intrinsic deficit. One common list of representatives for all words suffices. This remains true arbitrarily close to the optimum of each dual.

Thus an estimate of total weight by the second rule already needs the desired number of distinct generators in the input. Neither test converts the existence of many strict violations alone into an additional lower bound. Below, a *representative* is used to account for the value of a linear functional. The actual factors, bodies and prices never change.

## 1. Scope and fixed quantities

Use [MATRIX, Sections 1–3](https://github.com/amcnamara/research-complexity/blob/2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md) at the linked revision. For the correlation hull $`C_n`$ of the singles and pair products $`p(x)`$, take any nonempty real polytope $Q$ with generating list $`q_j`$, and $`R=C_n+Q`$. On one finite set $W$ containing the required facet prices and every tested panel, fix the full nonnegative factorization of width $r$,

```math
 S_j=h_Q-w\cdot q_j=Us_j,\qquad
 H_x=h_{C_n}-w\cdot p(x),\qquad
 S_j+H_x=Ut_{xj}.
```

For a panel $P$, write $`\pi`$ for its row law and $`\mathcal X_P`$ for its word list. Write $`u(w)`$ for the transpose of the row of $U$ and set

```math
 L=\mathrm{im}(U^\top),\qquad
 K=\ker U=L^\perp,\qquad
 \alpha=U^\top\pi,\qquad I_P=\mathrm{supp}(\alpha).
```

Fix **one** signed vector $`b_x`$ for each word with $`Ub_x=H_x`$. For example take $`b_x=t_{xj}-s_j`$ at any fixed $j$. Any other choice differs by a vector in $K$. The exact dual (3) amounts to

```math
 g_x=U^\top f_x\in L\cap\mathbb R_+^r,\qquad
 \sum_{x\in\mathcal X_P}g_x=\alpha,\qquad
 e=-\sum_x g_x^\top b_x.\qquad (5)
```

Every such split lifts to (3). Choose preimages and add the difference between $`\pi`$ and their sum to the origin preimage. This difference annihilates $U$ and all $`H_x`$. Thus $e$ is independent of the representatives. The split set is compact since $`0\le g_x\le\alpha`$. No support restriction on the signed $`f_x`$ is necessary.

For the sprint $`D=n(n+1)/2`$, $`k=\lceil24\log_2 D\rceil`$ and $`m=4k`$. Each panel uses one selector and $m$ other labels. Its prices have scores $`-(z-\sum_{i\in A}x_i)^2`$ for all nonempty data subsets $A$. The law is uniform on them. The words are the origin and the selector-one words with at most $k$ data ones and all outside bits zero. The support of every price on $`C_n`$ is zero. Let $`E_P`$ maximize (5). A test is a **strict violation** if $`e\gt \tau_P`$ for a fixed nonnegative threshold. Only panels with $`E_P\gt \tau_P`$ are eligible.

**Where the budget enters.** From any hypothetical pair of cost $`a+b=o(D^{3/2})`$ one may use $`r\le a+b`$ with no shared inequalities presumed. Eventually $`r+1\lt D^{3/2}`$, so the cited panel implication makes every panel eligible at $`\tau_P=1-1/D`$. Each panel has at least $`2^k\ge D^{24}`$ nonorigin words. The packing argument only needs more than $`r^2+r`$ such words for this first result. All conclusions allowing strict violations hold also with thresholds raised arbitrarily close to the individual optima from below. The implication forcing eligibility is separate from the packing theorems.

## 2. Counting use or requiring uniform bounds

Give each test nonnegative weight. If every generator with some $`g_{xi}\gt 0`$ pays the whole weight, its charged set is exactly $`I_P`$ by (5). For each unordered label pair $`\{i,j\}`$ use the price with score $`-(x_i-x_j)^2`$. Its row in $U$ is nonzero because a word with unequal bits has positive $`H_x`$ there. Fix any positive coordinate of this row. All tests whose panel uses that pair as selector and singleton data row charge this coordinate. Their total weight is at most one. Summing over the pairs counts each test exactly $m$ times, even with repeated optimizer choices. This proves the first bound.

Now consider signed debits and their sum,

```math
 d_{ix}=-g_{xi} b_{xi},\qquad q_i=\sum_x d_{ix},\qquad \sum_iq_i=e . \qquad (6)
```

For any fixed finite weighted family with positive total value, it is impossible to bound the total signed debit on each coordinate above **uniformly** over even one common choice of representatives varied across trials. Each total is affine on a translate of a linear space. If bounded above it is constant. But for any used $i$, choose a price where $`U_{wi}\gt 0`$ and a $Q$ winner $`q_j`$ there. Then $`s_{ji}=0`$ by nonnegativity. Taking $`b_x=t_{xj}-s_j`$ simultaneously for all words makes that coordinate's debit nonpositive everywhere. Constancy would therefore make every total nonpositive, contradicting the positive sum. This includes exact dual optimizers. Clipping before summing only increases these debits.

In fact one can obstruct even **adaptive** weights for the raw debits. Call $i$ movable if some $`v\in K`$ has $`v_i\ne0`$. A generic $`v\in K`$ is nonzero at every movable coordinate, by finite subspace avoidance. Every eligible $`I_P`$ meets these coordinates by the winner argument, since the others have invariant representatives. Hence

```math
 \sum_{i:v_i<0}\alpha_i |v_i|>0
```

on each eligible panel by $`\alpha^\top v=0`$. Replace every $`b_x`$ by $`b_x+Tv`$ for the same $`T\gt 0`$. On this fixed set of negative coordinates the total debit increases by $T$ times the displayed quantity independently of the split. The initial debits are uniformly bounded by (5) for the finite family of panels. With capacity one per coordinate, summing on this fixed set forces the total weight, and hence the total value, to tend to zero as $T$ grows. This change even preserves any simultaneous equalities $`b_x=z_x-d`$ in (2) with the $`z_x`$ fixed, by adjusting the free offset $d$. It leaves $`Ud`$ fixed.

## 3. The normalized packing theorem

For a number $a$ write $`[a]_+=\max(a,0)`$. For each test use either rule

```math
 p_i=\frac{l_i}{\sum_j l_j},\qquad
 l_i=[q_i]_+\quad\text{or}\quad l_i=\sum_x[d_{ix}]_+ . \qquad (7)
```

The denominator is at least $`e\gt 0`$. Pack any finite family of tests with weights $`\theta_t\ge0`$ and $`\sum_t\theta_t p_{ti}\le1`$ on every generator $i$. Permit repeating a panel with different violations. Use the **same** $`b_x`$ at every occurrence of the same word in the entire family. Optimize over all such lists, tests and weights.

**Theorem.** Let $J$ be the union of $`I_P`$ over eligible panels restricted to the movable coordinates. If each eligible panel has more than $`r^2+r`$ nonorigin words, then for either rule

```math
                  \sup\sum_t\theta_t=|J| . \qquad (8)
```

For the inequality $`\le`$, all splits vanish outside their active sets. On an immovable used coordinate the winner choice in Section 2 shows $`b_{xi}\ge0`$ for every word and **every** representative. So all the positive mass is on $J$. Sum its capacities. The reverse inequality uses the following two facts.

### Minimal positive supports

Every nonzero vector in $`L\cap\mathbb R_+^r`$ is a sum of nonnegative vectors in $L$ with inclusion-minimal nonempty supports. Subtract a maximal multiple of a minimal vector supported inside its support, and induct on the shrinking remainder. For a minimal vector $g$ of support $F$, the signed subspace $`L\cap\mathbb R^F`$ is the line through $g$. Indeed, from any $v$ in that subspace subtract $g$ times the least ratio $`v_i/g_i`$ on $F$. The remainder is nonnegative with a missing coordinate, hence zero. Here coordinate subspaces are embedded by zeros.

The orthogonal complement inside $`\mathbb R^F`$ of the projection of $K$ is just $`L\cap\mathbb R^F`$. It follows that, for entrywise product $`\odot`$,

```math
 \{g\odot v:v\in K\}
 =\left\{d:\mathrm{supp}(d)\subseteq F,\ \sum_i d_i=0\right\}. \qquad (9)
```

Indeed divide the desired coordinates by $`g_i`$ on $F$ and extend to $K$. A support of size one at $i$ would put the coordinate vector $`\mathbf e_i`$ in $L$, making $i$ immovable.

### Simultaneous concentration

For each $`i\in J`$ choose one eligible panel using it and take one test there. In a decomposition of its $`\alpha`$ select a minimal vector $`g\le\alpha`$ with $`g_i\gt 0`$. Choose $`j\ne i`$ on its support.

Each chosen panel has an optimal split with at most $r$ nonzero word vectors. If there are more, use a linear dependence of the nonzero vectors. Rescale them by one plus a small common parameter times their respective dependence coefficients. Both directions are feasible and preserve the sum. Optimality makes the objective constant along this line. Move to an endpoint that drops a vector and iterate.

Across at most $r$ tests, at most $`r^2`$ words are now used. Give each test a different nonorigin word $y$ from its panel outside **all** these supports. Mix its optimum with a small positive fraction $`\epsilon`$ of the split putting $g$ at $y$ and $`\alpha-g`$ at the origin. The resulting value still exceeds the prescribed threshold by continuity. No other test uses $y$ with positive mass.

For this word alone, change $`b_y`$ by an element of $K$. By (9) the change in its debit vector $`-\epsilon g\odot b_y`$ can be exactly $`T(\mathbf e_i-\mathbf e_j)`$ for arbitrary $`T\gt 0`$. Make all these changes in the one shared list. No other debit in that test changes. Under either rule its normalized charge tends to $`\mathbf e_i`$ as $T$ tends to infinity. If $J$ is nonempty, the maximum total load of the unit-weight tests tends to one. Divide every weight by that maximum to obtain feasible totals tending to $`|J|`$. The empty case follows from the upper bound.

**Meaning.** Even a minimal vector that supplies no positive value itself can redirect almost the entire normalized charge. The argument uses no copies of physical inequalities, and the optimizing splits can be perturbed as little as desired. It does not require exact optima to have unused positive mass on the chosen words. Consequently (8) is a supremum for strict tests, with no assertion about its attainment or the exact-optimum-only problem. Arbitrary *signed* word representatives are essential. Fixing the actual translated preimages or choosing representatives by a specified rule changes the question.

## 4. Scope checks and proof coverage

* [KERNEL, Sections 1–3](https://github.com/amcnamara/research-complexity/blob/fd2a8c31f284c40e7c842815fd541ad105558565/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-kernel/deficit.md) supplies the adverse test with $n$ transfers at additional width $4n^2$. Its row domination forces large *actual* losses even after changing representatives. Equations (6)–(9) preserve all those losses and change only where the accounting places them. This cannot certify a cubic cost for the starting lifts.
* If $Q$ is a point, (2) has value zero, there are no eligible panels and (8) gives zero.
* Every step uses the actual nonnegative factors, also when the two blocks use disjoint lists. For a fresh factorization one must recompute $K$, $`I_P`$ and $J$. The same theorem applies. After the sprint's padding the budget comparison uses $`r\le a+2b`$ and hence still $`r=o(D^{3/2})`$ along the hypothetical sequence. No invariance of individual debits across those changes is claimed.
* The earlier [overlap counterexample](https://github.com/amcnamara/research-complexity/blob/7640c81f7cd1f9186b8feccc37c0f4814f85907b/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/overlapping-bases/result.md) concerns changes of basis, and the [joint motion argument](https://github.com/amcnamara/research-complexity/blob/7640c81f7cd1f9186b8feccc37c0f4814f85907b/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/joint.md) counts overlapping tight coordinates. Here (9) changes **attribution** while keeping the factors and even the selected dual values fixed. The [restricted support comparison](https://github.com/amcnamara/research-complexity/blob/4508d253cdbcad025c179c64da823afbc0fe6a4b/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) does not control (8) on a complete factorization with all required prices.

[Charges.lean](Charges.lean) proves the signed line assertion from minimal positive support and the surjectivity in (9) for an arbitrary real subspace. It uses the annihilator of an intersection. The dual reduction, support decomposition, packing, simultaneous word choices and limits are hand arguments. The two declarations report only `propext`, `Classical.choice` and `Quot.sound`. Replay from the repository root with Lean v4.19.0 and the checkout's mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
ticket=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-share
file="$PWD/$ticket/Charges.lean"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$file"
```

The support decomposition is classical. Compare [Müller and Regensburger, Theorem 3 and Proposition 4](https://arxiv.org/pdf/1512.00267#page=6) ([journal](https://doi.org/10.3389/fgene.2016.00090)). The eligibility application uses [Braun and Pokutta, Theorem 4.4, ECCC revision 5, p. 14](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) through the cited MATRIX proof. Neither external comparison is a claim of priority for (8). Independent review of this packing argument remains open.
