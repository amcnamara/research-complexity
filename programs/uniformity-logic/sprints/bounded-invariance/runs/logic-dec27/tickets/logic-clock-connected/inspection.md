# Prescribed size and the inclusive control

CLOCK · [one square](squares.md) · candidate

For $`n\gt0`$ write $`B(\theta,n)`$ for the existence of one connected simple undirected graph on $n$ vertices of maximum degree at most three on which **exactly half** of the choices of a singleton $F$ make $`\theta`$ true. The explicit first-order sentence uses two reusable variable names, equality, adjacency and $F$. The vertex names serve only to present the witness. No order, further colours, counting or choice of a fresh graph per point is allowed. Define $`B(\theta,0)`$ to be false. Write $`I(\theta,n)`$ for existence through $n$, that is, the disjunction of $`B(\theta,j)`$ over $`1\le j\le n`$.

An inspector receives the explicit description and $`1^n`$. It is a single deterministic algorithm, polynomial in $n+2$ per fixed description. Charge preprocessing, all description conversion, every query, and the full cost of writing unary strings. The inspector supplies no exponent. These are existence equivalences, leaving both external conditions open.

## The prescribed question

Let $`\mathrm E,\mathrm{NE}`$ denote deterministic and nondeterministic time $`2^{O(b+1)}`$ on binary strings of length $b$. The following are equivalent.

1. $`\mathrm E=\mathrm{NE}`$.
2. There is an inspector for $B$.
3. Every individual fixed sentence has a polynomial-time unary algorithm, allowing unrelated algorithms.
4. One particular fixed sentence $`\theta_*`$ defined below has a polynomial-time unary algorithm.

**From the equality.** With the size written in binary the joint language belongs to $`\mathrm{NE}`$. Use a self-delimiting description and the binary size. Check syntax, guess one adjacency matrix, check degrees, symmetry and the diagonal, and iterate reachability from one vertex to check connectedness. For every first vertex evaluate bottom up with its singleton. There are at most $`(n+1)^2`$ assignments per subformula. Scanning tables for quantification and summing successful starts to compare twice the count to $n$ all have a fixed polynomial bound in $`|\theta|+n+2`$ on every branch, even on sequential tapes. The binary input has length $`O(|\theta|+\log(n+2))`$. Thus 1 gives one deterministic bound $`2^{O(|\theta|+1)}(n+2)^{O(1)}`$ including unary conversion. This proves 2, which gives 3 and then 4.

**A counted timer.** For a given effective polynomial-time nondeterministic test on positive unary indices $j$, compile one blank machine with exact accepting times

```math
 T(j)=2j+3+(j+2)^D
 \quad\text{for precisely the successful indices }j.
```

Choose $`D\ge1`$ effectively so the power strictly exceeds every branch time of the test, including setup. Apply the [SYNTH timer](../logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) at `1c40eff9c4cafd828760b547b0fee358d5b69715`. Guess $`j\ge1`$ marks on one data tape and $D$ timer tapes in parallel. Write a left delimiter and the marks moving right, then a right delimiter moving left, return across the marks and stay once at the left delimiter. Those are $2j+3$ simultaneous steps. No infinite guessing branch accepts.

Signal the first timer each subsequent step. A timer crosses to the other delimiter in $j+1$ signals and on the next signal stays there, reverses direction and signals the next tape on the same transition. The finite product table implements simultaneous relays. The first final signal therefore occurs after exactly $`(j+2)^D`$ further steps. Run the test concurrently on separate tracks or tapes. Store a completed decision and enter an accepting halt only on success at the first final signal. No extra step follows. This strictly increasing clock uses only the cost of a test built here.

**From one fixed sentence.** Consider the language of triples $`(P,x,1^a)`$ for which the given explicit nondeterministic machine $P$ accepts $x$ through $`2^a`$ steps. Reject malformed codes and use a linear-size self-delimiting encoding, including explicit lists of tapes and actions. One fixed simulation guesses transitions and maintains the cutoff within a polynomial in $`b+2^a+2`$, even scanning the whole description and used tape portions at each step. Thus the test takes $`2^{O(b+1)}`$ time. Every $`\mathrm{NE}`$ language reduces to this one with its fixed witnessing machine and $`a=C(|x|+1)`$ for some fixed integer $C$. The output length is linear in $`|x|+1`$.

On input $`1^j`$ form the binary numeral $1y$ for $j$ and apply the triple test to $y$. The effective exponential bound becomes an effective polynomial in $j+2$, including conversion. Compile this test by the timer and [the connected square construction](squares.md) into one fixed $`\theta_*`$, with its fixed cell half $c$. For every binary $y$, including the empty string, let $j$ have numeral $1y$. Then

```math
 y\text{ passes the triple test}
 \quad\Longleftrightarrow\quad
 B\big(\theta_*,2c(T(j)+1)^2\big).
```

The equality uses the **whole** connected spectrum and strict increase twice. Binary arithmetic for the size has polynomial cost and linear bit length in $`|y|+1`$. Thus one fixed binary spectrum is $`\mathrm{NE}`$-complete under polynomial-time reductions of linear output length. In 4, writing that size in unary and running the fixed polynomial-time algorithm take $`2^{O(|y|+1)}`$ time. Composing with the triple reduction gives $`\mathrm{NE}\subseteq\mathrm E`$. The reverse inclusion is automatic. The argument uses no way of computing the degree of an inspector. Compare [Chen, Müller and Yokoyama, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) and the [previous fixed-sentence argument](../logic-clock-squares/inspection.md#prescribed-sizes).

## The inclusive question

An inspector for $I$ exists exactly when the [full bounded order inspector](../../../../../../STATE.md) exists. The latter asks for order independence of a least fixed-point sentence on all finite relational structures through the unary bound.

**Using inclusive balance to inspect orders.** At exact positive size $j$ guess one relational structure and two linear orders. Verify the orders and test for disagreement of the given sentence on that same structure. Table sizes, assignment scans and nested fixed-point iterations have an effective polynomial bound for each fixed sentence. An iteration of arity $a$ from empty can make at most $`j^a`$ strict additions. Compose the counted timer for this test with the connected square compiler. For $`n\ge1`$, ask once through the bound $`2c(T(n)+1)^2`$. Strict increase shows this is exactly the existence of a disagreement through $n$. Negate for invariance. The compiler depends only on the sentence. Compute the fixed power and write the unary result in polynomial time for that sentence. At zero there is a unique empty order.

**Using order inspection to test inclusive balance.** In full least fixed-point logic guard nonempty simple undirected graphs by the degree cap and connectedness. For example require every vertex reachable from every other by the reflexive transitive closure. Define $A(x)$ by replacing $F$ with equality to a fresh $x$ in $`\theta`$, renaming bound variables. This predicate and the graph guard are independent of the auxiliary order. Compare $A$ and its complement in that order. Start a binary positive least fixed point with the pair of first elements in the respective sets. From any pair add the pair of their immediate successors in those sets when both exist. Require a pair of last elements. This holds exactly for two nonempty sets of equal size and has order-independent truth.

Conjoin the guard, this comparison and membership of the very first vertex in $A$. Disagreement now requires balance, and on every balanced graph choosing first from either set realizes both values. Thus counterexamples agree size for size. Keep the unary bound unchanged and complement the invariance answer. The same translation accepts extra order-independent guards in full logic.

**External identification.** By [Chen and Flum, Definitions 5–6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5), the full criterion is existence of a p-optimal proof system for tautologies. Their bounded semantics adds evaluation on a supplied structure to the through-bound invariance check. An inspector and ordinary ordered evaluation supply that semantics. Conversely apply its model checker to the sentence and its negation on one structure of the bound size with empty relations and disjoin the answers. This recovers invariance. Building that structure is charged.

An inspector for the prescribed size gives the inclusive inspector by testing all positive sizes through the bound. An inclusive answer alone loses later acceptance times whenever there is an earlier success. Neither a strict separation of the external conditions nor a converse between them is derived here.
