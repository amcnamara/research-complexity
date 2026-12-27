# Two scales of balanced products in a shared circuit

The standard balanced decomposition for sum-product networks gives a sum of products across possibly different splits. See [Martens and Medabalimi, Theorem 38 and proof](https://arxiv.org/pdf/1411.7717#page=50) and [de Colnet and Mengel, Theorem 2](https://proceedings.kr.org/2021/20/kr2021-0020-de-colnet-et-al.pdf#page=7). Here we balance **only data bits**, keep all selectors as formal variables, and track circuits for both sides of each split. This makes two successive uses of the decomposition possible. No bound on the original depth enters.

## Gate scopes and size

A formal bit has two indeterminates. The circuit is over nonnegative reals, with sum and product gates, nonnegative scalar weights allowed, and an output whose monomials use exactly one variable from each bit. We can remove all identically zero gates and unused branches when the output is nonzero. Every gate then has a well-defined scope of bits and its monomials each choose one variable per bit in that scope. For a fixed path from the gate to the output, extend any monomial at the gate by the same choices of monomials at the multiplicative siblings. All these extensions occur in the output by nonnegativity. The complementary scope therefore has to be fixed, even with sharing. This is the usual [automatic set-multilinearity argument](https://arxiv.org/pdf/2611.01055v1#page=13). Sum children have equal scopes. Product children have disjoint scopes whose union is the parent scope. A variable-free gate is a scalar.

With $K$ bits and $g$ operation gates, combine all scalar inputs at each gate, and replace repeated inputs to sums by weights. Product gates cannot repeat an input of nonempty scope. Fan-in is now at most $`g+2K+1`$. Replace each gate by binary operations at cost $`s=O((g+K+1)^2)`$ nodes including inputs, and charge only nonnegative weights at sums. Product scalars can be constant children. Starting with a wire count instead gives $`s=O(1+\text{wires}+K)`$. We work with a binary DAG of $s$ nodes, which has at most $`2s`$ incoming wires counted with multiplicities. Unary identities or a unary weighted sum are harmless.

## One split with a reusable complement

Let the circuit have $b$ data bits in its output scope, $`b\ge2`$. The other bits are selectors. Denote the polynomial at a gate $v$ by $`F_v`$. Starting at the output, traverse toward inputs while the current data width is greater than $`2b/3`$. Follow every input of a sum with its weight. At a product follow just the wider child in data width, breaking ties once, and multiply the path weight by the polynomial of the other child. Stop at the first gate of width at most $`2b/3`$ on each path. Every stop has data width **greater** than $`b/3`$, since a sum preserves width and the chosen product child keeps at least half. There is a stop on every path since leaves have width at most one.

Let $`H_v`$ be the sum of weights of the traversed paths reaching $v$, starting with one at the output. Propagate in reverse topological order, never past a stop. For each stop $v$, its scope together with that of $`H_v`$ partitions the entire input scope of this circuit, including the selectors. This follows by induction since a step at a product adds the disjoint sibling to the complement, and a step at a sum changes no scope. Expanding just these traversals gives

```math
F_{\rm out}=\sum_{v\ \mathrm{stop}} F_v H_v .
```

Every step is the distributive law or replacement of a product by one child times its sibling. Group **all** incoming paths to each gate before propagating. Using only one parent would omit summands. Following both children of a product would count its contribution twice. Paths can merge before the stop, and several paths can end at the same stop.

For a circuit of $s'$ nodes there are at most $s'$ stops. All complements use the original forward DAG plus an acyclic second computation from the output toward the inputs. Use one constant for the initial weight, at most one multiplication or weighted copy per traversed wire, and at most one binary addition per incoming contribution. There are at most $`2s'`$ wires. Each side of each split therefore has a circuit of size at most $`16s'`$ even if copied separately, with the same equal-scope and disjoint-scope conditions. Forward values needed as siblings may be shared without feeding any complement back into the forward computation. In particular the cost is independent of the number of original paths.

## Recursion and the number of labels

Start with $N$ data bits and let

```math
P=2+16sN^8 .
```

Recursively choose one stop term and split **both** of its factors when still above a data threshold $`z\ge1`$. At the next split on a branch the width has fallen by a factor at most $`2/3`$. Any branch from the original root has at most $`\lceil\log_{3/2}N\rceil\le1+2\log_2 N`$ splits. Throughout, each circuit has at most $`16^{1+2\log_2 N}s=16sN^8`$ nodes. This applies also if the recursion first stops at a coarser threshold and then continues to a finer one.

For a subproblem of width $`b\gt z`$, every final piece has width in $`(z/3,z]`$. The widths sum to $b$. There are fewer than $`3b/z`$ pieces and one fewer binary splits. Each resulting product is specified by the stop indices in preorder, with a blank at unused slots up to $`\lfloor3b/z\rfloor`$. The circuit, the chosen index and the tie rule determine the two children at each step. The stopping test determines when there is no choice. Thus at most $`P^{3b/z}`$ products suffice, despite changes of partition. A subproblem already of width at most $z$ needs one product. All the choices refer to the circuit, not to evaluated addresses.

Take $`1\le w\lt \alpha N/3`$ with $`0\lt\alpha\lt1`$. First stop at $`\alpha N`$. There are at most $`P^{3/\alpha}`$ coarse products. Each partitions the input into factors $`F_j`$ whose data widths $`b_j`$ lie in $`(\alpha N/3,\alpha N]`$. For one such product, resume at threshold $w$ inside every $`F_j`$. This writes each factor as a sum of at most $`R_j\le P^{3b_j/w}`$ products of tables of data width at most $w$. Each sum is still inside its own selector scope. Consequently

```math
\sum_j\log_2(R_j+1)
\le \sum_j(1+(3b_j/w)\log_2 P)
\le 4(N/w)\log_2 P .
\qquad (D)
```

The last inequality uses $`b_j\gt w`$ and $`P\ge2`$. The outer proof pays the number of coarse products. It uses **only the logarithm** in (D) for the fine products. Expanding and paying the number of fine products directly would lose the required bound.
