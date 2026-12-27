# A long interval immediately before a real failure

The [extra-clock counterexample](splitting.md) can be chosen with a quantitative property. Whenever [condition (3)](density.md) fails there is one recursive oracle giving the same positive deterministic effective joint inspection for $Y[h]$ with this negative guarantee for $D$.

Take **any** correct nondeterministic joint absence recognizer and total computable exponent $f$. For infinitely many distinct deterministic testers $E$ with finite first error length $M$ tending to infinity, **every** unary horizon $n$ in an interval

```math
 M-\Delta\le n\lt M,\qquad \Delta=M^{1-o(1)}
```

is clean, but its shortest accepting time exceeds $`(n+|E|+2)^{f(E)}`$. In particular the last clean query itself is included. Both the tester and the power are fixed throughout each interval. The testers vary between intervals. There is no eventual superpolynomial claim on a single globally clean description.

This refines the negative half by adapting [ORACLE's long-interval test](https://github.com/amcnamara/research-complexity/blob/1c13d1b9d550debd9ff2a4080578a3061b70d837/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-slack/sparse.md) to short nondeterministic accepting paths and the present query and guard costs. We make no sparsity assertion on the oracle. The difference from a deterministic transcript count is that every possible short accepting path would need to be excluded on a slow base. The construction searches for **one** such path at **any** horizon of the interval. If found it can make that path erroneous.

## Leave a wide interval

Use all conventions of [the splitting proof](splitting.md) with the following modifications. Repeat every pair of programs infinitely at distinct indices $i$. For the current trial set

```math
 q=4(C+1)(i+1),\quad a=qb,\quad
 t_{a,j}=2^{a+1}+j,\quad 0\le j\lt2^a,\quad m=2^{3a/4}.
```

Here $d$ still comes from the proposed bound on $`E_i`$, $C$ from $d$, and $`b=\lceil\log_2 x\rceil`$ from failure of (3) with degree $2qd$. The source code needs **none** of $d,C,q,b$ to recognize its lengths. It computes $a$ by the leading bit of $t$, checks the interval and divisibility of $a$ by four, obtains $j$ by subtraction and uses the displayed graph count. It rejects other parameters and insufficient layouts. The scale intervals are disjoint. $`L(t_{a,j})=a+2`$ is constant within one interval.

With $`s=\lfloor a^2/64\rfloor`$, $k=a$, and $`W=\lfloor(a+2)^3/8\rfloor`$, we have $`(a+1)3s\le W`$, $`a^2\le W`$ and $`(2m-1)W\le 2^{a+1}`$ eventually. The recombination inequality continues to hold. Its common charge $`r+r^3+2^{a/2}`$ is $`o(ma^3)`$, the state charge is $`O_d(a^2)`$ per graph, and $`r=da`$. The summaries, raw addresses and their dependencies are unchanged apart from the graph count. Choose $a$ also large enough to cover every horizon in this whole interval under $P$ steps at the proposed degree.

After the high decisions let $[l,u]$ be the surviving interval of slot indices. Then

```math
 u-l+1\ge2^{a-Cb},\qquad Cb/a\lt 1/(4(i+1)).
```

It has at least two slots. Start from its base, so every slot through $u$ is negative. **First** plant a successful row in slot $u$, avoiding the at most $CbP$ raw probes reserved there. This is allowed because the locked high decisions hold on every completion respecting the reservations. Freeze all other slots except $l$. Thus all slots before $l$ and strictly between $l$ and $u$ are negative. Slot $l$ still admits a negative base.

**Only now** process the small tests as before over the negative completions of slot $l$, retaining the successful slot $u$ throughout. No requirement of a globally negative block entered the recombination argument. It needs rejection of all negatives on the chosen row with the **other data fixed**. These data may include the later success. Finalize a base with first error at $`M=N(t_{a,u})`$.

## A single stage for all clean horizons in the interval

Put $`A=N(t_{a,l})`$. Enumerate the bounded paths on the base for all unary $`A\le n\lt M`$, including the untyped lengths. If **any** path accepts through $P$ steps, choose one and protect only its raw probes. Select an untouched row in slot $l$ and plant it by [the same finite argument](splitting.md#change-the-answer-at-this-slot-alone), preserving high decisions, small replies and the selected path. The new first error occurs at $A$. That path is false on its own horizon. Otherwise keep the base and the genuine later success. No factor for the number of horizons occurs in the count of protected probes.

Freeze through $P$. For a correct recognizer only the second case can occur. Earlier scales of this index were blank and later stages cannot change the answers through $M$. For every such index the entire interval is therefore slow. Repetition and fair simulation of the exponent programs give infinitely many indices for any proposed bound.

Finally $`\Delta=M-A=2W(u-l)\ge 2^{a-Cb-1}`$ and $`\log_2 M=a+O(\log a)`$. Since $i$ grows without bound and the selected scales diverge, the logarithmic width ratio tends to one. Equivalently $`M^p\le\Delta^{p+1}`$ eventually for every fixed positive integer $p$. This statement allows a vanishing fraction of the prefix. When (1) holds, the [positive ordinary implication](answers.md#joint-absence) remains valid at this same oracle.

## Controls

[Late.lean](Late.lean) verifies the logical alternative given the transplant hypothesis, the affine span inequality and the integer power comparison given the budget inequality. [interval.py](interval.py) checks 6,972 toy windows with an accepting path and 36 without one. In 3,486 cases computing the small reply before introducing the last success would give the wrong answer on the selected path. It also checks 360 finite exponent budgets. These tests isolate the order and arithmetic. The actual preservation of the short path uses the probability and reservation arguments.
