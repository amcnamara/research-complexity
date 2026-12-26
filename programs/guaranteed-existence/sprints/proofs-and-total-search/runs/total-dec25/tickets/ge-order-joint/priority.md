# What must change when degree drops

The [partition](proof.md) at `96902b28d5d8d06231f20b8dfd878c721840291c` can stop at a rectangle even when a source is available. Here is a sharp control for this freedom. The control is an **extra requirement** on the same exact identity. The unrestricted question is the case $k=0$.

## Score the merged list

Use the independent $n$ by $n$ model of (1) with $`n\ge2`$. First merge all equal consistent sets of literals, even across different output labels. For a matrix $x$ define the **source score** to be the sum, with coefficients, of the satisfied terms that fix a whole all-one row or a whole all-zero column. Include each such term once, even if it also fixes a rectangle or several sources. A term fixing neither contributes nothing to this score. Define the row score by counting just the terms fixing a full row of ones. On an input with any such row the scores agree, since neither a zero column nor a term fixing one is possible.

For $`0\le k\le n-2`$, impose score one whenever the number of sources is in $`1,\ldots,k`$. This is a numerical condition. Under signs the remaining terms may cancel. On ordered inputs a source already receives total score one by the exact identity, and with no source the score is automatically zero. At $k=n-2$ the requirement covers every possible multiplicity since $n-1$ or more sources exclude rectangles.

**Candidate tradeoff.** With signed reals or signed integers the minimum degree under this requirement is
```math
D_k=(k+3)n-k-2=3n-2+k(n-1).
\qquad (5)
```
There is a list at this degree using only coefficients of magnitude one with mass and support $`2^{O(n)}`$, uniformly in $k$. For **nonnegative** reals or integers, already the unique-source requirement forces degree $`n^2`$ and both mass and support $`\ge n^n`$. A positive unit partition at degree $`n^2`$ meets all the requirements together at cost $`O(n^n)`$. The unique-source case applies for $`n\ge3`$. At $n=2$ the full priority follows from the original identity and the degree is already four.

### A short falsifier at the minimum

For $`n\ge3`$, leave any three rows free and set every other cell to zero. If the row score were one on every matrix in this slice with a unique winning row, it would compute the OR of the three all-one rows. Indeed two or three such rows leave at most one varying row, so no rectangle can occur, and when none wins the row score is zero. This OR has multilinear degree $3n$, since the product of all three rows survives inclusion-exclusion. Consequently any list of degree $3n-2$ has a matrix on **each** such slice with a unique row source and a nonzero contribution from terms fixing a rectangle and no source. The argument works after complementing and transposing too.

## Signed lower bound for every threshold

Let $`R_i=\prod_{j=1}^n x_{ij}`$, $`R_T=\prod_{i\in T}R_i`$, and $F$ be the row score. Use ordinary multilinear polynomials on the Boolean cube and form
```math
J_k=\sum_{1\le |T|\le k}(-1)^{|T|+1}R_T,
\qquad H=F-J_k,
\qquad \deg H\le \max(D,kn),
\qquad (6)
```
where $D$ is the maximum degree of the proposed list. Whenever at most $k$ rows are full, $H$ vanishes. For zero such rows both summands are zero. For one through $k$ such rows use inclusion-exclusion and the imposed score.

Every surviving monomial of $H$ contains at least $k+1$ complete rows. Indeed for a set of cells $E$ containing fewer, the inputs whose ones are contained in $E$ all give zero. Inverting the subset sum on $E$ gives zero coefficient on $`\prod_{e\in E}x_e`$. This applies to the expansion in positive cell variables even though arbitrary negative literals were allowed originally.

Choose $k+1$ of those complete rows in each surviving monomial and factor them out. Average over all row permutations, transporting the chosen subsets. On an ordered input with $`h\ge k+1`$ winning rows the row score is one. Thus the averaged $H$ equals
```math
1-\sum_{j=1}^k(-1)^{j+1}\binom{h}{j}
=(-1)^k\binom{h-1}{k}.
```
All $`\binom{h}{k+1}`$ choices among the winners have equal shares since permutations of those rows preserve the input. Every other choice vanishes. Hence the averaged multiplier of the first $k+1$ rows, when these are full, has value
```math
\frac{(-1)^k\binom{h-1}{k}}{\binom{h}{k+1}}
=\frac{(-1)^k(k+1)}{h}.
\qquad (7)
```
Leave one further row free on $n$ bits and make each of the last $n-k-2$ rows constant on a separate bit. All inputs are ordered. Now $h$ is $k+1$ plus the product of the free row and the sum of the separate bits. As in [the share calculation](proof.md#why-this-degree-is-necessary), the full coefficient in (7) on these $2n-k-2$ bits is
```math
(-1)^k(k+1)\int_0^1 t^k (t-1)^{n-k-1}\,dt\ne0 .
```
Together with the $(k+1)n$ factored cells this gives $`\max(D,kn)\ge D_k`$. Since $`kn\lt D_k`$ the claim follows. Only the row side of priority was needed.

## Signed upper bound that survives merging

Retain the successful source leaves of (1). On a rectangle leaf $P$ the root has lost and every deleted vertex has lost. The only possible sources are the $u$ unused vertices behind the root on its side. No literal of $P$ meets one of those vertices. The degree of $P$ is at most $3n-2-u$ by (3), since $n-1-u$ vertices on the root side were deleted.

For each unused vertex $i$, let $`y_{ij}`$ be its win literal against opponent $j$. Use $x$ on the row side and $1-x$ on the column side. Write
```math
S_i=\prod_{j=1}^n y_{ij},
\qquad
A_i=\prod_{j=2}^{n}y_{ij},
\qquad
B_i=A_i-A_i(1-y_{i1}).
```
As functions $`B_i=S_i`$, and neither of the two displayed products of $`B_i`$ fixes the whole source. Replace $P$ by the following **expanded** list, with $T$ ranging over subsets of the unused vertices.
```math
P+\sum_{1\le |T|\le k}(-1)^{|T|+1}
\left(P\prod_{i\in T}S_i-P\prod_{i\in T}B_i\right).
\qquad (8)
```
Every product still fixes the original rectangle. Equality on the whole cube is unchanged. The only terms of (8) fixing a source are the ones with $`S_i`$ factors. In particular the opposite bank has already lost throughout. When there are $h$ sources the score on this leaf is $`\sum_{j=1}^{\min(h,k)}(-1)^{j+1}\binom{h}{j}`$, as desired.

This is sensitive to literal representation. Subtracting a second copy of the $`S_i`$ product with a different witness label would disappear on merging and give no gain. In (8) each chosen vertex is detectable from its nonempty set of $n-1$ common literals, since $`n\ge2`$. Its remaining cell is a win in the source product, absent or a loss in the expanded correction. Thus all products on one leaf are distinct, and products from different leaves are disjoint. Every final coefficient has magnitude one.

For $`j=|T|`$ the degree is at most $`3n-2-u+jn\le3n-2+j(n-1)`$. The exact local count is
```math
1+\sum_{j=1}^{\min(k,u)}\binom{u}{j}(1+2^j)\le 2^u+3^u .
```
Multiply (1) by at most $`2^n+3^n`$ to bound the whole list. Generation has polynomial bit overhead per product by subset and sign enumeration. Each product uses $`O(n^2\log n)`$ bits including its coefficient and witness. This proves (5) and the simultaneous upper.

## Positive coefficients force full priority

Suppose the score must equal one on every unique-source input and every coefficient is nonnegative. Consider any consistent positive-weight term without a fixed all-one row. It must specify a zero in **every** row. Otherwise fill an unblocked row with ones. Each other row can independently be made to fail, since none was fixed full. The matrix then has just one source and the term cannot fix a zero column either. It would contribute strictly positively outside the source score, impossible by total equality and nonnegativity. The same reasoning applies to columns.

It follows that the row score computes the OR of all $n$ full rows, on the entire cube. Its degree is $`n^2`$ from the full monomial. Also consider the $`n^n`$ matrices with exactly one zero in each row. No row term hits any of them. Every other term with positive coefficient specifies a zero in each row and hence hits at most one. Summing the identities gives mass at least $`n^n`$ and each matrix needs a distinct term.

For an upper bound take the partition (1) and refine only its rectangle leaves. Check the $u$ unused vertices one at a time, each by its first loss in a fixed opponent order. Stop at a full source or, if all have lost, keep the rectangle. All cells in these checks are fresh. The new positive unit leaves form a disjoint partition satisfying priority at every multiplicity. For each rectangle leaf the number of descendants is
```math
L_0=1,\qquad L_u=1+nL_{u-1}\le 2n^u
\quad (u\ge1,\ n\ge2).
```
For either root side and $h$ deletions on that side there are $`\binom{n-1+h}{h}`$ first-stage words, each with one success and at most $n$ rectangle outcomes having $u=n-1-h$. Thus the total count is at most
```math
2\sum_{h=0}^{n-1}\binom{n-1+h}{h}(1+2n^{n-h})
\le 6n^n(1-1/n)^{-n}
\le 6e^2 n^n .
\qquad (9)
```
The first inequality expands the product of $n$ geometric series. For the second use $`(1+1/(n-1))^n\le e^{n/(n-1)}`$. Each term again costs $`O(n^2\log n)`$ bits and polynomial generation time. This proves the claimed joint positive bounds.

## Scope

The [first-zero list](../ge-order-local/cycles.md#an-upper-construction-and-a-failure-case) at `a9f569f7f83eeba01539fb01ba79940da86c8333` selecting rows first computes the OR of full rows as an intermediate function. Preserving that function in the merged row score already forces degree $`n^2`$. This observation requires no assumption about how individual terms of that list merge. The [minimum-degree reduction](../ge-order-rectangles/degree.md) at `5a2aeca486130796e2b1f137203e01d8fac027d5` needs agreement with that function only on ordered inputs. The disjoint partition in (1) selects the first winning vertex on its side on ordered inputs, because no winner is ever deleted and the final root cannot fail there. Formula (5) prices how much of the agreement can persist under the stronger domain requirement.

These controls concern the score defined above. They give no separation of positive and signed costs at $k=0$, nor do they lower-bound ordinary proofs by pricing a prescribed choice of output. [Exact expansion tests](priority.py) discard all labels before evaluating the score.
