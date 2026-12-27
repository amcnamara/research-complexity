# What two observations alone buy

Let one circuit of size $S$ compute a $`D`$-bit message $`M(x,z)`$ on $B$ data bits and a free selector $z$. Assume only that

```math
x\longmapsto (M(x,0),M(x,1))
\qquad (6)
```

is injective on data of weight at most $t$. No decoder, list bound or choice of a successful setting per pattern is given. Use free input references, fan-out and output designations. The charged De Morgan model counts each constant, NOT, binary AND and binary OR. The full binary model allows any binary truth table at unit cost, including XOR, and may take constants free. No gate is charged twice for (6).

For $`t/\log B\to\infty`$, $`t=o(B)`$ and $`D=o(B)`$, I obtain the following bounds.

* Charged De Morgan requires $`S\ge (2-o(1))B`$. Whether $`(3-o(1))B`$ is necessary here remains open in this calculation.
* Full binary requires $`S\ge(7/4-o(1))B`$. For every such radius sequence, even $B$ admits examples with $`S\le 5B/2`$ and some sublinear width. Thus the coefficient three fails for this basis under (6) alone.
* In the [exact decision interface](selector.md) both bases still require coefficient three. There the same-context condition at repeated copies provides more than (6).

## A shared upper example in the full binary basis

Put $`B=2b`$ and write the data as two halves $`x,y`$. Take

```math
M((x,y),z)=H(x\oplus(z\land y))
\qquad (7)
```

with the selector broadcast to all pairs. The two inputs to $H$ are $x$ and $`x\oplus y`$, each of weight at most $t$. If $H$ is injective on that ball then equal observations imply equal data. Both observations use **one physical copy** of $H$. The selector-dependent part costs $`2b`$ gates before that copy. For $`t\ge2`$ the zero input collides at setting zero with $`(0,e_1)`$ and at setting one with $`(e_1,e_1)`$. Thus it fails the singleton requirement even on the sparse ball.

Here is the needed width choice for the three-bucket argument in [Zhang v1, Remark 4.5, p. 11](https://zenodo.org/api/records/25438060/files/paper_cc_journal_zenodo.pdf/content#page=11). Use $`D=\lceil b(t/b)^{1/4}\rceil=o(b)`$. Independently send three occurrences of each coordinate to uniform buckets among $D$, with replacement. Output their parities, at most $`3b`$ binary XOR gates. Empty outputs may be dropped. For a fixed support of size $`1\le k\le 2t`$ to give zero, its $`3k`$ occurrences must pair up within buckets. Odd $k$ is impossible. For even $k$ there are at most $`(3k)^{3k/2}`$ pairings and the probability of the equalities for one pairing is $`D^{-3k/2}`$. Union bounding over supports of each size gives

```math
\binom{b}{k}(3k/D)^{3k/2}
\le \left(\frac{C b\sqrt{k}}{D^{3/2}}\right)^k
\le \left(C'(t/b)^{1/8}\right)^k
```

for absolute constants $`C,C'`$. The sum tends to zero. Fix a successful choice once. The difference of any two distinct ball elements is excluded from the kernel. This is an existence proof for a fixed family of circuits, without random coins in the circuit. The total cost $`2b+3b`$ uses the price of XOR. It makes no such claim in the charged De Morgan basis.

## A common count and where single-observation injection breaks

Adapt [Zhang v1, Section 4.1, Lemma 4.1, p. 8](https://zenodo.org/api/records/25438060/files/paper_cc_journal_zenodo.pdf/content#page=8). Take $`3\le t\le B`$. Prune unused gates and attach $D$ fresh one-wire terminal sinks, respecting repeated outputs. Every data input is useful by injectivity on inputs of weight at most one. Among data inputs and paid gates keep the branching vertices of out-degree at least two. Collapse each chain of out-degree-one vertices to the next branch or terminal. Retain wire multiplicity. Treat the selector as a separate source with $d$ outgoing edges, and ignore any free constant sources in the lower count.

A data input belongs to its first branch or terminal, possibly itself. Call it private there. A surviving node's value depends only on its private bits, the incoming branch occurrences and external pins. Each private bit has a unique path to its owner and no other exit before the owner. Varying three private bits with the rest zero is impossible since all eight inputs would pass through one pair of bits. More generally, for a node with $`j\in\{1,2\}`$ private bits, any fixing of the other data of weight at most $`t-j`$ forces injectivity of the node's pair on its private cube. For two bits this forces bijectivity.

The original single-bit limit fails already at a multiplexer. With a single terminal, $`(x\land\neg z)\lor(y\land z)`$ uses three binary gates and one charged negation. Both data bits are private at that same terminal. Its two observations distinguish all four inputs. Applying the original limit independently at each setting would assume precisely the missing premise.

Let $a$ be the **number of data bits** private at terminals. Write $`u,v,r`$ for the numbers of branches owning one, two and zero private bits respectively. Let $E$ sum the out-degree excess above two over all branches. Counting physical edges gives

```math
\begin{aligned}
 B &= a+u+2v,\qquad a\le 2D,\\[0pt]
 B+S+u+v+r+E+d &\le 2S+D,\\[0pt]
 S &\ge 2B-a-D-v+r+E+d .
\end{aligned}
\qquad (8)
```

The inequalities hold for the pruned circuit and hence imply the resulting lower bounds for the original circuit. A charged constant has zero incoming wires. A query of arity larger than two would invalidate the incoming allowance in (8).

## Charged De Morgan gates

Say a wire is diagonal at a fixing if it has the same value at both settings. The private path from a **single** private bit has a fixed sign given by the parity of its negations. In each lane, after fixing other data, it computes a constant or a literal of that sign. Thus the two possible output pairs are comparable in the Boolean product order. When distinct, at least one is diagonal. For a branch with two private bits every pair is possible by bijectivity.

Consequently any set of at most $`L-1`$ private branches, with $`L=1+\lfloor(t-2)/2\rfloor`$, can be made diagonal simultaneously starting from all zero data. Visit them in topological order, choosing only their private inputs. The weight used at each step, including the full private cube then being tested, is at most $`2(L-1)`$. A later private choice cannot change an earlier branch by the first-exit property. This leaves two bits of weight available to vary at a common downstream branch. The comparable-pair claim fails for $`x\oplus z`$ in the full binary model.

Consider a branch with two private bits. Trace their paths up to their first meeting, an AND or OR gate. Hold all other data fixed with weight at most $`t-2`$. In each lane the two children of that gate are unary functions of the respective private bits. From the meeting to the owner the computation is unary in the meeting value. Each lane at the owner must be balanced on the four private choices by bijectivity. Two nonconstant children would yield weight one or three at the meeting, and no unary postprocessing can make that balanced. Two constant children cannot work either. Therefore each lane uses exactly one nonconstant child, and the lanes must use **different** children to form a bijection.

Each of the two child subtrees must therefore receive an occurrence that differs between settings. Count the boundary leaves of each subtree by tracing back through out-degree-one vertices to the first branches, selector or constants. Ignore its own private bit, which is unchanged between settings. If there is no selector occurrence and no incoming occurrence from a branch with zero private bits, the subtree must see at least $L$ distinct earlier private branches. Otherwise force all those earlier branches diagonal as above. They stay fixed while the two target bits vary. The child would then have identical unary functions in the two lanes, which contradicts its required switch.

These $`2v`$ subtrees use disjoint **boundary edge occurrences**. A branch output edge or selector edge has a unique continuation until its next surviving destination. Within one destination it cannot enter both of the disjoint child subtrees before the private paths meet. At most $`2r+E+d`$ subtrees can use a zero-private branch or selector edge. The remaining subtrees each consume at least $L$ occurrences from a total of at most $`2S+D`$. Thus

```math
 2v \le 2r+E+d+\frac{2S+D}{L},
 \qquad (2L+2)S\ge 4LB-(6L+1)D .
\qquad (9)
```

The second inequality follows from (8). This improvement over the duplication loss requires no sparsity of the selector dependence or limit on its fan-out.

## Arbitrary binary gates

Here the sign argument is unavailable. Instead use the residual capacity of each private branch in a two-copy version of Zhang's graph. For $`t\ge48`$ put $`\ell=\lfloor t/24\rfloor`$. Make one undirected edge for each two-private branch of out-degree two, joining its two contracted successors. Loops and parallel edges count. Treat all two-private successor branches as one dummy vertex. Keep every terminal, including terminals with private inputs, as a separate full-capacity destination.

For a set $J$ of at most $`4\ell`$ edges let $U$ count distinct incident one-private branches, $R$ distinct incident zero-private branches and terminals combined, and $W$ distinct two-private successor branches outside $J$ **before** identifying them. Then

```math
 2|J|\le U+2R .
\qquad (10)
```

Indeed, vary all private bits of the sources in $J$ and of the $U$ and $W$ branches. This is $`2|J|+U+2W\le 6|J|\le t`$ bits with the rest zero. Every path from a varied input to a terminal crosses one of the counted successors outside $J$. To see this, a path starting in $J$ can visit further sources in $J$ but must leave this finite acyclic set. Both exits of each such source are represented. The other varied inputs already pass through a counted successor. Hence the joint output is determined by at most $`2(U+R+W)`$ bits of observations. Injectivity gives (10). In particular the two-private successors contribute no net capacity.

Take two copies of the edge graph, gluing corresponding one-private vertices and the dummy, and leaving the $R$ types separate. For any set of at most $`4\ell`$ edges in this graph apply (10) to the two portions. The mean of the two counts of one-private endpoints is at most their union size. The sum of their full-capacity counts is exactly the number of copied full-capacity endpoints. Thus **no such edge set has more edges than vertices**.

Write $`e,q`$ for the total numbers of edges and vertices in the doubled graph. Then $`2(v-E)\le e\le 2v\le B`$ and $`q=u+2(r+D)+1`$. The short-walk argument of [Zhang v1, Sections 4.2–4.3](https://zenodo.org/api/records/25438060/files/paper_cc_journal_zenodo.pdf/content#page=9) gives

```math
 e-q\le \Delta,\qquad
 \Delta=\frac B2\left(B^{1/(\ell-1)}-1\right).
\qquad (11)
```

For completeness, if $`e-q\gt0`$, deleting vertices of degree at most one leaves a nonempty core with $`e'-q'\ge e-q`$, $`q'\lt e'\le B`$. Its average degree $`\bar d`$ satisfies $`\bar d-1\ge 1+2(e-q)/B`$. A uniform directed edge followed by uniform non-backtracking steps stays uniform on directed edges. The walk entropy for $`\ell`$ edges is at least $`\log(2e')+(\ell-1)\log(\bar d-1)`$ by convexity of $`x\log(x-1)`$ on $`x\ge 2`$ with the degree-weighted sampling of vertices. Three such walks with identical ordered endpoints would have a connected union with more edges than vertices by Zhang's Lemma 4.3. That union has at most $`3\ell`$ edges, impossible here. Thus $`2e'(\bar d-1)^{\ell-1}\le2(q')^2`$, giving (11).

Combining (8) and (11),

```math
 4v\le B-a+2r+2D+2E+1+\Delta,
 \qquad 4S\ge 7B-12D-1-\Delta .
\qquad (12)
```

Here $`\Delta=o(B)`$ when $`t/\log B\to\infty`$. Neither the graph argument nor the diagonal argument asserts that a selector setting by itself encodes the data. That distinction is central to the [decision application](selector.md#from-repeated-patterns-to-a-choice-of-singleton-fibers).
