# A strict comparison must change support

Use the [apex wall hypothesis](../po-sum-centers/sections.md#quantitative-statement) and [nonnegative identities](../po-sum-centers/moves.md#exact-load-accounting) at `3383abdb236b32a7d2bcea2534994f72bce66141`. Take the common normal fan of **all** maximum wires in a binary addition and maximum DAG with raw prices and zero. Count each physical gate once, allow repeated inputs and unrestricted sharing. No output or slack constraint is used. Write

```math
 w=(\alpha,(y_i),(y_{ij})),\qquad H_xw=\alpha-\sum_{i\in x} y_i-\sum_{\{i,j\}\subseteq x} y_{ij},\qquad X=\{w:\forall x,\ H_xw\ge0\}.
```

A high chamber $T$ is a closed full cone whose interior meets $`\mathrm{int}\,X`$. For the absolute input gaps $`r_i`$ of the physical maxima, take simultaneous choices

```math
 H_xw=\sum_i\lambda_{Tix}r_i(w)\quad(w\in T),\qquad \lambda_{Tix}\ge0,\qquad S_{Ti}=\{x:\lambda_{Tix}\gt0\}.                     \qquad (1)
```

Omit identically zero gaps. Stability requires equality of $`S_{Ti}`$ on adjacent high chambers whenever $`r_i`$ is positive on the relative interior of their shared facet. This allows coefficient magnitudes to change.

## Four chambers

Already for $`k=2`$ the following supplied graph satisfies every required wall and **no choice** in (1) is stable. Denote the prices by $`(\alpha,y,u,v)`$ and the four required linear forms by

```math
 A=\alpha,\qquad B=\alpha-y,\qquad C=\alpha-u,\qquad L=\alpha-y-u-v.
```

Use a maximum $`D=\max(0,y)`$ with gap $`d=2D-y=|y|`$. Include the comparisons of $`\alpha`$ with zero, with $u$ and with $`y+u+v`$, and of $v$ with zero. Compare $`\alpha+D`$ with $`2y`$, with signed difference $`F=\alpha+D-2y`$. Optionally add any finite list of comparisons

```math
 m(\alpha+D)+2cD\quad\text{against}\quad(2m+c)y,\qquad m,c\in\mathbb Z,\quad m\ge1,\quad c\ge0.
```

These reuse $D$ through reconverging sums and have signed differences $`mF+cd`$. All multiples stand for repeated additions. There are no other maxima. On $X$ all these signed differences are nonnegative, since $`F=B`$ for $`y\ge0`$ and $`F=A+2d`$ for $`y\le0`$. The comparisons for $`A,C,L`$ cover their walls directly. At a simple contact $`B=0`$ in $X$ we have $`y=\alpha\gt0`$, so the comparison for $F$ exposes exactly the required difference there. This verifies full coverage even beyond the generic simple prices.

Inside $`\mathrm{int}\,X`$ only the signs of $y$ and $v$ divide chambers. Both are measured and all other comparisons are strict. Conversely the indicated winning inequalities imply membership in $X$ since $`B=F`$ on one side and $`B=A+d`$ on the other. Thus there are exactly four high chambers. Around $`(5,0,-3,0)`$ they form a cycle in the sign order $`(+,+),(-,+),(-,-),(+,-)`$. The comparison for $A$ stays strict.

## The two feasible supports disagree

For the word of $B$, comparison of the coefficient of $u$ forces both $C$ and $L$ off, since both have coefficient $`-1`$ and all remaining rows have zero. This in turn forces $`|v|`$ off. Write $a$ for the weight on $A$ and aggregate the remaining terms as $`fF+zd`$, where $`a,f,z\ge0`$. This includes all redundant rows, even arbitrarily many copies of $F$.

* For $`y\gt0`$ compare coefficients in $`(B,d)`$. Now $`A=B+d`$, $`F=B`$, so $`a+f=1`$ and $`a+z=0`$. In particular $`a=0`$.
* For $`y\lt0`$ compare in $`(A,d)`$. Now $`B=A+d`$, $`F=A+2d`$, so $`a+f=1`$ and $`2f+z=1`$. Hence $`a\ge1/2`$.

Both sides are feasible by using $`B=F`$ and $`B=(A+F)/2`$ respectively. On the common facet both equalities reduce to $`B=A=F`$. The transverse coefficient of the identity forces a support change at the same strict physical gate on each of the two links crossing $`y=0`$. A choice of a different basis cannot avoid it. Adding the comparison of $`\alpha`$ with $y$ repairs the example by providing $`|B|`$ directly. This failure concerns the supplied graph.

## Controls and verification

The [sprint controls](../../../../SPRINT.md) preclude inferring support from output parity or fixing a single linear form at each label. In $`\sum_i\max(0,w_i,2w_i)`$ all residues occur and all box vertices are even. Doubling the sum of all maximum wires of the example makes its measured contribution even with identical gaps. In $`\max(w_1,\sum_{j\gt1}\max(0,w_j))`$ all subsets of later coordinates give different local rows at one label. Here $F$ uses this change of row with just one earlier comparison. With perfect matching, the positive odd-cut entries have a polynomial cover by two disjoint crossing edges present in the matching, since the crossing count is odd. See [Rothvoß, p. 6](https://arxiv.org/pdf/1311.2369#page=6). This obstruction to link stability uses no exponential rectangle bound.

[Lean](Switch.lean) proves elimination, aggregation, the forced support conflict and feasibility on the negative side from the scalar equations. [Exact replay](switch.py) checks the rows, separating functionals, four links, wall samples and controls with four redundant comparisons. The fan and whole-wall arguments are written proofs. The local counterexample is an author candidate. Independent review and priority are open.
