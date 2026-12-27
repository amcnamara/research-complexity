# Which quantifier can move past the oracle?

The [sparse construction](setup.md) gives one oracle for each prescribed $g$. This dependence is necessary. In fact there is an exact converse at a fixed recursive oracle, with no sparsity hypothesis.

Keep the model of the construction, $`L=|M|+2`$, and let $`\mathcal G`$ contain the nondecreasing unbounded positive integer functions on positive lengths, bounded by the identity and computable in polynomial time on unary inputs. In every assertion below, each inspector is deterministic and **correct on all pairs**. A clock on empty sources applies at every horizon when $`t_M=\infty`$.

**Proposition.** For each fixed recursive membership oracle $A$, the following statements are equivalent.

1. Some inspector has time $`2^{O(L)}(n+L)^{O(1)}`$ on all pairs.
2. Some inspector has time $`2^{O(L)}(n+L)^{O(1)}`$ on empty sources.
3. For every $`g\in\mathcal G`$ there exists an inspector with time $`2^{O(Lg(L))}(n+L)^{O(1)}`$ on empty sources.

In item 3 the inspector, constants and polynomial degree may all depend on $g$. There need be no procedure selecting them. Item 1 implies an everywhere bound of the form $`(n+L)^{f(M)}`$ with a total computable exponent, by absorbing $`2^{cL}`$ into $`(n+L)^{cL}`$.

## The compiled question

Use the [single-auxiliary construction at the assigned revision](https://github.com/amcnamara/research-complexity/blob/aaba142e6bd5d70ffab28385f9f78297d4e56960/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-empty/auxiliary.md#one-short-auxiliary-with-explicit-accounting). From $M$ and unary $n$ form a blank source $F$ that simulates only the first $n$ steps of $M$, accepting exactly on the witnessing branches, and a unary bound $u$ covering all branches of $F$. With absolute constants,

```math
\lambda=|F|+2=O(L+\log(n+2)),\qquad
u=(n+L)^a,\qquad
t_M\gt n\ \Longleftrightarrow\ t_F=\infty\ \Longleftrightarrow\ t_F\gt u.
```

The length estimate matters. For clarity, frame the code and binary horizon in $s$ bits. With block size $`b=\max(1,\lfloor(\log s)/2\rfloor)`$, use one dispatch state per block pointing to a printer named by the block. The shared printer states are binary suffixes of length at most $b$, each emitting a bit and going to the next suffix. A unary counter gets the next dispatch state by a scan from the left. The last block's padding is ignored by the framing. The number of states is $`O(1+s/b+2^b)`$, so the explicit fixed-tape list including binary destinations takes $`O(s)`$ bits. Initialization time is polynomial in $s$. The fixed interpreter tracks the remaining steps and simulates all tapes and charged queries with polynomial overhead in $n+L$. Compilation also costs polynomial time. This is the transition-destination encoding used in the cited construction. See [Aaronson, Lemma 17](https://www.scottaaronson.com/papers/bb.pdf#page=16) for the classical coding principle.

Item 1 implies 2 and 2 implies 3 by $`g\ge 1`$. The direct conversion from 2 to 1 works even without recursiveness. Run the empty-source inspector on $`(F,1^u)`$ with a cap $`2^{c\lambda}(u+\lambda)^c`$ covering its empty guarantee. Take its answer if timely and answer acceptance on timeout. Every negative original input makes $F$ globally empty, so a timeout there is impossible. The cap and its simulation cost, including construction of $F$ and unary $u$, fit item 1. In particular a bounded factor in place of $g$ in the main question never gives the proposed separation.

## The converse for arbitrary choices of inspector

Suppose item 1 fails. We build a single $`g_A\in\mathcal G`$ for which item 3 fails. Enumerate all deterministic oracle programs $`J_1,J_2,\ldots`$, including partial and incorrect ones. For fixed positive integers $r$ and $`j\le r`$, form a total test on the **original** input by compiling $F,u$ and running $`J_j(F,1^u)`$ up to

```math
B_r(\lambda,u)=2^{r^2\lambda}(u+\lambda)^r
```

steps. Use its verdict if timely and well formed, and answer acceptance otherwise. For fixed $r,j$ the bound on $`\lambda`$ gives this test the running time in item 1, whether or not $`J_j`$ makes any correct decisions. Therefore it makes an error somewhere.

An ordinary generator with a decider for $A$ hardwired performs the following stages $`r=1,2,\ldots`$.

* For every $`j\le r`$ search all valid original pairs in length order until this total test gives a wrong verdict. Exact comparison is decidable by finite exploration using the recursive oracle. Each search terminates by failure of item 1, including for partial $`J_j`$.
* Retain the maximum compiled length $`\lambda`$ seen on the chosen counterexamples for this stage. Spend at least $`\lambda+1`$ further ordinary steps for that maximum before emitting one completion signal. Then start the next stage.

Define $`g_A(x)`$ to be one plus the number of signals in the first $x$ ordinary steps of the generator. This is a polynomial-time unary function. Simulate just $x$ steps of one fixed machine, counting signals, with the cost of evaluating $A$ internal to the simulated computation. The generator is independent of the input length used to observe it. There is no signal on the first step and at most one on any later step. Thus $`1\le g_A(x)\le x`$ for $`x\ge 1`$. The function is nondecreasing and all stages finish, so it is unbounded.

At every selected counterexample of stage $r$, its compiled length $`\lambda`$ satisfies $`g_A(\lambda)\le r`$. The signal for stage $r$ is strictly later than the first $`\lambda`$ steps. This holds even if the search at that stage took far longer than the length itself.

If item 3 held for this $`g_A`$, take a correct program $`J_j`$ and an integer $c$ covering every empty input by $`2^{c\lambda g_A(\lambda)}(u+\lambda)^c`$. Choose $`r\ge\max(j,c)`$. At the counterexample found for $j$ in that stage, the original answer must be negative. On a positive input either the correct verdict or the default would be positive. Thus $F$ is empty there. But

```math
2^{c\lambda g_A(\lambda)}(u+\lambda)^c
\le 2^{r^2\lambda}(u+\lambda)^r ,
```

so the verdict was timely and correct, a contradiction. This proves the converse.

The fixed-oracle argument uses recursiveness only to search for errors by an ordinary computation. It does not turn one prescribed unbounded setup allowance into a single exponential one. For any individual allowed $g$, [the construction](setup.md) rules out that implication at a sparse recursive oracle, even with a fixed quadratic dependence on the unary horizon.
