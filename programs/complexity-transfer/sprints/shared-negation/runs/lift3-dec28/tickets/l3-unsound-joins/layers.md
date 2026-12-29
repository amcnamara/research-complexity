# One residual parity against products of changing cuts

**PRIOR · compare · candidate.** Here is a single distribution against products of rectangles that need not use the same partition. It lives entirely at a prescribed interior weight of the [fixed short-path experiment](failures.md). No projection or choice of a witness is charged. The number of layers is allowed to grow with $P$.

Take a positive integer $b$ and $`D=72b`$, with $`D=O(\ell)`$. Use $D$ layers of $`n=\lfloor cP/(D\ell^2)\rfloor`$ sites each for sufficiently small fixed $`c\gt0`$. The symbol $D$ here counts layers only. Between each pair of successive layers put a fixed simple bipartite graph with degrees at most an absolute constant $q_0$ such that **any two sets of at least $`n/100`$ on their respective sides have an edge between them**. For existence, take the union of $`q_0=30000`$ independent random perfect matchings, deleting repeated edges. A fixed pair of such sets is missed with probability at most $`\exp(-q_0 n/10000)`$. There are at most $`4^n`$ pairs. The same graph can be reused. This choice and the entire layout precede the checks.

## Test masks

Each site $i$ has four designated raw permissions, one for each binary pair $`(a_i,c_i)`$, and two more permissions for an auxiliary bit $`\lambda_i`$. Independently at each site enable one uniformly chosen pair and one uniformly chosen auxiliary value. The local multiplier is

```math
 z_i=a_i+\lambda_i c_i\quad\text{over }\mathbb F_2.
```

At the first layer each site receives one. At every subsequent layer it receives the sum of the outputs of its immediate predecessors. It multiplies that input by $`z_i`$. The sum of the last outputs is the bit

```math
 F=\sum_{\text{paths }p}\prod_{i\in p} z_i ,
```

where paths go through one site in each layer. Let $`\chi=(-1)^F`$. One may add $`O(\ell)`$ independent auxiliary pairs, each with one uniformly chosen raw permission enabled, as specified below. They do not affect $F$. Denote this one product distribution on masks by $`\nu`$.

### Exact placement

Make a binary wire system with a common pin $`t=1`$. Use $t$ as the first-layer input and require the output sum to equal $t$. The following lists implement the arithmetic on a fixed layout, including the case $`t=0`$ for repair.

* At each site allow $000$ and give the other four tuples $`(1,a_i,c_i)`$ their distinct permission bits. The first coordinate is the incoming bit. The outgoing pair is its product with the selected pair. Use the sign flip on the first coordinate, so no encoded triple is $111$.
* Apply a two-incidence list to the outgoing second digit. Always allow $00$ and control the tuples $`(1,\lambda_i)`$ by the two auxiliary permissions. Add the resulting digit to the outgoing first digit.
* Make all copies by binary branching equality trees and sums by ternary parity trees. Handle degree one by transmission. For each optional auxiliary pair of independent extra ports introduce two binary variables allowed zero and enabled at one by their respective ports. Require the two variables equal and add their common bit into the final sum. At exactly one enabled port they contribute zero. At both enabled ports they can contribute either bit.

Use [the signed routing](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#encoding-the-left-side-of-1) with at least three inserted sites per wire and more than $`H\ell`$ internal sites on the common wire before branching. The guest size including the wires is $`O(q_0 Dn+\ell)`$, within the elementary bound after choosing $c$. The number of used sockets is $`o(P)`$. Every designated and auxiliary permission occurs on its own physical port. There are no input complements or repeated input values used to balance a cut. All sampled inputs have the same weight. Choose common additional permissions on unused sockets as in [the first placement](failures.md#physical-placement-and-additions).

On the sampled masks all lists are affine. Decoded values are forced at the actual pin, including at the optional pairs. Thus $`F=0`$ gives an actual negative by matching label-one marginals of any odd solution. When $`F=1`$ a coherent binary solution exists, with each one-run of length at most two by the wire signs. Its every extension into the band is a required positive. Each mask belongs to $Z$ since setting $t$ to zero on the system side gives the all-zero decoded solution and a missed site on the common wire accommodates the pin. Hence $`\chi=1`$ labels failures and $`\chi=-1`$ labels required positives, with no errors and no unclassified part of the support.

## The correlation bound

Call a partition of **all raw ports** balanced when each side gets at least one third of the $`4Dn`$ designated ports. Split any group internally as desired. A rectangle is an arbitrary Boolean product of a function on each side. For any product $W$ of up to $`2b`$ such rectangles, each on its own partition, and also for the empty product, there is an absolute $`\kappa\gt0`$ such that

```math
 \left|\mathbb E_\nu[\chi W]\right|\le
 \delta,\qquad \delta=\exp(-\kappa n/16^D).                 \qquad (1)
```

This is a number-on-forehead calculation for the chosen product. The distribution is the same for all products.

### Find private pairs

View $W$ as at most $`4b`$ side functions. Each misses at least $`4Dn/3`$ designated ports. It therefore misses at least two alternatives at each of at least $`Dn/9`$ sites, since otherwise even counting four per such site and one per other site is insufficient. At least $`D/17`$ layers contain at least $`n/18`$ such sites. Indeed if the number is $g$, the count is at most $`gn+(D-g)n/18`$. As $`D/17\gt4b`$, assign each function a distinct such layer.

On each assigned layer keep a set of at least $`n/18`$ suitable sites. At each kept site choose two alternatives unseen by its assigned function. On unassigned layers keep all sites and choose any two alternatives per site.

There exist $`p\ge c_1 n`$ vertex-disjoint full paths in the kept sets with **no edge between successive layers of different chosen paths**, for an absolute $`c_1\gt0`$. While all layers retain at least $`n/25`$ available sites, a forward reachability search finds a path. At least $`n/100`$ vertices are reachable in the first layer. In the next layer fewer than $`n/100`$ available vertices can have no neighbor among the reachable ones. This maintains the bound inductively. Remove every site of the chosen path and its neighbors. At most $`1+2q_0`$ sites are removed in any layer at a step. This proves the claim uniformly in $D$.

### Keep the highest-degree terms

At each of the selected sites first expose whether the sampled alternative belongs to its chosen pair, and expose its auxiliary bit. Conditional on belonging, the two alternatives are equally likely. Distinct pairs of digits give different multipliers for at least one choice of auxiliary bit, so the probability of belonging and having distinct multipliers is at least $`1/4`$. Keep a path only when this happens at every one of its sites. The keep events are independent across paths with probabilities at least $`4^{-D}`$. Reveal all data except the choices within the pairs along kept paths.

Given this exposure, write $u$ for the number kept. Their remaining multipliers are independent uniform bits, named $`X_{i,j}`$ by layer $i$ and path $j$. Each assigned side function misses the entire row of these bits at its assigned layer. Indeed only its two unseen raw ports can change at each of the corresponding sites. Extra auxiliary permissions were exposed. Any monomial using a still unknown bit in every layer must follow **one** kept path by separation. Consequently the conditional polynomial is

```math
 F=\sum_{j=1}^{u}\prod_{i=1}^D X_{i,j}
       +\sum_{i=1}^D Q_i(X_{\ne i}) ,
```

where each lower term is allocated to a layer it misses. Put its sign in the factor missing that row, using a constant-one factor for any unassigned row. Thus only the first sum remains in the phase against a product of bounded functions each missing one row.

### Repeated squaring

For completeness, let $G$ be the sign of the first sum. Square the absolute expectation, applying Cauchy–Schwarz over the rows other than row one to discard the factor missing row one. Expand the inner square with two independent copies of row one. The factors missing row two still miss that row even after taking both copies. Apply the same inequality over everything except row two, and continue. After $D$ steps the $`2^D`$ power is bounded by

```math
 \mathbb E\prod_{\epsilon\in\{0,1\}^D}
 G(X_1^{\epsilon_1},\ldots,X_D^{\epsilon_D})
 =\left(1-2^{1-D}\right)^u .
```

Indeed for each column the exponent modulo two in the product is $`\prod_i(X_{i,j}^0+X_{i,j}^1)`$, which is one with probability $`2^{-D}`$, independently between columns. With $`\theta=(1-2^{1-D})^{1/2^D}`$ the resulting bound is $`\theta^u`$. Average over the exposure. By concavity $`1-\theta\ge 2^{1-2D}`$, so

```math
 \mathbb E[\theta^u]\le (1-4^{-D}(1-\theta))^p
 \le \exp(-2p/16^D).
```

This proves (1). In particular each class has mass between $`(1-\delta)/2`$ and $`(1+\delta)/2`$. Choosing the private pairs and paths after the side functions are given is only a way of conditioning the original distribution.
