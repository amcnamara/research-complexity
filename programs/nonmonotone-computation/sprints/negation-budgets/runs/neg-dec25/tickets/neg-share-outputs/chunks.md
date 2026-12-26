# Using fewer binary outputs at zero error

Interpolation between no helper and a full record index is possible by certifying the first failed prefix at a **block boundary**. Partition $n$ vertices consecutively into $`a\le n`$ nonempty blocks of size at most $`m=\lceil n/a\rceil`$. Use $`\lceil\log_2 a\rceil`$ exposed bits. For either cost in [model (1)](elimination.md), there is a transformation with

```math
C(n,\lceil\log_2 a\rceil,\epsilon)
\le a n(n+1) \max_{1\le t\le m+1} C_0(t,\epsilon), \qquad (11)
```

where $C$ on the left is the infimum with paid helpers. The one- and two-vertex problems use their ordinary stars. For each specific choice of raw lists the bound on cost holds with their costs on the right, simultaneously for support and mass. The error does not grow.

Compute a bit at every block end saying whether the entire prefix through there has a winner. For each vertex, chain its conjunction of wins against successive opponents in index order, skipping itself. All prefix stars relevant to this test are among those intermediate results. OR them at each boundary and take the first failed test, or the last boundary if none failed. Expose **only its block index**. A running conjunction and binary encoding after the boundary tests give total preprocessing cost $`O(n^2+a\log(a+1))`$ including input complements. All tests remain internal.

For a fixed code let $B$ be the current block, $A$ all earlier vertices. Unless $A$ is empty there is exactly one winner $v$ of $A$ on this branch. Create a copy for every possible $v$ gated by its full raw star within $A$. With no earlier vertices take just one copy with no gate. Put an unassisted list on $`B\cup\{v\}`$, or $B$ if $A$ is empty. Include the code test in each term. A local triangle with any refinements is already legal. For a local star at $u$, retain the term including its refinements and multiply by the following alternatives, each a conjunction.

* Require all remaining wins of $u$ in the **entire tournament**.
* If $`u\in B`$ and $A$ is nonempty, for each $`t\in A\setminus\{v\}`$ require that $t$ be the first vertex of $A$ beating $u$. This specifies the cycle $`t\to u\to v\to t`$ using the local star and the gate for $v$.

On the selected branch, a local winner that does not win the current prefix must lose to an earlier vertex of $A$ other than $v$. It cannot itself be $v$. This gives exactly one triangle alternative. A local winner that wins the current prefix is possible only at the last boundary when no prefix test failed. It then wins globally and only the first alternative applies. These alternatives preserve the value of every gated local term. Each surviving conjunction explicitly fixes a full raw witness even on other inputs. This proves (11).

Using [the reviewed upper list](https://github.com/amcnamara/research-complexity/blob/56464b631f16faf61c752bee85b0ce4d15356ea7/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two/review.md) gives, at zero error,

```math
\log_2 C\le \tfrac12\log_2^2(m+1)+O(\log n).
```

In particular for any fixed $`c\gt 0`$ one can use $`g=\lceil\log_2 n-c\sqrt{\log_2 n}\rceil`$ bits for all sufficiently large $n$, with both charges polynomial. Take $`a=2^g`$. The polynomial exponent can depend on $c$. This permits an unbounded saving in binary outputs relative to the direct last-record implementation. The [elimination lower bound (3)](elimination.md) only forces $`\log_2\log_2 n-O(1)`$ bits for polynomial exact cost. The intermediate range remains undecided.
