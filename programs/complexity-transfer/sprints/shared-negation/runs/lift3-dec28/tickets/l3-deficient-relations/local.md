# Small global dimension can still require wide local tests

**PRIOR · compare · candidate.** On the same [coupled examples](cuts.md) a logarithmic-dimensional space of possible dual slopes suffices for the [global test](kernel.md). Even after collapsing equality wires, there is a compatible shift for which an impossible odd witness passes all local consistency tests through **linear** width in the number of terminals. The proof permits adaptive choices of seed coordinates and arbitrary local Boolean inferences. This tests the cost of *finding* the consequences of a small dimension. It does not lower-bound the cost of acting on a known global subspace.

## A sparse odd query

Use the nine permutations of [the three-type construction](cuts.md#a-graph-with-three-colors). In addition require that every set $F$ of $`1\le t\le\delta n`$ original variable terminals has at least $`9t/5`$ distinct check neighbors, with $`\delta\gt0`$ a sufficiently small absolute constant. This can be imposed simultaneously. With $`j=\lfloor9t/5\rfloor`$, the probability of a violation for some set of size $t$ is at most

```math
 \binom{3n}t\binom{3n}j (j/n)^{3t}
 \le \left(C(t/n)^{1/5}\right)^t .
```

Indeed every matching must send its selected subset into the target set of the relevant check type. Sampling without replacement only decreases the bound using independent draws. Use $`t\le j\le 9t/5`$ in the factorial estimate. Sum up to $`\sqrt n`$ and then beyond, choosing $`C\delta^{1/5}\lt1/2`$. The sum tends to zero, so this does not disturb either previous property. Counting the $3t$ incidences shows that at least $`3t/5`$ neighbors occur exactly once.

In a dual witness the three slopes at check $j$ all equal a bit $`y_j`$. Subdivisions transmit the same slope. Each variable terminal $i$ gives the equation $`a_i\cdot y=0`$ where $`a_i`$ is the indicator of its three check neighbors. These are the rows of $`A^\top`$. With check shifts $c$ the odd parity requirement is exactly $`c\cdot y=1`$. Indeed terms from fixed incidence signs telescope against their equal wire slopes, leaving just the shift of each wire times its slope. Use one shifted wire per desired check.

Take $`g+1`$ check positions at pairwise bipartite graph distance greater than six. This is possible by bounded degree and $`g=O(\ell)`$. Their evaluation functionals on $`\ker A^\top`$ are dependent. Choose a nonzero dependency $c$ supported on these positions. Thus $`c\in\mathop{\mathrm{im}} A`$ and the primal shift is compatible. The odd query is impossible. Its weight is at most $`g+1`$. It is an actual short-path positive with arbitrary allowed padding.

**No sum of at most $`\delta n`$ rows equals $c$.** Otherwise every unique neighbor of its nonempty row set $F$ would be in this separated support. No row can be isolated among $F$ under sharing a neighbor, since then all three neighbors would be unique and only distance two apart. For every unique neighbor take its incident row and one other row of $F$ sharing a neighbor with that row. The pairs so obtained are disjoint. An intersection would put the corresponding unique neighbors at distance at most six. This gives at most $`|F|/2`$ unique neighbors, contradicting $`3|F|/5`$.

## Local answers that persist under every small extension

Write $`m=\lfloor\delta n/2\rfloor`$ and $`d=\lfloor\delta n/10\rfloor`$. For large orders $`d+|c|\le3m/5`$. For any set $U$ of at most $d$ check coordinates give the following relation on its bits. Require **all** equations obtained by summing at most $m$ of the ordinary rows, optionally adding the odd query once, whose final left sides are supported on $U$. Include the right sides in the sums.

1. The resulting equations at $U$ are closed under XOR. A sum of two descriptions uses at most $2m$ ordinary rows after cancellations. Their ordinary sum has support size at most $`d+|c|`$. By unique neighbors its row count is at most $`5(d+|c|)/3\le m`$. This also covers zero ordinary rows.
2. At the empty set the only equation is trivial by the separated-support claim. Every answer restricts to one on a smaller set since no required equation there is lost.
3. Every answer extends when one coordinate is added up to size $d$. Equations not using the new bit hold. The others each prescribe a value for it. Opposite prescriptions would add to an equation on the old coordinates violated by the old answer, contrary to closure. Iterate to get extension to any larger allowed set. In particular all relations are nonempty.

The relations satisfy the input equations on their scopes, including the single odd query. Any exact filtering by joins of local constraints, arbitrary Boolean consequences on the joined variables, projections and repeated passes cannot discard these answers if the union of variables used at each inference has size at most $d$. In fact extend an answer on the output to the union, then restrict it to each premise. It satisfies them all and so satisfies their implied condition on the output. This argument uses the joint scope of each inference, including variables projected away.

Even if the procedure first guesses up to $k$ coordinates of the putative witness, a branch survives with residual inference width $b$ whenever $`k+b\le d`$. Answer guesses by extension, retaining prior answers as conditions. Filter every later relation by those choices and use the same extension proof on their union with the seeds. This also handles adaptive branching interleaved with filtering if the guessed coordinates along a branch remain charged to its budget. A query on a parity can be granted by revealing all its coordinates and charging their union. Thus methods requiring a local refutation on **every** branch, even freely chosen for the current word, require

```math
 k+b=\Omega(n)=\Omega(P/\ell^3).
```

This applies to the displayed scalar presentation. Arbitrary auxiliary summaries or global linear equations introduced without a derivation of the stated width are outside the model. The $`O(P^3)`$ test uses precisely such global information, certified for applicability by positive local direction tests. The number of coordinates touched by a linear form need not be the number of gates a new method must pay for it.

## Marginals give the same obstruction

On each scope take the uniform distribution on its relation. These distributions have **exactly** matching marginals. Indeed each relation is a nonempty affine subspace. Restriction onto a smaller scope is surjective by extension, and every fiber is a translate of the same kernel. Thus the smaller uniform distribution is the pushforward of the larger one. For two incomparable scopes apply this to their intersection. With seeds fixed to a surviving answer use the uniform distribution conditional on those seeds in each enlarged scope. The same projection proof applies.

Consequently even arbitrary reasoning valid for all consistent probability tables through this scope bound cannot refute the query, including on at least one branch under adaptive conditioning. This covers linear constraints that express nonnegativity, normalization, projection and support on the original equations at those scopes. Adding a joint distribution on all coordinates, additional global moment conditions or derived equations involving new variables can change the conclusion.

## A positive version with unknown seed locations

For comparison work on **arbitrary** binary socket lists, without supplying any layout or grouping. For each pair of present tuples at a socket, its XOR gives a homogeneous slope equation on incident edges, authorized by the AND of the two permissions. Require pins and nonempty lists. Preselect $k$ seed edges and guess their slope values in all $`2^k`$ ways. From each authorized equation infer a coordinate whenever all its other coordinates have flags. Use positive OR over all legal local combinations and keep old flags at each round. After $`2|E|+1`$ rounds no more flags can appear. Pass a guess if contradictory flags occur, some flagged slope violates a local equation, or all sites can choose locally flagged slopes with attainable constants summing to zero. The last test is the same two-state parity table as in [the global decision](kernel.md), using each local constant value achieved on some present tuple. AND the answers over guesses.

An odd witness supplies a guess for which every inferred flag is true, every available constant is correct, and no passing condition holds. This needs no coverage hypothesis. On a compatible input suppose the seeds generate all coordinates by these equation rules, considering just which coordinates have become known. For any guess, every coordinate then gets at least one flag. In the absence of contradiction or violation the selected constants must sum to zero by compatibility. Thus the circuit accepts. The cost is $`O(P^2 2^k)`$ per seed set by bounded degree and the round bound. The flags use no NOTs. An OR of such decisions pays separately for the seed sets. Arbitrary added permissions preserve an existing positive answer and no failure is incorrectly accepted.

For a layout-free condition, suppose a fixed distribution on $k$-tuples of seed edges generates every coordinate with probability at least $`\alpha`$ on **each** covered positive. One list of $`O(P/\alpha)`$ samples works on every such word by the union bound. For example suppose some coordinates follow with no seeds and the rest can be generated from one seed in each of $j$ disjoint classes, where $`1\le j\le k`$ and each class contains at least $`|E|/(Ck)`$ edges. The classes may be hidden, as with equalities along unknown connected wires. Using uniform independent seeds, the first $j$ hit the classes in some order with probability at least $`j!/(Ck)^j\ge(eC)^{-k}`$ for $`C\ge1`$, by comparing the decreasing products $`j!/(Ck)^j`$ through $k$. No-seed generation is automatic. Thus for fixed $C$ and $`k\le \ell/\log_2(2eC)`$ the whole bank costs $`O(P^4)`$ on all weights. This prices a regime in which independent interactions can be learned. The separated shift rules out justifying such local learning merely by the dimension of the true solution space.
