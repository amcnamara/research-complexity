# How many wrong earlier votes must a correction carry?

**MERGE · reuse · candidate.** A single score cell must support an exponentially large product of false-hit multiplicities. This is a restriction on **separate** label tests. No order on their outputs as weight or affine rank increases is assumed. The labels in a run can have incompatible partitions, errors and vetoes. Even certificates justified only on the words still to be classified suffice.

Use the [fixed comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md). Keep the ordered Lift2 split graph including its matching, request order, trees and first-core singleton charge. Set $P=16v$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. An answer is deterministic and nonuniform. Accept the entire upward closure $U$ of the coherent binary rows and reject the entire downward closure $V$ of common two-entry edge-table words of the required parities. The gap is free. Count all physical binary AND, OR and unary NOT gates, including raw complements and shared gates once. Depth, fan-out, wires, constants and inputs are free. Compare at the literal $`P^8`$ cap. Assume simultaneous induced packing, full-alphabet Index lifting and connected rational Tseitin degree.

Take $X,Y$ to be the two required signs on the [reviewed disagreement](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). Allow preliminary sequential [one-sided removals](https://github.com/amcnamara/research-complexity/blob/3323e7a5f4c44813460a99d81af6191a8234a2bd/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-local-orders/removal.md#sequential-removal-and-the-two-gate-allowances) at any fixed polynomial price. A stage accepts with $A=1$ or rejects with $B=0$, for increasing raw bits sound on the then surviving signs. Wrapping the suffix decision $G$ by $`A\lor(B\land G)`$ from back to front gives two positive filters by setting the final $G$ to zero and one. Both have polynomial price. They have values $(0,1)$ exactly on survivors among required inputs. This includes globally sound cheap families of either sign, with their producers paid. Only final filter answers can be omitted from the tests below.

## Winner and certificate

Fix a scalar score with $H$ values. At each score $j$ take the [last true label](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/escape.md#a-sufficient-condition-allowing-false-hits), including a constant default at the start. Omit empty cells from lower-bound sums. Positions never winning on the remaining promise can be dropped. Each attained position must have a unique sign. Combine consecutive equal signs into runs, from low to high priority. If $`c_j`$ counts positive-to-negative changes, there are $`r_j\le 2c_j+2`$ runs. Put $`C=\sum_j c_j`$. The positive circuit model requires increasing score cuts and labels. The obstruction permits even signed tests with the stated descriptions.

There are two laws on remaining $X,Y$ with the following property. Their construction in [the comparison test](comparisons.md) uses the control pieces to ensure deferral. A **short event** can use its own two balanced partitions, arbitrary local functions, real comparisons and additional comparisons of sums of local terms with only linearly many interacting pairs along each transcript. The choices can differ for every event. In particular one can compare local raw counts and different bounded-group affine rank sums, even when groups cross both partitions. For the two laws $`\mu,\nu`$ and fixed $`\epsilon=2^{-\gamma P}`$ every such event $E$ satisfies

```math
                          |\mu E-\nu E|\le\epsilon.                    \qquad (1)
```

Write $`M=\mu+\nu`$ for mass of total two. In a fixed score $j$ let $`W_i`$ be the words won by run $i$ and $`s_i`$ their sign. For this run choose any nonnegative weighted sum $`D_i`$ of short events, of total coefficient $`a_i`$. Impose only the following conditions on these supports.

* On $`W_i`$, cover with $`D_i\ge 1`$, or charge $`e_i=\int_{W_i}(1-D_i)_+\,dM`$.
* On the opposite sign the sum can be positive **only** where the score is $j$ and a strictly later run wins. Its integral there is at most $`b_i`$ times the mass of those later opposite winners. For zero mass take $`b_i=0`$. A pointwise upper bound there also works.
* On other words of its own sign there is no restriction.

A simple choice takes one event per label in this run including the test for the true score. Short successful computations may stop at different times and time out elsewhere. They need to cover the **winning** words. Their errors on opposite signs already discarded by a later run cost only their average multiplicity $`b_i`$. More generally the events need not reproduce the actual label on any other words. This permits choosing the evidence for a label by earlier replies, provided its selection is included in the short computation. The weights and laws are for analysis and grant no physical gates.

## Mass calculation

Set $`m_i=M(W_i)`$ and $`T_i=\sum_{h\gt i}m_h`$. By (1) and the three conditions, comparing the integral on its own sign with that on the opposite sign gives

```math
 m_i\le e_i+\epsilon a_i+
 \sum_{\substack{h\gt i\\s_h\ne s_i}}\int_{W_h} D_i\,dM
 \le e_i+\epsilon a_i+b_iT_i .                                      \qquad (2)
```

In fact (2) keeps the individual integrals. For $`m_h\gt 0`$ divide them by $`m_h`$ to get coefficients $`d_{ih}`$, setting all other entries to zero. They form a strictly upper triangular matrix. Thus the column of masses is bounded entrywise by $`(I+d+\cdots+d^{r_j-1})(e+\epsilon a)`$. Only paths through actual earlier errors of alternating signs enter this bound.

Add $`T_i`$ in (2) and iterate backwards. Restore the score subscripts to obtain

```math
 2\le\sum_j
      \left(\sum_i(e_{ji}+\epsilon a_{ji})\right)
      \prod_i(1+b_{ji}).                                            \qquad (3)
```

For perfect coverage and $`N_{ji}`$ unweighted events per run, taking $`a_{ji}=b_{ji}=N_{ji}`$ even gives $`2\le\epsilon\sum_j(\prod_i(1+N_{ji})-1)`$ by telescoping with the additive $`\epsilon`$. This proof does not test the entire OR using one partition, sum incompatible negative errors as disjoint or assume anything about the communication of the last index itself.

## What the scale excludes

Take perfect coverage and total weight $`2^{o(P)}`$ across all runs and scores, including polynomially many unit labels. Equation (3) implies

```math
       \max_j\sum_i\log_2(1+b_{ji})\ge\gamma P-o(P).                 \qquad (4)
```

The same conclusion with a possibly smaller constant holds for exponentially small total uncovered mass. Large counts at one run only contribute their logarithm. For each score separately let $`B_j=\sum_i b_{ji}`$. Concavity bounds the left side by $`\max_j r_j\log_2(1+B_j/r_j)`$. Consequently if every $`B_j\le PA`$ with $`A\ge1`$, some **one** score has

```math
               1+c_j=\Omega\left(\frac{P}{\log_2(2A)}\right).         \qquad (5)
```

Indeed at $`r_j=tP/\log_2(2A)`$ the bound divided by $P$ is at most $`t(2+\log_2(1+1/t))`$ for $`0\lt t\le1`$, and increases with $`r_j`$. An alternative sufficient condition for (5) is $`b_{ji}\le A`$ throughout. No hypothesis on the other scores of a word is used.

* Even $O(P)$ arbitrary short labels **per score** force $`C=\Omega(P)`$. So do polynomial lists with bounded mean wrong multiplicity per run, however large their correct multiplicity. The cost parameter of the last-label conversion is then at least $`\ell-O(1)`$. This excludes every growing saving by that conversion. For $`A=2^{O(\sqrt\ell)}`$ this reaches the lower midpoint $`\ell-L/2-O(1)`$ in the same class. With $`A=\ell^{O(1)}`$ it gives $`\ell-\log_2 L-O(1)`$.
* Conversely to get $H+C=O(P/g)$ with $`1\ll g\le\ell`$, some cell needs $`B_j\ge P\,2^{\Omega(g)}`$. To see this, $`r_j=O(P/g)`$ and (4) force $`B_j\ge r_j(2^{\Omega(P/r_j)}-1)`$ there. In particular, at the upper endpoint the required load is polynomially superlinear, and at the midpoint it exceeds every $`P\ell^{O(1)}`$. These are requirements on the actual false votes even if labeling a word with one correct vote in isolation is easy.
* With arbitrary polynomially many short labels the unweighted estimate alone can fall to $`\Omega(P/\ell)`$ runs. A large run can be replaced by one test for its OR if that test too is short. Arbitrary such replacements are **not** licensed by (1). The bounds apply at any fixed polynomial degree, for all sufficiently large orders and hence on all subsequences. They bound the proposed representation. A signed decision ignoring this list has no asserted short description.

[Charge.lean](Charge.lean) checks the scalar step, product bound and unweighted telescoping after passing to masses. [charge.py](charge.py) checks the claim on finite lists with ties and errors and tests a limitation of the mass argument. The comparison restriction, choice of laws, integrations and asymptotics are hand proofs. No independent review of this deduction is claimed.

## Why individual discrepancy loses the logarithm

Here is a sharp order check on (1) **as an estimate about a table of bits**. Use one score, a negative default at level zero, and $r$ alternating levels starting positive. Give each level $`i\ge1`$ exactly $`m\ge2`$ labels. Give inputs won there mass $`w_i=m^{r-i}`$, split equally among $m$ types. A type makes only its own label true there, plus all $m$ previous labels if $`i\gt 1`$, and the default. Take a separate word won by the default with mass $`w_0=w_1-w_2+w_3-\cdots\gt 0`$. Both signs have the same total $`Z\ge m^{r-1}`$. Divide by $Z$.

The default is perfectly balanced. Each label below the last level has signed imbalance zero since $`w_i/m=w_{i+1}`$. Each label at the top has absolute imbalance $`1/(mZ)\le m^{-r}`$. The last true vote is always right. Thus even an exponentially small individual discrepancy allows $`r=\Theta(P/\log m)`$ levels when $m$ grows polynomially. Taking $`m=\lceil P^a\rceil`$ with $`0\lt a\lt 7`$ and $`r=\lceil P/\log_2 m\rceil`$ gives $`o(P^8)`$ entries. These abstract types can be placed on distinct equal-weight words of a cube of dimension $`O(\log P)`$, with positive labels by OR of corresponding minimal terms at $`O(mr\log P)`$ gates, still $`o(P^8)`$ at fixed $a$. This is **not** a realization on the residual. Intersections of two earlier labels already see an entire next level. True physical short events can have much more structure than their individual means.

There is also a direct error test. At one score use incomparable words $(1,0)$ positive and $(0,1)$ negative. Use two positive votes on the first coordinate, two negative votes on the second and a final constant positive. Every earlier triggered vote is correct on each word. The last vote fails on the negative. Default and ties are irrelevant here. The top vote cannot pass (2) with zero later errors and small discrepancy while covering the positive. A check charging just disagreement among the **earlier** votes would miss the failure.
