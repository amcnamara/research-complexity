# The two-variable boundary

The comparison uses equality, an arbitrary digraph $E$ and a strict auxiliary order. There is no primitive successor of that order, counting quantifier or other relation. The quantifier count below is syntactic, allowing repeated binding of the same name.

## A direct bound for formulas false off paths

**Claim.** Let a two-variable first-order sentence $`\psi`$ have $s$ quantifier occurrences after expressing universal quantification by negation and existential quantification. Suppose it is false for every order on every digraph other than a single spanning directed path. Then every finite model has at most

```math
1+8\cdot4^s
```

vertices. The support hypothesis concerns truth itself. A promise that the inspector will only be asked about paths would change the question.

**Preservation test.** In the original ordered graph, color each vertex by $s$ bits. For each quantified subformula occurrence record its truth with both variable names initially assigned to that vertex. Quantifying one name leaves at most the other name free. Thus a recorded bit is sufficient even if the two names had different values before the quantifier.

Write $`D(x,y)`$ for the complete atomic diagram of the pair, including equality, order, both edge directions and both loops. In the modified graph write $`D'`$ and keep the **old** colors $c$. Suppose for each vertex $x$ the set

```math
\{(c(y),D(x,y)):y\in A\}
```

is unchanged, with $A$ the carrier. The analogous fact with second coordinate fixed follows by reversing the diagram. Multiplicities play no role.

For any subformula, the old evaluation at $`(x,y)`$ equals the new evaluation at $`(u,v)`$ if the endpoint colors agree respectively and $`D(x,y)=D'(u,v)`$. Induct on syntax. Atoms and Boolean operations follow immediately. For $`\exists x`$ first replace the old free endpoint $y$ by $v$ **in the old graph**, using the recorded bit for this occurrence. With $v$ fixed, every witness on either side has a witness of the same color and pair diagram on the other side. The induction hypothesis transfers the body. For $`\exists y`$ use $`x,u`$ instead. This avoids any assumption about truth colors computed after modification.

[Two.lean](Two.lean) proves the induction as `TwoNames.preserve` for atomic tests on a general diagram type and a coloring recording these bits. `TwoNames.cover_pair` reduces one direction of the set condition to two replacement witnesses if only one unordered pair changes. Apply it both ways. The coloring, diagram interpretation and choice of witnesses below are hand arguments.

## Adding one edge

Color each path edge by the ordered pair of endpoint colors and its orientation relative to the order. There are at most $`2\cdot4^s`$ classes. If the claimed bound fails, one class has at least five edges. Take five. Their sources are distinct and their targets are distinct. In the following choice read the order backwards if needed so each selected edge points from earlier to later. This convention only describes comparisons. The interpreted order stays fixed.

1. Take the earliest of the five sources, $a$. All five targets are later than $a$. At most two are neighbors of $a$ on the path. Keep the edges whose targets are nonneighbors of $a$, leaving at least three.
2. Take the latest remaining target, $b$. The other remaining targets provide a nonneighbor of $a$ with the same color as $b$ on the same side of $a$. All remaining sources precede $b$. At most two are neighbors of $b$, leaving a nonneighbor of $b$ with the color of $a$ on the same side of $b$. None of these remaining sources is $a$ because its own edge was discarded.
3. Add just $`E(a,b)`$. At the two endpoints the old nonedge diagrams remain available by step 2. The new edge diagrams were already available by the original selected edge out of $a$ and the selected edge into $b$. Every other pair except the reverse is unchanged. This verifies both set inclusions with the required colors.

The sentence therefore retains its truth (take an unchanged diagonal pair). The new graph has an extra outgoing edge at $a$ and an extra incoming edge at $b$, contradicting the support hypothesis. This proves the bound. It also yields a finite test on this promised family by inspecting through the smaller of the unary input and the displayed cutoff. No test of the promise is needed.

[Check the selection argument](chord.py) with `python3 -B chord.py`. It compares the two sets at each changed endpoint for every same-orientation group of five edges in every order of an eight-vertex single-color path (11,592 groups). It also checks all 226,800 orders giving a common orientation to the five disjoint even-to-odd edges of a ten-vertex path with alternating colors. These are tests of the combinatorial step.

## Arbitrary two-variable sentences

[Zeume and Harwath](https://arxiv.org/abs/1604.05843) give global decidability on all finite structures. [Bednarczyk and Grange, Theorem 3.7](https://arxiv.org/pdf/2304.08410#page=8) give the coNExpTime-complete classification. This concerns the question whether all sizes agree. A single bounded inspector first decides that global question. For a globally invariant formula it returns agreement. Otherwise it enumerates finite digraphs by increasing size, comparing orders of each **same** graph until it finds the least failure size. The global answer guarantees termination. All this work depends only on the formula. Comparing with the input takes linear time in its unary length. The unrestricted two-variable control therefore also works without the support promise.

An effective translation of blank-machine acceptance into disagreement by one two-variable sentence per machine, with an unbounded cutoff function of $n$ for each machine, is impossible. Global noninvariance of the compiled sentence would be equivalent to existence of an accepting computation, by taking the union over all $n$. Blank-machine acceptance is undecidable already in the deterministic case by hardwiring an input and entering an accepting state on halt. Under the support hypothesis the direct bound alone gives the contradiction. The global theorem covers even removal of that hypothesis. This establishes minimality for this translation format. It gives no running-time lower bound against a general inspector.
