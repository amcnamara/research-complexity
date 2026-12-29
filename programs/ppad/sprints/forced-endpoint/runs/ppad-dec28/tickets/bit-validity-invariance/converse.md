# What a face buys without a separate predicate

Here is a converse to [the joint transfer](joint.md). Use all the original eligible requests and allow full sharing. Consider tests with these two properties.

1. At every bad length for the coordinate, some miss has all its invalid names in a face $`(u,v)=(1,0)`$ for two distinct raw coordinates, with at least one invalid name.
2. On a forced tuple (5) realized at the stated length and width, with a nonempty invalid list on such a face, there is a polynomial-time way to compute the test's reply given $`M,n,Z,U,c`$ explicitly. It need work only on realizable tuples of this kind. Charge one fixed polynomial in $M+2$ and truncate attempts on other tuples.

Property 2 holds in particular for programs using evaluations only. It also holds for [the two tests](joint.md#the-special-branch-and-its-invariance) **without** the additional arbitrary marking condition. Given the list, try rows read from the repeated positions of listed words, checking the fixed probes and width as usual. If the syntax-based test passes, some listed word exhibits its repetitions. Conversely a row passing this list procedure exhibits the same word and thus forces recovery on every eligible implementation. Fallback on a forced tuple gives $c$. Property 1 follows from the constructed witnesses at every bad length.

**Theorem.** Up to common increasing polynomial padding, the disjoint failure pairs for this class are exactly the disjoint pairs from (8). In particular, for this class a universal tally $`\mathrm{NP}`$ upper bound holds exactly when all the unary existential projections in (8) are in $`\mathrm{NP}`$. This statement retains both thresholds even when the predicate is already among the verification ancestors. There is no hypothesis of an independent suffix circuit for the predicate.

## An exact normal form for all lengths

Fix $M,n$ for the [binary layout](sparse.md#model), assuming some split exists. The total $`q=g+s`$ is unique. In fact

```math
H(q)+1\le H(g)+H(s)\le 2H(q).
```

For the lower inequality one of $g,s$ is at least $q/2$, with header at least $`H(q)-2`$, and the other has header at least three. If the total increases, the greatest possible combined header saving is $`H(q)-1`$. Since $`q+1\lt 2^W`$, this is strictly below the cost $4+2W$ of another gate. All reference widths are nondecreasing.

Choose a split with largest prefix $g$. We have $`g\ge s`$ by symmetry of the header sum. Then necessarily

```math
s+1=2^\lambda\quad\text{for some integer }\lambda\ge0 .\qquad (10)
```

Suppose $`2^\lambda\lt s+1\lt2^{\lambda+1}`$. Moving one suffix gate into the prefix keeps the suffix header. Maximality forces the prefix header to jump, so $`g+2=2^{r+1}`$ where $`r=\lfloor\log_2(g+1)\rfloor`$. Instead move enough gates so the new suffix plus one is $`2^\lambda-1`$. This is positive since the interior case implies $`\lambda\ge1`$. The number moved lies between one and $`2^\lambda\le g+1`$. Hence the prefix header goes up exactly two and the suffix header goes down exactly two. This is another legal split at the same length with a larger prefix, a contradiction.

The change preserves access to all earlier inputs of the moved gates. Gate order remains unchanged. The original map references and verification result are still available in the larger prefix. The predicate may use any previous wire. In particular a marked input that was eligible at another split yields an equivalent input at this one. This is an assertion about the available split. Existence of a polynomial-time way to certify the new print as eligible is separate.

`Headers.lean` proves (10) from maximality for the actual header formula and proves the strict increase with total from monotonicity of the address width and other charges. As an additional finite check, grouping splits by the combined header for each total through 4095 gives the expected suffix in each group.

## The reduction on a unary input

At input $`1^M`$ guess the width, the two positions, lists and $c$ of (5), with a nonempty invalid list. Check the face, inclusions, distinctness and the cubic cap. Find the maximal split by trying counts through $M$. Require existence of a split. Simulate the procedure of property 2 and reject unless it predicts $1-c$. An arbitrary response on a tuple having no implementation will be harmless.

Use $u$ as the **existing** bit $p$ of (8), and all other inputs as data. Delete the $u$ position in the lists. The residual invalid list is nonempty proper, since its members all have $v=0$. The same holds for a nonempty exceptional list. Permuting raw inputs has no cost. At any successful size comparison the required verifier gives actual maps by [the face construction](sparse.md#realizing-a-validity-function-at-no-additional-gate-cost). Use the following budgets and outputs.

* For $`\varnothing\ne U\subsetneq Z`$ keep both lists, $c$ and $`(k,s)=(g,s)`$ in (8). The verifier and predicate are exactly the two target functions. Every actual print gives those two references at the maximal split.
* For $`U=\varnothing`$, or for $`U=Z`$ with $c=1$, just compare the first output to budget $g$. Use it also as the second output in (8), by choosing the residual invalid list twice with bit one and suffix zero. The actual predicate can be taken as a constant or the verifier respectively.
* For $`U=Z`$ with $c=0$ the predicate needs the complement of the verifier. If $`s\ge1`$, again compare only the first output to budget $g$, and use a suffix gate for the complement. If $s=0$, compare to budget $g-1$, rejecting a negative budget. Indeed both complementary functions depend on at least two inputs, by the face and nonemptiness. The earlier of the two required gates must occur within the first $g-1$ slots. Its table may be complemented for a single-output comparison. Conversely the one extra gate suffices.

All guesses, comparisons of lengths and production of explicit lists take a polynomial clock. The existential test of the **sizes** is exactly the residual condition (8). A positive comparison builds an eligible tuple on which the simulated reply is therefore exact. It gives a miss. A missed tuple from property 1 gives a successful row. This proves the upper direction at the original lengths. The other direction is the joint transfer. For the universal certificate equivalence, pair a single language with the empty one and unpad. A polynomial-time orientation for every menu in this class is likewise equivalent to polynomial separability of all disjoint pairs of form (8).

The argument uses the two positions for two different reasons. One supplies the common input without an extra gate, and together they give genuine maps with no gate charge. A sparse invalid list need not lie on such a face. Also, invariance of a given syntax reader says its reply is well defined on representable tuples. It does not by itself supply the polynomial procedure in property 2. The proof makes no reduction of arbitrary syntax readers to evaluation access.
