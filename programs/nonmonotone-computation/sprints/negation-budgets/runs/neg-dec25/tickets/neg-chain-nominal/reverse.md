# Exactly how much weight span does a reverse projection need?

Use the [nominal promise](projection.md#model) for either PM or EVEN with $`n\ge6`$, $`m=\lfloor n/2\rfloor`$, $`h=n-m`$ and $`A=(m-1)^2`$. Suppose $`0\le D\le (n-1)^2-A`$. A projection to the edge-count problem uses constants and uncomplemented input bits, with arbitrary repetitions, and one fixed target interval. The target side is unrestricted.

## One projection preserving the decision

The minimum possible target weight span is **exactly**

```math
2h+D .
```

Indeed every allowed block is connected. Two of its rows have at least $`m-2\ge1`$ common neighbors, and all its columns have neighbors. Thus $`1\le c\le 2h+1`$. From $`w=d+2n-c`$ one gets

```math
m^2\le w\le m^2+2h+D .
```

The identity therefore works, even at the same side. In particular $`N_P(n,D)\le W_P(n,m^2,2h+D)`$.

Conversely **every** source variable must occur. For any designated edge hide a complete block away from its endpoints and put a perfect matching containing the edge on the remaining pairs. Delete the edge. Nullity stays at $A$. Both PM and EVEN fall since two isolated vertices remain. If the edge is ignored then the two projected graphs coincide. This argument needs no bound on the size or type of the target decision procedure.

Now start with just a complete block and $2h$ isolates. Attach each isolate to one opposite vertex of the block, adding $2h$ bridges in succession. Nullity is unchanged and the graph is connected. Add any $D$ further edges. There is room since the complete graph has nullity $`(n-1)^2`$. Both endpoints of this increasing chain are promised. Their projected weights differ by at least $`2h+D`$ since every added bit occurs and none is negated. This proves necessity. A distribution over decisions using **the same projection** and pointwise success strictly above one half also needs every variable.

This proves a barrier for that form of converse. A general positive computation can reject graphs with isolates before passing on a subproblem, for example. The proof requires the map to land in the band even on these graphs.

## A restriction even without preserving the decision

Consider any list of constant and raw positive wires read as an edge vector. It need only have weight in some fixed interval of span $W$ on every nominal input. The vector need not decide anything. If $`W\lt h`$, then

```math
\text{number of nonconstant positions, counting repetitions}\ \le W.
```

To prove this, mark the input positions used at least once.

* If $`W+1`$ different rows contain marks, choose one marked edge from each. Locate a complete block avoiding all those rows and all the chosen columns, possible since $`W+1\le h`$. Start with just the block, then add the chosen edges. Each chosen row is a leaf so the added subgraph is a forest and the two nullities are $A$. The output weights differ by at least $`W+1`$. This contradiction bounds the number of marked rows by $W$. Exchange the shores to bound the marked columns as well.
* Since $`W\lt h`$ implies $`W\le m`$, a complete block can contain **every** marked position. Another complete block can avoid every marked row. Use each block alone, with isolates elsewhere. On these two nominal inputs the vector weight difference is exactly the number of nonconstant positions. This proves the bound including repetitions.

The bound is attained by repeating any input edge $W$ times, using constant zeros in unused positions of a sufficiently large target graph. It requires **no** inequality between $W$ and $D$. All examples in the proof have a complete block at zero excess.

## Consequence for many fixed calls

Allow an arbitrary shared positive combiner on raw bits and answers of $q$ fixed queries. Each query may have its own start and side. It takes only constants and raw positive bits, must be promised on **every** nominal input, has span at most $`W\lt h`$, and returns one bit given by a monotone decision on its promise. This allows any number of consumers of each answer.

Each query depends on at most $W$ raw bits. A positive expression for its answer is the OR over attainable accepting patterns of the AND of those raw bits set to one in the pattern. Indeed two ordered raw patterns give ordered queried vectors, including any repetitions, and both queried vectors are in the promise. Unattainable patterns need no terms. This costs $`O((W+1)2^W)`$ binary gates per distinct query. Replacing each answer once keeps the original sharing.

Consequently a polynomial number of universally promised literal queries at logarithmic spans can be eliminated at polynomial cost. If the law is a finite input-independent distribution on such outer DAGs and every draw satisfies these hypotheses, the same replacement preserves the output of every draw on the nominal domain. This is a size statement, with no efficient procedure for finding the truth tables required. It does not treat guards allowing queries outside their promises, raw inputs preprocessed by arbitrary gates, or queries wired from earlier answers. It supplies no lower bound for unrestricted positive circuits.
