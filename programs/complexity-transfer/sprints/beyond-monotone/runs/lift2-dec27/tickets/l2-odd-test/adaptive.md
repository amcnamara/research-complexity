# When the next witness can depend on the answers

**SUPPORT · circuit · information comparison.** The [independent exposure theorem](exposure.md) concerns a fixed union chosen before the fresh input. An address can be found first if fresh answers may guide later queries. Here is a separate comparison to locate that distinction precisely.

Fix a law. Use only its supported expressions. A query names **any** one supported expression and learns every bit in it. Charge one query, ignoring the internal computation and the choice of the next expression. The evaluator must agree with a monotone Boolean test on the upward closure of supported positives and the downward closure of their paired negatives. No condition is needed on its evaluation elsewhere. This latter convention only concerns the decision tree. The test is still a monotone function on the full cube. This measures the information consulted on a path, and places no bound on the number of different paths or on the union of their gates.

At the assigned dimensions the worst exact cost in this experiment is $`\Theta(\sqrt P)`$ queries. For inverse polynomial advantage there is a lower bound $`\Omega(\sqrt{P/\lg P})`$. The inverse polynomial bounds leave a factor $`O(\sqrt{\lg P})`$ open. Neither conclusion identifies adaptive queries with independent samples or with physical gates.

## Upper bound on every law

Use the monotone test which is the OR of all supported expression conjunctions. It accepts throughout the positive closure and rejects throughout the negative closure by odd intersection. On the promise there is therefore either an expression entirely one or an expression entirely zero, and these alternatives are exclusive.

First query any expressions with more than $b$ as yet unread positions, until there are none, costing at most $`q/(b+1)`$ queries. Now choose an expression still capable of being all one, and query it. If all one, accept. If none is available, reject. Otherwise repeat. Every expression still capable of being all zero at the start of a step meets the chosen expression at an **unread** position. Any previously read common bit would have eliminated one candidate. So each step consumes at least one of the remaining at most $b$ unread positions in **every** surviving all-zero candidate. When an all-zero expression is complete one may reject immediately, and when all such candidates are eliminated one may accept. This is the usual [certificate decision-tree argument](https://www.math.toronto.edu/swastik/courses/rutgers/topics-S20/lec3.pdf) with a whole certificate as one query. It costs at most $`q/(b+1)+b`$ queries for $`b=\lceil\sqrt q\rceil`$. A direct circuit for the chosen test has price at most the sum of supported expression lengths, potentially exponential.

## An adverse array law

Choose $`m,k\ge1`$ with $`h=m+2mk(k-1)\le P`$. Work before [the fixed augmentation](exposure.md#an-admissible-law-with-scattered-relevant-positions) in dimension $`P+d`$. Use unit directions $`u_i`$ for $`i\in[m]`$, one $`\theta`$, $g$ dummies and $`P-h`$ filler directions. Set $`t=\sum_i u_i`$, and let $F$ consist of $`t+\theta`$ and the dummy directions.

For each $i$ use two $`k\times k`$ arrays indexed by $`c=0,1`$, with label $`u_i+c\theta`$ for array $c$. In each row use $`k-1`$ new private directions as the first columns, and the sum of those directions and the array label as the last. Use disjoint directions for all rows. Each complete row sums to the array label and **any** $`k-1`$ entries project to a basis on that row's private directions. Use two copies of each filler, one copy of each dummy and $`2m(k-1)^2`$ zero columns as additional variable positions. There are exactly $`2P+g`$ variables and full rank, with independent designations.

Start with an independent uniform missing slot per row, in both arrays, and choose a uniform marked row for each array, independently. Choose independent fair bits $`b_i`$. In group $i$ fill back the missing slot of the marked row of array $`b_i`$. Leave all other missing slots empty. This gives $W$ upon adding one copy of each filler. Add all dummies to obtain $Y$. The enabled columns in $W$ are independent, since after the private pivots the one complete row per group supplies $`u_i+b_i\theta`$. There are exactly $P$ enabled positions. Write $`z=\sum_i b_i\bmod 2`$.

* At $`z=0`$, $W$ is a positive endpoint, and its expression consists of the $m$ complete rows.
* At $`z=1`$, $Y$ spans an independent hyperplane through $F$ missing $t$. Its normal takes value one on $`\theta`$, value $`b_i`$ on $`u_i`$ and zero on fillers and dummies. Its values on all enabled positions vanish. On the missing slot of any incomplete row its value must be the value of the row label, by summing the row. Thus precisely the missing slots of the opposite array in each group have value one.

Use the fair mixture of $`E(W)`$ at even parity and $`\overline{E(Y)}`$ at odd parity. As in [the address calculation](exposure.md#an-admissible-law-with-scattered-relevant-positions) these are positives and the normal gives the old positions of the complemented witness. In either orientation **every** supported witness reads exactly $k$ array positions per group. On each of $`E(W),\overline{E(Y)}`$ the outside positions are fixed. Both restrictions are always in the required promise by the subset comparison in [passes.md](passes.md#two-restrictions-at-the-same-weight).

## Even arbitrary probes have a cost

Permit arbitrary adaptive probes of at most $`sk`$ distinct array cells per group, in any interleaving, and give all outside positions. This covers $s$ witness queries. For each of the two orientations one can additionally disclose whether the queried cell would be the filled cell for **either** bit choice, and reveal $`b_i`$ upon such a hit. Until the first hit in group $i$, the answers there are those of the original one-missing-slot array, with the appropriate orientation, independent of $`b_i`$.

For one group, follow the algorithm on the original arrays with no hit flags, to the end of its probe budget. It encounters the first potential hit exactly when it probes a baseline missing slot in a marked row. The marked rows are independent of that baseline path. The hit probability is therefore at most the expected number of missing slots found on the path divided by $k$.

To bound that expectation, fix all other rows and algorithm coins. For a particular row let $r$ be the number of distinct cells the baseline path would probe there if all its cells were present. Extend any partial algorithm arbitrarily within budget on unrealized histories. Until the first missing slot the real probes follow that same order. The probability of finding it is $`r/k`$. The expected number of probes on the row is at least

```math
 \sum_{j=0}^{r-1}(1-j/k)
 =\frac{r(2k-r+1)}{2k}
 \ge\frac{r(k+1)}{2k}.
```

Summing over rows gives at most $`2sk/(k+1)`$ expected discoveries and hence hit probability at most $`\min(1,2s/(k+1))`$.

The probability of hits in **all** groups is at most the product of those bounds even for interleaving. To see this, at each local history take the best remaining probability of a hit using the remaining local budget, with value one for an already successful group. Conditioned on a fixed global history the group data remain independent because a fixed decision path imposes only separate local answer conditions. A probe changes one factor and cannot raise its conditional expectation by the definition of the local optimum. Thus the product cannot increase in expectation. At termination it dominates the event of all hits.

If some group remains unhit, the parity is still fair given the entire flagged transcript. Couple the two orientations by running the ordinary orientation for one bound and the complemented orientation for the other. In either run the accepted indicator has correlation with $`(-1)^z`$ of absolute value at most **one half** the all-hit probability, by subtracting the constant one half and using fairness off that event. Since parity is fair, the two conditional differences in [equation (1)](passes.md#two-restrictions-at-the-same-weight) yield

```math
 \Delta_\mu(T)\le\min(1,2s/(k+1))^m .
```

Take $`k=\lfloor\sqrt{P/(2m)}\rfloor`$, which fits at large $P$ for either of the choices below. One group forces $`\Omega(\sqrt P)`$ queries for constant advantage. Taking $`m=\lceil\lg P\rceil`$ forces $`\Omega(\sqrt{P/\lg P})`$ for inverse polynomial advantage.

The adverse law itself has a cheap test when all raw bits are available. On ordinary words detect each bit value by an OR of complete-row conjunctions in the corresponding array. On complemented words detect it by an AND of nonempty-row disjunctions in the **opposite** array. Use one added high pivot and one low copy as orientation flags. Accumulate both parity signs and select the required parity in each orientation. This costs at most $`4m(k^2-1)+12(m-1)+3=O(P)`$ binary gates. Thus the adaptive obstruction concerns the allowed source of fresh information.
