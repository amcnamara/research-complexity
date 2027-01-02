# Reversing pure heights in the original direct table

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · author deduction. The [linear-size interpolation of pure heights on triples](heights.md#programming-the-pure-heights) uses the fact that one label leaves two others. Here is the more expensive comparison for the **entire** [direct table](../../../../../objective-mixtures/MODEL.md#a-direct-realization-on-the-original-bits). There is no assumption on the incoming mixed-cell vertices or row factors.

Let $`r=\lfloor n/12\rfloor\ge2`$, $`k=3r`$, $`d=\binom k2`$. Start with any serving body $R$ of lift size $a$ and joint width $b$. We use its image in pair coordinates, of lift size at most $a$. The mask prices are $`y_A=(1_{i,j\in A})_{i\lt j}`$ and $W$ is a nonnegative mixture. Its mass $M$ is the pair sum divided by $`\binom r2`$. Each singleton $`p_i`$ is the incident sum divided by $`r-1`$. This reading change loses no vertex deficits. For each vertex of the image choose a preimage vertex by exposure. Conversely any coefficient vector in pair space is realized by negating the label-pair slots in the ambient body. Write $h$ for the support in these pair readings.

## The comparison

There is a refit with every pure height zero and with both costs increased by at most
```math
                            s=a+4d+4k+2.
```
On this body the relative estimate [heights (3)](heights.md#programming-the-pure-heights) holds with $`d(W)=\sum_i\min(p_i,M-p_i)`$, at all scales. With $`2k^2+1`$ further products the pure coefficients can average linearly in $W$.

There is also a refit with the [exact entrywise decrease](drop.md#statement) throughout, with all coefficients continuous piecewise linear on the genuine cone. Its two costs are bounded by
```math
                 a+s+2k,\qquad
                 2k^2+1+2k(2(b+s)+1).                                \qquad (1)
```
The larger multiplication of the width here matters. For the requested cubic test up to logarithms we use [the logarithmic triple bound](drop.md) directly. Formula (1) does not transfer such a rate from a different price.

## How to cancel the height at each mask

Let $`C=\max_{q\in R}\|q\|_\infty`$ and take $`H\gt(k-1)C`$. Use a body of added scores given by the affine image of
```math
 \begin{aligned}
  &0\le z_i\le1,\qquad \sum_i z_i=r,\\[0pt]
  &v_{ij}\ge0,\qquad v_{ij}\ge z_i+z_j-1,\qquad
                   v_{ij}\le z_i,\quad v_{ij}\le z_j,\\[0pt]
  &h(v)\le t\le dC.
 \end{aligned}
```
Specifically the score at $W$ is
```math
                 -Mt-H\sum_i(p_i+Mz_i-2p_i z_i).
```
These variables describe a bounded polytope. The support epigraph takes at most $`a+1`$ inequalities. Indeed write the lift as $`Ax\le b_*,Ex=f`$ with image $`Px+q_*`$ and use the equations and inequalities
```math
    A^\top u+E^\top w=P^\top v,\qquad u\ge0,\qquad
    b_*^\top u+f^\top w+q_*\cdot v\le t .
```
This follows by linear duality since every support is finite and attained. The lift need not be bounded. Counting also the upper bound on $t$, the new body costs at most $`a+4d+2k+2`$.

At any pure mask let $`x_i=1_{i\in A}`$. The [four product inequalities, equation (2)](https://arxiv.org/pdf/1702.04813v3#page=2) imply
```math
           |v_{ij}-x_ix_j|\le |z_i-x_i|+|z_j-x_j|.
```
When both bits are one use the lower bound $`z_i+z_j-1`$, and otherwise use an upper bound at a zero bit. The total error is at most $`(k-1)\|z-x\|_1`$. The last sum in the score equals $`\|z-x\|_1`$ at this mask. By the definition of $C$ the score is therefore at most
```math
                 -h(y_A)-(H-(k-1)C)\|z-x\|_1 .
```
Choosing $`z=x`$, $`v=y_A`$ and $`t=h(y_A)`$ gives equality at the desired height. This also handles fractional columns with no rounding in the lift. The sum with $R$ has zero pure heights. Add the independent mismatch box of [heights](heights.md), costing another $`2k`$ inequalities. All added support deficits use at most the same count of products for the entire set of words and vertices. The relative estimate there works with the constant six in the pair distance bound replaced by $`2d`$.

For a fixed direct word let $j$ count hits on a pure mask and let $`\alpha,\beta`$ denote the two mode bits. Its pure loss is
```math
          \beta(1-\alpha)+(\alpha-\beta)j+\binom j2
                        =g(\alpha+1-\beta+j).
```
This is a multilinear quadratic on mask bits, using $`x_i^2=x_i`$. The other part of each pure entry before the mismatch box is also quadratic. At every box corner of weight $r$ the base value is nonnegative by zero pure heights. At every other corner add a multiple of $`\sum_i x_i-r`$ chosen for that column. Now the [literal telescoping proof](heights.md#linear-factors-on-all-pure-rows) applies verbatim with $k$ bits. The box scale can be enlarged once to cover all columns. Every pure factor is a constant, a literal or a pair of literals with linear average in the observed readings.

Finally use each singleton as a binary count. The forms $`C_{i0}=p_i`$ and $`C_{i1}=M-p_i`$ are squared count differences at levels zero and one. They separate all distinct masks. Apply the [paired entry construction](drop.md#the-list-and-the-pure-coefficients) with these $`2k`$ classes and choose the scale at the nonpure cell vertices as there. This proves (1) with the zero word, every mode, all ties and strict deficits. The [numerical concentration](drop.md#numerical-concentration-and-its-limit) follows with the factor four replaced by two.

[proxy.py](proxy.py) checks the height inequality on 1,395 integral and fractional proxy comparisons at $`r=2`$ and 42,588 at $`r=3`$ using a finite test body. It also checks 3,840 and 172,032 direct mode and word evaluations respectively. These are finite controls. The construction by duality and the bounds are hand proofs. As in the triple test, every scale may depend on the supplied real witness. We give no uniform bit size or generation claim.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-defect
python3 -B "$d/proxy.py"
```
