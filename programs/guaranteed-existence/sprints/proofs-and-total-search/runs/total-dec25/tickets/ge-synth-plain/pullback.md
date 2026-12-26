# The cost of choosing one mark per row

**Two obstructions.** A way to use a functional pigeonhole proof on a plain board is to keep just one mark in each nonempty row, then expand the resulting functions on all input bits. Even a selector with shared randomness can leave a very expensive expansion.

1. For [Tripodo's functional proof, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6), combine **all** terms attached to just one empty-row source. To represent this one contribution at polynomial mass after selection, the worst-case selector must inspect $`\Omega(m/\log m)`$ other rows. This holds even if the other contributions are never charged.
2. For **every** functional proof, consider a row-local selector that breaks two-way ties fairly. If each original refinement is priced separately after averaging the selector, total mass is at least $`n^2(3/2)^{n-1}/5`$ for $`n\ge4`$, uniformly in the number of pigeons. This includes any independent uniform choices and a single shared random order of the holes.

Both claims hold at $m=2n$ and $`m=n^2`$. The charges are on specified intermediate representations. Cross-term cancellation or a direct plain proof escapes these arguments.

## Experiment

Use $`m\gt n`$ rows and $`n\ge2`$ holes. Every Boolean board is an input. A plain source is an empty row or a pair of different rows hitting one hole. Functional sources also include two hits within one row. An identity expresses one as a real linear combination of refinements of sources, with both literal polarities and arbitrary width. Charge the sum of absolute coefficients, with repeated identical terms combined if desired. Work pointwise, as in [Potechin and Zhang, ICALP 2024, Definitions 5–9 and Remark 10](https://doi.org/10.4230/LIPIcs.ICALP.2024.117).

Write $`\|f\|_\square`$ for minimum mass in **unrestricted** literal cubes on this full board. This can only be cheaper than requiring every summand to refine a plain source. A signed test whose sum on every cube has absolute value at most one gives a lower bound on this norm by pairing with $f$.

Let a selector retain an input mark in each nonempty row, and leave empty rows empty. Draw its random tape independently of the input, allowing shared coins. Apply it once to the board and take exact expectations of pulled-back terms. The functional identity stays exact. Within-row collisions disappear. The selected empty rows and cross-row collisions are genuine, but representing their refinements is a separate cost. In particular this is a test of an algebraic translation. The query cost of finding a mark plays no role except in the explicit dependence restriction below.

**A two-bit test.** Within a row leave only positions $j,k$ available. Put signed weights
```math
00\mapsto 1,\qquad 11\mapsto 1,\qquad 10\mapsto -1,\qquad 01\mapsto 0 .
```
The total is one. A row cube containing both positive cells also contains the negative cell. Thus the test has absolute sum at most one on each row cube. Tensor copies on any number of rows and fix all other bits. Every cube factors by row, so the bound persists. Against the event that no selected mark is in $j$, the negative cells vanish, because a singleton must be retained. This remains true for adaptive selectors.

## One contribution even after combining refinements

Let $u$ count used holes **after** selection. Tripodo counts empty rows plus column excess minus row excess, where excess counts marks after the first. On the selected board row excess vanishes and the sum is $m-u$. The contribution of a specified empty-row source $i$, with all terms of the reciprocal already combined, is therefore
```math
B_i(x)=\mathbb E\left[\frac{\mathbf 1_{\text{row }i\text{ empty}}}{m-u}\right].
```
Allow arbitrary dependence across rows subject only to the following test. Fix two holes. For each tape and each row $v$ other than $i$, start on the board with just those two marks in $v$ and all other rows empty. Suppose the output at $v$ stays fixed whenever its own row and a designated set of at most $q$ other rows stay fixed as on this board. Any adaptive query procedure reading at most $q$ other rows on those single-doubleton boards qualifies by replaying its path. Each read may return the entire row. No bound on any other path is used.

Then
```math
\|B_i\|_\square\ \ge\space
\frac{2^{(m-2-q)/(2(2q+1))}-(m-1)}{(m-1)(m-2)} . \qquad (1)
```

Choose an anchor row $r$ uniformly among the $m-1$ rows other than $i$. Uniformly orient the two holes as $j,k$. Pin $r$ to the singleton $k$, keep $i$ empty and put the test on the remaining $m-2$ rows. If $Z$ indicates that no selection uses $j$, then
```math
\frac1{m-u}=\frac1{m-2}-\frac{Z}{(m-1)(m-2)}.
```
For fixed tape, the test of $Z$ counts subsets of free rows which, when given double marks with the others empty, all select $k$. Every negative cell would force $j$.

Draw arcs from each candidate row $v$ to its designated other rows. Discard $i,r$ and rows pointing to $r$. The expected number left, for each tape, is at least $m-2-q$ by summing the indegrees at candidate anchors. Among these rows keep only those whose single-doubleton choice was $k$. Averaging orientation retains half in expectation. The induced undirected graph on these $b$ retained rows has an independent set of size at least $b/(2q+1)$. Indeed every induced subgraph has at most $q$ times its vertex count in edges, so greedily take a vertex of degree at most $2q$ and delete it with its neighbors.

Every subset of that independent set works simultaneously. None of its rows sees the anchor or any other changed row in its designated set. Thus the signed test of $Z$ is at least $`2^{b/(2q+1)}`$. Average over the three choices and use convexity. Some **fixed** anchor and orientation give at least the exponential in (1) after averaging the tape. Apply the two-level formula to get (1). This order of averaging is needed because the expansion is allowed to combine different tapes.

For $q=0$ this already forces exponential mass in $m$. At $m=n^2$ a method using a polynomial budget for this contribution needs $`q=\Omega(n^2/\log n)`$. In particular first-mark selection, even with nonuniform row-dependent orders, fails. The same reasoning applies if only $M$ rows are retained from a larger board and selection is performed on them, with $M$ replacing $m$. If other rows are accessible, fix them empty throughout.

## Every starting identity under fair row-local selection

Here each row's choice depends only on its marks and the tape. On a row with two marks each is selected with probability one half. Dependence across rows through the tape is unrestricted. Given any functional identity with refinement terms $C$ and coefficients $`c_C`$, write $`\widetilde C`$ for the expected indicator of $C$ after selection. The charge in this experiment is
```math
\sum_C |c_C|\ \|\widetilde C\|_\square .
```
Thus a term may have **any** literal representation, even an optimal one unrelated to the selection procedure.

Restrict the starting identity to maps, with exactly one mark per row. Discard terms vanishing on maps. All others pin two rows to the same hole and restrict each outside row to a nonempty allowed set of holes. Write $s$ for the number of outside rows whose allowed set has size between two and $n-1$ inclusive. In each such row $C$ can only have negative literals. Fix all other rows to accepted singletons and in each of the $s$ rows choose a forbidden hole $j$ and an allowed hole $k$ for its test. The empty row passes its negative literals. For a fixed tape the tensor pairing is $`2^w`$, where $w$ is the number of these rows choosing $k$ on a doubleton. Indeed each of the $w$ rows contributes two positive cells, each other row just one, and the negative singleton never passes. Consequently
```math
\|\widetilde C\|_\square\ge\mathbb E 2^w\ge 2^{s/2}. \qquad (2)
```
Even arbitrary deterministic row-local priorities give the same **average cost** bound if the starting identity is uniformly relabelled by a common hole permutation independently of those priorities. Relabel the test too. For each row the ordered pair is then uniform among distinct holes. Thus the same bound applies to a permutation-invariant weighted list of terms with no fairness assumption.

### A weighted map lower bound

Use [the centered extension, equations (2)–(3)](../ge-surplus-range/range.md) at `029e44589bf5a86fc3cc87a8b007e0b19fc07c7a`. We give the required calculation because the new per-row price changes the useful parameter range.

For functions $`f_i`$ on the holes, let $`a_i`$ be their uniform means and $`g_i=f_i-a_i`$. Define a linear functional on maps by
```math
L\left(\prod_i f_i\right)\space
=\sum_{|S|\le n}\left(\prod_{i\notin S}a_i\right)\space
\mathbb E_{\mathrm{inj}(S)}\prod_{i\in S}g_i.
```
Use a uniform injection on the indicated rows. Multilinearity determines the functional on the singleton basis, and $L(1)=1$. For a collision at hole $h$, group the sum by the centered **outside** rows $S$. If $`|S|\le n-2`$, both pinned rows can be expanded fully on a single uniform injection, so the contribution vanishes. At size $n$ both pinned rows contribute means only, giving $`1/n^2`$. At size $n-1$ let $r$ denote the unused hole. The constant and two single-centered terms from the pins sum to $`(2n\mathbf 1_{r=h}-1)/n^2`$.

Take the outside functions to be the allowed-set indicators, and put $`v_i=\sqrt{a_i(1-a_i)}`$. By [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/pdf/math/0508096v1#page=1) the absolute uniform permutation average of a product is at most the product of the uniform root mean squares. Insert a constant row for an unconditioned injection of size $n-1$. Conditioning on missing $h$ inflates the product by at most $`(n/(n-1))^{(n-1)/2}\le\sqrt e`$. Since the conditioning event has probability $1/n$, this gives, with all products now on outside rows,
```math
n^2|L(C)|\le\space
\left(\sum_{|S|=n}+(1+2\sqrt e)\sum_{|S|=n-1}\right)\space
\prod_{i\in S}v_i\prod_{i\notin S}a_i.
```
Set $`\lambda=3/2`$. At either level $k$ the unweighted sum of products is at most $`\lambda^{-k}\prod_i(a_i+\lambda v_i)`$. For a full allowed set the factor is one, and for a singleton it is at most one since $`1+\lambda\sqrt{n-1}\le n`$ for $`n\ge4`$. For every other allowed set,
```math
a_i+\lambda v_i\le(1+\sqrt{1+\lambda^2})/2\le\sqrt 2.
```
The first inequality is Cauchy–Schwarz on the unit vector $`(2a_i-1,2v_i)`$. As $`1+2\sqrt e+1/\lambda\lt5`$, we have
```math
|L(C)|\le 5 n^{-2}\lambda^{1-n}2^{s/2}.
```
Pair with the identity and use (2). This proves the second obstruction. Its essential step is that the product of the row prices pays for every outside-row sum **without** a dependence on the number of rows. The unweighted map problem itself admits cheap identities at high surplus.

## Checks and limits

[Exact checks](pullback.py) compare the signed map atom formula to the two surviving levels for 6, 210 and 3,060 nonempty box representatives at $(m,n)=(4,2),(6,3),(6,4)$. At nine rows the two-level identity and the convexity estimate pass 69,984 evaluations each for $q=0,1,2$ with two tapes. At $n=32$ and $m=1024$ the first bound with $q=0$ exceeds $`2^{490}`$ and the second exceeds $`2^{25}`$. The script computes these last inequalities from the formulas.

[Lean](Pullback.lean) proves `cubeBound` for the tensor test on products of two-bit literal cubes, `noSingleton` and `twoLevels` for a function vanishing whenever the negative singleton occurs, and `rowPrice` for the scalar estimate. All four reports list `propext`, `Classical.choice` and `Quot.sound`. The anchor argument, weighted functional and model translations are hand proofs. No optimality of either obstruction is claimed.

Run at the repository root with Lean 4.19 and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-plain
python3 -B "$d/pullback.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Pullback.lean")
```
