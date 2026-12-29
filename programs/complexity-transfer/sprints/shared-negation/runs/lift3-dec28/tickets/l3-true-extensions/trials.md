# A sufficient rank bound after an arbitrary first projection

The [slope trials](../l3-chosen-ranks/slopes.md#few-varying-bits) at `0aea72432cbca8a2d3efd4d351ce17f1bda6052b` already sample checks which are constant on each omitted list. The [reference comparisons](../l3-observation-height/cones.md#down-and-up-at-all-references) at `015a464f8935aa45d34778848a2e6b083213a95c` use a related conditional sample. The following version at [one live vector](quotient.md#the-actual-branch) permits an arbitrary preliminary linear test. Neither a signed lower reference inside the hidden set nor a bound on the total number of within-row differences is required.

## Use the remaining rank

Work after exact exterior elimination. Write $B$ for the matrix of **possible** remaining columns, $t$ for the projected target, $`E_y`$ for the coordinate subspace supported on the actually enabled permissions, $`S_y=B E_y`$. The entries of $`B,t`$ have both signs. The support is hidden. For clarity, $B$ here denotes a matrix, unrelated to the permanent subspace in (3).

Choose any linear projection $A$ of the ambient space to at most $`O(P)`$ coordinates. It can depend on all data computed in both signs on the branch. For a further fixed linear functional $`\lambda`$ allow a positive test of

```math
 (At,\lambda t)\in (A,\lambda)S_y .                            \qquad (14)
```

For every positive this is true. To reject a negative it suffices that at least one available $A$ have
```math
 At\notin A S_y\qquad\text{or}\qquad
 \dim(S_y\cap\ker A)\le\kappa.                                  \qquad (15)
```

Indeed in the second case with $`At\in A S_y`$, take $`s\in S_y`$ with $`As=At`$. The possible residuals $`t+s'`$ with $`As'=At`$, $`s'\in S_y`$, form the affine space $`t+s+(S_y\cap\ker A)`$ missing zero. A uniform binary functional is one throughout it with probability $`2^{-1-\dim(S_y\cap\ker A)}`$. Such a trial fails (14). Equivalently the dimension in (15) is the rank of $B$ on the supported coefficient kernel $`E_y\cap\ker(AB)`$. Dependencies among the available choices are counted just once.

For each negative choose one witnessing map if there is one. A fixed common list of $`N=\lceil 4(P+1)2^{\kappa+1}\rceil`$ rows works simultaneously by a union bound over at most $`2^P`$ raw inputs, using padded fixed coordinates. AND all tests over the list and maps. No choice of witness is requested at evaluation. Extra tests cannot hurt a positive, and the result need not identify which allocation or projection rejected a negative. It suffices for a test to accept all required positives and reject whenever the indicated projected span excludes the target on a required negative.

For $M$ projections of cost $a$ each for their signed data, with (14) costing $s$ positive gates once the entries are formed, a charge per branch is

```math
 O\bigl(P^3+M(a+P^3)+MP2^\kappa(P^2+s)\bigr).                   \qquad (16)
```

This includes the initial exterior computation, signed matrix products once per projection, the appended row products, and all binary combinations. The earlier selector and its auxiliary circuits are charged as in [the same-order implication](quotient.md#test-the-entire-earlier-window-first). The tests share the signed data across all allocations. No hidden membership flag for $`E_y`$ is negated.

## Two concrete implementations

**Paired permissions.** Use [(5)](pins.md#one-actual-color) with *any* second columns, even with many short dependencies. On the specified logical restriction ignore the dummies and take $A$ to be projection to the private coordinates. If a pair is missing, the first part already fails. Otherwise the loss is the rank of the second columns of the doubles and so is below $d$. For (14) compute the possible parities of selecting one enabled option at each position. OR the two options by their signed row value and use two running parity flags, combining by the two possible sums for each output. This uses $`O(n)`$ gates per fixed row on the restriction. Thus $`O(Pn2^d)`$ gates suffice throughout the growing band. This subsumes the [injective version](pins.md#an-escape-using-projections-of-the-positive-inputs) for decision. It uses the earlier slope idea. The same argument with a mandatory private coordinate per block handles any number of options per block for the two-sign promise when successful positives have actual one-per-block choices. On negatives, even a linear combination giving (14) must be impossible at some trial. For the paired instance, odd multiplicity in a pair means exactly one.

**Small intersections.** As another implementation, take a fixed binary tree with the possible columns as leaves. For each cut between a subtree and the remaining leaves, suppose the spans on its two sides after $A$ intersect in dimension at most $w$, before reading the permissions. Appending one row increases this bound by at most one, by projecting back and bounding the kernel dimension. A supplied order or tree computed from signed data can also be used if its routing is paid for.

At a node list the vectors in the span of the possible inside columns whose difference from the projected target lies in the outside span. This is empty or an affine translate of the intersection with at most $`2^{w+1}`$ entries. Compute both signs of the lists with validity flags by binary elimination. One can impose the inside and outside coefficient equations on a common vector, take one solution, project a kernel basis onto that vector, and keep independent projected directions. Enumerate all binary sums of that basis in padded slots with missing directions zero. All these matrices have dimensions $`O(P)`$. At leaves flag zero and, if enabled, the leaf vector, wherever they occur in the list. At parents OR the ANDs for pairs of flagged children adding to the indicated vector, with the equalities and list validity tested on signed data. A supported expression for a listed vector always splits into listed child vectors because the outside completion can use the other child. Conversely the two inside expressions can be added. At the root a valid flagged entry gives exactly (14).

With a fixed tree this gives $`s=O(P^4+P^2 2^{3w})`$, counting $`O(P^3)`$ elimination per node, $`O(P(w+1)2^{w+1})`$ for list entries and $`O(P2^{3(w+1)})`$ for direct comparisons per node. For example $`a=O(P^4)`$, $`M\le P^{1/4}`$, $`\kappa\le\ell`$, $`w\le\ell/2`$ give (16) within $`O(P^{25/4})`$. Hence those hypotheses for all the true tests would suffice for the literal cap, the midpoint at $`u=\Theta(\sqrt\ell)`$ and the matching upper at $`u=\Theta(\ell)`$ with a small multiplier.

## A test of the entire projection strategy

There is a second placement on exactly the same kind of true band. Use the same matrix $H$ from [the correlation](pins.md#the-correlation) but change the two columns and target to

```math
 a_{i,b}=(H_i,b),\qquad t=(0,1)
 \quad\text{in }\mathbb F_2^m\oplus\mathbb F_2 .                   \qquad (17)
```

The [choice of groups, counts, dummy settings and both signs](pins.md#one-actual-color) used only the placement size. Use it unchanged here. On one-option words $y$, precisely the $`2^m`$ settings $`y_i=x\cdot H_i`$ are negative, one per $`x\in\mathbb F_2^m`$. Indeed the active span is then the graph $`G_x`$ of the linear functional $x$, a hyperplane missing the target. Every other setting gives the full space, since projection to the first coordinates is surjective and the only alternative to an isomorphism is a nonzero kernel. Take one such positive as control.

Consider queries returning the **whole image of the enabled span** by an arbitrary linear map. This includes (14) and arbitrary functions of the image. Even when querying before contracting all permanent columns, one can contract their images for the analysis. They are contained in every answer, so equality after contraction is equality before it. By [(3)](quotient.md#exact-representation-on-the-concentrated-placement) the effective query on these words is a map $Q$ on the space of (17). Write $`l=\dim\ker Q`$. It can have large physical rank on irrelevant columns. It differs from its answer on the positive control only when $`\ker Q\subseteq G_x`$, or equivalently when $`(x,1)`$ is in its row space. If $`l=m+1`$ no such normal occurs. Otherwise at most $`2^{m-l}`$ such normals occur, by intersecting the row space with last coordinate one.

On the control path every negative must be distinguished somewhere, so for distinct effective queries there
```math
 \sum_Q 2^{-l(Q)}\ge1 .                                          \qquad (18)
```

The maps may be chosen adaptively from all previous answers, the fixed exterior and all the fixed count and selector data. This also bounds the sum needed with independent random seeds in expectation by replacing the right side by $`1-2\varepsilon`$ for pointwise error $`\varepsilon`$, using a common seed for the control and a uniform negative. Extra readings of the individual varying inputs or other unfixed auxiliary bits are outside this observation model.

Now take any binary decomposition tree for one such query. On the $n$ columns enabled at a negative there is a cut separating between $`n/3`$ and $`2n/3`$ of them. Descend through the larger child until its count is at most $`2n/3`$. On the unprojected graph $`G_x`$, the dimensions on any such split are those of the corresponding columns of $H$, so their intersection dimension is at least $`n/3-h/2`$ by property 3. Under $Q$ the image of this intersection still lies in the intersection, with loss at most $l$. Consequently width at most $w$ implies

```math
 l\ge n/3-h/2-w .                                                 \qquad (19)
```

This works for different trees and cuts for every query. A tree on all physical columns of a query gives the same inequality. Delete inactive columns and contract the permanent ones in the tested partition. Neither operation increases intersection dimension, since contraction of a nonzero column reduces the rank on its side and the union rank by one, and the rank on the other side cannot increase. One may even use the tree just on the activated columns of any one negative. Alternatively the split on the possible zero options alone also gives (19) by the same rank calculation.

Thus queries of width $`o(n)`$ require $`2^{\Omega(n)}`$ observations. In particular this defeats any fixed polynomial bank of these trials, even with arbitrary Boolean readout and repeated use of the full answers. For the base projection in (15), its rank loss on any such negative is at least $`l-1`$, so the small-loss alternative cannot hold with small width even for a projection chosen specifically for that negative. The other alternative still requires the count (18) when using the specified observations alone. A circuit exposing one Boolean answer per distinct fixed test cannot divide the count by sharing its internal gates. It has at most its gate count plus $`P+2`$ distinct signals and equivalent answer bits need only be used once. This is an interface restriction, without any lower bound on unrestricted gate count.

**Control across the band.** There is a cheap escape. A double gives the target immediately. Without a double the lower endpoint of $n$ enabled **options** forces exactly one per pair. Check whether the resulting $y$ lies outside the row space of $H$ by testing a basis of its orthogonal complement for an odd sum. The two options give both input bits where this check matters. OR the odd sums and double flags. This is positive, costs $`O(n^2)`$, and works on both signs across all allocations with at least $n$ enabled options. Use the version without dummies for this full band, or the fixed dummy substitutions with that same lower endpoint on the options. The test can read positions directly and combine parities before checking the answer.

The count in (18) is the [earlier hyperplane principle](../l3-span/images.md#the-observations) at `e9464792803e1dd7735aca0c1a2f0918a755318d`. The issue here is **where** rank must be retained after fixing one color, eliminating the exact exterior and contracting also the hidden constants. A bound on global discarded dimensions need not refer to these surviving directions. The connection to (15), the arbitrary cut after contraction, and the separate obstruction to interleaved [common facts](facts.md) concern different classes. No restriction to image observations is used in the common-fact proof.
