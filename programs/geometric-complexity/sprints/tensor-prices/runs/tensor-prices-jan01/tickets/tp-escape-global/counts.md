# Transferring exact counts and reducing the label set

ESCAPE · [slack](../../../../../../OBLIGATIONS.md). Work in the same collective model as [the profile calculation](profile.md) at `4b001fdc192f4778330044949c4d909d74aa5783`. This handles some very small marginal probabilities, including disjoint active blocks with arbitrarily unequal weights. It also locates a remaining regime with many distinct rare labels.

## An identity on every column

Normalize positive mass to one in the following calculations. For an arbitrary nonnegative array write $u$ for its normalized singleton vector and $Y$ for its normalized symmetric pair matrix **with diagonal filled by** $u$. Thus $`Y\mathbf1=r u`$ and $`\mathbf1^\top u=r`$. The tests themselves use the original scaled grid, so all the small moment bounds of the profile proof hold. Include the full interval with cap $k$ and degree-two square bases to cover all words and enforce (3) of that proof. For every label $i$ also use the interval with $`U=\{i\}`$, empty optional set and cap one. This checks $`u_i\le1`$.

Suppose on the intended required law a fixed subset $A$ always has exactly $m$ labels in the mask, $`1\le m\lt r`$. Impose the two scalar tests of (2) in [the profile proof](profile.md#what-one-additional-scalar-test-can-impose) on $A$ and its complement with caps $m$ and $`r-m`$. At an admitted array $`u(A)=m`$ follows. For each label $i$ also take the two tests

```math
      U=\{i\},\qquad D=A\setminus\{i\}
       \quad\text{or}\quad D=A^c\setminus\{i\},
       \qquad s=m\quad\text{or}\quad s=r-m
```

respectively, with just the constant square base. At the required input take the moments of mask traces on $D$ from masks missing $i$. Their total is the mass times $`1-u_i`$, and every trace has size the specified cap. Thus all these systems admit the input at zero allowance, even if a whole group of masks has tiny positive weight.

At a simultaneously feasible input let $`d_j=u_j-Y_{ij}`$, including $`d_i=0`$. Summing demands over each side gives

```math
 \sum_{j\in A}d_j\le m(1-u_i),\qquad
 \sum_{j\notin A}d_j\le(r-m)(1-u_i),\qquad
 \sum_j d_j=r(1-u_i).
```

Both inequalities must be equalities. In fact each $`d_j\ge0`$ since nonnegative singleton moments dominate the demands and any strict improvement is impossible. Therefore

```math
                   u(A)=m,\qquad Y\mathbf1_A=m u .                 \qquad (1)
```

This works also at $`u_i=1`$. The zero-mass array is safe by nonnegativity. At most $k$ linearly independent subset indicators need be used to preserve (1) for their entire span. The right-hand constants extend linearly because they are the true normalized singleton sums on the chosen sets. The all-ones indicator with count $r$ is free.

Call labels equivalent if the difference of their unit vectors is a linear combination of these indicators with resulting count zero. Then $`u_i=u_j`$ and the two **filled columns** of $Y$ agree. This conclusion needs exact subset identities or some other proof of transfer. Mere equality of two readings at the required input does not establish it.

If a word includes two equivalent labels $i,j$, removing one cannot increase its loss in mode $`(0,1)`$. Indeed the change on adding back $i$ is at least $`-u_i+Y_{ij}=0`$. A single selected label from a class can be replaced by any representative without changing the loss. Consequently it suffices to test words on an arbitrary fixed representative set $R$. The other three modes follow directly. This does not charge an optimizer-dependent choice of representatives inside any single cover.

## A polynomial cover for disjoint blocks with a common core

Fix a common core of size $`r-l`$ and pairwise disjoint blocks of size $`l\ge1`$, $`r\ge3`$. Use any law selecting the core and exactly one block. Unused labels are allowed. One cover using $`O(k^2)`$ intervals and at most quadratic monomial lists works on the entire family at once.

Take a transversal containing one representative per block. Use (1) with count one for this set, for each single change of representative and for adjoining any one unused label. All labels of each block become equivalent and all unused labels have zero columns. Use (1) for the singleton of every core label too. On the representative set the first transversal gives total one and forces every cross-block entry zero. Indeed on a representative row its own diagonal already pays the whole right-hand side of (1). Every core column is $u$, and a core label has singleton one. Therefore the normalized pair readings are exactly those of the core and one block chosen with the new representative masses. They are genuine. This proves collective soundness even without applying the short-word reasoning. There are only linearly many chosen subsets, needing two scalar tests and two more per label each. No lower bound on the block probabilities is required.

This also gives an adverse test for attempting to use a new nonzero hidden pool of labels on the same support. The unused-label equations would force the whole pool to vanish. If the core and the blocks are part of a varying input, listing all choices can cost $`\exp(O(k\log k))`$ covers by direct assignment of class indices to labels. The count above is for one prescribed structure.

## Combining transferred identities with marginal groups

For an arbitrary required input, fix a collection of identities as above, a representative set $R$, and a threshold $`0\lt\rho\le 1`$. Group the required singleton values of representatives at least $`\rho`$ into dyadic classes starting at $`\rho`$. The classes of size at least $`128/\theta^2`$ at their own lower endpoints $`\theta`$ form $H$. Apply [the window tests](profile.md#a-bound-on-how-many-labels-from-one-group-can-occur) to them. Put $`L=R\setminus H`$, $`h=\lceil80/\rho\rceil`$. Every potentially negative word can then be replaced by one on $R$ containing at most $h$ members of $H$.

There is one collectively sound cover accepting this required input at zero allowance with per-cover cost at most

```math
 \mathrm{poly}(k)\, \min\left\{ k^{O(\sqrt{|L|+h})},\ \min_{2\le b\le k} b^{O(h)} k^{O((|L|+\lceil |H|/b\rceil+h)^{1/3})} \right\}.                                                        \qquad (2)
```

Take the first option directly from the full-interval short-word test. For the second use integer $b$ and subsets of $H$ covering all its subsets of size at most $h$. When $`|H|\le2bh`$ one may keep all of $H$ if $`|H|\le h`$, or list the $h$-sets at cost at most $`(2eb)^h`$ by the binomial estimate. In this case each chosen set has size at most $h$. Otherwise sample sets of size $`m=\lceil |H|/b\rceil`$. Each $h$-set is contained with probability at least $`(1/(2b))^h`$ by sampling without replacement. A union bound over at most $`2^k`$ subsets gives a fixed list of at most $`(k+1)(2b)^h`$ sets. Add $L$ to each chosen set. Their sizes are at most $`|L|+\lceil|H|/b\rceil+h`$.

On each resulting set $S$, use [the checked deletion rule](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-depth/review.md) and [the capped moment leaf](../tp-escape-plane/plane.md#covering-all-label-sets) on just these $`m'=|S|`$ labels. This use is combinatorial. The trace of a mask on $S$ has variable size, but all selected hit counts and optional traces used by the proof are unchanged. In the rejection argument there are at most $`m'`$ active labels, the lower bound on the selected incidence is $`T/m'`$, the deletion shortfall is bounded by $`2(m'-|D|)`$ and the terminal score inequality becomes $`sV\lt7m'`$. Thus cap $`s=\lceil (m')^{2/3}\rceil`$ and depth $`\lceil 7m'/s\rceil`$ suffice for large $`m'`$. For bounded sizes one may include each word directly with empty optional set.

For this **fixed** required input run the argument with the ordinary leaf accepting true feasible short-trace masses. Keep the final accepting leaf and the accepting subtree for every removed label at its removal round, recursively. There are at most $`k^{O((m')^{1/3})}`$ retained intervals, each admitting actual moments at zero allowance. On any grid array feasible for the associated capped square systems every retained interval has nonnegative word losses by the hit identity. The intervals cover all subwords of $S$ by the first-removal argument. Each list costs at most $`k^{O((m')^{1/3})}`$. No fresh choices depending on the admitted array are used. The full interval at degree two ensures literal coverage even of the discarded selections.

For example take $`\rho=r^{-1/3}`$ and $`b=\lceil\log r\rceil`$. If there are only $`O(k/\log r)`$ representatives below this threshold, then $`|L|=O(k/\log r)`$ including all the smaller dyadic classes. Formula (2) gives

```math
           \exp\big(O(r^{1/3}(\log r)^{2/3})\big)
```

on each such required input, with no restriction on the number of the larger readings. This beats the local exponent on that regime. The example includes laws with arbitrary correlations on these representatives.

There may be $`\Theta(k)`$ distinct representatives far below the threshold. A bound on the sum of their marginal probabilities alone does not bound the longest trace left by an event of very small positive mass. Formula (2) leaves the general worst per-cover question open. Also the choices of identities, windows and accepted subtrees depend on the required input. If used literally on the binary grid, at most $`2^N`$ covers arise by taking one per required string, where $N$ here denotes the grid bit length. Even with a charged implementation for each individual test, selecting by enumerating this list gives no improved upper bound for $B$.
