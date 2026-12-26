# Where nonnegativity matters

Work in [the same independent matrix model](compositions.md). Allow arbitrary degree in this note. For any exact list with nonnegative real coefficients, each consistent product has coefficient at most one, by evaluation anywhere it holds. Thus a lower bound on mass also lower-bounds support. The positive partition in (2) settles sufficiency within a polynomial factor at the minimum degree. Here are three checks on the larger degree range of [the signed block construction](blocks.md).

## An obstruction for every nonnegative list

Write $`\mathcal R_J`$ for products fixing a full row and with their zero literals occurring in **exactly** the set of columns $J$. For a pair of distinct columns $c,d$ we have
```math
\sum_{W\in\mathcal R_{\{c,d\}}}c_W
\ \ge\ \binom a2-a .
\qquad (16)
```
In particular different pairs must pay separately when $`a\ge4`$. A bound on the mass and support of the entire row sublist is
```math
1+b(a-1)+\binom b2\max\left(0,\binom a2-a\right).
\qquad (17)
```
The empty set costs one on the all-ones input. For a singleton $`\{c\}`$ set all columns except $c$ to ones, and put a single one in $c$ in each of the $a$ ways. Each input has only a row violation. No row product can cover two such inputs. Products with no zeros used on these inputs have total mass at most one, by the all-ones input. This proves the singleton payment.

For (16) delete a specified full row as in (6). On positive residual monomials use
```math
T(x_P)=1_{\{\text{no matching of size two in }P\text{ on columns }c,d\}} .
```
Ignore all other columns in this test. On the residual cube they are fixed to ones in the atom representation of $T$. Indeed the test is unchanged by adjoining any of those cells to $P$. If an atom contains incomparable rows on $c,d$, its two diagonal positives already furnish the matching, so expansion as in (4) gives zero. Thus $T$ is supported on nested matrices. It is invariant under row permutations and gives a common signed measure on matrices with a full row by the same deletion rule. Assign zero to all other matrices.

The event that a specified nonempty set of rows are full has weight one for sets of size one or two and zero for larger sets. This follows by deleting one of these rows and applying $T$ to the other specified rows. The measure of the whole cube is $`a-\binom a2`$ by inclusion-exclusion. Only terms fixing full rows contribute.

Consider such a term with residual positive set $P$ and negative set $Q$. Compute its response by (4) using $T$.

* If $Q$ meets an outside column the response is zero. For $Q$ empty it is nonnegative.
* Suppose $Q$ is nonempty in just one of the pair. With the other column fixed in $P$, a matching exists either already, or exactly if at least one edge from some fixed subset of $Q$ is added. In the latter description the subset can be empty. Summing the no-matching indicator with alternating signs gives zero or one.
* Suppose $Q$ meets both. As functions of the included edges on $c,d$ the no-matching indicator is the sum of the two missing-column indicators, minus the empty-graph indicator, plus one indicator for each graph consisting of the two edges of a single row and nothing else. These are all possibilities. The missing-column contributions vanish by cancellation over the other column. For $P$ empty on $c,d$, the remaining sum is minus one plus the number of complete pairs in $Q$. For $P$ nonempty on the two columns, at most one of the single-row graphs can contain those edges, and its contribution is zero or a single sign. In every case the response is at least minus one.

The total negative response needed for (16) can therefore come only from that pair, at cost at least one unit of coefficient mass per unit of negative response. This is the step using nonnegativity.

### A signed list with no such payments

In the [signed list (12)–(15)](blocks.md) every row output uses only positive literals, since each ordinary negative **block** test expands as a constant minus a positive product. A literal zero column is incompatible with a full row. In a rectangle output, for each incidentally fixed full row $i$, replace its entire row product as in [the earlier priority correction (8)](../ge-order-joint/priority.md#signed-upper-bound-that-survives-merging) by
```math
\prod_{j=2}^b x_{ij}
-\left(\prod_{j=2}^b x_{ij}\right)(1-x_{i1}).
```
This preserves the function exactly. Both products omit a positive cell of the row, and the designated rectangle was disjoint from every such row. The substitution adds no position and costs a factor at most $`2^a`$ overall. After merging, any term fixing a full row still has **no zero literals**. Thus the singleton and pair payments disappear even on the entire Boolean cube while retaining the signed upper in (11). This changes which products carry the cost. The aggregate positive lower (17) alone does not separate the optimal positive and signed costs.

### Scope and replay

A direct extension to three columns fails. On three residual rows and three columns use the indicator of no matching of size three. Take
```math
P=\{(1,1),(3,3)\},\qquad Q=\{(2,1),(1,2)\}.
```
A matching first occurs when both optional edges are added. The response is $1-1-1+0=-1$ despite only two negative columns. Thus the same accounting does not force a separate payment for each triple.

[signs.py](signs.py) checks all $`3^{2m}`$ mixed products for each $`1\le m\le5`$ residual rows, computes the pair responses on four deletion partitions, and replays the triple failure. At $4$ by $16$ each of the 120 pairs sees three negative responses of size one and has net response minus two. At $6$ by $6$ there are ten such negative responses per pair and net response minus nine. The script also checks the signed replacement on all inputs of three shapes. At $3$ by $6$ using blocks of size two, 702 occurrences become 710 before merging. The resulting 682 terms have absolute mass 682, maximum degree 14 and no row products with a negative literal.

## Exact nonnegative substitution for the block event

Require a sublist to implement the zero block calculation in (13) by itself, with all coefficients nonnegative. For a block of width $t$ this function is
```math
\prod_{i=1}^a\left(1-\prod_{j=1}^t x_{ij}\right).
```
Every consistent term of positive coefficient must fix at least one zero in every row. Otherwise complete an untouched or partially specified row to all ones, making the target zero while the term still contributes. On the $`t^a`$ inputs with exactly one zero in each row a contributing product reveals the entire tuple of zero positions. Hence at least $`t^a`$ terms and $`t^a`$ units of mass are required. Taking a first zero in each row attains this for the event without a violation requirement.

This obstruction also holds with the original violation requirement. On the abstract deletion leaf where the very first block beats every row, there are no other tests. A leaf-by-leaf nonnegative expansion must represent just this function even after the other blocks are fixed arbitrarily. At $`b=a^2,t=a`$ the cost already exceeds the desired scale. The signed list pays only (15) for **all** leaves. This proves a need for signs in this substitution strategy. It leaves open a different nonnegative partition that redistributes contributions among leaves.

## Arbitrary deterministic cell comparison trees

Every such tree finding a violation has at least $`\binom{a+b}{a}`$ reachable leaves even on ordered inputs. Maintain a set of surviving vertices above all removed vertices in a total order. The removed vertices have fixed order. A query involving a removed vertex has a fixed answer. A query of two survivors can go either way. Remove the loser, placing it immediately above all previously removed vertices. Both choices preserve all prior answers. The invariant starts with all vertices surviving and permits arbitrary order of the survivors.

As long as both sides survive the tree cannot stop. There is an ordered completion with a row above all other vertices and another with a column above all others. They share no violation. With $i,j$ survivors the two branches of the first comparison of survivors thus have at least the respective leaf counts for $i-1,j$ and $i,j-1$. Each axis has the lower bound one. Pascal's recursion proves the claim. Equivalently, branch only until an axis and then choose one ordered completion in each branch.

This tree bound is sharp for the number of leaves meeting ordered inputs. In the [two-queue construction](../ge-order-joint/proof.md) every deletion word admits the ordered completion just described and its final scan succeeds there. There are $`\binom{a+b}{a}`$ successes. The other leaves contain a rectangle. All reachable tree leaves yield distinct products since any two disagree on a comparison. At $`b=a^2`$ these trees therefore cannot match the relaxed signed bound even at unlimited depth. General nonnegative lists need not come from trees. Neither this obstruction nor (17) resolves the unrestricted nonnegative cost above minimum degree.
