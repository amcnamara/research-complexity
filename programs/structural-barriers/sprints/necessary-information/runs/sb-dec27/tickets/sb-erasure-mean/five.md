# Sharp boundary for a guarantee on every fixed binary pattern

**Candidate theorem.** For $N\ge K\ge1$ and $L\ge3$, the [binary redraw inequality](fibers.md) holds on **every fixed mask tuple** if and only if at least one of

```math
K=1,\qquad N\le K+1,\qquad L\le5
```

holds. Thus in these ranges every mask law independent of the values works. Outside them a bad mask exists. Its probability under the specified independent erasures does not decide the sign after averaging.

The positive direction for $L\le5$ works over every finite field, and permits any number of receivers when every row reaches at most two or misses at most two. This strengthens the [nested outside sets criterion](flags.md) by a separate way to remove a receiver. The key is to use disjoint parts of the **domain** of its row matrix. Individual coordinate subsets used by other receivers may still overlap.

## Two rank tests on a random block

Let $B:E\to W$ be a uniform linear map of finite vector spaces. For arbitrary fixed linear maps $P,Q$ out of $W$, the ranks of $PB$ and $QB$ have nonnegative covariance after applying any two nondecreasing real functions, respectively.

Indeed the two row spaces of $P$ and $Q$ in the dual of $W$ can be made coordinate subspaces in a common basis. Extend a basis of their intersection separately to bases of each and complete the union to a basis of the dual. Applying these forms to $B$ gives independent uniform rows on $E$. The two ranks use a common group of rows and two disjoint private groups. Conditional on the common group the two scores are independent, and each conditional mean increases weakly with the rank of that group. To see this, couple the common spans at two ranks by nesting them, using invariance of the private rows under changes of basis. The one-variable covariance identity proves the claim. This covers rectangular projections and zero-dimensional spaces.

## Removing a receiver

Reserve the original all-receiver rows, condition on them and pass to the quotient by their span. This leaves uniform independent rows with the indicated sharing. The conditional redraw is now the product of the individual span probabilities in the quotient. As in [the two-recipient argument](flags.md#proof-of-the-probability-comparison), split every row reaching just two receivers into independent private copies. This can only decrease actual simultaneous success. A row reaching one receiver is private.

Choose a pivot. Require that **each remaining shared row missed by the pivot is missed by at most one other receiver**. Write $X:V\to W$ for the uniform matrix of all rows at the pivot, including its private rows, where $\dim V=d$ is the residual source dimension and $\dim W$ is its count. We may assume $\dim W\ge d$. The pivot event $G$ is injectivity of $X$.

Fix just the shared rows missed by the pivot, with map $F:V\to\mathbb F_q^J$ for a set of positions $J$. For each other receiver $i$ let $M_i\subseteq J$ be the positions in this map missed by that receiver. The $M_i$ are pairwise disjoint. Write

```math
U=\ker F,\qquad D_i=\{x\in V:\mathrm{supp}(Fx)\subseteq M_i\}=U\oplus E_i
```

using any complements. Then $U$ and all the $E_i$ form a direct sum together. Indeed if $\sum_i x_i\in U$ with $x_i\in E_i$, the $Fx_i$ sum to zero with disjoint supports. Each $x_i$ belongs to $U$ and hence is zero. Complete this sum to $V$ by one more subspace. [Five.lean](Five.lean) verifies the disjoint-support and complement steps.

Let $P_i$ project pivot coordinates onto positions also seen by receiver $i$. Given $X$, the other receivers succeed independently using their private rows. Their individual probabilities are

```math
g_i(X)=s\left(b_i,\dim D_i-\dim P_i X(D_i)\right)
```

with $b_i$ private rows and $s(b,h)$ the probability of spanning in dimension $h$ with $b$ fresh rows. This is the kernel left after the outside rows and shared pivot rows. Restricting private rows to it gives uniform rows. Thus $g_i$ increases weakly with the displayed image dimension.

### Compare on the separate parts

Condition on $`A=X|_U`$. The maps $`B_i=X|_{E_i}`$ and the map on the extra complement are independent and uniform, by the direct sum. For fixed $A$, each $g_i$ depends only on $B_i$, through a nondecreasing function of $\mathrm{rank}(Q_i B_i)$ where $Q_i$ is $P_i$ followed by the quotient by $P_i A(U)$.

Fix all blocks except $B_i$. If $X$ is noninjective already on the other blocks together, $G$ is impossible. Otherwise $G$ requires injectivity of $B_i$ after quotienting $W$ by the combined image of the other blocks. Its indicator is increasing in the rank of precisely this projection of $B_i$. By the two-rank comparison,

```math
\mathbb E_{B_i}[\mathbf1_G g_i]\ge\mathbb E_{B_i}[\mathbf1_G]\,\bar g_i(A),\qquad \bar g_i(A)=\mathbb E_{B_i} g_i .
```

The other $g_j$ are nonnegative and do not depend on $B_i$. Multiply by them and integrate. Repeat with each remaining factor **in the original joint distribution**, now omitting the factors already replaced by their means. This gives

```math
\mathbb E\left[\mathbf1_G\prod_i g_i\mid A\right]\ge\Pr(G\mid A)\prod_i\bar g_i(A).
```

The individual rank comparison here uses two tests only. No assumption of pairwise positive correlation under conditioning on several successes is needed.

### Compare on the common part

Given $A$, the probability of $G$ is zero for a noninjective $A$ and a constant for all injective $A$, by uniform completion. Each $\bar g_i(A)$ is nondecreasing under inclusion of $A(U)$ in $W$. Indeed holding $B_i$ fixed, enlarging that subspace can only enlarge its sum with $B_i(E_i)$ and hence its projected image. Couple the image of uniform $A$ with that of uniform injective $A$ by taking a random ordered basis of $W$ and the spans of its first $r$ and first $\dim U$ vectors, respectively, with $r$ independently sampled from the actual rank law. The marginals are correct by invariance. Thus

```math
\mathbb E\left[\Pr(G\mid A)\prod_i\bar g_i(A)\right]\ge\Pr(G)\,\mathbb E\prod_i\bar g_i(A)=\Pr(G)\,\mathbb E\prod_i g_i .
```

The last equality uses independent blocks conditional on $A$. This factors off the pivot's marginal probability. It is independent of the fixed outside rows. Average those rows and delete the pivot. What remains has exactly the original marginal sharing among the remaining receivers after any private splits.

## Induction and sharpness

Repeat after deleting the pivot, splitting rows with two recipients at each stage and never reserving additional common rows. For $L\le5$ any row still shared after splitting reaches at least three and therefore misses at most two. The same upper bound on omissions persists on deletion in the more general sufficient condition. The induction ends with the product of individual probabilities. Averaging the initially reserved values proves the redraw inequality.

When $K=1$, share the noncommon rows one by one. Any receiver still in need of the current row requires it to be nonzero. One shared nonzero value satisfies all such requests and the comparison follows immediately. When $N\le K+1$, either a receiver has fewer than $K$ positions or each receiver misses at most one position. The [nested outside sets induction](flags.md) then applies, since after each deletion and split the pivot misses at most one **shared** position.

Finally take $K\ge2$, $N\ge K+2$ and $L\ge6$. Use $K-2$ all-receiver rows followed by four rows requested in the [six distinct pairs](../sb-volume/decoder.md#the-fixed-pattern-product-inequality-fails). Extra receivers repeat a pair and extra rows have no recipients. If the common rows are dependent nobody can span. If independent, the quotient is a binary plane. All six pairs spanning would require four different nonzero vectors there, an impossibility. The redraw succeeds with conditional probability $(3/8)^L$. The full-rank common event has positive probability. This proves sharpness over the binary field for all three parameters.

## Checks and a consequence for the averaged problem

[five.py](five.py) tests every pair of positive rank thresholds for row spaces in dimension three on blocks of dimension three and in dimension four on blocks of dimension two, 7203 pairs altogether. It checks all 462 and 4368 families of five distinct feasible masks in $(N,K)=(4,2)$ and $(5,3)$, respectively. In the second space twelve of these were outside the earlier greedy nesting check. The six-receiver obstruction is checked in both spaces. The two-projection covariance, the conditional block argument and the induction are hand proofs.

Receivers with deterministic full masks may be dropped if any others remain. The actual probability stays the same and the redraw can only increase, since their omission preserves the common set. Thus even in a larger system the bound holds when at most five receivers can miss. This observation applies to deterministic counts conditional on the counts being known as well.
