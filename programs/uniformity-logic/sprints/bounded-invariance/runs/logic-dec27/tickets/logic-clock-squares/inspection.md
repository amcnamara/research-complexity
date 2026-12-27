# One prescribed size and the inclusive endpoint

CLOCK · [exact clock](squares.md) · candidate

Write $`B(\theta,n)`$ for the existence, at positive size $n$, of one labelled simple undirected graph of maximum degree at most three on which $`\theta(E,F)`$ is true for exactly half the first vertices. Use two reusable names, ordinary first-order quantifiers, equality and no other vocabulary. Set $`B(\theta,0)`$ false. There is no input graph to the inspector. All choices of $F$ in a witness refer to the same edge relation.

## Prescribed sizes

The following are equivalent. Here $`\mathrm E`$ and $`\mathrm{NE}`$ mean deterministic and nondeterministic time $`2^{O(b+1)}`$ respectively on inputs of bit length $b$.

1. $`\mathrm E=\mathrm{NE}`$.
2. There is one deterministic algorithm for $`B(\theta,n)`$ given an explicit sentence and $`1^n`$, polynomial per fixed sentence, with no algorithm for its exponent required.
3. Each fixed sentence has a polynomial-time unary algorithm, even allowing unrelated algorithms.
4. The one fixed sentence $`\theta_*`$ constructed below has a polynomial-time unary algorithm.

**Upper direction.** With $n$ binary, the joint language belongs to $`\mathrm{NE}`$. Guess one adjacency table. Verify the graph and degree restrictions. For each first vertex give its singleton and evaluate the explicit formula bottom up. There are at most $`(n+1)^2`$ assignments per subformula. Projection over one name costs a further polynomial factor, and repeated table scans suffice. Count all true choices and double the count for the final equality. This takes polynomial time in $`|\theta|+n+2`$ on every branch, including syntax checks. A self-delimiting binary input costs $`O(|\theta|+\log(n+2))`$ bits. Under statement 1 a deterministic algorithm, including unary conversion, costs $`2^{O(|\theta|+1)}(n+2)^{O(1)}`$. This gives 2, and 2 implies 3 implies 4.

**A clock with no accidental accepting times.** For a fixed nondeterministic test with effective polynomial time on unary integers $`j\ge1`$, set

```math
 T(j)=2j+3+(j+2)^D
```

for an effective integer $`D\ge1`$ making the power strictly exceed the entire test cost. Use the [parallel timer](../logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) at `1c40eff9c4cafd828760b547b0fee358d5b69715`. In the blank machine, generate the positive number of marks nondeterministically on the data and $D$ timer tapes simultaneously. Write the left delimiter, the $j$ marks, and the right delimiter, stepping right except on the last write which moves left. Return over the $j$ marks and stay once at the left delimiter. This costs $2j+3$ joint steps. Guessing forever never accepts.

Now signal the first timer every step. A timer needs $j+1$ signals to reach the other delimiter, and one signal there to stay, reverse and relay on that same transition. The finite product control implements all simultaneous relays. Run the test on separate tapes in parallel, charging input handling and any simulation setup in its time bound. Store an early decision. Enter the accepting halt only at the first final relay and only on stored success, with no continuation. Thus the exact accepting times are $T(j)$ for positive tests. Both the machine and $D$ are fixed before any query, and $T$ is strictly increasing. This argument needs an effective clock on the test built inside the machine alone.

**One hard sentence.** Use the binary language of well-formed triples $`(D_0,x,1^a)`$ for which the explicit machine $`D_0`$ has an accepting branch on $x$ in at most $`2^a`$ steps. Use a linear-size self-delimiting encoding. One universal nondeterministic simulation checks this in $`2^{O(b+1)}`$ time, since even scanning the whole table and all tape prefixes on each step and maintaining a cutoff costs polynomial time in $`b+2^a+2`$. Any language in $`\mathrm{NE}`$ reduces to this one with $`a=K(|x|+1)`$ and a fixed witnessing machine and integer $K$. The encoded output length is linear in $`|x|+1`$.

On positive unary input $j$ form its binary numeral $1y$ and test that universal language on $y$. A known exponential clock for this one simulation becomes an effective polynomial in $j+2$, including numeral conversion. Apply the timer and then [the single-isolate construction](squares.md). Denote the one resulting sentence by $`\theta_*`$. For every string $y$, including the empty one, take $`j=\mathrm{value}_2(1y)`$. Then

```math
 y\text{ passes the universal test}
 \quad\Longleftrightarrow\quad B\big(\theta_*,2c(T(j)+1)^2\big).
```

Computing the size in binary by fixed-degree arithmetic takes polynomial time in the length of $y$ and gives bit length $`O(|y|+1)`$. Thus this single binary spectrum is $`\mathrm{NE}`$-complete under polynomial-time reductions of linear output length. With the algorithm of 4, writing the size in unary and executing the algorithm still take $`2^{O(|y|+1)}`$ time. Composing with the triple encoding gives $`\mathrm{NE}\subseteq\mathrm E`$. The other inclusion is automatic. Compare [Chen, Müller and Yokoyama, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) for exact blank halting and the [cycle comparison](../logic-symmetry-cycle/inspection.md#exact-sizes) at `f10e6e740c394b583bc0caf6063314aeef73e704` for a different graph vocabulary. This proof uses no extraction of a degree and no description that changes with $y$.

## Through a bound

The inclusive question asks whether $`B(\theta,m)`$ holds for **some** $`1\le m\le n`$. For a compiled machine the bound $`2c(t+1)^2`$ gives acceptance through $t$, including $t=0$, by strict increase and the full spectrum equality. This query loses information about later accepting times. A machine stopping at zero or after one step and a machine stopping only at zero give the same inclusive source answers.

A uniform polynomial-per-sentence inclusive inspector is equivalent to the [full bounded order inspector](../../../../../../STATE.md), as in [the previous comparison](../logic-symmetry-degree/result.md) at `65c92b2356fd6c203e4bb7815879cd642ee42c06`.

* Given a least fixed-point sentence, a unary test at $j$ guesses one relational structure and two orders. Check both orders and evaluate on the same structure, accepting disagreement. For each fixed sentence the tables, scans, and nested iterations have a computable polynomial bound. At arity $r$ a positive iteration can add tuples strictly at most $`j^r`$ times. Use the timer above followed by (2), then ask once through $`2c(T(n)+1)^2`$ for $`n\ge1`$. The entire unary output has polynomial cost per description. Complement the answer for invariance. At zero there is only one order.
* Conversely use full logic to guard the graph, positive size and the degree cap. Replace $F$ by equality to a free vertex to define the order-independent set of true choices. Compare that set and its complement by a positive least fixed point pairing the first elements in the auxiliary order and then their respective successive elements until exhausted. Require a matched pair of last elements, and require the very first vertex to be a true choice. A balanced graph has both choices for the first vertex. Exactly those graphs give disagreement, at unchanged size. Copy the unary bound and complement the invariance answer.

By [Chen and Flum, Definitions 5–6 and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5), the inclusive endpoint is existence of a p-optimal proof system for tautologies. Their bounded semantics combines order inspection with ordered evaluation. Conversely disjoin its tests of the sentence and its negation on a fixed structure with empty relations at the given positive size. This recovers bounded invariance. An exact inspector also gives the inclusive inspector by a polynomial number of calls. No strict separation or reverse implication between the two existence conditions is inferred.
