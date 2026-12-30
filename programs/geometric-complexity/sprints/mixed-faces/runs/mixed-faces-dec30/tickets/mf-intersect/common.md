# One shared reading vector cannot serve ten labels

This extends [the sharp subset-rank construction](rank.md). The experiment has $`p\ge10`$, $`m\ge128`$. Here we use only the first ten labels and $`O(m^2)`$ further inequalities. For any remaining labels use the grouped construction there. The **same chosen section** passes all rank tests (R), and at each of the first ten labels separately the available slacks can recover every vanishing affine reading, on every word, at every test. At a single test, however, the ten labels together cannot recover the mixed readings, even if every nonzero scalar coefficient can be replaced arbitrarily. This example preserves prices and violates the required faces.

## Ninety columns

Use unit vectors with dimension determined by the bank or the smaller cube. At label $j$ designate nine special losing candidates with $`x=e_1`$ and $`y=(1,u,0,\ldots,0)`$, where $`u\in\{0,1\}^9`$.

* At $`1\le j\le9`$ take zero and the eight units other than $`e_j`$, in that order with increasing indices. These points affinely span $`u_j=0`$.
* At $`j=10`$ take $`e_1`$ and $`e_1+e_i`$ for $`2\le i\le9`$. These affinely span $`u_1=1`$.

All other one-selector words here are ordinary. At each of the ten labels choose two ordinary words with $`x=0`$ and respectively $`y=0,e_1`$. Call them sentinels. For auxiliary slots use the boxes in [the construction](rank.md), with unspecified values zero. Supply the following values at the chosen preimages, independently of the test.

1. For each label and pair of positions, install the four indicators of the two-bit states at **ordinary** words of that label only.
2. Install one slot common to all special words, with value one plus the indicator of position eight in the list of nine. Per label install seven more slots on its nine special words, each one plus the indicator of its respective position one through seven.
3. For each special word and **each** of the twenty sentinels install the indicator of just that pair of words. Also install a singleton indicator for each sentinel.

## Availability and the separate recoveries

Call a test distinguished if it fixes $`X=0`$ at all ten labels. All twenty sentinels then win. At any other test one of them loses. In fact a nonzero prescribed left word excludes both sentinels of its label, while fixing the right bank can admit at most one of the two.

On label $j$ an affine reading vanishing on the winners has, for $`B_j=X`$, the form

```math
          (x-q_j)^\top (W y+v_j).
```

The coefficient matrix $W$ is common, since only the mixed products contribute to it. The form follows by setting $`x=q_j`$ with $y$ arbitrary. For $`B_j=Y`$ interchange banks and transpose the mixed matrix. On the ordinary words every term is recoverable from the pair indicators in step 1 with a mismatch on the specified bit. These indicators vanish on **all** winning atoms, including special words. They also recover any literal mismatch restricted to ordinary words, by summing over the other bit.

At a test that is not distinguished, every losing special word has its own available indicator from step 3 paired with a losing sentinel. Subtract that sentinel's available singleton to obtain the exact special indicator. Winning words already have reading zero. Thus all readings on these ten labels can be supplied even jointly in this case.

At a distinguished test the only slots available and positive anywhere on the nine special words at label $j$ are

* the lower slack $`x_{j1}`$ in the one-selector piece, equal to one on these nine,
* the seven private slots and the single common slot of step 2.

Indeed every pair in step 3 contains a winner. Complements of auxiliary slots and both sides of each mixed box are positive at winners. The first-piece slacks vanish on the one-selector points. In the active piece the label weight, its other positive upper slacks and all positive free-bank slacks are positive at some winner. The other lower left slacks vanish at these nine points. Use precisely the active inequalities specified in [the construction](rank.md).

The nine columns of values on the nine words consist of the all-ones vector and the all-ones vector plus each of the first eight coordinate units. They are a basis. At this label in isolation we can therefore realize any readings on the nine words. Remove the unwanted ordinary contribution of $`x_{j1}`$ by step 1, since the distinguished test fixes this bit to zero. This establishes the separate claim with the actual slacks.

## All ranks pass

The ordinary columns here can pay for their rank from step 1 alone. For a test other than a distinguished one there is a distinct available step 3 pair slot per losing special column. These suffice for its rank bound without counting any ordinary slots twice.

At a distinguished test take any subset of special words meeting $k$ nonempty lists. For $`k=1`$ there are at most nine words with nine slots. For $`k\ge2`$ the union has $`1+8k`$ slots. Every affine reading as above restricts to a label-dependent constant plus a common linear function of the nine coordinates of $u$. Its evaluation space therefore has dimension at most $`k+9\le1+8k`$. Add the disjoint charges on ordinary words and on other groups. This proves (R) for all subsets.

## Why common vectors fail

At a distinguished test the mixed reading on the special words is exactly $`e_1 y^\top`$. Identify the first ten entries of its first row with $`(t,u)=(1,u)`$, all other entries zero. The nine words at each label span a nine-dimensional hyperplane of this ten-dimensional space. Their hyperplanes are

```math
       u_j=0\quad(1\le j\le9),\qquad u_1=t\quad(j=10).
```

If nine slot vectors recover nine independent outputs, their span must equal that output space. Thus the common slot vector must belong to every hyperplane. Their intersection is zero. With that slot zero only eight vectors remain at each label, a contradiction. This argument even allows arbitrary replacement of scalar values, including dropping entries, within the available supports on these words.

**Remaining question.** A tight set of columns, whose available union has size equal to the reading rank, confines every vector in that union to the reading span. A nearly tight set allows slack dimensions. The example shows why intersecting the confined spaces can detect failures missed by testing ranks alone. It does not show that an arbitrary cheap formulation has enough such sets.

## Comparisons

The matching count has a classical interpretation. On any independent family of columns, (R) gives [Hall's condition](https://doi.org/10.1112/jlms/s1-10.37.26) for matching into available slots, since every subfamily is independent. Conversely matching each independent family implies (R) by choosing a basis. Representability of a transversal matroid, as in [Piff–Welsh, stated as Theorem 3 here](https://arxiv.org/pdf/1707.06727v1#page=4), permits choosing a representation. Our target vectors are prescribed. The [lossless expansion comparison](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/CRVW01/crvw01.pdf#page=1) of Capalbo, Reingold, Vadhan and Wigderson concerns neighbor counts for all small sets. Our direct random argument expands only matchings after forbidden rows and columns are removed. Neither theorem is a premise of the construction.

The local programs semantic query `lossless expander transversal matroid` and academic queries `lossless expanders` and `transversal matroid representation` were run with [these snapshot limits](verification.md). Local citation and reference samples for arXiv 1707.06727 and the Hall and expander DOIs returned no resolved neighbors. The primary comparison for transversal matroids was the later proof, without an edition check of the 1970 paper. Priority remains open.

[Exact replay](groups.py) uses [the rational basis routine](replay.py). Run the command below from the repository root. It checks the ten output bases, their normal rank, the separate slack basis, all 1,023 nonempty subsets of lists by difference directions (including 56 direct elimination checks), 40,282 dimension and counting estimates, and 4,096 cell placements in a small table with one forbidden row and one forbidden column. The random existence proof, availability and general subset argument remain hand proofs.

```sh
python3 -B programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-intersect/groups.py
```
