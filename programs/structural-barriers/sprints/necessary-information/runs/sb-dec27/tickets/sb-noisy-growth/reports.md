# Short reports from small tests of joint feasibility

**Candidate lemma for the [chain obligation](../../../../../../OBLIGATIONS.md).** Two parties share a table with $n\ge1$ rows and finitely many columns. Each entry consists of a finite list of required answers $`(z,s)`$, where $z$ is a question and $`s\in\{-1,1\}`$. Lists may overlap or be empty. Within a column an occurrence identifies its row as well as its question and answer. Only the supplier knows a set $S$ of true rows.

Fix any one-bit decoder $`D_{2,r}(b,z)\in\{-1,1\}`$ with a public tape $r$ of finite support and $`b\in\{-1,1\}`$. A possible report is a vector $`v\in[-1,1]^{\mathrm{supp}(r)}`$. Given $r$, send a random sign of mean $`v_r`$ using fresh coins. Its correlation with a required answer is

```math
C_{z,s}(v)=
\mathbb E_r\,s\left(
\frac{1+v_r}{2}D_{2,r}(+1,z)+\frac{1-v_r}{2}D_{2,r}(-1,z)
\right).
\qquad (1)
```

Call a set of occurrences feasible at level $c$ if **one** vector gives correlation at least $c$ on every occurrence. This includes constant decoder columns and arbitrary offsets in (1). All sets, feasibility decisions and choices of vectors can be tabulated in advance. Use a fixed public rule for each choice.

Suppose in every column **each set of at most 100 occurrences on true rows** is feasible at level $7/20$. For any integer $`1\le t\le n`$, a single forward message of at most

```math
10^6\left\lceil 4100\,n/t\right\rceil
\qquad (2)
```

bits using independent public randomness lets both sides compute the same set $J$ of surviving rows.

* For each fixed $`i\in S`$, $`\Pr[i\notin J]\lt 10^{-6}`$.
* In **every** column the parties can identify fewer than $100t$ exceptional rows of $J$ from the table and $J$ alone. The union of all remaining lists in that column is feasible at level $1/20$.

No column is specified to the supplier. There is no charge for naming a row or a question in any round because all choices other than (2) are reproducible. The second conclusion holds on every tape when the parties share the table. The first conclusion is pointwise.

## Why 100 tests suffice

If every subset of at most 100 occurrences is feasible at level $c$, all occurrences together are feasible at level $`c-1/10`$. This is a special case of [Adiprasito, Bárány, Mustafa and Terpai, Theorem 1.2](https://arxiv.org/pdf/1806.08725v3#page=2), with each halfspace intersected with the cube and the output projected back to the cube. Here is a direct proof for these reports.

Give the tape space the inner product $`\langle v,u\rangle=\mathbb E_r v_r u_r`$. The cube lies in its unit ball. Each constraint is affine with slope vector $a$ whose coordinates are $`s(D_{2,r}(+1,z)-D_{2,r}(-1,z))/2`$, so $`\|a\|\le1`$. Start at zero. While some required correlation is strictly below $`c-1/10`$, add $`a/10`$ for the first such constraint and clip every coordinate to the cube. For any vector $u$ feasible at level $c$ on this constraint, the squared distance to $u$ after the step is bounded by

```math
\|v-u\|^2-\tfrac15\langle a,u-v\rangle+\tfrac1{100}\|a\|^2
\lt \|v-u\|^2-\tfrac1{100}.
\qquad (3)
```

Clipping cannot increase the distance. If 100 steps occurred, choose a common $u$ just for their at most 100 constraints. Its initial squared distance is at most one. Applying (3) for this same $u$ at every step gives a negative final squared distance. This proves the assertion, including repeated choices.

Apply this assertion to the true rows at level $7/20$. In each column the supplier can therefore choose a report with correlations at least $1/4$ on **all** their occurrences. Empty sets impose no conditions.

## How one block tests many obstructions

Give every row an initial integer score 4000. Retain positive scores and freeze a row forever when its score first becomes nonpositive. In each column form the following hypergraph on retained rows. For each set of at most 100 occurrences in those rows infeasible at level $3/20$, take its **set of rows** as an edge, keeping one witnessing set of occurrences for it. There may be several occurrences in one row. The edge has between one and 100 vertices.

Compute a greedy maximal matching of these edges in a fixed order in each column. Stop if all these matchings have size below $t$. In each column make the vertices of its matching exceptional. Removing them leaves no edge by maximality. Thus every set of at most 100 remaining occurrences is feasible at level $3/20$. By (3) the entire remainder is feasible at level $1/20$.

Otherwise choose the first column with at least $t$ matched edges and take the first $t$ such edges. The supplier uses its level $1/4$ report for this column on $10^6$ new independent trials, sending one bit per trial. Both parties evaluate the decoder on the **same trials and bits** at every witnessing occurrence. In each edge choose the occurrence with smallest empirical correlation, breaking ties in fixed order. Subtract 100 from its row's score and add one to each **other row** of this edge. All other scores stay fixed. The supplier can write the complete message in advance.

Each edge reduces the total score by at least one, even with repeated rows in its witness. The edges are vertex-disjoint and every score is at least $-99$. Thus the number of rounds is at most $`4099\,n/t`$ on every tape. Pad as in (2), with a final stopping test. A receiver using a different table can simply return a default at the cap.

## Risk for a fixed true row

Condition on the entire past before a round. If the fixed true row is in the matching, it is in exactly one selected edge. Its **every** witnessing occurrence has mean correlation at least $1/4$. In that edge some occurrence has mean below $3/20$ for the supplier's chosen report. Fix one such low occurrence before the trials. For the true row to lose, either that low occurrence estimates at least $1/5$, or some occurrence in the true row estimates at most $1/5$.

For any one occurrence the average of $10^6$ independent signs deviates by at least $1/20$ with probability at most $`2\exp(-1250)`$ by the bounded sum inequality. A union bound over at most 100 occurrences gives loss probability below $1/1000$. This step permits arbitrary dependence **between** the estimates. It also explains why testing only one occurrence per row could give a wrong update.

Write $`\rho=199/200`$. On a participating round the conditional expected multiplier of $`\rho^h`$ for this row's score $h$ is at most

```math
\rho+\tfrac1{1000}\rho^{-100}\le 199/200+2/1000\lt1
\qquad (4)
```

by Bernoulli's inequality. Otherwise its multiplier is one. Iterate through the padded cap. A lost row contributes at least one at the end, so the loss probability is at most $`\rho^{4000}\le 2^{-20}\lt10^{-6}`$, using $`(200/199)^{200}\ge2`$. This proves both conclusions.

Compared with [the pair procedure](https://github.com/amcnamara/research-complexity/blob/0380bd2ecca484ca9454b06c61788e05461c4e34/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noisy-second/pairs.md), this test asks whether one decoder can meet a list of inequalities. Selecting a loser even on atypical samples gives a deterministic cap. No pairwise diameter bound is required.
