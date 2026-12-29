# Why the lifted negatives cannot just be made independent

A tempting replacement for the [full-rank source](rank.md) is to use the *original* lifted lower bound, with a linear-size switch construction that makes the negative masks independent. The following obstruction concerns the representation itself, even if the eventual monotone comparison has arbitrary sharing. There is a linear nullity loss for wire substitutions. It persists for many nonlinear positive substitutions, and the [density version](density.md) covers rare choices of negatives.

This is a separate test of the [three-premise lower route](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at `c060812c806717c8acbca153a2de1d39121b3dfc`. No hardness assumption is used in the obstruction. The [Bolzano v2 separation, Section 4.1](https://arxiv.org/pdf/2610.09769v2#page=4) and [Lift2's direct-sum argument](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-rank-source/sources.md#cost-of-converting-one-target-to-full-rank) at `ef5068b3f9efa78a410043d3f4b77a20debd8f39` are relevant prior comparisons. The extension here allows nonzero dimension on each negative, uses defects on coherent address rows, and gives quantitative exceptions for arbitrary support menus. A [further test](adaptive.md) allows zero certificates varying with the negative and the positive witnesses to be chosen arbitrarily once.

## The rank test

Fix a binary projection on $N$ switches, a closed baseline and affine target. Write this as $`Ax=b`$ with support restricted to the open set. Entries may be repeated, constants or outputs of arbitrary computations. A map from another promise assigns an open mask $`S(X)`$ to each input $X$. Require positive images feasible and tested negative images infeasible. Everything is in one fixed affine system. Negative masks need not be independent. Their nullity is

```math
 \nu(Y)=\dim\{x:Ax=0,\ \mathrm{supp}(x)\subseteq S(Y)\}.
```

For each positive $X$ choose **one** feasible vector and write $`v_X=(x,1)`$ in dimension $`N+1`$. Consider a binary tree separating these positives. At each internal node choose a tested negative $Y$ of nullity at most $d$ and partition the remaining positives into two nonempty children. Require the unions of $`S(X)\setminus S(Y)`$ over the two children to be disjoint. It suffices that the same condition hold on supports of the chosen witnesses. The split and the negative may depend on the previous outcomes. A leaf may retain more than one positive.

**Claim.** With root witness rank $r$, the tree has at most
```math
 2^d\max(1,r-d)\le 2^d(N+1)
```
leaves. At a full $k$-bit split with $`k\gt d`$ one must have $`N+1\ge d+2^{k-d}`$. In particular one cannot force even $`d+\log_2(N+1)+1`$ full binary levels.

For proof, each witness has a nonzero coordinate outside $S(Y)$, or $Y$ would be feasible. Both child spans therefore have strictly smaller dimension than their sum. Their intersection vanishes on all disabled coordinates. Its last coordinate must also vanish. Every vector $`(x,c)`$ in the parent span satisfies $`Ax=cb`$, and last coordinate one would make the negative feasible. Thus the intersection has dimension at most $d$. At node rank $r$ the child ranks $`r_0,r_1`$ satisfy
```math
 r_i\lt r,\qquad r_0+r_1\le r+d .
```
If $`r\le d+1`$ there are at most $`2^{r-1}`$ distinct witnesses since the last coordinate is one. Witnesses in different leaves are distinct at their first split. This starts the induction. For $`r\ge d+2`$, if both child ranks exceed $d$, add the inductive bounds using the displayed sum. If one rank is at most $d$, its contribution is at most $`2^d`$ and the other is at most $`2^d(r-d-1)`$. This proves the bound. The first inequality in the claim also works for a family with only a fraction of the bit patterns present, by suppressing unary nodes.

### Why this exact resource matters

At a fixed negative reference for the [monotone comparator](lower.md#a-coordinate-that-charges-a-change), later switch openings on a negative image are intended to stay independent. Every previous support lies in the next. A nullity loss cannot be repaired by further openings. Even a proof tolerating a small number of independent directions of ambiguity in the **final** support is subject to the rank test. On a cube in the disagreement it applies equally when only residual correctness is needed. The test places no restriction on the NOT gates or on any downstream decoder. Its hypothesis is on the **one common map** taking a hard source into that cube.

## One bit of a row per edge

Let $G$ be connected, loopless with $n$ vertices and $M$ edges. Use one ordered address on each edge in a coherent row. A negative is given by edge tables, with local tuples allowed if the selected entries sum to the prescribed vertex charge. Its total charge is odd. Use either the two-address comparison itself or the fixed-alphabet Index relation before the physical tuple construction. All choices below are exact legal positives and negatives. The labels of a discrepancy are the offending vertices.

On each edge choose two distinct addresses, to be the bit of a row in a family of size $`2^M`$. For each tested edge $e=vw$ fix one negative as follows. On edges other than $e$, give both addresses the same value. Choose these constants so that at bit zero on $e$ the only violated vertex is $v$. At bit one on $e$ the only violation is then $w$. One may use any initial constant edge vector whose vertex sums are the charge plus the unit at $v$, then complement its value at the second address of $e$. Such a vector exists by eliminating the even right side toward a root on a spanning tree. If the alphabet is even and at least four the other entries can make every table balanced.

For a wire substitution assigning each open permission one raw port or a constant, a disabled coordinate that can be used by a positive comes from the unique violated vertex of that row. Thus the two answers to the tested edge have disjoint possible disabled coordinates. The same holds if each permission is an arbitrary conjunction of positive ports, by fixing any one failed conjunct on the negative. Even a different single vertex per coordinate **depending on this negative** suffices if every positive that can use the disabled coordinate violates there. Compositions of the source embedding and the proposed installation must satisfy the condition on the source rows. It is not automatic under an arbitrary circuit.

The tests can be chosen independently for every edge. Hence at most $`d+\log_2(N+1)`$ edges can even **admit** a test of this form of nullity at most $d$ on this row family. Otherwise split on all those bits. In particular some negative incurs at least $`M-\log_2(N+1)`$ dimensions of nullity. For an alternate binary test requiring connected slope support, fix one spanning tree, fix its row addresses to zero and use only the $`M-n+1`$ other bits. In the negative for one of them put slope one on every tree edge and on the tested edge, zero elsewhere. Adjust offsets as before. Tree edges contribute fixed values on all the chosen rows. This gives the same conclusion with $`M-n+1`$ in place of $M$. On the prescribed four-regular host that is $`v+1`$. Neither version modifies the singleton charge.

At the literal cap a hard copy whose address-bit count exceeds the logarithm of the available switches cannot be installed with independent images of all these negatives by this method. On a source of order proportional to $`\ell`$ take the proportionality constant sufficiently large and $`N\le P`$. A loss linear in that order is then forced, **within one copy**. On larger sources the same inequality grows with their edge count. To use the old lower premises one would have to prove hardness on the selected smaller set of negatives, use a map evading the simultaneous splits, or deal with nonindependent paths. Restricting to a rare path does not by itself give the first implication.
