# Exact reports with a fractional cover of exceptional pairs

Use the [finite model and costs](controls.md). Write $`P_z=\{x:P(x,z)\}`$. For each incident question $z$ take its first supplier $`x_z`$ in a fixed order of $X$. In any cover of total weight at most $`2w`$ let

```math
s(x,z)=\sum_{i:\ z\in R_i,\ x,x_z\in L_i}\lambda_i .
```

Fix $`0\lt\delta\le1`$. Call an incidence exceptional if $`s(x,z)\lt\delta`$. Let $L$ be the minimum fractional cover weight of a relation $`P_E`$ between the exceptional pairs and $P$ under inclusion. It may contain other pairs but every pair in the chosen relation must receive unit coverage by rectangles inside that relation. We always have $`0\le L\le w`$.

**Claim.** Put $`J_+=1+\ln(1+\ln w)`$. At $`p=\lfloor w^{3/4}\rfloor`$ one has

```math
q_*=O\left(\frac{w}{\delta p}+\frac{L}{p}J_+^2+\log(w+1)\right). \qquad (1)
```

In particular for fixed $`\delta`$, weight $`L=O(w/J_+^2)`$ suffices for the target. There may be exceptional pairs at every question. The test permits any finite representation of their fractional cover, regardless of the size of its terms. One reports a label on a question with a certificate that cannot hurt the opposite label, or leaves it for a second rule. Charging only for the smaller side of a stand-alone protocol need not certify the larger side.

## The overlap and the endpoint

Write $`T_z=\{i:z\in R_i\}`$, $`S_x=\{i:x\in L_i\}`$ and let $`\lambda`$ denote weight on indices. If $`\lambda(T_z)\le2-\delta`$ then inclusion-exclusion gives $`s(x,z)\ge\delta`$ for every incident supplier. Below two by a fixed margin there are no exceptions. This special case also follows from the [shared weight criterion](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/mixed.md#a-criterion-at-the-requested-scale) with the same constant-factor accounting for a nonoptimal cover.

At load at most two put $`C_z=T_z\setminus S_{x_z}`$. Its weight is at most one. Every exceptional supplier covers weight strictly above $`1-\delta`$ inside $`C_z`$, and any two such suppliers cover weight strictly above $`1-2\delta`$ in common there. This statement is local to $z$. It does not bound $L$. The common reader has to work on a pair even when it cannot identify which of these suppliers or the first supplier is relevant.

## Two collections on the same incidence relation

Group questions by their first supplier. Any two members of a block have intersecting supplier supports, so for a given $y$ all permitted questions of a block forcing a label force the same one. Here a forced label means $`D_2(0,z)\ne D_2(1,z)`$, in which case the observer knows the label from $`D_1(y,z)`$. Opposite labels at fixed $y$ have disjoint supports in $X$.

For the block collection, restrict the right side of each positive term to questions whose first supplier equals the earliest member of its left side. Every term contributing to $`s(x,z)`$ survives there. Divide the weights by $`\delta`$ and remove empty rectangles, obtaining weight $`M\le2w/\delta`$. Each nonexceptional pair has block coverage at least one. Some other pairs may have positive coverage less than one. Use the full original relation in the block test. Count a block for the table only at a nonexceptional incidence.

For the other collection use a cover of $`P_E`$ of weight $L$. Request certificates on the entire relation $`P_E`$. This permits the two collections to overlap even within a question.

It suffices to work for large $w$. For bounded $w$, greedily choose suppliers admitting a new question until none remains and send their actual separate bits. Each step costs a disjoint unit of any cover because a rectangle serving a chosen pair cannot serve the next new question. The reader uses the first admitting supplier. For $`L=0`$ omit all operations with the second collection.

## Selecting the first message

Use notation $`D=\ln w`$, $`J=1+\ln D`$ and

```math
K=128w/(\delta p),\qquad k=64\max(1,L/p).
```

For a class $F$ and law $`\nu`$ on it, a collection $`c\in\{B,E\}`$ and questions $G$, let $`I_c(F,G)`$ contain the terms of collection $c$ whose left side meets $F$ and right side meets $G$. Let $`m_c(F,G)`$ be their weight. Define $`A_c(G)`$ as the suppliers in $F$ admitted by some question of $G$ in $`P_c`$, where $`P_B=P`$ and $`P_E`$ is the chosen subrelation. Thus each charged term has its left side inside $`A_c(G)`$ when restricted to $F$. Use $`a=\nu(A_c(G))`$ and binary entropy $`H(a)`$ in nats.

In collection $E$ write $`U_i`$ for left sides and $`v_i`$ for weights. Fix a global supplier law $`\mu`$ maximizing $`\sum_i v_i\ln\mu(U_i)`$. Set $`r_i=k\nu(U_i)`$, $`b_i=k\mu(U_i)`$. All $`b_i`$ are positive. Differentiating toward each point gives $`\sum_i v_i r_i/b_i\le L`$ by averaging over $`\nu`$. Use the [full gain potential](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/gain.md#full-gain)

```math
f(r)=\frac1h\sum_l\frac{lr}{l+r},\qquad d_a(r)=f(r)-a f(r/a)
```

where the $h$ scales start at $`u=1/(128J)`$ and double through the first one reaching $`D^4`$. Thus $`h=O(J)`$. For $`a=0`$ only $`d_0(0)=0`$ will be needed.

Require for **all** sets $G$ the following two tests, each at its own probability $a$, including $`a\gt1/2`$.

```math
\begin{aligned}
(1-a)m_B(F,G)&\le K H(a),\\[0pt]
(1-a)m_E(F,G)+\sum_{i\in I_E(F,G)}v_i d_a(r_i)/b_i&\le k H(a).
\end{aligned} \qquad (2)
```

For every starting supplier law split at any violating test according to membership in its $`A_c(G)`$. On the negative branch delete that set. Keep the class on the positive branch and condition the law on either branch, discarding null branches. Classes or law supports strictly decrease on each positive-probability path until termination, since probability one cannot violate either test. The potential is

```math
\frac{m_B(F,Z)}K+
\frac{m_E(F,Z)+\sum_i v_i f(r_i)/b_i}{k}
\le\frac M K+\frac{2L}k\le 3p/64.
```

Both mass terms are nonincreasing. For the nonlinear terms concavity gives nonnegative expected drop. At a charged term of $E$ its full expected drop before weighting is exactly $`d_a(r_i)`$ since the negative branch has argument zero. Thus the expected loss at a violation pays for $`H(a)`$, even at $`a=0`$. Telescoping gives leaf entropy at most $`3p/64`$ nats. Some leaf class has starting mass at least $`e^{-3p/64}`$.

Each such class is an intersection of complements of supports from $P$ and $`P_E`$. For classes shattered by the ranges of classes containing a supplier, take one supplier excluded from each class alone. Each exclusion has a witnessing question in one of the two relations, missed in that relation by all the other chosen suppliers. Within each relation these isolated pairs require disjoint units of cover weight. The dimension is at most $`w+L`$, using the original optimum of $P$ for this argument. In particular we never charge one unit to a pair of partial block coverage.

Take all nonempty classes of this form admitting a law satisfying (2). By finite minimax the large-leaf conclusion gives a distribution on these classes covering each supplier to probability at least $`e^{-3p/64}`$. The [finite sampling estimate](https://github.com/amcnamara/research-complexity/blob/7136a487f10e3d50753f4182551f74229aacc842/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels/sampling.md#a-sampling-fact) with error half this large yields a public covering list of size $`O((w+1)(p+1)e^{3p/32})\le2^p`$. Send the first containing class index. Its law is public. Using $`P_E`$ for the second test matters. Unit coverage of its entire union is used both here and in selecting certificates.

## A table for the regular incidences

At the chosen class and actual observer value, let $`G_j`$ be the incident permitted questions forcing label $j$ under $P$. Set $`a_j=\nu(A_B(G_j))`$ and $`b_j'=\nu(A_E(G_j))`$. We have $`a_0+a_1\le1`$ and $`b_j'\le a_j`$ by disjointness and inclusion. For each side count the blocks containing at least one question of $`G_j`$ with a nonexceptional incidence in $F$. Write $`n_j`$ for this count. Different blocks charge disjoint terms, giving $`n_j\le m_B(F,G_j)`$. The two sets of counted blocks are disjoint. There are at most $w$ blocks in all, since their first suppliers each admit a question missed by all earlier suppliers.

We can specify the required labels on all counted blocks in $`O(K+\log(w+1))`$ bits. To see this, suppose $`a_j=a\le a_{1-j}`$. If $a=0$ use the other label everywhere. Otherwise $`0\lt a\le1/2`$ and (2) gives

```math
n_j\le2K H(a),\qquad n_{1-j}\le K(1+\ln(1/a)).
```

Indeed $`H(t)/(1-t)\le1+\ln(1/(1-t))`$. A random table assigning $j$ independently with probability $a$ has negative log success probability at most

```math
2K a(1+\ln(1/a))\ln(1/a)+2K a(1+\ln(1/a))=O(K).
```

For fixed counts the bias $`n_j/(n_0+n_1)`$ is at least as good, and an empty requirement needs no bias. For every pair of counts, take $`\lceil e^{C K}(1+w\ln 3)\rceil`$ independent tables for a sufficiently large absolute constant $C$. There are at most $`3^{\lfloor w\rfloor}`$ partial labelings. The union bound gives a fixed library for that pair. Send the counts and an index. Any unconstrained bit in this table may be wrong on an incidence that requires the other collection.

## A certified answer on one side of the second collection

We now give a partial rule for each $j$ with $`b_j'\le1-D^{-2}`$. It must answer on all of $`G_j`$ with an incidence in $F$ under $`P_E`$. It may abstain elsewhere. Whenever it answers on a forced legal question in the class, its answer must be correct for the **original** relation. Its length is $`O(kJ^2+\log(w+1))`$ bits.

Let $G$ be any remaining subset of the required questions, $`a=\nu(A_E(G))`$. By (2) and nonnegative gain,

```math
m_E(F,G)\le k H(a)/(1-a)\le 4kJ .
```

At $`a\le D^{-2}`$ this is $`O(k/D)`$ by the sharper entropy estimate $`H(a)\le a(1+\ln(1/a))`$ with the zero convention. In the middle range $`D^{-2}\le a\le1-D^{-2}`$ use

```math
\frac{H(a)}{1-a}\le 4Ja,\qquad
\frac{H(a)}{\ln(1/a)}\le 8Ja .
```

For the first bound use $`1-a\ge1/2`$ if $`a\le1/2`$, and $`1+\ln(1/(1-a))\le2J`$ otherwise. The second follows from $`\ln(1/a)\ge1-a`$.

For $`u\le r\le D^2`$ the [scale calculation](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/gain.md#full-gain) gives

```math
d_a(r)\ge r\ln(1/a)/(16h).
```

For $`a\le1/2`$ use the scales between $r$ and $`r/a`$. For $`a\gt1/2`$ take a single scale $`l\in[r,2r]`$. Its contribution before averaging is $`r(1-a)/((1+r/l)(1+al/r))\ge r(1-a)/6`$, which suffices since $`\ln(1/a)\le2(1-a)`$.

Initially choose $`\lceil k/D\rceil`$ private suppliers from $F$ such that after deleting all questions they admit under $`P_E`$, the remaining indices with $`r_i\gt D^2`$ satisfy

```math
\sum v_i r_i\le 4kJ D^2 e^{-D}.
```

This follows by independent draws from $`\nu`$, using miss probability at most $`e^{-r_i/D}`$ and the bound on initial live weight. Completeness ensures that every remaining live term is missed.

Set $`N=4096khJ`$. In the middle range we claim

```math
\sum_{i\in I_E(F,G)}v_i r_i e^{-N\mu(U_i)}\le ka/8. \qquad (3)
```

Small arguments below $u$ contribute at most $`4u kJa=ka/32`$. In the middle, (2) and the scale inequality give $`\sum v_i r_i/b_i\le128hkJa`$. The exponential factor is at most $`1/(4096hJ b_i)`$, so these terms cost at most $`ka/32`$. The initial private choice bounds the remaining terms by $`ka/32`$ for sufficiently large $w$.

For each supplier $`x\in A_E(G)`$ take the test of those indices in $`I_E(F,G)`$ whose left side contains $x$. Dividing (3) by $k$ and averaging gives one such test $R$ with $`\sum_{i\in R}v_i e^{-N\mu(U_i)}\le1/8`$, since outside that set of suppliers the tests are empty. Record it and delete all questions in $G$ admitted by this supplier under $`P_E`$. At least one unit disappears, by coverage of any one deleted pair. There are at most $`4kJ`$ tests. When $`a\le D^{-2}`$ finish by greedily adding $`O(k/D)`$ private suppliers from $F$ using the remaining weight bound.

Use the [common library for weighted tests](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/joint.md#a-common-library-for-weighted-tests) with size parameter $`2kJ`$, intensity $N$ and total weight bounded by $w$. Its proof only needs the total weight as an upper bound, using dummy probability in the second approximation. For clarity, there are at most $`4kJ`$ tests to satisfy, $`2kJ\le N\le w`$ eventually and each test has expected missed weight at most $`1/8`$. The two finite approximations there and positive association give a public library with $`O(kJ+\ln w)`$ index bits and at most $`\lceil8N\rceil`$ suppliers per list. For the recorded tests some list misses strictly less than one unit in each. It hits all deleted questions of the loop, since missing one would miss a unit in the test of its chosen supplier.

Send that index and actual separate labels on the list. On any hit under $P$ return the listed supplier's label. For private suppliers keep only those that cover a required question on this side. Each therefore admits no opposite question of $`G_{1-j}`$ in $P$. Use [the polynomial union library](https://github.com/amcnamara/research-complexity/blob/46e401492e71a9788f9373059a1e9f0fbdd8ea83/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-intermediate-weight/unions.md#a-polynomial-list-before-taking-unions) on the **original** relation. Each private supplier gets a union containing all its questions and missing $`G_{1-j}`$. Indeed the rectangle indices covering a required incidence at this supplier give probability at least $`1/w`$ of such a union under normalized optimal weights. The library simultaneously catches these intervals. Transmit $`O(k/D+1)`$ names at $`O(\log(w+1))`$ bits each. On these unions return $j$. On the rest abstain. This is the claimed partial rule, including control. It has no false answers even on questions outside $`P_E`$ that are forced in the row.

## One reader

* If both $`b_j'\le1-D^{-2}`$, send both partial rules followed by the block table. Use the first nonabstention, otherwise the table. Any forced question with no certificate must have a nonexceptional incidence in the class. Its block was counted.
* If $`b_j'\gt1-D^{-2}`$, then $`a_{1-j}\lt D^{-2}`$. Send the partial rule only for $`1-j`$. Also list explicitly the $`O(K/D)`$ counted blocks on that side, by (2). Use the rule when it answers. Otherwise use $`1-j`$ on the listed blocks and $j$ elsewhere. Every forced question on side $`1-j`$ is covered, and a forced question on side $j$ cannot share a listed block.

Finally apply $`D_2`$. Equal decoder outputs need no special handling. Pad for both modes and include their identifiers, counts, occupancy bits and all labels. The explicit list costs $`O(K+\log(w+1))`$ bits. The total is $`O(K+kJ^2+\log(w+1))`$, proving (1) since $`J^2=O(\log w)`$ for large $w$. The first index and the supplier law never go to the reader.

## Verification boundary

[Slack.lean](Slack.lean) verifies the lower bound on the one-scale gain for the upper half of the probability range and the two deficit inequalities used in [the load price](controls.md#cover-prices). [The finite checks](exceptions.py) test the gain sum, entropy and table bias numerically and the two modes on all four-status patterns of four questions in two blocks. They include cases where using only one partial rule followed by an unconstrained table gives the wrong answer. The class selection, sampling and limiting arguments above remain mathematical proofs.
