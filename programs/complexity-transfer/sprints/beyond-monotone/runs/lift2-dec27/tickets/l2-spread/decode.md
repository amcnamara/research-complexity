# Locating bypasses from the promised function

**ESCAPE · circuit · candidate obstruction.** On a fixed set of switch ports one can recover which large factors have a live one-bit bypass, even if all names and roles are changed after the circuit is fixed. The remaining ports can describe any wiring of a given weight. This costs $`O(P^4)`$ binary monotone gates for the unary count. The computation has no supplied decoder and works simultaneously for all the projections described below. A variant drops the weight condition for a polynomial menu. This is a statement about a statistic, with no correctness claim for it as a separator.

## Model and observable output

Use the [fixed labelled host and promise](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/host.md#frozen-comparison) of `2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893` with $`P=16v`$. Fix a set $U$ of physical input bits called switches. Write a word as $`(c,x)`$ where $x$ lists those bits and $c$ the rest. Call $c$ the program. These are ordinary port inputs. We charge every gate using them. An eligible $c$ makes **every** setting of $x$ a promised word with forced answer
```math
G(x)=f(x_{R-1})\land \bigwedge_{i=0}^{R-2}\big(z_i\lor f(x_i)\big),\qquad R\ge 2.
```
Here $f$ is any one nonconstant binary span predicate on $n$ columns, used identically in the $R$ copies. The blocks and flags are disjoint switches in **any** order. Remaining switches do not affect the answer. In particular they may supply the [score padding](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/fibers.md#prepare-copies-with-a-common-score). The copied weights are restricted only when sampling. These are the full-cube projections in the earlier proof. We do not extend a promise on just a few slices by assumption.

Write $`J_f=\{j:f(e_j)=1\}`$ for the singleton successes. We construct the unary thresholds of
```math
D(c,x)=\sum_{i=0}^{R-2}
\left[z_i=1\ \text{or some } j\in J_f\ \text{has } (x_i)_j=1\right].
\qquad (1)
```
The decoder knows neither this partition nor $f$. In the equal-weight version even $`n,R,f`$ may vary. A bound on $R$ can be used to truncate the thresholds everywhere. Off the specified inputs the statistic need only be monotone.

## A representation from the host

Use the [earlier total extension](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget). There is one column per port $`(w,t)`$, for vertex $w$ with charge $`\chi_w`$ and four-bit tuple $t$. It is
```math
\chi_w e_*+\sum_{e\ni w} e_{e,t_e}\in\mathbb F_2^{1+2|E|}.
```
The target is $`e_*`$. On a coherent address word the indicated columns sum to the target by odd charge and cancellation. On a subset of one Bob word the linear form with coefficient one on $`e_*`$ and the corresponding table bits on the other coordinates kills every enabled column but misses the target. Thus this representation is exact on every eligible face, whatever a separator might do on gap words.

For fixed $c$ project the remaining columns and target modulo the span of the enabled program columns, by linear elimination. This yields a representation on $U$ alone. The target is nonzero and in the span of all remaining columns since $G$ is nonconstant. We now recover (1) from **any** such representation.

## Why the relevant components are intrinsic

For a binary representation with target $t$, take a column basis $B$ and write all vectors in that basis. Join each nonbasis column to the basis indices in its support. The connected components give a direct sum since no column meets two components. Call a component active when its part of $t$ is nonzero. The span question is the conjunction over active components. For each such component mark precisely the columns equal to that part of the target.

The active components and their marks depend only on the labelled Boolean function. This is an application of the classical uniqueness of a connected matroid from its port, due to [Lehman, 1964](https://doi.org/10.1137/0112059), see [Oxley, Theorem 4.3.3](https://www.math.ens.psl.eu/~benoist/refs/Oxley.pdf#page=141). Here is a binary proof to spell out how unused switches and the target are handled.

Let $`S\subseteq B`$ be the support of $t$. A minimal successful set is independent and sums to $t$, since any dependence could be removed. Let $W$ be the binary span of incidence vectors of symmetric differences of pairs of minimal successes. It is contained in the kernel. If column $j$ outside $B$ has support $`A_j`$ meeting $S$, then
```math
S,\qquad (S\mathbin{\triangle} A_j)\cup\{j\}
```
are both minimal successes. The second is independent because it omits a basis coordinate of $`A_j`$. Consequently the fundamental relation with support $`A_j\cup\{j\}`$ belongs to $W$.

This also holds for every nonbasis column at finite graph distance from $S$. Induct on this distance, simultaneously for all bases. For distance greater than one take a shortest path beginning $`s,j,b,\ldots`$ from $S$ to the desired nonbasis column $l$. Exchange $s$ for $j$ in the basis. The new target support includes $b$, since $`b\in A_j`$ and $`b\notin S`$. All later nonbasis columns of the path missed $s$, by shortestness. Their expansions, including the one for $l$, are unchanged. The suffix from $b$ is now a shorter path, proving the assertion.

Every coordinate in an active component therefore occurs in a minimal success. Indeed this holds for $S$ and for every coordinate of a fundamental relation in $W$. No minimal success uses an inactive component. On the active coordinates the full kernel is $W$, since the indicated fundamental relations eliminate every nonbasis coefficient. This determines all minimal dependencies there from the function. Each fundamental relation is a minimal dependency. Conversely any minimal dependency lies in one component by the direct sum. Thus joining coordinates in common minimal dependencies recovers exactly the same components, including isolated active coordinates. Finally restrict any minimal success to one component. Its sum is the local target, so a column is marked precisely if the symmetric difference of its singleton with that restriction lies in $W$. This proves the claim without enumerating the minimal successes in the algorithm.

## Identify the bypassed factors

Compute the intrinsic data instead in the evident direct sum implementing $G$. Write $e$ for the number of essential variables of $f$, equivalently those occurring in minimal successes. Each bypassed block has exactly $`e+1`$ essential variables. A bypass alone succeeds in its block. If it had two active components the singleton could not succeed, since an active component needs at least one input. Thus the whole essential part of each bypassed block is a single component. Its marked columns are exactly its flag and the singleton successes of $f$. The mandatory block has at most $e$ essential variables in total. Dummy switches are inactive.

It follows that the **largest active components**, by number of coordinates, are precisely the $`R-1`$ bypassed ones. Count those with at least one enabled marked column. This is (1), with no ambiguity even if a flag is identical as a column to some data bits. The procedure also covers a single essential variable, repeated and zero columns, direct factors inside $f$ and targets with more than one minimum witness.

## Physical implementations

**All programs of one weight.** Suppose the program has known weight $a$. For each program bit its complement is the threshold for at least $a$ ones among the others. This includes $`a=0`$. All these thresholds cost $`O(P^3)`$ binary monotone gates by prefix tables. Ordinary Boolean processing on the program can now supply both signs of every internal bit by De Morgan gates with constant overhead. Switch bits occur only positively at the end.

One may run elimination on the ordered columns of the host, putting enabled program columns first by zeroing disabled ones, then processing the switches in order. Use row operations to turn successive independent columns into distinct unit vectors, updating **all** columns and the target. Pivot only on rows outside previously chosen pivot rows, then clear the other entries of the new column. Previously selected unit columns are unchanged. Discard the pivot rows of the program to obtain the quotient basis coordinates. There are $`O(P)`$ pivots, each implemented by a scan of $`O(P)`$ rows with conditional row swaps and additions of length $`O(P)`$. Even a separate scan for each entry of a selected row keeps the total within $`O(P^4)`$. On invalid programs the Boolean computation may use arbitrary defaults.

Compute graph reachability by allowing each intermediate vertex in turn in $`O(P^3)`$ gates. For each coordinate compute the component size by a threshold table, whether it meets the target support, whether it is the least index of its component and the equality tests for marks. The largest active component size and all $`O(P^2)`$ bits saying that a representative counts a given marked coordinate cost at most $`O(P^4)`$ gates together. For each representative OR the ANDs of its marking bits with the actual switches. A prefix threshold table on these results supplies all thresholds of $D$. This proves the stated bound. Neither column testing nor the identification of the groups uses an uncharged input negation.

**Arbitrary weights on a menu.** Suppose there are $F$ possible programs on this same bank, each giving the same number of accepting switch settings. This holds for arbitrary permuted copies of one question and any unused switches. If $`c\le c'`$ then $`G_c\le G_{c'}`$ by the host span extension, so equality of the counts forces equality of the two functions. Consequently all intrinsic marking bits are identical. For each program in the menu test containment of its set of ones by a conjunction. Supply each marking bit by OR over the conjunctions predicting it. A program's own term is present and any other term present agrees. Precompute the finite tables nonuniformly. The joint cost is $`O((F+1)P^2)`$. This covers programs of arbitrarily different weights, without a condition on their mutual distances or how one would read a routing plan.

**Several possible weights.** If $`a_1\lt\cdots\lt a_H`$ are the possible program weights, compute a monotone version $`D_j`$ on layer $`a_j`$ by the first procedure. Put $`R_*`$ at least the maximum copy count, at most $P$, and truncate each output to $`R_*-1`$. At a valid program on layer $`a_j`$ encode $`(j-1)R_*+D_j`$ by thresholds. For threshold $`(j-1)R_*+b`$, $`0\le b\lt R_*`$, use
```math
[|c|\gt a_j]\ \lor\big([|c|\ge a_j]\land[D_j\ge b]\big).
```
Use constant one for threshold zero. These are nested on **all** words. The cost is $`O(HP^4)`$, with at most $`HR_*`$ values. Thus the same argument can absorb more program variation when this many values fit. All three implementations keep the projection fixed during each experiment and allow it to be chosen after construction of the network.

## Finite verification

[The replay](decode.py) groups all 28,861 eligible three-row five-column presentations with target the first unit by the 771 distinct families of minimal successes. It checks identical active components and marks within every class. A second test hides direct sums behind permutations, invertible row operations, arbitrary additions from the contracted space and irrelevant columns. All 3,675 recovered lists agreed, including 2,775 layouts with input columns equal to the target and 900 with a split mandatory block. The layer test checked 10,682 threshold patterns, including off-layer words. It keeps the extra guard at threshold zero, which is true on each programmed layer and can be replaced by one everywhere. These are consistency checks of the abstract calculation. The host application and complexity estimate are hand arguments.
