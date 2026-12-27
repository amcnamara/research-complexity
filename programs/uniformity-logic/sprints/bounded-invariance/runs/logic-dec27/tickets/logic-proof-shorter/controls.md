# Stress tests for exact size and simultaneous choices

[controls.py](controls.py) checks the finite examples below. It has no sentence input. [Assembly.lean](Assembly.lean) proves the graph assembly step under explicit hypotheses.

## How far two evaluations go

Use the root-neighbor predicate $`A(x)=\exists y\,(F(y)\land E(x,y))`$ in the current view. A vertex is a true start if it has some neighbor. This is the sentence $`\exists x\,A(x)`$. For extra bits in a letter we can conjoin a Boolean tautology in a closed test. For instance, use both closed tests $`\exists x\,D_b(x)`$ in tautologies, where
```math
 D_b(x)=\exists y\,(x\ne y\land A(y)\land E_b(x,y)),
 \qquad E_1=E,\quad E_0=\neg E .
```
All formulas expand with the two names. A nested occurrence of $A$ at $y$ rebinds $x$ only locally. Repeated bits and bits constant across a column do not affect equality of letters.

* **A single column can miss a prohibition.** Take two positive roots $i,j$ with neighbor sets $`\{v,p,q\}`$ and $`\{v,r,s\}`$ respectively, and two negative isolates. Make the first neighbor set a clique, the second independent, with no other edges. In the four columns, the letter of $v$ has multiplicities $`3,3,8,8`$. But in the first view $`D_0(v)`$ is false, so two distinct copies of $v$ must be joined. In the second view $`D_1(v)`$ is false, so they must be nonadjacent. The pair of positive views singles out $v$. This is a local obstruction to the proposed copy, with the original letters held fixed.
* **Pair projections can permit genuinely new words.** Use just $`\exists x\,A(x)`$ with four positive and four negative roots. For each even-parity four-bit vector add a point having that adjacency vector to the positive roots and no other edges. Every two coordinates of any vector occur on at least two points, including repeated coordinates interpreted consistently. All eight odd vectors are absent as whole words. Each can nevertheless be added as an unflagged point with the given adjacencies, keeping the designated signs.
* **The exceptional list can be quadratic.** Take $m$ positive roots and $m$ negative isolates. Add a point for every pair of positive roots, adjacent to just those two among the roots. Join two pair points exactly when their intervals in the index order strictly interlace. Add two isolates for padding. For $`m\ge4`$ only the roots are unique in individual columns. In every restriction to $k$ paired positions, retaining all vertices, the exceptional set is the retained roots and their $`\binom{k}{2}`$ pair points. Two positive-neighbor bits of value one determine the pair point. Every other unflagged cell, unless empty, has at least two realizations. For instance the cell seeing one of two given positives but missing the other has $`m-2`$ pair points. At $m=7$ the test finds 420 names for 35 points and checks all 127 nonempty restrictions. It checks equality of lookup answers for each relative order pattern, including incidence depending on the order of **four** distinct indices.

The code compares sets of possible unions of coverage masks after each choice of up to three exceptional columns with direct enumeration of the bit vectors. Each of two choices per column can be forbidden or cover any subset of two obligations. It repeats the test with each possible fixed incidence, covering 112,576 cases. Individually attainable requests can be jointly impossible. If one column offers masks 01 and 10, their union 11 is unavailable. Duplicating the column under two names would give the wrong answer. This is why slot aliases are identified **before** choosing rows.

## Turning local choices into edges

In [the realization proof](projections.md#building-the-witnessing-graph), take the surviving words as the type $W$ in [Assembly.lean](Assembly.lean), and take all view-occurrence pairs as $I$. Use $C$ for the exceptional points and $X$ for the dedicated copies plus padding. The normal points are $X$ together with three copies of $`W\times I`$.

* The lemma **route** starts with requests at individual normal points. For each pending index choose a legal target word and bit. Put the request in the next pool, reserving the index of this request at its target word. Equality of target points for one source forces equality of indices. The layer map precludes loops and reciprocal requests. For each unordered pair, the lemma proves existence of a legal bit satisfying every prescription and makes a symmetric choice, preferring true when it fits.
* The lemma **assemble** joins these edges to the fixed exceptional graph and one feasible row per other point. The hypotheses on the exceptional graph are symmetry and absence of loops. The old edges are exactly preserved. The sets of requests in this lemma omit those already covered on the diagonal and within the exceptional graph. Every unpaid exceptional request must have an assigned dedicated witness with the required feasible row. The lemma proves the simultaneous coverage, legality of new pairs, symmetry and absence of loops for the whole graph.

Constructing the finite sets, ensuring the checks on the exceptional graph, taking the specified number of copies, verifying sizes, and applying the syntax induction are hand steps.

## Two size traps

**Finite success need not persist at a fixed count.** Require the neighbors of the root to form a singleton and the distinct nonneighbors also to form a singleton. Each set has a unary definition, so ordinary two-variable quantification suffices for both uniqueness tests. A true start forces size three. On an edge and one isolate the two endpoints are true and the isolate is false. Thus $`W_\theta(3,1)`$ holds while $`U_\theta(1)`$ fails. Among labelled graphs at sizes one through six the numbers with both signs were $`0,0,6,0,0,0`$. This tests the predicate with the count held fixed.

**Having few exceptional points does not imply a polynomial-size model.** Use [the earlier prefix sentence](../logic-synth-minority/prefix.md#counting-only-passing-selectors) at `6c14778e0aa70738424b09380870198b53a5283f`, with the four selector tests and no grid checks. Fix its overhead $d$ once. For at least $`k\gt d`$ true starts, parsing must succeed. With $m$ passing selectors there are $`b=d+m\ge k`$ true starts. Even across failed levels the two extension choices, bit preservation and return from the second role to the first force every prefix on the passing selectors. The population bound **before** imposing any external cutoff is
```math
 n\ge 2^{d+m}-1 + (|I_{\rm sel}|-m)\ge 2^k-1 ,
```
where $`I_{\rm sel}`$ is the selector set. Taking $`m=k-d`$ and just the prescribed prefix construction attains $`2^k-1`$ with at least $k$ false starts as well. Thus even one fixed unbounded sentence can require exponential size at prescribed count $k$. Two-view information limits exceptional points. The full words still matter to the envelope.

Finally [the oracle proof](oracles.md#a-first-word-is-still-too-much) uses asymptotic bounds. The script checks 21 finite combinations of exponent and group length by integer arithmetic on logarithms, maximizing accessible addresses by using constant exponent one for the indexed machines. It constructs no oracle.
