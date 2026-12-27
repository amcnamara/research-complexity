# Why a bounded number of table descriptions suffices

Use $`W_\theta(n,k)`$ and $`H_\theta(k)`$ from [the realization proof](projections.md). In this note **unbounded** means

```math
 \forall k\ge1\quad\exists n\ge1\quad W_\theta(n,k).
```

There is no relation between $k$ and $n$ in this definition. The competing bounded case means that some count fails at every size. The algorithm need never decide which case holds.

## A fast sufficient test

For each count $k$, consider the tables of the [projection construction](projections.md#what-to-retain-from-the-graph). Each lookup involves at most four views.

| Information | Views used |
|---|---|
| Capped multiplicity of a pair of letters | $i,j$ |
| Letter carried at view $l$ by the point defined by a slot | $i,j,l$ |
| Equality and incidence of two slot points | $i,j,i',j'$ |

Write a view as a position in $`1,\ldots,k`$ and one of the two signs. Restrict the table descriptions as follows. The entry may depend on the sort of lookup, the actual letters in its arguments, the signs of all view arguments and the relative order **including equality** of their positions. It may not depend otherwise on their positions. Repeated views and the two opposite views at one position are covered. There are finitely many inputs and outputs to such rules for the given sentence, independently of $k$. Use all rules with these finite domains, allowing arbitrary dummies for unused entries. There is an effective enumeration from the formula.

For a positive $k$, expand each rule into the ordinary tables at $k$ pairs of roots. Apply all checks, row computations and deletions in [the first part](projections.md). Return success if any rule passes. Denote this deterministic test by $`A_\theta(k)`$. The rule search costs a constant depending on the syntax. Even the expanded tables have polynomial size in $k$ per sentence. Including all verification the time is $`2^{O_\theta(k+1)}`$. By construction
```math
 A_\theta(k)\ \Longrightarrow\space
 \forall n\ge H_\theta(k)\quad W_\theta(n,k).
```

## Completeness on every unbounded sentence

**Claim.** For an unbounded sentence, $`A_\theta(k)`$ succeeds for every $`k\ge1`$.

Fix $k$ and take a witness at count $M$ where $M$ can be as large as needed. Choose $M$ true and $M$ false roots and pair them in any order to form $M$ positions. The graph may have many additional vertices. Compute the actual local letters on the **entire** graph for these $2M$ evaluations. No coordinate uses another root's interpretation.

For each $`t=1,2,3,4`$, color a $t$-element subset of positions by the following finite record. Order that subset increasingly and give the results of every table lookup whose set of distinct positions is exactly this subset. Arrange the lookup keys by ranks in this order, signs and letters, without storing the position numbers or graph vertex names. Equality and adjacency of the points in a slot query are just bits. Any interior point of the graph can be used by the lookup, whether a chosen root or not. The number of colors for each $t$ depends only on the fixed syntax. In particular the identity of a point is **never** used as a color.

By finite Ramsey applied successively to these four uniformities there are $k$ positions homogeneous simultaneously for each of the four colorings, provided $M$ was large enough. To see the quantifiers, take the desired output size to be at least $`\max(k,4)`$, and work backwards through the four finite Ramsey numbers to choose the initial size. Shrink to $k$ in the end. Also require $`2M\gt D=(2kg)^2`$. Unboundedness supplies such a graph. Existence of this finite selection is all that is used. The decision procedure never constructs $M$ or the large witness.

Keep the selected views and **all** vertices, discarding only the other view labels. Capped multiplicities in a retained pair still range over exactly the same graph. A slot for such a pair names exactly the old point, with the old letters in the retained views. The actual tables restricted to the $k$ positions therefore have one of the enumerated descriptions. There is at least one point outside their exceptional set, since the graph has at least $2M$ vertices. The [no-loss argument](projections.md#choose-an-entire-row-at-a-time) shows that these tables pass. This proves the claim.

The graph reconstructed by the test can be much smaller than the graph used for this selection. No homogeneity of its full words or of its original witness choices was assumed. Only the lookups of arity through four were homogenized.

## Turning a sufficient test into a uniform decision

Let
```math
 U_\theta(k)=W_\theta(H_\theta(k),k).
```
This is equivalent to success at arbitrarily large sizes with the fixed count $k$. In particular it decreases weakly with $k$, by keeping just a subset of the marked roots. Unboundedness is equivalent to $`U_\theta(k)`$ at **all** positive $k$. For the nontrivial direction, given $k$, take a witness at a count large enough that its size is at least $`H_\theta(k)`$, and weaken. Alternatively use the claim above.

One algorithm computes $`U_\theta(k)`$.

1. Run $`A_\theta(k)`$. On success return yes.
2. Otherwise, for $`j=1,\ldots,k`$ test $`W_\theta(H_\theta(j),j)`$ by exhaustive enumeration on precisely that carrier. Stop at the first no and return no. If the loop finishes, return yes.

All steps are total. Soundness of the fast test and monotonicity of $U$ prove correctness. The slow branch has a **uniform bound on the indices visited for each fixed sentence**. For an unbounded sentence it never runs. For a bounded one, fix any positive $b$ with $`U_\theta(b)`$ false. At most the first $b$ tests are executed, including on an arbitrarily large input. Their graph generation, flag choices and syntax checks cost a finite constant depending only on $`\theta`$ and $b$, plus handling the input counter. The algorithm is not given $b$. It runs the displayed loop with the actual limit $k$. This proves a total bound of $`2^{O_\theta(k+1)}`$ with no claim that the startup constant is computable from $`\theta`$.

This is one algorithm on both inputs. A separate hardwired cutoff per sentence would not supply it. The order of the fallback matters. Exhaustively testing the single large count $k$ upon failure would have no justification for the same clock.

## Exact size

For any fixed nonnegative threshold $f$ computable in polynomial time on a unary input and satisfying $`f(n)=o(\log(n+1))`$, use the following single algorithm on the sentence and $`1^n`$.

* Compute $k=f(n)$. Return yes at zero count and no when $`n\lt 2k`$ for positive count.
* Compute $`H_\theta(k)`$. If $`n\lt H_\theta(k)`$, decide directly on that precise size by enumerating the labelled graphs and evaluating all starts.
* Otherwise return $`U_\theta(k)`$ by the preceding procedure.

The [stabilization equivalence](projections.md#building-the-witnessing-graph) justifies the last step. The answer always concerns the requested size. The loop in the fallback examines other **counts** to decide an eventual fixed-count predicate. It does not take a disjunction over smaller carriers at their own thresholds.

For fixed syntax, $`\log_2 H_\theta(k)=O_\theta(k+1)`$. Thus only finitely many input sizes at positive count fail the size comparison, even for an oscillating $f$. Direct enumeration there is finite per sentence, requiring no supplied rate of little-oh. During a polynomial-time scan of the unary input, also form the binary counter for $n$. Normalize the output of $f$ to binary as part of computing it. With the syntax and the two binary integers on separate work tapes, the remaining cost is bounded by $`(1+\log_2 n)^{O(1)}+2^{O_\theta(k+1)}=(n+1)^{o(1)}`$ for this fixed threshold and syntax. This includes comparing sizes in binary even when $k$ stays bounded, producing auxiliary inputs from scratch and evaluating the formula on explicitly generated tables. The finite early cases can be absorbed in the constants. Reading, computing the threshold and the overall decision take polynomial time in unary size per sentence. The enumeration on early sizes, and the possible bounded-case work, give no effective running-time certificate for an arbitrary description.

In particular, for the assigned threshold put $`l=\lceil\log_2(n+1)\rceil`$ and return the least integer $k$ with $`k^2\ge l`$ as the count. Both steps use only integer operations. The exact positive block of constant count is
```math
 2^{(k-1)^2}\le n\le 2^{k^2}-1.
```
An exponential in $k$ is eventually below its first size. After a sentence-dependent prefix **each entire block has the single answer** $`U_\theta(k)`$. Since $U$ is nonincreasing, in this example the exact-size language of each fixed sentence is finite or cofinite. The algorithm proves uniformity across sentences as well.

## An explicit transition for the assigned count

For the envelope used here and positive $k$, use $`s\ge2`$ and bound
```math
 H_\theta(k)\le (1+4u)s^2g^s
 \le 2^{4u+2s+(q+1)s}=2^{(10q+6)k}.
```
Thus $`k\ge10q+8`$ gives $`H_\theta(k)\lt 2^{(k-1)^2}`$. This makes the stabilization comparison effective. It does not bound the possible first impossible count in the fallback. [Uniform.lean](Uniform.lean) proves the envelope, the integer block equivalence, the strict inequality at the bottom of the block and the correctness and bounded visits of the fallback given soundness, monotonicity and completeness on unbounded descriptions. The finite Ramsey argument and machine implementation are by hand.
