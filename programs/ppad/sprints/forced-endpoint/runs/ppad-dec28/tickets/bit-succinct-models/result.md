# When does a directed cover have to compute the endpoint bit?

**Candidate for the [unrestricted circuit obligation](../../../../../../OBLIGATIONS.md#ppad-proof-obligations).** One uniformly specified, nonexact approximation model makes the directed change test recover the exact separator cost at a smaller length within five gates. Every row admits a local error from a sublinear circuit. The model has no access to correct labels. The circuit needs to work through every possible way of padding the smaller input. Each physical gate can spoil only one of those ways.

For the ordered two-name format and $`m=64m_0`$ vertex bits with $`m_0`$ a sufficiently large power of two, let $`N,N_0`$ be the respective printed lengths. On the full promised sides the main result is

```math
C_{N_0}\le H_N\le C_{N_0}+5,\qquad N=\Theta(N_0).
```

Here $C$ counts physical AND, OR and NOT gates of a minimum exact separator over all Boolean completions. The directed cost $H$ uses one rooted circuit, one fixed model in this example, every topological order, and no constraint on mixed rows. [Proof and exact hypotheses](permute.md). This reduces a lower-bound question to a specified nonexact model. A superpolynomial bound on the forced colours remains open.

## Results to check separately

| Claim | Scope and comparison |
| --- | --- |
| [Replay, (1)](replay.md) | Up to $`9s+4`$ gates, the directed test is equivalent to requiring the ordinary answer to be right on every row where at least one model has no generated error. One replay exposes every internal discrepancy even with cancellation and arbitrary fan-out. |
| [Shifts, (2)–(5)](shifts.md) | On the full endpoint promise, each model alone can cost one gate while $q$ together cost between $q$ and $`5q-4`$ up to linear $q$. With a different partition, each model alone costs linear size. The family has a short uniform rule in both cases. |
| [Shared prefixes, (6)–(8)](prefix.md) | At the same length one model allows only errors whose locations are generated a digit at a time. For one-bit digits $`C_D\le 5H+19N`$ for all labellings, and $`H=\Theta(C_D)`$ on the forced colours. |
| [Closed groups, (9)–(10)](blocks.md) | With no immune rows and a closed group of at most $`r\ge2`$ rows per operation sequence, the universal ceiling is $`O_r(N^{2^{r-1}})`$, improving to $`O_r(N^{2^{r-2}})`$ for exact NOT. Both exponents are sharp over arbitrary labellings. |
| [Printed permutations, (11)](permute.md) | With exact NOT, $`r=\log_2 N-\log_2\log_2 N+O(1)`$ rows suffice for the five-gate result. Individual applications of the rule are polynomial in $N$. The number of possible permutation tags is exponential and their bits are part of $N$. |

The [parent](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/cover.md) bounded the cost via total VC dimension and also observed the relevance of short interval circuits. Here the upper bounds use generated errors and restrictions on the gate operations. All new models use all Boolean columns. The exact Boolean model is a control only. With it, every terminal and gate is exact, and the directed cost equals ordinary cost by definition.

## A rich model whose hard states need long computations

An additional control separates nominal richness from reachability. Order the $`m'=|D|\ge1`$ rows lexicographically. Regard a column as an unsigned $`m'`$-bit integer. Take all columns, the exact terminals and exact NOT. For AND and OR return the smaller parent integer plus one modulo $`2^{m'}`$. The operations are symmetric. This is a uniform rule with linear work in the column length and potentially exponential work in printed length. Unlike the preceding local rules it does not assume cheap random access to one output bit.

Starting with zero and repeatedly feeding one state to both inputs eventually generates every column. Yet with $s$ gates every generated column is at signed cyclic distance at most $s$ from some input, constant or complement of one. A binary step chooses one of its parents and increments it. Complementing negates the offset and complements the starting column. Thus at most $`(2N+2)(2s+1)`$ states occur across **all** circuits of size at most $s$. Their VC dimension is at most the base-two logarithm of this number. Counting label tables shows that most columns at the lengths above are outside both this generated family and any prescribed polynomial ordinary circuit budget.

The [parent's bin proof](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/cover.md#upper-bound-even-for-simultaneous-directed-changes) applies if the VC dimension of states generated in $`192Nd`$ gates is at most $d$ for some integer $`d\ge1`$. Its only predictions come from $`16d`$ bins at cost at most $`12N`$ per bin. The control satisfies this condition for $`d=O(\log(N+1))`$ by the count above. Here an even cheaper witness is $`1\land1`$. The increment wraps around to zero, so its single change suffices for any labelling. This example meets the reachability test without using any fixed exact region. [prefix.py](prefix.py) also checks the full counter orbit on cubes of one through three input bits.

## Remaining decision and evidence

For one fixed locality a sufficient next inequality is $`H_N\gt N^a`$ for every fixed positive integer $a$ at arbitrarily large printed lengths on the actual promised labels. Equation (11) makes the difficulty precise. A concrete next test is to disallow the dedicated tag positions and instead require a bound on how many base restrictions **intrinsic to the printed promise** a gate can spoil. Proving such a statement would require both many surviving restrictions and a lower bound for the answer on the surviving rows. No such claim follows from the number of possible tags or from counting arbitrary labellings.

This work extends [the earlier circuit result](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/results/bit-observable.json). [Gate-error comparisons](replay.md#comparison-and-checks) and [finite closure comparisons](blocks.md#prior-comparison-and-verification) distinguish external statements from the deductions here. No independent review or priority claim. The named Lean checks verify parts of the argument. The model constructions, translations from printed words, most gate counts and asymptotics have hand proofs. All computations are on synthetic examples.

For replay use the toolchain and Mathlib pin in the [shift checks](shifts.md#verification). Run `Replay.lean`, `Prefix.lean`, `Shift.lean` and `Assembly.lean`, then `python3 -B` on `replay.py`, `shift.py`, `prefix.py` and `blocks.py` in this directory. With `here` from [the first check](replay.md#comparison-and-checks), use `node graph/github_math.cjs "$here"/*.md` and `node --test graph/test_markdown_math.cjs` from the repository root.
