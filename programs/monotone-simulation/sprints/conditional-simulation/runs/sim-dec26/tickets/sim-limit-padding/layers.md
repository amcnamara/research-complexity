# A circuit for selected layers of HALF-CLIQUE or K3 covers arbitrary bands

**LIMIT · obstruction.** Fix one of the two [benchmark families](../../../../../../../negation-bounds.md). Use its own input length $N$, triangular only for native HALF-CLIQUE (HC). Write

```math
I_N=[\lceil N/3\rceil,\lfloor 2N/3\rfloor]\cap\mathbb Z.
```

Suppose **one** positive circuit agrees with the target on all words of each of $d$ distinct weights in $`I_N`$. The weights may be scattered and may depend on the circuit. For every small enough increasing source, this gives a positive circuit on **any** $d$ consecutive source layers that fit. The cost is the original gate count plus a quadratic term in the source arity, independent of the gaps. Consecutive target layers need no extra gates. The proof uses the exact single-output nonuniform model with binary AND and OR, charged unary NOTs, free constants and wires, arbitrary depth and fan-out. Positive means zero NOTs.

This answers a quantifier issue. The hypothesis of small ordinary circuits for a fixed target only supplies ordinary circuits for that target and its ignored-coordinate extensions. A positive simulation assertion restricted to the original target need not mention any of those extensions. A counterexample for another function would have no force without a reduction respecting the layers. Both benchmarks admit such a reduction **inside their original input coordinates**.

## Keeping one edge per bit

Let $f$ be an increasing bit on $r$ inputs with an ordinary circuit of $s$ gates. The following graph is a specification of a restriction. Its vertices represent local records, not gates in the restricted circuit. Let $v$ be the number of graph vertices available. It suffices that

```math
v\ge256,\qquad 64(4s+2r+4)\le v. \qquad (1)
```

First make a graph with $p$ independent parts and $p+e$ vertices.

* For each input make a part with two possible values of a bit $`y_i`$. For each gate make a part of all consistent local assignments to its incoming wires and result. A binary gate has at most four choices. Repeated wires must agree and constant wires have their stated values.
* Add a singleton demanding output one and a separate singleton anchor. For an output wired directly to a constant, take the demand to be compatible with everything for constant one and incompatible with the anchor for constant zero.
* Between distinct parts retain the edges for records agreeing on their common wires. The anchor is unconstrained except for the constant case and the following $r$ distinct edges. The edge from the anchor to the value-one vertex of input $i$ has label $`x_i`$. Every other edge is constant.

A transversal clique specifies an accepting assignment $`y\le x`$ by local consistency in gate order. Conversely any such assignment fills the parts. Existence is exactly $f(x)$ by monotonicity, using $y=x$ for one direction. In particular each input, even an unused input, occurs on **one** edge. We have $`p+e\le 4s+2r+2`$. The local records can come from a signed circuit. No negated input is fed to the target.

### Native HC

Put $`k=\lceil v/2\rceil`$ and $`N=\binom v2`$. Join $k-p$ new singleton parts completely to the graph and one another. There are now $k$ parts on $k+e$ vertices. Put the remaining $`u=v-k-e`$ vertices in an independent set. Permit each of them to connect freely to the $k-2$ new or old parts other than **two designated new singletons**. These singletons exist by (1).

A clique using an extra vertex can have at most one vertex from each of $k-2$ other parts, hence has size at most $k-1$. A clique of size $k$ must use every original and new part. Thus the free connections never affect the answer, even if all are present. Omitting only one singleton could let an extra vertex replace it.

Let $B$ count the constant ones before adding free connections. We may reserve exactly $F=u(k-2)$ independently settable edges by using one representative in each permitted part. Fix all other optional edges low. We have

```math
\binom{k-p}{2}\le B\le\binom{k+e}{2},
\qquad B+r\le N/3,\qquad B+F\ge 2N/3. \qquad (2)
```

Indeed $`p,e,r\le v/64`$. The three numbers $k-p-1$, $u$ and $k-2$ are at least $`12v/25`$, and $`k+e\le13v/25`$. Substituting gives (2) for $`v\ge256`$. Both parities are included.

### K3

Use [Kardeş v1, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at $`\varepsilon=1`$, with its fixed seeds, $`v=\lfloor\sqrt{N/8}\rfloor`$, $`Q=\binom v2\le N/16`$ and a child length $`h=m(2^j-1)\le Q`$. Work at large lengths where the two children exist. Set one child all high and the other all low. Each seed is increasing and nonconstant, and majority preserves the endpoints. This leaves exactly HC. Use its restriction above, with its optional edges low. Take the $`F=N-2h-Q`$ genuinely ignored coordinates as the new free positions. The new constant count $B$ satisfies $`B+r\le h+Q\le N/8`$ and $`B+F\ge F\ge13N/16`$. Thus (2)'s two capacity inequalities hold here too. This uses no computational assumption about the children or ordinary size of HC.

## Paying for gaps

In either construction the weight is $`B+|x|`$ plus the number of free ones. Order the selected weights $`a_0\lt\cdots\lt a_{d-1}`$. To cover $`\ell,\ldots,\ell+d-1`$ in $[0,r]$, prescribe

```math
t_i=a_i-B-(\ell+i),\qquad 0\le t_0\le\cdots\le t_{d-1}\le F. \qquad (3)
```

The bounds follow from (2), and each gap is at least one. Tie $`t_0`$ free bits high and, for $`1\le i\lt d`$, feed $`t_i-t_{i-1}`$ further bits the same positive threshold $`[|x|\ge\ell+i]`$. Tie the rest low. Thus the weight at $`|x|=\ell+i`$ is exactly $`a_i`$. The answer remains $f(x)$ for all $x$. The thresholds share a counting table on prefixes, using at most $`2r^2`$ gates by updating each cut by an OR of its old value with the AND of the last bit and the preceding cut. Repeated wires cost nothing. For a consecutive selection every difference vanishes.

Substitute these wires into the **same** layer circuit. This proves the claim, also for subsets of its successful weights. With separated weights the map uses positive preprocessing. Treating repeated copies of raw data bits as weight preserving would be incorrect.

## Consequences with one size degree

Use either scale below. All guarantees hold at **every sufficiently large** allowed length with a fixed size degree. The first scale asks for a number of layers tending to infinity. The second asks for at least $`\lfloor c\log_2 N\rfloor`$ layers for some fixed $`c\gt0`$.

1. **Universal.** At every large multiple of four $M$, each increasing bit of ordinary size at most $M$ on $M$ inputs has one polynomial positive circuit on the stated number of consecutive layers starting at $M/2$. The width bound is common to all those bits. The logarithmic case is [(M)](https://github.com/amcnamara/research-complexity/blob/8e48723c868a4b07c5624e113a88686a3a46414c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/layers.md).
2. **Fixed family.** At each allowed $N$, there is a polynomial positive circuit for some set in $`I_N`$ of at least the stated cardinality.
3. **Cover.** Polynomial-size positive answers collectively cover $`I_N`$ in the sense that each **entire** layer has at least one correct answer. The number of answers is $o(N)$ on the first scale or $`O(N/\log N)`$ on the second. Each answer has a common polynomial gate bound, allowing arbitrary sharing.

**From 3 to 2 to 1** no ordinary-size hypothesis on the benchmark is needed. Pigeonhole gives 2. For 1 use $`r=M,\ s\le M,\ v=640M`$. Take $`N=\binom v2`$ for HC or $`N=8v^2`$ for K3. Condition (1) holds, and $`N=\Theta(M^2)`$. Apply (3), truncating the requested width to at most $M/4$. Cost $`N^B+2M^2`$ is polynomial for one fixed $B$. These are fixed schedules, so neither sparse favorable lengths nor a change of size degree can enter this implication.

**From 1 to 3**, assume the chosen target itself has ordinary size at most $`N^A`$ eventually, with $A$ fixed. Embed it by ignoring extra inputs at the least multiple of four $`M\ge\max(4N,N^A)`$. For any target interval of starting weight $l$ of length at most the available width, set $`M/2-l`$ spare bits high. That interval maps into the promised middle band. Partitioning all weights at this width gives 3 even with consecutive intervals and polynomial total cost. The width tends to infinity along this schedule on the first scale, and is at least logarithmic on the second. For any desired **fixed** logarithmic coefficient $C$ one may increase $M$ to at least $`N^{1+C/c}`$ before rounding. This can change the degree. A single size bound for arbitrarily large $C$ does not follow.

Thus, under its own ordinary-size hypothesis, **each** target separately tests the universal question on both scales. In particular mere existence of a good circuit on scattered whole layers would already have a universal consequence. A cover by pieces of individual layers, or a circuit with a few NOTs and no such cover, has no such implication from this proof.

## Checks and provenance

[Layers.lean](Layers.lean) proves `forcedParts` for the abstract edge conditions, `spareEdges` from the displayed counting hypotheses and `offsets` for an arbitrary finite list. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings fatal reported only `propext`, `Classical.choice` and `Quot.sound`. [layers.py](layers.py) checked 9,901 graph orders, 16,948 label tests and 81,642 selected-weight cases. The circuit interpretation, local records, graph counts leading to the hypotheses, K3 restriction and asymptotics are hand proofs. Replay from this directory with `mathlib_project` set to a project built against that revision.

```sh
python3 -B layers.py
file="$PWD/Layers.lean"
(cd "$mathlib_project" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Kardeş v1, Lemma 4.1 and padding, p. 8](https://arxiv.org/pdf/2612.00464v1#page=8) uses the classical multipartite compatibility argument for recursive matching, allowing repeated variable labels. Compare the [earlier ignored-bit argument](https://github.com/amcnamara/research-complexity/blob/e93b986580eac9cc8016c5acef6bf0d7d4d42fa0/metrics/2026-12-25-circuits/central-bands.md). The point here is to enforce one edge per bit, leave a linear range of safe offsets **within a fixed target**, and use positive thresholds to compress gaps. The transfer does not resolve [Fathi's question on p. 240](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=240). Independent review and priority remain open.
