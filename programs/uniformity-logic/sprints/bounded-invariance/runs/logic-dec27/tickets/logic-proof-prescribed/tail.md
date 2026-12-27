# At one binary length the answers eventually form a final interval

Fix an ordinary first-order sentence $`\theta`$ with equality, the simple undirected edge relation and a unary first predicate, using just two reusable variable names. On the labelled carrier $[n]$ write $`b_\theta(G)`$ for the number of vertices $v$ at which the interpretation $`F=\{v\}`$ makes the sentence true. Our problem has answer yes at $`n\ge1`$ if **one** graph has

```math
 \min(b_\theta(G),n-b_\theta(G))\ge k,\qquad
 k=\lceil\log_2(n+1)\rceil .
```

Thus $k$ is exactly the length of the canonical binary expansion of $n$. An algorithm receives the sentence and $n$ in unary. There must be one deterministic decision algorithm, polynomial in $n+1$ for each fixed sentence. No selector of exponents is required.

## A quadratic bound for potentially unsafe copies

First keep $k$ fixed independent of $n$. Mark $s=2k$ distinct roots witnessing both answers, $k$ of each. We need preserve only **these evaluations**. The [previous cloning argument](../logic-synth-minority/small.md#a-small-model-with-all-obligations-paid-for) at `f38bdbf0abce50027f38075eff4eb6259878de41` uses repetition of the type for all $s$ roots together. That sufficient condition can require exponential size in $k$. Here only two roots at a time need be compared.

For root $i$ let $`t_i(x)`$ give the truth values at $x$ of every subformula of $`\theta`$ with one free variable, putting that variable at $x$. Include membership in the root singleton. Closed subformulas have common values for this evaluation. With $q$ the number of these slots put $`B=2^q`$. For an unmarked point $p$ define a set of **bits**

```math
 C_i(p)=\{E(p,z): z\ne p,\ t_i(z)=t_i(p)\}\subseteq\{0,1\}.
```

If some bit $h$ belongs to all these sets, clone $p$. Retain the old graph, connect the new point $`p'`$ to every old $`x\ne p`$ exactly as $p$ is connected to $x$, and put $h$ on the pair of distinct points $`p,p'`$. Keep the new diagonal false and all old root interpretations unchanged.

For each fixed $i$ the old unary and closed values remain correct and $`p'`$ has the unary values of $p$. To see this, write quantifiers using existential tests and negation. A quantified subformula has at most one free variable. In its matrix, once the proper unary and closed subformulas are evaluated, a pair test depends only on their values at the two points, the equality bit and the edge bit. In the induction for an old point any old witness still works. A witness at $`p'`$ for $`x\ne p`$ is replaceable by $p$. For $x=p$ use an actual $`z\ne p`$ of the same $i$-type realizing $h$. This replacement can depend on $i$. At $`p'`$ transfer a self witness at $p$ to its own diagonal and keep every other old witness. In reverse the exceptional distinct pair uses the same replacement $z$, in the other argument order if needed. A closed existential gains no new unary values and loses none. Boolean operations and atoms start and complete the induction. Hence the two signs persist on the *same* graph.

A family of subsets of the two bits with every pair intersecting, including self pairs, has nonempty intersection. Indeed if zero and one were both absent from the intersection, one set forbidding each would give a disjoint pair. So if $p$ cannot use this rule there exist $i,j$ with $`C_i(p)\cap C_j(p)=\varnothing`$. Its pair of types $`(t_i(p),t_j(p))`$ occurs **only once** in the graph. Any second point of that pair would supply a common bit. For each of the $`s^2`$ ordered pairs at most $`B^2`$ points can be so isolated.

Consequently for

```math
 n> s+s^2B^2
```

every witness graph has a copyable unmarked point. One may iterate the rule, including by choosing another point each time. The proof requires neither that the new point preserve the count of unmarked true starts nor any estimate of its own answer. It is crucial that the edge table is simple and undirected, and the formulas contain no counting quantifiers and no ambient order. The two-bit argument concerns the two possibilities for a single **unordered** pair.

## Consequence and direct upper bound

For fixed $`\theta`$ choose an effective $`k_0\ge4`$ so that $`2^{k-1}>2k+4k^2B^2`$ for all $`k\ge k_0`$. Search by doubling until the first such inequality at or beyond four. The right side grows by less than a factor of two thereafter. For these lengths the successful sizes in $`[2^{k-1},2^k-1]`$ are empty or a final interval. At the next length $k$ changes and this assertion starts afresh. A blank-machine construction using just the very last size of a block is consistent with the result. Encoding an arbitrary alternating sequence of answers inside a block is impossible.

Write $`\mathrm E=\mathrm{DTIME}(2^{O(n)})`$ and $`\mathrm{NE}=\mathrm{NTIME}(2^{O(n)})`$, taking the union over constants. **If $`\mathrm E=\mathrm{NE}`$, the requested uniform algorithm exists.** Encode a sentence of bit length $r$ by $`1^r0`$ followed by those bits and then canonical binary $n$. Check well-formedness. Guess one edge bit per unordered distinct pair, implicitly rejecting loops. For each root tabulate every subformula on assignments to the two names, using the one chosen edge table. A quantifier can scan the domain for each assignment, so even a direct table implementation with ordinary sequential lookups takes time polynomial in $r+n+1$ with a common degree. Count, compare and accept exactly on qualification. On malformed inputs reject. This is a **single** language in $`\mathrm{NE}`$ since the binary encoding length is $2r+1+k$. Under the equality its deterministic decision costs $`2^{O(r)}(n+1)^{O(1)}`$, including conversion from unary. This direction even has a common degree.

## A smaller sufficient hypothesis

Consider the assertion

```math
 \text{Every language in }\mathrm{NE}\text{ that is a lexicographic final interval}
 \text{ at each length belongs to }\mathrm E. \qquad (\ast)
```

Allow the empty interval and the full interval. The order is among **all binary strings of the same length**, including leading zeros. We show that this assertion suffices for the single algorithm, even with no effective translation from nondeterministic to deterministic machines.

Assign $`\theta`$ the integer $z$ whose binary writing is one followed by its syntax bits. At stretched word length

```math
 m=2^z(2k+1)
```

recover $z$ uniquely by removing the factors of two, then $k$ from the odd part. Use one language on strings of length $m$. Reject at length zero or for an invalid code or $k=0$. Read the first $k$ bits as an unsigned integer $N$. Accept if some size between $`2^{k-1}`$ and $N$ inclusive qualifies for the recovered sentence. This property is upward closed at length $m$. It is in $`\mathrm{NE}`$ by guessing a size and running the uniform binary test above. Decoding is polynomial in $m$, the sentence is short, and $`k\le m`$. Computing the large stretch from a presented code is unnecessary inside this language.

Given the actual sentence and unary query, handle $`k\lt k_0`$ by exhaustive finite testing. For all larger $k$ write the canonical bits of $n$ followed by zero padding to $m$ and apply the one deterministic algorithm from $`(\ast)`$. The final-interval property proves equality of answers at the **prescribed** size. Producing the stretch and writing all padding costs at most polynomial in $m$ after decoding the original input. Time $`2^{O(m)}`$ is polynomial in $n+1$ for each fixed $z$. All early exhaustive work is bounded by a computable constant per sentence. The stretch gives no common exponent. By the same argument an exponential-time algorithm for just this one stretched language suffices.

## Checks

[Twin.lean](Twin.lean) proves the isolation rule, a bound by the product of the two root and two type counts, and preservation of arbitrary existential matrix tests on types, equality and the pair bit after adding one copy. It assumes the finite lists and the unmarked domain in the bound. The identification of subformula types and induction on syntax are by hand.

[twins.py](twins.py) ranges over all 1,096 labelled graphs on three through five points, two marked roots, and existential color observations at depth one or two. Colors retain the old color and the set of adjacency and color combinations seen at **distinct** points. In 21,296 graph/root/depth cases it checked 21,924 clone choices. For 4,740 candidate points the test succeeded with no other unmarked point matching the whole type vector. For 1,680 points every individual view allowed some bit but their intersection was empty. Twelve additional seeded 50-point examples checked 912 choices. These are finite controls for the type argument, without assuming that the roots must already have opposite answers. The script also checks the stretch and the integer threshold.
