# Charging information in an order of regions

SYNTH · [family](../../../../../../OBLIGATIONS.md) · candidate. Keep the hypotheses of [the directed cut bound](cuts.md). The next bound is sharp on some instances where no directed cut takes a constant fraction of the clauses. It also gives a criterion depending only on the **actual accepting distribution**. All entropies and relative entropies are in bits.

## A union of conditional copies

Let $`P,R`$ be random subsets of a set of $j$ labels with $`P\cap R=\varnothing`$ surely. Think of predicate failures and raw failures. A choice must contain $P$ and avoid $R$. With $`a\ge1`$ an integer, there is such a random choice $V$ with
```math
 I(P,R;V)\le j/a+aI(P;R). \qquad (14)
```
Given $R$, sample $a$ independent sets from the conditional law of $P$, taking the original $P$ as the first. Let $V$ be their union. It contains $P$ and all its labels avoid $R$. Write $`P^a`$ for the tuple. By conditional independence and exchangeability,
```math
 aI(P;V\mid R)\le I(P^a;V\mid R)\le H(V\mid R)\le j .
```
For the first inequality expand by the chain rule. Each summand conditions on earlier samples. These preserve the first entropy and can only reduce the entropy given $V$. In the other direction,
```math
 I(R;V)\le I(R;P^a)\le aI(R;P),
```
by subadditivity before conditioning and additivity afterward. This proves (14). The input need not have a product distribution. The union is a certificate for a single input and need not be recoverable by either party from its part alone.

Apply this to any partition of the mixed labels into batches $B$ on an arbitrary distribution $Q$ of accepting inputs. Write $`P_B,R_B`$ for the respective failure sets, and $`j_B=|B|`$. Make the choices independently **conditional on the input**, using each pair only. For the union $V$ of the chosen indices, subadditivity gives
```math
 I_Q(X;V)
 \le\sum_B \big(j_B/a_B+a_B I_Q(P_B;R_B)\big)
 \le 3\sum_B \sqrt{j_B I_Q(P_B;R_B)}+\epsilon . \qquad (15)
```
Use $`a_B=\lceil\sqrt{j_B/I_Q(P_B;R_B)}\rceil`$ for positive information since it is at most $`j_B`$. For zero information a single deterministic choice suffices by independence and disjointness. The slack $`\epsilon\gt0`$ may thus be taken arbitrarily small.

Two conversions from (15) are useful. With $V$ drawn independently from its marginal let $`z(x)`$ be its probability of selecting true sides throughout $x$. The original conditional law is supported there, so
```math
 \mathbb E_Q[-\log_2 z(X)]\le I_Q(X;V).
```
This follows by normalizing the marginal on successful choices. Compare [HOST's reverse use under rejection](https://github.com/amcnamara/research-complexity/blob/a5b46b2af28859caf067c463a686fe3bd2bff08f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/choices.md#choosing-one-supplying-region-in-unrestricted-mixed-clauses). By Jensen there is a single choice of $Q$-mass at least $`2^{-I_Q(X;V)}`$. Alternatively at least three quarters of $Q$ has $`z(x)\ge 2^{-4(I_Q(X;V)+1)}`$ by Markov. A list of $`\lceil 2^{4(I_Q(X;V)+1)+1}\rceil`$ independent marginal draws covers in expectation at least $`(3/4)(1-\exp(-2))\gt1/2`$. Use a deterministic realization. Thus
```math
 \log_2 M(F)\le
 O\!\left(1+\inf_{\{B\}}\sum_B\sqrt{j_B I_{\mu(\cdot\mid F)}(P_B;R_B)}\right). \qquad (16)
```
This yields an observable sufficient condition for the desired scale. For instance sum of the batch informations $`O_A(L)`$ suffices by Cauchy–Schwarz. Under [HOST's hypotheses including rejection](https://github.com/amcnamara/research-complexity/blob/a5b46b2af28859caf067c463a686fe3bd2bff08f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/choices.md#sampling-and-the-two-sided-entropy-sum) equation (2) there instead forces the sum of square roots in (15) to be at least $`(2^{-19}c\nu+\omega(L))/3`$ for **every** batching. For single-label batches, (16) need not be as good as [the binary entropy formula](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/compatibility.md#consequence-under-hosts-rejection-estimates). Here we can group whole vectors of flags before paying.

## When the raw regions can all be earlier

Suppose the labels can be partitioned into $d$ classes, each with its own ordering of the regions in which each raw part reads **only earlier regions** than its own predicate. There is no bound on the number of earlier regions. Then
```math
 \log_2 M(F)=O_A(\sqrt{dNL}). \qquad (17)
```

One route uses the product law as in [the cut proof](cuts.md#one-outside-region-first). Take any remaining subset of the mixed passers with product mass at least $`2^{-D}`$, $`D=\lceil (2A+8)L\rceil`$, and let $Q$ be product conditioned on this subset. In a single order group together all its labels at the same predicate region $H$. Data processing and the chain rule give
```math
 \sum_{B\text{ in this order}} I_Q(P_B;R_B)
 \le \sum_H I_Q(X_H;X_{\lt H})
 = \sum_H H_Q(X_H)-H_Q(X)
 \le D_{\mathrm{KL}}(Q\Vert\Pr_\beta)\le D. \qquad (18)
```
The penultimate inequality drops the sum of the regional marginal divergences. The comparison uses independent regions only in the **reference**. Apply (15) and Cauchy–Schwarz over all orders to obtain a single choice covering a fraction at least $`2^{-3\sqrt{NdD}}`$ of this remainder. Remove it and continue. At most $`\lceil (D+1)2^{3\sqrt{NdD}}\rceil`$ choices leave less than $`2^{-D}`$ product mass. Every chosen index set works on the entire domain wherever its chosen sides pass. Apply [the report comparison (1)](law.md) once to the omitted mixed passers. This proves (17).

Another route makes (18) directly useful for (16). Take the joint regional reports from (1) including all needed mixed truth values. Let $Q$ be the actual law of the reports given acceptance of the whole term, $Z$ their product reference law. If $`B_0`$ consists of reports with $`Q(y)\gt 2^{(2A+4)L} Z(y)`$, its $Z$-mass is at most $`2^{-(2A+4)L}`$. Thus (1) gives $`Q(B_0)\le2^{-(2-o(1))L}`$. Every report atom of positive $Q$-mass has $`Z(y)\ge64^{-m}`$. The exceptional contribution to the divergence is at most $`6m Q(B_0)=o(1)`$. Consequently
```math
 D_{\mathrm{KL}}(Q\Vert Z)\le(2A+4)L+o(1). \qquad (19)
```
Use the reports in place of the full region inputs in (18). Only $Q$ is conditioned on the extra conjuncts. Product structure after accepting the term is nowhere assumed. In particular if every label is in one order the desired bound holds even if many different predicates read regions used by other raw clauses.

**Separation of methods.** In $b_0$ ordered regions let each of regions $`2,\ldots,b_0`$ supply a predicate for an equal number of clauses that each have a raw literal in **every** earlier region. Use distinct positions as needed. A single directed cut capturing entire raw sides can take at most one such group, because an earlier captured predicate would be a raw region of every later one. This has $`d=1`$ in (17). Repeating the same raw support pattern with all other regions for each predicate forces at least $`b_0`$ orders, since each predicate must be last somewhere. These statements concern supports. They are not lower bounds on the list size.

## Why the sum in one batch per region can be expensive

Take $a$ independent fair bits in distinct regions and impose even parity. For each odd pattern put one clause forbidding it, in **each** of the $a$ orientations. A clause uses the literal of its pivot as predicate and all other mismatch literals as raw. Under uniform even parity the product divergence is one. In the batch at a pivot, the raw failure vector identifies the entire word outside the pivot since there is exactly one odd completion. The predicate vector identifies the pivot bit. Hence the batch mutual information is one at each of the $a$ pivots. Their sum grows like $a$, despite the product divergence of one.

This phenomenon persists with biased bits as in the independent reference. For bias $`\beta\in[1/64,1/8]`$, even parity has probability $`(1+(1-2\beta)^a)/2`$. The conditional marginal at a pivot tends uniformly to $`\beta`$, so each information tends to $`H_2(\beta)`$. The divergence is at most one. One can equally use many independent copies at the reference. This is a test of a proposed **information inequality** before transferring to the plant. It is not a counterexample to (8) or to the sharper desired bound. Indeed the number of labels is $`a2^{a-1}`$ per copy and enumeration of even words costs at most $a$ bits per copy.

More broadly the count entering (17) can be improved when the last example's coarse orientations are cheap. Partition each batch further or use a joint distribution of choices of small information directly. What is missing from this argument for general cyclic incidence is a uniform bound on the **minimum weighted cost**, not merely control of the unweighted sum for one fixed partition.
