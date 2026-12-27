# A constant tolerance suffices for the original clock

BALANCE · [Realization](../../../../../../OBLIGATIONS.md) · candidate for independent review

**Yes.** Keep the [fixed universal machine](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) and the [one-isolate product rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) without adding any branch. For each sufficiently large positive even $n$, one simple undirected graph of maximum degree three on exactly $n$ vertices has

```math
0\le n/2-b\le D,\qquad D=8c+2cP^2-1.
```

Here $b$ counts all singleton choices satisfying the same ordinary two-name sentence. The cell parameter $c$ and a positive control cycle length $P$ are effective constants of the fixed realization. In particular **any tolerance tending to infinity eventually accepts every even size**. The graph can have several components. It has no external labels, order, supplied computation or extra predicates.

## Why there are enough row tags

Project the clock's actual finite joint instruction table onto its control states. Keep each indexed edge, including its reads, writes and moves. A walk can follow an edge by source state alone. This is a device for assigning letters. The machine still needs all its reads to execute that edge.

There are arbitrarily long genuine accepting walks. In the [word convention](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) take the description $`e=u(1)u(1)u(3)u(0)`$. Its initial state is the accepting halt. The words $`y=f(e)f(\varepsilon)1^s`$ for $`s\ge0`$ all pass the inner test. Already at $s=0$ the length is 20 and the index is 2095800. The outer machine can guess the positive integer $j$ whose numeral is $1y$ and can accept in $`T(j)=2j+3+(j+2)^d`$ transitions. These lengths are unbounded.

Consequently some directed cycle occurs on a walk from the initial state to the accepting halt. Find such a cycle by finite reachability, take a path to its base and a path from there to the halt. Let $a$ be one plus the length of their concatenation and $P$ the cycle length. The initial state differs from the forced halt, hence $a\ge2$. Inserting $t$ copies of the cycle gives a walk for **every** side $`w=a+Pt`$, $`t\ge0`$. Equivalently, repeat a closed subwalk of a long accepting run. The resulting tags need not describe a legal computation. In particular repeating the guess while retaining the old suffix makes no assertion about the timer's legal duration.

## Where the allowance goes

On each such square use the walk for the uniform row tags, keep every symbol blank and erase **every** head, including at the first corner. The [predicate audit](local.md) shows that the geometric, control, stop, read, boundary, copy and arrival tests then pass everywhere. Only initialization of the head bits fails, all at the same cell. The original port test checks structure at visited cells and requires the full letter rule at the start. Exactly the shortened corner tail loses its $c-1$ eligible votes.

Put $N=n/2$. If

```math
n\ge16c\big(a+P\max(a,17)\big)^2,
```

the [eight-square lemma](packing.md) produces eight available sides with total area $S$ and $`N=cS+r`$, $`0\le r\lt2cP^2`$. It pairs opposite displacements about one centre so that linear terms cancel. Their graphs use $2cS-8$ vertices. Add $8+2r$ isolates. The isolate guard passes and none of these isolates votes. Thus $`b=c(S-8)`$ and $`N-b=8c+r`$, proving the claim. This is an existence construction at the given size. It uses no independent choice of graph for different marks.

## The suggested four squares

In the literal guess phase the first mark is compulsory. Subsequent marks take one tick each, with closing the guess a separate delimiter write. **If the optional mark returns to the same control state**, a single valid accepting path through that state works with arbitrarily many extra copies of that indexed edge. Then $P=1$ and every side at least $a$ is available. A duration ledger alone need not specify the state names or rule out a redundant phase bit. The proof above covers that ambiguity.

For this unit loop, put $`K=\lfloor N/c\rfloor`$. Represent $K$ by four nonnegative squares. Drop sides below $a$, including zeros. If $`K\gt4(a-1)^2`$ at least one remains. Write $k$ for the retained count and $B$ for the discarded area. Put $`r=N-cK+cB`$ and use $`J=k+2r`$ isolates. The [exact count](local.md) gives

```math
N-b=ck+r-[J=1]\le 5c-1+3c(a-1)^2.
```

In particular a single retained square with zero remainder gets its isolate vote. The missing vertex per corner is included even when there is no small summand.

One can also take $D=5c-1$ for the unit loop at a later effective onset. Write $`K=4^u V`$ with $`4\nmid V`$. For $`V\gt(48a)^6`$, [Jacobi's count and the elementary triple bound](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/supply.md) give at least $8V$ signed ordered representations of $V$ and at most $`4(2a-1)48V^{5/6}\lt8V`$ with a coordinate of absolute value below $a$. Scale the absolute values of an avoiding representation by $2^u$. For smaller $V$, any representation works after dropping zeros when $`K\ge a^2(48a)^6`$, since then $`2^u\ge a`$. Thus eventually $B=0$ in the same count.

## Scope of the conclusion

* **Finite control.** The progression proof works for any implementation with an accepting state walk through a cycle, the specified unguarded halt and the same product tests. Changing the implementation can change $c,P,a$ and the onset. No additional accepting time is required.
* **Local predicates.** The precise loss depends on the actual tests. For example, replacing the cell rule $R(z)$ by $`R(z)\land R(hz)`$ preserves the everywhere-valid systems, alphabet and exact spectrum. On the very same squares it loses a further $c$ votes per square at the horizontal predecessor of the corner. Any fixed finite list of such redundant translates still costs only a bounded number of cells. The exact-spectrum [black-box premise](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/statement.md) specifies only equality. This argument gives no constant guarantee for arbitrary other compilers. In particular it needs the headless letters and the stated tests.
* **Small tolerances.** In the [earlier shifted-size law](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/squares.md) every checked cell must vote for $`D\le c-2`$ at large even sizes. For $`2D\lt c`$, querying $`2cK+2D`$ with tolerance $D$ recovers whether $K$ is an actual accepting area. Nonsquare $K$ already give infinitely many failures. With the exact clock reduction this range retains binary $`\mathrm{NE}`$-completeness. The earlier [one-vote transition](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/tolerance.md) used a different machine that supplied extra legal sides. Here the allowance pays for failed cells in the original sentence.

The least sufficient fixed tolerance remains open. The construction removes information from the growing-tolerance existence question on even sizes. It supplies no algorithm for exact balance, lower bound for unrestricted deciders or class separation. [Evidence and replay](evidence.md) distinguish the proof, attribution, finite checks and formal scope.
