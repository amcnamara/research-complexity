# What uniform short address projections force

**TRACE · candidate · structural lower bound**

[Graph proof](sharp.md) · [Address threshold](restriction.md) · [Decoded threshold](range.md) · [Checks and sources](evidence.md)

The universal $`2^{\Omega(m)}`$ question **remains open**. The leading coefficient of the previous sufficient exponent doubles. There are also sharp, different thresholds for two local tests on a restricted row side. Neither test characterizes the cost of a graph.

## Universal statement

Write $`s=\log_2 n`$, $`m=\lceil s^3\rceil`$, $`a=\log_2 m`$, $`b=\log_2 a`$ and $`k=\lceil m/a\rceil`$. Fix $`C\ge1`$. On any nonempty public set $`A\subseteq[m]^n`$ require every named pattern on $`i\le k`$ addresses to have probability at most $`C m^{-i}`$ under the uniform row law. Exact uniformity with multiplicity is $C=1$.

For sufficiently large $n$ and **every** unsatisfiable Boolean CNF $F$ of subcube width at least $`3k`$,

```math
\boxed{\log_2 D_A(F)\ge k\left(b-\log_2 b-\frac{20}{b}\right).}
```

This includes the requested bounded-arity, linear-width case. Bob has all $nm$ table bits and the decoded bit at $i$ is $`y_i[x_i]`$. Every false clause occurrence is legal. The root covers the whole product. Each internal rectangle is covered by two children, which may overlap or enlarge. Each sink has one occurrence valid throughout its rectangle. The cost $`D_A(F)`$ counts all physical vertices including shared vertices once each and includes sinks. Source width counts fixed coordinates of the widest node, minimized over the analogous subcube DAG on the whole Boolean cube. The graph is exact, with no random choices or error. The row law is used in the proof.

The [prior estimate, equation (1)](https://github.com/amcnamara/research-complexity/blob/151d41e3f1d019c5b9806af7c352762ab8c7d56a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-sparse/spread.md) reserves half the projection order for the next request. It gives at best leading coefficient one half on $kb$ at this scale. The new exponent has coefficient one and is still $`o(m)`$. The [first improvement](bound.md) works at width $k$ with $`O_C(1)`$ error per address.

The [sharper proof](sharp.md) keeps just $`O(kb/a)`$ positions in reserve. For each physical vertex it deletes unsupported rows and small table intersections from global live sets. The row assignment is independent of Bob. A variable restriction rate charges all table deletions there at once. On a fixed surviving column set, the [integral cover](integral.md) isolates nearly one exceptional cell per bit of lost density. It prices larger obstructions by truncated projection bounds. This lets the simulation request the union of **both** prospective child memories before choosing a branch. It may duplicate source derivations because the source cost is width. No charge is multiplied by the number of ways to enter a communication vertex.

## Two local thresholds under exactness

Fix $`0\lt c\lt1`$ and restrict the rows to any $U$ with relative mass at least $`2^{-cm-1}`$. Measure probabilities with original multiplicities on $U$. Omit positions once for that row side. For fixed $`0\lt\theta\le1`$ the worst minimum omission counts are as follows.

| Guarantee on remaining positions | Tested order | Number omitted |
|---|---:|---:|
| All address probabilities within relative error $`1/m`$ of uniform | $`\lfloor\theta\log_m n\rfloor`$ | $`n^{\min(1,(1+2c)\theta)+o(1)}`$ |
| For each column set of density at least $`2^{-m/4}`$, at least half the rows realize every decoded pattern on every request | $`\lfloor\theta\log_2 n\rfloor`$ | $`n^{\theta+o(1)}`$ |

The [first bound](restriction.md) is sharp even for restoring mere address support. A [linear number](linear.md) is necessary above its critical parameter. The lower construction matches all named individual-letter projections, including those crossing several blocks, and realizes the weights with distinct rows.

In the [second bound](range.md), for $`\theta\lt1`$ the same omitted set works for every column set of density $`2^{-D}`$ with $`D\le m`$, with successful fraction at least $`1-D/m-o(1)`$. The successful rows can depend on the column set. The proof combines centered and factorial moments at different orders, then stops likelihood ratios at low conditional probabilities under the avoiding law. This controls all requests on each successful row. For $`\theta\gt1`$ a linear number of omissions can be necessary even with the full product as the original domain and column density tending to one. At the critical parameters the power one does not resolve the constant fraction.

## Why examples and lower bounds coexist

* **Sparse hard domains.** The [earlier finite sample](https://github.com/amcnamara/research-complexity/blob/151d41e3f1d019c5b9806af7c352762ab8c7d56a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-sparse/transfer.md) chooses one good domain before seeing the formula. The [balanced constructions](clusters.md) retain the full $`2^{\Omega(m)}`$ lower bound at the exact requested ceiling $k$. The exact family costs $`\Theta(k\log n)`$ bits of row index, optimal in order by the projection dimension bound. The [sparse refinement](sparse.md) costs $`m+O(\log m)`$ bits and has relative error at most $`1/m`$ through order $k$ together with **exact** uniformity through order $`\lfloor m/(100s)\rfloor`$. This attains the optimal leading index cost and the optimal order of exact strength at that cost. The constructions are nonuniform. A raw row costs $`n\lceil\log_2 m\rceil`$ bits. These index costs are separate from vertex count.
* **The distinction between exact and approximate.** Both examples can split into $`2^{o(m)}`$ clusters, each still hard after any eighth of its rows are removed. Every piece defeats large spread outside $`O(m)`$ pins. Even with the optimal order of exact strength on a sparse set, [the linear-prefix variant](sparse.md) gives a restricted side of mass at least $`2^{-cm}`$ on which every sublinear omission fails to restore singleton support or the simultaneous decoded guarantee. The constant in that strength can depend on $c$. With near-uniformity alone [a longer construction](scales.md) already gives such an obstruction at mass $`2^{-o(m)}`$. The [optimal one-cluster mass](mass.md) quantifies a separation for longer lists of coordinates. With only $k$ pins, an exact modular-sum partition already defeats the uniform singleton test used in the graph proof at a logarithmic split cost of $`k(b-\log_2 b)+o(k/b)`$.
* **Adaptivity and sharing.** [Short certificates](adaptive.md) can still require more than $m$ adaptive probes. [Simultaneous obstructions](scales.md) exclude the particular local certificate criterion across many orders even after small arbitrary deletions. Conversely [the nesting tradeoff](chains.md) forces at least $`2^{\Omega(k)}`$ decreasing subsequences to partition the marked row sides of any graph of size at most $`2^{c_0m}`$ for sufficiently small fixed $`c_0\gt0`$, using the stated sweep. It uses [the signed test](signed.md) and [its posterior estimate](stability.md). No general upper bound on that partition number is known here.

**Remaining implication.** The omitted set for one row side can change at the next vertex. A decoded bit that was free can become exceptional there. Even the sharp simultaneous order above is much smaller than the memory size in the graph proof. The constructions obstruct particular local conditions and retain hard continuations. They give no upper bound witnessing failure of the universal conjecture.

**Decision for further testing.** Check the integral cover and the stopped likelihood estimate independently. A distinct structural test is to require that successive vertices admit a common exceptional coordinate set of size below the source width margin, then bound the cost of replacing that set when entering a shared vertex. A useful result would charge replacements once per physical vertex or exhibit a legal binary cover forcing incompatible replacements. The existing single-rectangle examples do not decide that test.
