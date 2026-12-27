# One unary size versus all sizes through a bound

CLOCK · [connected cubic spectrum](spectrum.md) · candidate

For $`n\gt0`$ let $`B(\theta,n)`$ mean that **one** labelled connected simple undirected graph of size $n$, every degree exactly three, gives exactly half true first choices for $`\theta`$. The only symbols are equality, adjacency and the first singleton. Use ordinary first-order quantification with two reusable names. The labels themselves are inaccessible. Set $`B(\theta,0)`$ false. Let $`I(\theta,n)`$ mean $`B(\theta,j)`$ for some $`1\le j\le n`$.

The inspector is one deterministic algorithm on an explicit sentence and unary $`1^n`$. Its entire time, including description processing, rewriting, setup, output and all queries, is polynomial in $n+2$ for each fixed sentence. No algorithm for computing that polynomial is supplied.

## Prescribed size

The following are equivalent, writing $`\mathrm E,\mathrm{NE}`$ for deterministic and nondeterministic time $`2^{O(b+1)}`$ on binary strings of length $b$.

1. $`\mathrm E=\mathrm{NE}`$.
2. An inspector exists for $B$.
3. There are polynomial-time unary algorithms for all individual fixed sentences, even if unrelated.
4. The one fixed sentence $`\theta_*`$ below has a polynomial-time unary algorithm.

**Upper direction.** Give the joint language a self-delimiting binary description and a binary size. Reject malformed inputs and zero. Guess one adjacency matrix. Check symmetry, diagonal, degrees **equal to three** and connectedness by iterating reachability from one point. For each possible marked vertex evaluate every subformula on at most $`(n+1)^2`$ assignments, with a further polynomial cost for projections and sequential table scans. Compare twice the number of successful vertices with $n$. No independent graph guess is made for a new vertex.

Every branch takes a fixed polynomial in $`|\theta|+n+2`$, giving membership in $`\mathrm{NE}`$ for the binary input. Under 1 the deterministic time is $`2^{O(|\theta|+1)}(n+2)^{O(1)}`$ using a linear-size description encoding, including conversion from unary. This gives 2. Fixing descriptions gives 3 and then 4.

**A hard sentence independent of the input.** Use the [fixed test and timer](../logic-clock-connected/inspection.md#the-prescribed-question) at `f7531c6fe49f247d65cfa2838e578a4c18265f39`. Here are the clock and size substitutions.

Let $U$ consist of well-formed binary codes of triples $`(P,x,1^a)`$ such that the explicitly given nondeterministic machine $P$ has an accepting branch on $x$ through $`2^a`$ steps. Use linear-size self-delimiting codes and explicit tape and action lists. A fixed simulation uses time polynomial in $`b+2^a+2`$ on each branch, including table scans, tape prefixes and a counter. This is $`2^{O(b+1)}`$. Conversely a language in $`\mathrm{NE}`$ reduces to $U$ by fixing its witnessing machine and writing $`a=K(|x|+1)`$ with a suitable fixed integer $K$. The output length is linear in $`|x|+1`$.

On a positive unary index $j$ form its binary numeral $1y$ and test $`y\in U`$. This has a known polynomial bound in $j+2$ including conversion. Use the [parallel timer](../logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) at `1c40eff9c4cafd828760b547b0fee358d5b69715` with an effective $`D\ge1`$ so the power in

```math
 T(j)=2j+3+(j+2)^D
```

strictly exceeds that bound. A blank machine guesses $`j\ge1`$ marks on data and timer tapes in parallel. Writing the left delimiter, marks and right delimiter, returning over the marks and staying once at the left delimiter costs $2j+3$ joint transitions. The right delimiter write moves left. Signal the first timer each subsequent tick. Each timer takes $j+1$ signals to cross and one to reverse in place and relay on the same transition. The first final relay occurs after exactly $`(j+2)^D`$ ticks. Run the test in parallel on other tapes, retain its result, and accept only at the final relay on success. No acceptance is possible on an endless guessing branch or at any later time on that branch of the test. This clock is for our own explicit test.

Compile this one machine by [the spectrum theorem](spectrum.md) to $`\theta_*`$ with fixed cubic cell size $`C_*`$. For every binary string $y$, including the empty one, use $j$ with numeral $1y$. Then

```math
 y\in U\quad\Longleftrightarrow\quad
 B\big(\theta_*, C_*(T(j)+1)^2\big).
```

Both the timer and square maps are strictly increasing. Exactness uses the exclusion of all other accepting counts and all other graph sizes. Fixed-degree arithmetic computes the size in binary with bit length linear in $`|y|+1`$ and polynomial work in that length. Thus the single binary spectrum is $`\mathrm{NE}`$-complete under polynomial-time reductions with linear output length. Under 4 writing the size in unary and running its fixed polynomial-time algorithm cost $`2^{O(|y|+1)}`$. Composing with the triple reduction gives $`\mathrm{NE}\subseteq\mathrm E`$. The reverse inclusion always holds. No degree of an inspector is used to construct any sentence, timer or size map.

## Inclusive control

[SYMMETRY](../logic-symmetry-regular/result.md#consequences-and-limits) at `6bccf8a91ff0ad0fd379e548d16a485af53ca1d9` already proposes the equivalence for $I$ even on connected cubic graphs. Its positive direction needs only that every witness supplies an accepting square within the bound and that a single accepting square can be connected. The original modular joins can connect several squares. Those facts suffice for $I$ and do not imply the exact-size converse used above.

The following gives both directions for the new construction as well.

* **From inclusive balance to bounded order inspection.** For a given least fixed-point sentence with auxiliary order, test at positive unary $j$ whether some single structure has disagreeing evaluations in two orders. Guess the relation tables once, guess and verify both orders, and evaluate twice. For fixed syntax all assignment scans have effective polynomial cost. A positive iteration of arity $r$ from empty admits at most $`j^r`$ strict increases. Induction over nested subformulas gives the required effective bound. Apply the same timer with its own fixed $D$, then the spectrum theorem. For $`n\ge1`$, one query through $`C_M(T(n)+1)^2`$ detects exactly a disagreement through $n$ by strict increase. Complement to decide invariance. The map has polynomial unary writing cost per description, including the fixed power, and the description is fixed first.
* **From bounded order inspection to inclusive balance.** In full least fixed-point logic guard a nonempty simple undirected graph, require exactly three neighbors at every vertex and require reachability between every pair. Replace the singleton in $`\theta`$ by equality to a fresh free vertex after renaming bound variables. This gives an order-independent set $A$ of successful starts. In the auxiliary order match the first element of $A$ to the first of its complement, then close the binary relation positively under simultaneous immediate succession within the two sets. Require the pair of last elements. This holds exactly for equal positive counts, independently of the order. Conjoin membership of the very first vertex in $A$. Precisely on balanced witnesses the two first choices can give different results. The size bound is unchanged. Complement the invariance answer.

Zero gives no positive balance witness and the empty structure has just one order. For the [full bounded criterion](../../../../../../STATE.md), the external identification is [Chen and Flum, Definitions 5–6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). Their bounded semantics performs ordered evaluation once invariance through the size holds. Conversely disjoin the model checks of the sentence and its negation on one structure of the bound size with empty relations. This recovers bounded invariance, with structure preparation charged. Thus the inclusive criterion is existence of a p-optimal proof system for tautologies.

Scanning positive sizes through the bound shows that a prescribed-size inspector suffices for the inclusive question. We derive neither a converse between the two criteria nor a strict separation. Both external existence questions remain open.
