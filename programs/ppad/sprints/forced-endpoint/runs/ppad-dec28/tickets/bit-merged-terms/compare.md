# Two ways to colour the switched count chain

**MASS · candidate for the mass obligation.** On the same lifted formula, one two-colour merger costs exactly four and another costs at least one quarter of the original exponential mass for an identity on the full cube. Both allow either colour alone to occur. The identity on the full cube imposes an extra requirement on mixed inputs. The comparison below specifies where it is used.

## Input and prices

Use the [switched chain, (1)–(3)](https://github.com/amcnamara/research-complexity/blob/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/result.md) and its [review](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md). These are internal dependencies. For $`n\ge 2^{24}`$ put $`D=\lfloor n/(64\cdot4097)\rfloor`$, $`q=\lfloor D/8\rfloor`$. Write $`L_*`$ for minimum real absolute mass in the reviewed model. Its estimates are

```math
2^{q/2}\le L_*\le O(n\log n\,2^n).
```

For clarity, each main link takes $n$ ones and a layer of population $`C_{i-1}`$ with $`C_0=n+1`$ fixed. It routes them through $512$ consecutive Beneš networks on $`M=2^{\lceil\log_2(8n)\rceil}`$ positions, then compares with two copies of each activity of the next layer of $2n$ bits. Its target population is $`2C_i`$. The terminal link compares a routing of layer $n$ to $n$ ones. Use zero padding. Raw inputs are activities and every row output. There are no switch selectors. A switch fails if the two incoming and two outgoing bits have unequal sums. A comparison fails on inequality. Every raw bit is the XOR of two private input bits. A label is a particular lifted clause, fixing all involved pairs to one forbidden pattern. Thus a failed constraint supplies exactly one label there. Every input has a failure already in the first link, by odd versus even population.

Write $X$ for this lifted cube. Fix a colouring of the labels, with red $1$ and blue $0$. Let $`V_c`$ be the union of the violation sets of colour $c$. The pure side $`A_c=X\setminus V_{1-c}`$ consists of inputs with **only** colour $c$. Put $`A=A_0\cup A_1`$, and $`b|_{A_c}=c`$. Mixed inputs lie in both violation unions. For a literal cube $Q$ the exact merged rule is

```math
(Q,c)\text{ legal}\quad\Longleftrightarrow\quad
Q\subseteq V_c\quad\Longleftrightarrow\quad Q\cap A_{1-c}=\varnothing .
```

Equivalently, the partial assignment has no completion satisfying every clause of colour $c$. This permits different violations at different completions. The rule is unchanged if validity is checked only on promised inputs. A cube disjoint from $A$ may be dropped in that case.

Use finite sums of indicators with arbitrary fixed real coefficients. Charge the sum of absolute values after collecting equal terms. Allow all literal refinements of either polarity, unlimited width and support, exact equality, no extension variables and no randomness. Minima exist by finiteness of the cube dictionary and a feasible bounded mass sublevel set. Distinguish three costs.

* $`H_X`$ uses legal labelled cubes summing to one on $X$.
* $`H_A`$ uses legal labelled cubes summing to one on $A$ alone.
* $`B_A`$ uses **all** cubes, without labels, summing to $b$ on $A$ alone. Mixed values can be arbitrary reals. Requiring a Boolean completion can only raise this last price.

Keeping just the red part of a promised identity computes the bit there. Every original term is legal with its inherited colour. Therefore

```math
B_A\le H_A\le H_X\le L_*.
```

The independent prediction before comparison was that a coarse union could have large correlation with the old test. A single setting bit is unavailable in this chain. The first example uses one actual wire.

## One padded comparison gives exact prices

Colour just the comparison of a specified final wire $w$ to a padded zero in the first link red, including both its lifted failures. All remaining labels are blue. Write $`w=u\oplus v`$. The two pair patterns of odd parity certify red. Each even pattern rules out red and so certifies blue. These four cubes partition $X$.

To prove optimality set every layer population to $n$. Target the first routing at its required word with just the specified zero changed to one. This word has population $`2n+1`$, as required. All later routings can meet their targets exactly. Equal-weight lists are connected by a permutation, routable by one network, with the others copying. Fix these raw values and arbitrary lifts except at the pair $`(u,v)`$. On this face the odd points fail just the red comparison. The even points fail just the last switch feeding it, since that output has changed by one. Thus all four points are promised. Any legal cube intersecting the face contains only one point there, proving $`H_A\ge4`$. The alternating sum, odd minus even, is two on the bit and at most one in absolute value on every cube. The two odd indicators attain the lower bound. Consequently

```math
H_X=H_A=4,\qquad B_A=2.
```

The same bit formula is Boolean everywhere. Fixing $`u=v=0`$ certifies blue with no common failed clause. Indeed, route the excess unit to a different padded zero instead. Now there is just one blue comparison failure, distinct from the switch failure above. Even on $A$ the two completions have no common failure.

Let $`\lambda`$ be the normalized lifted signed test in the review. Its raw law $`\mu`$ after Walsh truncation satisfies $`|\mu[w=1]|\le 2^{-249D+1/2}`$ by the [raw estimate (9)](https://github.com/amcnamara/research-complexity/blob/53d980c6d62e991edf32a5d1515cb1360507409f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/transfer.md), since $w=1$ is itself a raw comparison violation of width one. Uniform lifts give

```math
\left|\lambda[u=v=0]-\tfrac12\right|\le 2^{-249D-1/2}.
```

This legal term defeats exponential decay. The mass calculation separately excludes a stronger lower bound by any other test for this merger.

## Alternating constraints preserve the full identity cost

Order the switch rows of the first link, its comparison row, the switch rows of the second link, its comparison row, and so on through the terminal comparison. Alternate red and blue, starting with red. Give every preimage of every failure in a row that row's colour. No selector is added.

Within **one** colour the constraints are a product on disjoint blocks of raw bits. A switch occupies its own block, since each row output feeds only the following row. The two comparisons that use one activity form a block of three bits including that activity. Its next use is in the opposite colour's first switch row. Padded comparisons form singletons. Fixed ports introduce no shared variables. Every block separately admits a satisfying assignment. Satisfying all blocks of either colour gives a point purely of the other colour by unsatisfiability. Mixed points exist too, for instance by forcing failures at two disjoint switches in consecutive rows.

Under a lifted cube, just the complete pairs prescribe raw bits. A legal cube of colour $c$ must prevent satisfying at least one block of that colour, since completions on distinct blocks combine. Each such obstruction splits into at most **four** old terms.

1. Complement the outgoing switch bits. The four ports must then have weight two, including constants. A partial assignment blocks this exactly when at least three ports are fixed alike. At most one raw bit remains free. Split its pair in all compatible ways.
2. A block of two comparisons is impossible exactly when two of its three bits are fixed differently. Again at most one pair remains to split. A blocked comparison to a constant is already a violation.

Every resulting piece extends a particular lifted failure. A fully variable switch with three oriented ones fixed gives a genuine union term. Its fourth port can vary, so neither switch pattern is common. One may take the three ports at an interior row with fully variable neighbours. No other clause has all its bits fixed by those three pairs. Its absolute price under $`\lambda`$ is at most $`4\cdot2^{-q/2}`$ by the reviewed term estimate. This bound holds for every legal cube and every further refinement. Splitting a whole identity with the original coefficients gives

```math
L_*/4\le H_X\le L_*.
```

This last conversion requires equality on $X$. A signed test on $X$ alone does not test an equality restricted to $A$.

## Scope and prior work

These are hand proofs for two specified partitions. There is no prescribed partition in the single-label bound. [Göös et al., v3, Theorem 7 in Section 6.1](https://arxiv.org/pdf/2205.02168v3#page=21) compare unary Nullstellensatz and query formulations for finding a violated clause. [Braulov, Filmus and Smal, v1, pp. 3–5](https://arxiv.org/pdf/2612.37676v1#page=3) distinguish signed and weighted Hitting by coefficient rules and require a weakening of an individual input clause. Here the changed support condition is implication of a union, and the cost is absolute real mass. These comparisons establish no priority claim. The [promise calculation](promise.md) and [description map](result.md) address the two remaining changes of domain. No bound on a separator's running time follows.
