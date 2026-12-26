# How much information a selection of true alternatives must carry

**HOST · family · candidate necessary conditions.** A dense term that rejects the required losers cannot frequently be covered by any fixed short list of ways to choose a true side in each clause. This holds for **preselected noncanonical conjunctions**. The supervisor proposed the binary sampling argument below for SYNTH's entropy test, conditional on this extension of [the raw result](raw.md). We verify the extension, then give a separate bound of order $k$ bits for choosing a supplying region across arbitrary mixed clauses. These are costs of specifying choices in a proof. They are not gate counts.

## Which lists are covered

Use the [original slice and promises](reserve.md#target-and-model) and the [winner law](raw.md#a-small-live-reserve-inside-the-larger-pool) $`\mu`$ throughout this note. Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$. Take a term $F$ of fixed polynomial price with $`\mu(F)\ge n^{-A}`$ for fixed $`A\ge1`$. Suppose $F$ rejects every stipulated loser. These hypotheses hold for some term of a correct OR of price at most $`n^A`$. Write $`\pi`$ for $`\mu`$ conditioned on $F$ passing.

First take mixed clauses $`r_i\lor p_i`$. The raw side $`r_i`$ is any signed disjunction. The predicate $`p_i`$ reads **one region per clause**, allowed to vary with the clause. The separate conjuncts of [the raw test](raw.md#exact-statement-and-accounting) are allowed. Fix the split before the draw. For **any** subset $I$ of indices put

```math
 G_I=\bigwedge_{i\in I}r_i,\qquad
 E_I=\{X:G_I(X)=1,\ p_i(X)=1\ \text{for every }i
             \text{ with }G_I\not\Rightarrow r_i\}.
```

Implications are on the whole weight slice. Keep any separate conjuncts as well. $`E_I`$ implies $F$. If all the raw sides in $I$ and all the regional sides outside $I$ pass, the mixed requirements for $`E_I`$ hold, since $`G_I`$ implies every raw side indexed by $I$. Both facts hold even if **no** winner has precisely $I$ as its set of regional failures.

**List bound.** For $`M=\lfloor2^{2^{-19}c\nu}\rfloor`$, the largest $`\pi`$-mass $`\delta`$ covered by a union of $M$ sets $`E_I`$ is at most $`2^{-\omega(L)}`$.

The original statement used a list of possible functions of the form $`G_F(X)`$. Here is exactly what needs changing.

1. Supply any fixed list of at most $M$ conjunctions $`G_I`$ instead. They use the original raw clauses. [The restriction calculation](raw.md#raw-clauses-become-short-trees) charges at most $`n^A M`$ conjunctions across terms, using only their fixed representations. The per-conjunction long-path error is at most $`2\cdot2^{-\lfloor c/4096\rfloor\nu/5}`$ after the common truncation error. There is no count over the possible index sets beyond the list.
2. On $`E_I`$ use the path for $`G_I`$ and the [same local filters](raw.md#only-record-path-queries-in-the-enlargement) for the remaining regional conditions. Every residual $`p_i`$ is local. If the actual winning column is retained, a different retained column gives a required loser in $`E_I`$, contradicting soundness. For the exceptional event of a unique retained column one may use the constant polynomial in that argument, or directly list the unique column per record. The reserve likelihood factor is at most $`2^{-(1/4-o(1))c\nu}`$, which still pays for the records and the list. Canonical realizability was used only for an accepting input to **supply** its own identifier. Neither step needs it for an identifier supplied beforehand.
3. The resulting bound $`2^{-\omega(L)}`$ under $`\mu`$ survives division by $`\mu(F)\ge 2^{-AL}`$. Take the maximizing finite list before the draw. There is no assertion that the union of **all** possible lists has small mass.

## Sampling and the two-sided entropy sum

For any distribution on choices of one side per clause, fixed independently of the sampled input, let $`z(X)`$ be the probability all chosen sides hold. A full choice specifies the indices $I$ where it uses the raw side. Its success on an accepting input implies membership in $`E_I`$. Sampling $M$ independent choices and then averaging over $X$ gives

```math
 \mathbb E_\pi[1-(1-z(X))^M]\le\delta .
```

For $`s\ge0`$, on $`-\log_2 z(X)\le\log_2 M+s`$ we have $`Mz(X)\ge2^{-s}`$. Use $`1-(1-z)^M\ge1-\exp(-Mz)`$ and the chord on the unit interval to get

```math
 \Pr_\pi[-\log_2 z(X)\le\log_2 M+s]
 \le \frac{2^s\delta}{1-\exp(-1)} .
 \qquad (1)
```

Zero success has infinite cost. Taking $`s=\min(\log_2 M,\tfrac12\log_2(1/\delta))`$ gives

```math
 \mathbb E_\pi[-\log_2 z(X)]\ge \log_2 M+\omega(L) .
 \qquad (2)
```

Indeed $`s=\omega(L)`$, the discarded probability is $`2^{-\omega(L)}`$ and $`(\log_2 M+s)2^{-\omega(L)}=o(1)`$. If $`\delta=0`$ the success probabilities vanish almost surely.

Now set $`a_i=\Pr_\pi[r_i=0]`$ and $`b_i=\Pr_\pi[p_i=0]`$. Independently choose raw with probability $`b_i/(a_i+b_i)`$ and regional otherwise, using any choice if both vanish. The two failures are disjoint on $F$. A raw failure contributes $`-\log_2(a_i/(a_i+b_i))`$ on that event, a regional failure contributes $`-\log_2(b_i/(a_i+b_i))`$, and two true sides contribute zero. Hence with zero contributions omitted and $`H_2`$ binary entropy,

```math
 \sum_{i:\ a_i+b_i\gt0}(a_i+b_i)
 H_2\!\left(\frac{a_i}{a_i+b_i}\right)
 =\mathbb E_\pi[-\log_2 z(X)]
 \ge \log_2 M+\omega(L).
 \qquad (3)
```

No independence of clause outcomes on $X$ is used. The random choices only supply a distribution on lists for the proof.

## Choosing one supplying region in unrestricted mixed clauses

Here every atom separately reads one region, and each clause may mix **all** regions. Include signed literals in their own regions. Combine alternatives in the same region by OR. A choice now specifies one region per clause. It succeeds if all selected regional disjunctions pass. Include all ordinary local conjuncts. In this version all clauses use the stipulated regional model, with no extra global predicates.

For any fixed distribution on such full choices we have the stronger bound

```math
 \Pr_\pi[-\log_2 z(X)\le c\lambda/8]\le 2^{-\omega(L)} .
 \qquad (4)
```

To see this, use the **full** reserve of [the prediction draw](probes.md#arrange-the-winner-without-exposing-additional-unknown-positions). Thinning in the raw test was auxiliary and never affected $X$ or its success conditioning. Each region meets the image in fewer than $`\lfloor c/2\rfloor`$ positions except on a common exception of probability $`2^{-\Omega(c\nu)}`$ before conditioning, by [the region estimate](reserve.md#draw-a-pool-independently-of-the-polynomial). Thus taking a prefix in any fixed order gives a union $U$ with $`\lfloor c/2\rfloor\le t=|K\cap U|\le c`$.

Fix a choice. It supplies a product of regional predicates implying $F$. For the actual cut take $`T=K\cap U`$ and $`J=R\cup T`$ with $R$ the full reserve. Given $`B,C,|K|,U,t,J`$, consider $t$-sets in $`J\cap U`$ satisfying the product's **inside** predicates with the known background and padding. When the choice succeeds, $T$ is the only such column, since any other gives a stipulated loser still passing all the selected predicates at the same exterior. Before imposing success, the chance of hitting this specified column is at most

```math
 (m^{1/8} k/m)^t\le 2^{-(3/16-o(1))c\lambda}.
```

Indeed the column identifies the old reserve by removing itself from $J$, paying at most $`m^{t/8}`$ times the mass of $J$, and must be contained in the independent image. Sum over $J$ as in [the all-field proof](flags.md#encode-a-small-support-into-the-reserve). The cut and numerical guesses cost $`2^{o(c)}`$. Normalize by at worst $`2^{o(L)+AL}`$ for the draw and acceptance of $F$.

Average over choices **before** adding back the common exception. Off that exception the expectation of $z$ with the event indicator is at most $`2^{-(3/16-o(1))c\lambda}`$. Markov's inequality then gives (4), since the exception itself costs $`2^{-\omega(L)}`$ after conditioning. Charging this exception separately per choice would lose the scale. If an independent choice in clause $i$ assigns probabilities $`q_{ij}`$ to regions $j$ and $`A_i(X)`$ denotes its set of true regions, then (4) implies

```math
 \sum_i\mathbb E_\pi\!\left[-\log_2\sum_{j\in A_i(X)}q_{ij}\right]
 \ge (1-o(1))c\lambda/8=\Omega(k).
 \qquad (5)
```

This does not permit a single choice to select a raw disjunction extending over many regions, as (3) does.

**Information in a successful choice.** In either version let $V$ depend arbitrarily on $X$, even randomly, but always specify a successful full choice. Use its marginal as the independent distribution defining $z$. For each $X$ the conditional law of $V$ is supported on choices of marginal mass $`z(X)`$. Its relative entropy from the marginal is at least $`-\log_2 z(X)`$ by normalizing that marginal on this set and using nonnegativity of relative entropy. Thus the mutual information $`I_\pi(X;V)`$ in bits is at least (2) in the two-sided case and at least $`(1-o(1))c\lambda/8`$ in the regional case. There is no assumption that the original circuit explicitly reports $V$.

## Which SYNTH comparisons change the test

All three cited extremal comparisons impose **density**. They can have large lists on terms accepting required losers. Equations (1)–(5) above also require **rejection**.

* [One outside negative literal](https://github.com/amcnamara/research-complexity/blob/2087bbfc04dfb151c2265be82787024e1cec73a4/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/address.md) already prevents inferring the needed short list from accepting mass alone. The direct [positive exterior test](outside.md) predates the published comparison. [The signed argument](rate.md) uses the example to explain why we retain rejection and control changes at the exterior.
* [Smaller side, (9)–(10)](https://github.com/amcnamara/research-complexity/blob/74873d5a7b15dcb20901dec243b282630bf307ff/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/matrix.md#scope-theorem). For permitted supports with smaller size $d$ satisfying $`d/L\to\infty`$, the worst logarithm of the half-mass list is $`(H_2(p/m)+o(1))d`$. The lower example can use positive clauses alone and pass on nearly all whole one-exchange neighborhoods. Thus even this stability cannot justify replacing the list deduction by a search for a short move. In the other direction, the upper bound and the noncanonical premise here exclude a dense sound term below any fixed relative margin from $`2^{-19}c\nu/H_2(p/m)`$ in this scope regime. A half-mass list contradicts the bound on $`\delta`$.
* [Clause count, (15)–(18)](https://github.com/amcnamara/research-complexity/blob/3fe802c1cb84767b93fdce20e251e1e45b71e2fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md#threshold-for-a-common-regional-side). With all regional tests on one common largest region and raw literals outside it, for $`L\le N\le L\ell^{3/2}`$ mixed clauses the worst logarithm is $`\Theta_A(\sqrt{NL})`$. In particular the list argument alone excludes a sufficiently small constant times $`(c\nu)^2/L`$ clauses. Above a large constant times this order there are density counterexamples, even at raw width $`O(\nu)`$. The [upper proof by disjointness](https://github.com/amcnamara/research-complexity/blob/3fe802c1cb84767b93fdce20e251e1e45b71e2fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md#price-of-moving-to-the-planted-law) uses conjunctions selected from a product rectangle. Their canonical realizability is unnecessary by the proof above. This transfer also works when the [additional support and overlap hypotheses](https://github.com/amcnamara/research-complexity/blob/3fe802c1cb84767b93fdce20e251e1e45b71e2fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md#price-of-moving-to-the-planted-law) there give a list of size at most $M$ covering half the accepting mass. It gives no such threshold from clause count alone for arbitrary overlapping scopes.

In particular [the overlap test, (19)](https://github.com/amcnamara/research-complexity/blob/25483c737f6e2be4d2e01f702d822116f8457a0b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/shared.md#the-unrestricted-count) gives different list costs for the written split. Moving raw literals from the inside into the local predicate can change that split. For a fixed sound term the necessary conditions apply anew to any permitted split chosen before the sample. The disjoint single-region case already has the stronger direct obstruction, since all its signed clauses can be assigned to just one group and [many groups would be necessary](outside.md#group-the-positions-before-the-draw). The decision is to retain the direct rejection arguments. The new uses of the density comparisons are the scope and clause thresholds for the list inference itself and the distinction between the two hypotheses. [SYNTH's final compatibility argument](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/compatibility.md) also gives the graph interpretation used in [the handback](result.md#what-a-choice-of-true-alternatives-costs).

## Checks

[Choices.lean](Choices.lean) verifies inclusion for a selection in a noncanonical list entry, the implication back to the clauses, and the power identity for a finite repeated-choice count. The three reports use at most `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B choices.py` here. [The finite checks](choices.py) use 79 nonempty accepting examples, including 417 noncanonical selections and 73 strict cover inclusions. They check 237 list bounds and 1,659 tails in rational arithmetic, compare the two entropy expressions numerically and test the information inequality on 200 correlated laws. The list application, probability and information arguments are hand deductions. No independent verdict or novelty claim.
