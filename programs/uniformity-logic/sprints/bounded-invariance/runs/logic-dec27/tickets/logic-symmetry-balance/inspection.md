# When a positive answer is informative

This consequence uses the **exact** [private-star construction](stars.md) with $`p=1,Q=2`$, without padding. For a first-point sentence $`\theta`$ let $`B_\theta(n)`$ be its labelled count at literal half. Write $`E(\theta,N)`$ for existence of a positive size $`n\le N`$ with $`B_\theta(n)\gt0`$. The bounded question has a varying description and a unary horizon.

## Fixed description, exact unary size

For the exact sentence of [the reduction](result.md) the set $`\{1^n:B_\theta(n)\gt0\}`$ is $`\mathrm{NP}_1`$-complete under polynomial tally many-one reductions. Membership follows by guessing the graph and trying every singleton deterministically. Given a nondeterministic polynomial-time tally recognizer use its accepting path count in that reduction. The answer before division is $`n!`$ times this count. Positivity is preserved in both directions, including zero paths. For this particular sentence the canonical interpretation also removes the factorial on passing to isomorphism classes. Every position is determined by structure, order rank or partner index, so each contributing graph is rigid. The requested count throughout is on labelled graphs.

## One bounded algorithm across descriptions

Compare with [the program's order inspector](https://github.com/amcnamara/research-complexity/blob/1209b5814b99056800670fe30dffadd015512517/programs/uniformity-logic/STATE.md#full-target) for least fixed-point sentences over relational structures with an auxiliary linear order. For either problem require one computable algorithm taking the description and unary bound, polynomial in the bound for each fixed description. No procedure for obtaining a polynomial from an arbitrary such algorithm is assumed.

**From order disagreement to balance.** Given a least fixed-point description $`\chi`$, form a tally evaluator guessing the structure of size $`j\ge1`$ once, then two orders on it. Test the same relation tables with each order. Accept on exclusive or. A fixed relational signature needs polynomial space for its tables and polynomial time to guess them. There is an effective polynomial time bound for the two evaluations by formula recursion. For each positive fixed point of arity $a$, iteration from empty makes at most $`j^a`$ strict additions. Count the cost of enumerating tuples and evaluating each nested body in each round. Orders may be guessed as lists and checked.

Use the [timer construction](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) directly on this evaluator. It gives an accepting blank history only at times $`\tau(j)=2j+3+(j+2)^D`$, exactly for sizes $j$ with disagreement, with effective $D$ fixed by $`\chi`$. Use the [direct two-order trace](result.md#why-one-fixed-source-suffices) and then the exact construction for this machine. There is no universal-machine index padding in this translation. Its positive graph sizes are **precisely**

```math
 n(j)=s+12(\tau(j)+1)(2\tau(j)+1)
 \quad\text{for sizes }j\text{ with disagreement}.
```

Here $s$ is a computable constant of the graph sentence. The construction has no minimum query exception. The timer is strictly increasing, hence order disagreement through $`N\ge1`$ is exactly $`E(\theta,n(N))`$. The enlarged bound is polynomial and writable in polynomial time per $`\chi`$. For an invariance answer complement this Boolean value.

**From balance to order disagreement.** Given any $`\theta`$, take one binary input relation, guarded to be a simple graph on a nonempty carrier. Make the unary formula $`H(z)`$ by interpreting $`F(x)`$ as $`x=z`$ at each argument, avoiding capture. Extra names are available inside least fixed-point logic. This unary predicate is independent of the auxiliary order.

In that order let $U$ be the subsequence of $H$-points and $V$ the subsequence of the others. First, last and immediate successor within either subsequence are first-order definable by restricting quantifiers. Start a binary relation at the pair of first elements of $`U,V`$ and close it under taking one successor in each subsequence simultaneously. This is a positive least fixed point. In detail the generating formula at $`x,y`$ is

```math
 (\mathrm{First}_U(x)\land\mathrm{First}_V(y))
 \ \lor\ \exists a\exists b\,
 (R(a,b)\land\mathrm{Next}_U(a,x)\land\mathrm{Next}_V(b,y)).
```

Induction on the stages pairs exactly equal ranks, until one subsequence ends. Require the pair of last elements to belong to this relation. The test fails when either subsequence is empty and otherwise tests equal cardinality in every auxiliary order. Conjoin it with $H$ at the first point of the **whole** auxiliary order. A balanced graph has both kinds of starts and admits both outcomes. Every other input, including any failed graph guard, always gives false. Hence existence of a balanced graph is equivalent to order disagreement, preserving the bound. Bound zero is trivial because an empty carrier cannot have two different orders.

The translations fix all descriptions before receiving the bound. They give the same uniform algorithm requirement in both directions. For **any** disagreement in the first-point fragment one can decide existence through a bound uniformly in polynomial time per description by summing the [nonnegative pair counts](result.md#the-ordered-pair-comparison) over sizes.

## Limits

Without a bound even existence of balance for some size is undecidable over descriptions. Apply the same direct trace and graph map to a blank machine that simulates a hardwired instance and accepts upon halting. There is a balanced graph exactly when it halts, including the allowed zero-step history. This gives no lower bound on bounded inspection. The fixed-sentence unary completeness statement alone would also leave the uniform bounded question unresolved. The two description translations, independent of the numerical hardness statement, give the stated equivalence.
