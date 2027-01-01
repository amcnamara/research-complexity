# Which lost directions must be shared by many different pairings?

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use the [direct prices and one-way transfer](contacts.md), the [prime cyclic shifts and cost notation](overlap.md), and the [whole winning faces](incidence.md). The [pairwise charge of SWITCH](../om-switch/intersections.md#3-intersecting-the-actual-row-sets) and its [triple adaptation by DENSE](../om-dense-triples/spaces.md#a-consequence-after-projection) already concern ranks of shared coordinates, including dependencies from other choices of winner. Here we count the **same original inequalities** across a growing number of choices simultaneously. See the [source comparison](overlap.md#local-precedents) for the scope of the two factor sides.

## Conclusions

Suppose $`a,H(R)=O(N^2\log N)`$. Use a fixed lift with $a$ inequalities in its affine hull modulo lineality, writing $K$ for the kernel of its projection on directions. For each of the $s$ prime shifts choose **any** generic positive tight law on the specified triples. Write $`G_c`$ for the whole winning preimage at shift $c$, and $`K_c=K\cap\mathop{\rm dir}(G_c)`$. These are subspaces of the same $K$.

1. Except for $`O(\log N)`$ shifts, **every** such law loses $`\Omega(N^2/\log N)`$ dimensions of $K$ on reaching $`G_c`$. In every sufficiently large subcollection of shifts, the mean pair of distinct shifts loses this order of magnitude **in common**, measured by $`\dim K-\dim(K_c+K_d)`$.
2. For any fixed $`0\lt\epsilon\lt1/3`$, there are $`\Omega_\epsilon(\log N/\log\log N)`$ distinct shifts and at least $`N^{2-\epsilon}`$ original inequalities tight on **all** their chosen preimages, whose normals are independent on $K$. The group of shifts and the inequalities can depend on the choices of laws. This is a simultaneous intersection, with a further option to prescribe the first shift from a large set.
3. Both costs apply again after a completed tight restriction retaining a linear fraction of the original bits, with only a one-dimensional loss in passing back to the original kernel. Inequalities already tight on the parent cannot contribute. On successive restrictions one may therefore add the costs along **one** branch.
4. There is also a [two-sided version](#both-sides-of-a-factorization) for the joint factors without a bound on $H$. Two disjoint sets of indices of the stated size can be found for the same list of shifts, one on each side, measuring only changes invisible to the opposite factor.

The proof uses exact nonnegative incidence with no bounds on wall count, slack sizes or tie multiplicities. There is no claim that the chosen $`G_c`$ intersect.

## Common tight rows restrict the kernel

Put $`t=s^2-s-D`$ as in [the overlap bound](overlap.md#whole-winning-faces-give-the-column-spaces). In particular $`D=O(N^{5/3}(\log N)^{4/3})`$ and $`t=\Theta(N^2)`$. In the following calculation work in the direction space $W$ of the lift restricted **linearly** to directions projecting into the fixed $`2s^2`$ dimensional space of left and right cross tables. This space contains $K$. Write $`Y_c=W\cap\mathop{\rm dir}(G_c)`$. The projection of $`Y_c`$ contains a subspace of dimension at least $`s^2-D`$ of the arrays $`E_c(X)`$ in that proof. All its members belong to the same graph space of dimension $`s^2`$, by vanishing of the tight readings. Each such projected face direction lifts to a difference in the preimage direction space by taking linear combinations of preimages.

For distinct shifts $c,d$, the two graph spaces intersect in dimension $s$, since translation by their nonzero difference has just one cycle. Consequently

```math
         \dim W-\dim(Y_c+Y_d+K)\le 2D+s=:e .                        \qquad (1)
```

On $W$ take $`J_c`$ a set of **exactly** $t$ independent inequality normals tight on $`G_c`$. Such a set exists. These normals together span the annihilator of $`Y_c`$, since the simultaneous kernel of the full set is $`Y_c`$. Its codimension is at least $t$ by projecting $`Y_d`$ modulo the first graph. Inequality signs are immaterial to this independence statement. The equations of the lift were removed by passing to its affine hull.

If $`J\subseteq J_c\cap J_d`$, the loss in rank on restricting its normals from $W$ to $K$ is at most $e$. Indeed all linear combinations of these normals already kill $`Y_c+Y_d`$, and those killing $K$ as well lie in the annihilator in (1). The surviving forms on $K$ vanish on $`K_c+K_d`$. Hence

```math
 |J_c\cap J_d|\le e+\dim K-\dim(K_c+K_d) .                           \qquad (2)
```

This uses the dimension of the common quotient, which may be smaller than either separate loss.

In a subcollection of $n$ shifts, average over two independent uniform draws with replacement. The mean intersection is at least $`t^2/a`$ by [the coordinate calculation](overlap.md#an-incidence-calculation-with-two-spaces-per-pairing). The diagonal costs $`t/n`$. For $`n\ge4a/t`$, the mean of $`\dim K-\dim(K_c+K_d)`$ on distinct draws is therefore at least $`t^2/(2a)`$ for large $N$, since $`e=o(t^2/a)`$. If at least $`\lceil4a/t\rceil`$ shifts each admitted even one law losing strictly fewer than $`t^2/(2a)`$ dimensions, choosing those laws independently would contradict this bound. This proves the first conclusion with the universal quantifier on laws for the remaining shifts.

## A growing number of shifts at once

Use the following elementary count for $s$ sets of size $t$ in an $a$-element universe. At least half of all memberships are at indices appearing in at least $`st/(2a)`$ sets. So at least $`s/3`$ sets contain at least $`t/4`$ of these frequent indices. Choose any one as the first and start with these frequent indices. Whenever $`j\le st/(4a)`$ sets have been chosen, every surviving index lies in at least $`st/(4a)`$ unused sets. Summing these memberships gives an unused set retaining at least a fraction $`t/(4a)`$ of the current indices. Thus one sequence has intersection size at least

```math
                  \frac t4\left(\frac{t}{4a}\right)^{l-1}
                           \qquad(1\le l\le st/(4a))                 \qquad (3)
```

at every prefix of length $l$. One can equally use integer thresholds $`u=\lfloor st/(4a)\rfloor`$ and fraction $`u/s`$, losing at most a factor of two in the fraction for large $N$.

Here $`t/a=\Omega(1/\log N)`$. Take $`l=\lfloor(\epsilon/4)\log N/\log\log N\rfloor`$. For large $N$ the bound in (3) is at least $`N^{2-\epsilon/2}`$, since its logarithm is at least $`2\log N-(l-1)(\log\log N+O(1))-O(1)`$. At most $e$ dimensions are lost on restriction to $K$, by the first two shifts alone. Selecting independent restrictions gives at least $`N^{2-\epsilon}`$ tight inequalities as claimed. The same inequalities work throughout the selected sequence.

## Later restrictions along one branch

Start instead at a completed two-sided labeling on $`m=\Theta(N)`$ bits with all tight readings constant on the whole winning face. Restrict the lift to that preimage, and project to one chosen positive representative per bit. The resulting body has at most the old $H$ by extending any labeling on the representatives to all physical labels and mixing by a sufficiently small positive amount from the old exposing law. All older mass stays permanently nonmonochromatic. This argument includes every choice of moving and tight parts at the new labels. The old cost is an upper bound on the new cost.

The direction kernel for this projection contains the surviving original kernel with codimension at most one. Indeed on the completed face, all physical edge differences are determined by the differences on positive representatives and one common opposite entry by [the opposite-pair equations](contacts.md#a-criterion-using-the-whole-polytope). Thus (2) and the intersection-rank estimate remain valid on the surviving **original** kernel with $e$ increased by one. All the counts still hold with $m$ in place of $N$. A facet already tight throughout the parent vanishes on that kernel and on the parent direction space, so it cannot be charged again.

The child laws on the representatives are tight after identifying the corresponding old bits with the indicated signs. The whole next preimage is obtained by the small move just described. If desired, append a generic positive law on all newly tight physical triples to complete the new labeling. Inclusion retains all the tight inequalities. Along any such chain the independent losses on successive surviving kernels add. Indeed later kernels are nested and lie in the common nullspace of all earlier charged forms. A linear dependence can be restricted to the last parent kernel, forcing the coefficients of the last group to vanish, and so on. This does not justify summing across choices of child.

## Both sides of a factorization

Use the [joint row and column changes](overlap.md#the-joint-table-with-no-assumption-on-contacts) at width $`a=O(N^2\log N)`$, with $`D=0`$ and $`t=s^2-s`$. Here $a$ denotes joint width only. Let $`U,V`$ be the spans of the chosen changes on the two sides, and $`U_c,V_c`$ their spaces at shift $c$. Let $`K_U\subset U`$ and $`K_V\subset V`$ consist of changes invisible respectively to **all** original columns and **all** original rows. Then

```math
           \dim U-\dim K_U\le2s^2+1,\qquad \dim V-\dim K_V\le2s^2 .
```

For two different shifts, the crossed rank argument gives dimension at least $`2t`$ on each side even after quotienting by its invisible changes. Thus $`U_c+U_d+K_U`$ has codimension at most $`2s+1`$ in $U$, and similarly at most $`2s`$ on the other side.

Choose $t$ independent coordinate readings on $V$ from the support of $`U_c`$, with index set $`J_c`$. Choose $t$ independent coordinate readings on $U$ from the support of $`V_c`$, with index set $`L_c`$. This uses the same pairing ranks. The first set vanishes on $`V_c`$, the second on $`U_c`$, and they are disjoint by the actual nonnegative zeros at that shift. Apply (3) to the $s$ **products** $`J_c\times L_c`$, now of size $`t^2`$ in $`a^2`$ possible positions. The resulting common size is at least

```math
            \frac{t^2}{4}\left(\frac{t^2}{4a^2}\right)^{l-1}
            \ge N^{4-3\epsilon/4}
```

for the same $l$ and all large $N$. The intersection of the products is the product of the intersections. Each of the latter has size at most $`t=O(N^2)`$, so **both** have size at least a constant times $`N^{2-3\epsilon/4}`$. Restricting the first set to $`K_V`$ and the second to $`K_U`$ loses at most $`2s`$ and $`2s+1`$ ranks respectively by the same argument as (1). Thus at least $`N^{2-\epsilon}`$ independent readings on each invisible space occur on two disjoint sets of indices shared by the same shifts. These spaces depend on the final factors. Arbitrary changes to the factors preserving nonnegativity and all products are allowed before performing the test.

## Evidence and limit

[Shared.lean](Shared.lean) proves the loss of rank on restricting an evaluation map to a kernel, the double count and the integer version of the extension step in (3). Its three axiom checks at trust zero on Lean 4.19 report only `propext`, `Classical.choice` and `Quot.sound`. [shared.py](shared.py) checks the counting steps on 51,692 indexed families and the kernel comparison on all 4,096 and 300,763 ordered triples of binary subspaces in dimensions three and four. Reproduce with [the same commands](contacts.md#evidence-and-scope). The real lift, generic laws, selection of the frequent indices, asymptotics and interpretation of the changes are hand arguments, with [the previous source limits](overlap.md#verification-and-scope). The averaging steps are elementary. Priority is unresolved.

These estimates force large repeated sets even if the lift has surplus dimensions. They do not exclude such repetition. At present the separate hidden losses forced down the branch shrink as the number of remaining bits falls. A bound making their sum exceed the full lift cost, or another constraint on their possible reuse, is still missing.
