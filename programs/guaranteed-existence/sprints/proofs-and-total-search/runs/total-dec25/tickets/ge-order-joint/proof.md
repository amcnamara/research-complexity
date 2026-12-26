# One partition at the minimum degree

**Candidate theorem.** For $`n\ge1`$ use all Boolean $n$ by $n$ matrices with independent cells. A legal cube specifies an all-one row, an all-zero column or either alternating pattern on a two-by-two submatrix. It can fix any further cells to either value. Its degree is the number of distinct cells fixed. There is a single list $`\mathcal L`$ of disjoint legal cubes with
```math
\sum_{W\in\mathcal L} 1_W(x)=1 \quad\text{for every }x,
\qquad
\max_{W\in\mathcal L}\deg W=3n-2,
\qquad
|\mathcal L|=(n-1)\binom{2n}{n}+2 .
\qquad (1)
```
All coefficients are positive units. Thus the real and integer masses and the two support counts of this very list equal its displayed length, before and after merging. In particular they are $`2^{O(n)}`$. The degree is minimum even for arbitrary signed real lists. The construction uses no extension variables, advice about the input, randomness or error.

## Generating all the terms

Allow $`a\ge1`$ rows and $`b\ge1`$ columns. A one directs the edge from row to column, a zero from column to row. Call the tail the winner of a comparison. A **source** wins against every vertex on the other side. A directed four-cycle is exactly an alternating rectangle.

**First stage.** Put the rows and columns in two fixed lists. Compare their first remaining elements, delete the loser and repeat until one list is empty. Record the comparisons as literals. Mark the current first element of the surviving list as the root $z$. Unused elements behind it need no tests.

Every deleted vertex $v$ has a parent, the vertex $p(v)$ that beat it. This parent is deleted later or is $z$. Indeed the winner stays first until it loses or play ends. Thus following parents reaches $z$, giving a tree directed from $z$ to the deleted vertices. All vertices opposite $z$ were deleted. Its children are exactly the opponents it met directly, in the nonempty final run of wins by the same side.

**Second stage.** Read the deletion record backwards. For every $v$ opposite $z$ that is not its child, test the edge from $z$ to $v$. Stop at the first loss by $z$. If none occurs, the recorded literals certify that it is a source.

At a first loss write $u=p(v)$ and $w=p(u)$. The vertex $u$ is on the root side and distinct from $z$. The vertex $w$ is opposite $z$, distinct from $v$, and was deleted later than $v$. Hence $z$ already beat $w$, either directly during deletion or earlier in the backwards scan. The four distinct vertices give
```math
z\longrightarrow w\longrightarrow u\longrightarrow v\longrightarrow z .
\qquad (2)
```
Every arrow is in the current product. This argument works with other sources or other rectangles present.

**Static expansion.** Branch both ways at every comparison. In the first stage each step deletes an endpoint, so no cell repeats. In the second stage all queries are distinct cells skipped by the root. For each first-stage word output the product for every possible first failed test with all preceding successful tests, and one more for all successes. Include all first-stage literals in each product. These are the actual terms. They are consistent, and any two differ in the result of their first divergent comparison. Every matrix satisfies exactly one of them. Equivalently every internal product $P$ splits into $Px$ and $P(1-x)$ for a fresh cell $x$. Expanding from the empty product proves (1) as an identity. Only the final list is charged and no intermediate product is used as an axiom.

## Degree and count

For a row root, suppose $h$ rows were deleted and it won $k$ direct comparisons. The two stages fix at most
```math
b+h+(b-k)\le a+2b-2
\qquad (0\le h\le a-1,\ k\ge1).
\qquad (3)
```
If $`a\ge2`$, delete $b-1$ columns, then $a-1$ rows, then one column and take all successes. This realizes equality. The column-root bound is $2a+b-2$ and is attained for $`b\ge2`$. When one side has size one the degree is $ab$. Its sole vertex can win all $ab$ comparisons. Thus for $`a,b\ge2`$ the maximum is $`a+b+\max(a,b)-2`$.

Write $`B=\binom{a+b}{a}`$. A row root occurs on $`B_R=\binom{a+b-1}{a-1}`$ words. Indeed a word with a final run of at least $t$ column deletions, for $`1\le t\le b`$, has an arbitrary prefix with $b-t$ column deletions and at most $a-1$ row deletions followed by those $t$ deletions. This counts
```math
\sum_{h=0}^{a-1}\binom{b-t+h}{h}=\binom{a+b-t}{a-1}.
```
At $t=1$ this gives $`B_R`$. Summing over $t$ counts the sum of $k$ over row roots, which is $B-1$ by the same binomial identity. Each such word gives $b-k+1$ final products. For column roots the number of words is $`B_C=\binom{a+b-1}{b-1}`$ and their final runs again have sum $B-1$. The total number of products is
```math
(b+1)B_R+(a+1)B_C-2(B-1).
\qquad (4)
```
On a square $`B_R+B_C=B`$ yields (1), including $n=1$. Exactly $B$ products come from the all-success outcomes. The rest certify rectangles.

Writing $N=a+b$ and $M$ for (4), a literal list with violation labels and unit coefficients uses $`O(MN\log N)`$ bits. A depth-first traversal keeping the deletion record and current literals writes it with $`O(N\log N)`$ working bits and polynomial bit cost per output, for example $`O(N^2\log N)`$ per output amortized using linear scans of the record. The binary tree is full with $M-1$ internal nodes. For formal twin indeterminates $`x,\bar x`$ the same tree telescopes by adding $`P(1-x-\bar x)`$ for each internal product to the sum of leaves. These are $M-1$ additional unit multiples of complement axioms, of degree at most the same maximum. This last accounting charges one multiplier per axiom occurrence. It is separate from the cell identity in (1).

## Why this degree is necessary

Here is the rectangular version of [the earlier share test](../ge-order-rectangles/degree.md#a-forced-share-of-the-row-terms) at `5a2aeca486130796e2b1f137203e01d8fac027d5`. Call a matrix **ordered** if its rows have nested sets of ones, equivalently if it has no alternating rectangle. Consider any real identity of maximum degree $D$ for $`a,b\ge2`$. Designate a full row in every product fixing one and factor its $b$ cells out. Average the decomposition over permutations of the rows, transporting designations. On an ordered input with row one full, only row products contribute. Swapping two full rows preserves the matrix, so the sum of the averaged multipliers for row one is the reciprocal of the number of full rows.

Leave the second row free with bits $`u_1,\ldots,u_b`$. Let the remaining $a-2$ rows be constant within each row with independent bits $`v_i`$. All such matrices are ordered. The required multiplier sum has degree at most $D-b$ after these substitutions, and equals
```math
\frac{1}{1+\prod_{j=1}^{b}u_j+\sum_{i=3}^a v_i}
=\int_0^1 \left(1+(t-1)\prod_{j=1}^{b}u_j\right)
\prod_{i=3}^{a}(1+(t-1)v_i)\,dt .
```
Its coefficient on all $b+a-2$ free bits is $`(-1)^{a-1}/a`$. Thus $`D\ge a+2b-2`$. Complementing and transposing gives $`D\ge2a+b-2`$. For $a=1$ take all cells one and for $b=1$ take all cells zero to force degree $ab$. This proves minimum degree for reals and integers, including for a list tested only on ordered inputs.
