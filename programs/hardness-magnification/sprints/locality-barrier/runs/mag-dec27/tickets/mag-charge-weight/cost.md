# Counting the ancestors of the weight-dependent messages

**Candidate for cost.** Use the [exact decision and signals in (1)](balanced.md). Write $d$ for their total listed width and $u$ for the exceptional row count in (2), including the small prefix orbits. For all sufficiently large $n$, the number $S$ of ordinary gates in the union of the lists' ancestors satisfies

```math
S\ge 3(N-u)-4d-O\!\left(N\sqrt{\frac{\log n}{n}}\right).
\qquad (5)
```

In particular $`S\ge(3-o(1))N`$ when $`u,d=o(N)`$. This holds for arbitrary binary gates, free constants, wire reuse and unbounded depth, hence for the paid De Morgan model. **One additional arbitrary one-bit gate on the entire input** leaves (5) valid for the ordinary gates alone. The price for allowing more such gates is explicit below. No decoder or exterior-count implementation is charged separately.

## Extracting one cut

Use [the capped face proof, one-batch lemma (6) and its lifting argument](../mag-charge-semantic/cost.md#one-batch-on-a-specified-set-of-eligible-inputs) at `6a77fd1c472b5dbd5d38664a2181e9cd90818d19`. That hand proof adapts [Zhang v1, Sections 4.1 and 4.4, proof of Theorem 4.6](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12). Here is the precise input we need. For a binary DAG with $`N=2^n`$ raw inputs, at most $S$ gates and $d$ designated outputs, keep any set of $A$ inputs eligible. For $`\ell\ge2`$ integral, set $`R=9\ell`$. If

```math
3A-S-4d-1\ge \frac{nN}{\ell-1},
\qquad (6)
```

some nonempty set of at most $R$ eligible inputs has a vertex cut to the outputs smaller by at least one. The cut is topological. Other inputs and constant pins keep all their wires.

In brief, an unused eligible input or two with the same first branching vertex or terminal already suffice. Otherwise, after compression of chains with a single exit, the auxiliary multigraph has at most $N$ edges and edge excess at least the left side of (6). Branching vertices owning only excluded inputs remain explicit endpoints. The estimate uses at most two incoming wires per ordinary gate. The non-backtracking walk argument finds at most $`3\ell`$ edges with fewer incident vertices than edges. Taking the private inputs of their labels and the external private successors gives at most $`9\ell`$ inputs intercepted by strictly fewer vertices. See [the full count and graph proof](../mag-charge-semantic/cost.md) at the above pin. In particular, excluding a source never deletes arbitrary incoming paths.

To include $q$ arbitrary additional one-bit gates, disconnect those gates, keeping their output values as $q$ formal constant sources with the original fan-out. All outputs are still designated. The remaining binary topology works for all $`2^q`$ choices of the values, without simplifying by value. Even if the gates were nested, on each actual input their true answers supply one consistent choice. Once their answers are specified, paths starting at the raw inputs in this binary topology account for all remaining variation. This observation applies also if a listed output is itself one of those answers.

Put $`L=2^h=N/B`$ and $`t=\lfloor n^2/32\rfloor`$ as before. Assume $`R\le t`$, and define

```math
c_*=\max_{0\le a\le t}\left(a-\log_2\binom a{\lfloor a/2\rfloor}\right),
\quad K=1+q+\lfloor Lc_*\rfloor .
\qquad (7)
```

We claim the finite bound

```math
S\gt 3(N-u)-4d-1-\frac{nN}{\ell-1}
-\frac{3BR(K-1)}{t-R+1}.
\qquad (8)
```

Suppose it fails. Forbid the exceptional rows permanently. After $j$ batches exclude all selected positions and all blocks with fewer than $R$ places left under the cap $t$. The number excluded is at most

```math
u+\frac{BRj}{t-R+1}.
```

Indeed in a retained block with $i$ selected positions, exclusion costs $i$ or $B$, with the latter possible only when $`i\ge t-R+1`$. Both costs are bounded by $`Bi/(t-R+1)`$. There are at most $`Rj`$ selected positions. This is the capped induction of [the earlier proof](../mag-charge-semantic/cost.md#enforcing-the-cap-and-adding-losses), with the exceptional rows kept out of eligibility from the start. It prices them by $`3u`$ in (8).

For every $`0\le j\lt K`$ the remaining eligible count now satisfies (6). Select another batch and its cut in the same topology. Thus the union $I$ of inputs has at most $t$ positions in each retained block and none elsewhere. The source batches are disjoint, so for $`P=|I|`$ the cut union has size at most $`P-K`$, even when its vertices overlap. No earlier path is removed or simplified. For **every** fixing outside $I$, equal cut values and equal answers at the $q$ exceptional gates imply equal outputs. Otherwise tracing a differing output backwards would find a differing source along a path avoiding the cut. Hence

```math
|C(\{0,1\}^I,v)|\le 2^{P-K+q}\lt 2^{P-Lc_*}
\qquad\text{for every fixing }v .
```

This contradicts [the single balanced fixing of (4)](balanced.md#fixing-the-other-rows-once). The order of quantifiers matters. The cut works for every fixing, so the balanced fixing can be chosen after the cut. Neither the image counts on different fixings nor the costs of different blocks have been added. This proves (8).

## Scale and oracle comparison

Take

```math
a=\log_2(t+1)+q/L,\qquad
\ell=1+\left\lceil\sqrt{nt/a}\right\rceil .
```

If $`q=o(Ln)`$ then $`a=o(n)`$, $`R=o(t)`$ and $`K-1\le La`$. Hence (8) gives

```math
S\ge 3(N-u)-4d-O\!\left(N\sqrt{\frac{na}{t}}\right).
\qquad (9)
```

This yields (5) for $`q=0`$ or $`q=1`$. The estimate treats an arbitrary Boolean answer as one more bit in the cut. It imposes no arity bound on it.

**A unit-price oracle for each answer is different.** The incoming-wire estimate leading to (6) cannot cover even one gate of arity $B$ at binary price. For example one query on a block can return its parity at cost one. Any ordinary binary DAG computing that bit needs at least $`B-1`$ gates by connectivity of all $B$ input paths. Counting a small number of answers by (9) avoids that incoming-wire step for them.

For a matched sufficient message, assign an index to every local pattern occurring in $Y$ and one shared failure index to all others. At fixed exterior, failing patterns all reject. This message ignores the count and so satisfies (1). With $`w=\lceil\log_2(|Y|+1)\rceil`$ bits a block, one arbitrary one-bit query on its $B$ pins per bit suffices. In a common language use an additional $`O(n+\log w)`$ fixed header pins identifying the block, dimensions and output bit. Thus all blocks use at most $`Lw=O(N/n^2)`$ queries, arity $`O(B)`$, one query on a path and $`O(Nn^2\log n)`$ pins, with at most two charged header constants. This exceeds the answer range of (9). For arbitrary prescribed count-dependent signals one query per bit on all $N$ rows also suffices if their functions are free. For a **single** unbounded-output operation on the same data, producing all the listed bits can of course be designated as the operation itself. The one-bit convention is essential.

These comparisons price the joint observations. A single arbitrary gate on all $N$ bits can also answer the decision directly if that is the only output requested. [The decision issue and counterexamples](limits.md) are separate.
