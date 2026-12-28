# Recovering the square and gluing rows

Assume [the named-ball hypotheses and short-return conclusion](returns.md). All statements about paths below use the adaptive experiment convention in that note. Take

```math
 C=200(R+W+5),\qquad k=\min(n,Cs)
```

at $`n=2cs^2`$. Here $W$ is the fixed walk bound and $R$ the prescribed graph radius. One can more generally use $`s=\max(1,\lfloor\sqrt{n/(2c)}\rfloor)`$ in this budget on the even domain $`n\ge6`$. We prove that feasibility implies **some balanced graph**. We also obtain a distribution on balanced graphs with the supplied inventory in expectation. This second claim involves actual graphs on the same names, with the prescribed set of winners. It does not require realizing the supplied joint observations.

## Saturation at the corner

We may assume $`k\lt n`$. Write $`m=n/(2c)`$ and $`t=\lfloor\sqrt m\rfloor`$, using the already proved root accounting. Thus $`t=s`$ on either domain. The one corner is a counted root type class of total mass one. Choose a name $z$ and a full answer there of positive probability identifying a corner. **Condition** on this one answer for the remainder. No other observed root can be a corner and the conditional root count remains $m$.

For any name $x$ that is a root let $`I(x),J(x)`$ denote the distances in the forward axes to their next marks, including the starting position. Both are in $`[0,t-1]`$ by the short-return proof. To assign these coordinates request at most two paths of length $t$. If their values are $`i,j`$, then
```math
 h^i v^j x=z .
```
Indeed the terminal root must have both marks by transverse invariance and commutation, and is compared with the retained corner answer.

For each pair fix the short inverse word from $z$ ending at $`x_{ij}=h^{-i}v^{-j}z`$. Compare it with the preceding coordinate experiment at **one** given name $x$. On a joint observation, finding that $x$ is a root at distances $`i,j`$ implies that this inverse word ends at $x$. Thus, always conditional on the same corner answer,

```math
 \sum_x \Pr[x\text{ is a root at }(i,j)]
 \ \le\ \sum_x\Pr[x_{ij}=x]=1 .
```

The left sides sum to $m$ over the $`t^2`$ pairs, and $`m\ge t^2`$. Equality holds everywhere, $`m=t^2`$, and each individual summand inequality is equality. The inverse word therefore lands at a root with those exact distances with probability one. For example, if that implication failed with positive probability, some definite endpoint name would give a strict inequality in its joint experiment. This proves coverage without retaining a table of $`t^2`$ names. A positive proposal of a smaller square leaving additional mass would violate this saturation.

## The recovered incidences

Any two observed roots with the same pair coincide, by adjoining the inverse path. Different pairs give different roots by deterministic coordinate reading. The step $h$ preserves $J$ since every compared vertical offset has the same $Y$ at adjacent horizontal positions. It decreases positive $I$ by one. If $I$ is zero, its successor must have $`I=t-1`$. Otherwise if the new value were $`i'\lt t-1`$, adjoin the inverse path for $`(i'+1,J)`$. Its horizontal successor has the same pair as the proposed successor, hence is that successor. Reversing the edge contradicts $`I=0`$ at the original root. The same proof gives the vertical boundary. These comparisons use only a bounded number of paths at once. In particular there is no shifted return at a cut.

Change to ordinary increasing coordinates by negating the two distances modulo $t$. The axes are now cyclic successors. The only $X$ is column zero and the only $Y$ is row zero, in the sense that the flag holds throughout exactly that column or row. The original rule at each root is witnessed by the positive first-tail query as in [the accounting argument](returns.md#local-accounting-by-names).

## Consistent rows despite data-dependent names

A specified row can be requested by an inverse vertical path of length less than $t$ from $z$ to its first column followed by one horizontal traversal. This costs at most $`2t+1`$ requests. Use this fixed prescription separately for every requested row. Repeated positions and the common prefixes can be read just once. The laws of the resulting letter rows are consistent on every subcollection within budget. Indeed the adaptive experiment lemma compares any two orders or a projection by completing the other paths, one set of rows at a time. A positive tuple cannot disagree with the assigned coordinates at even one of its positions. Test that one position by adjoining the short walks above. For the same reason all its within-band incidences and covered rules hold simultaneously. There are finitely many checks on a fixed tuple, and each individual violation would admit a positive extension to the corresponding test. We do not retain every auxiliary check.

Put $`b=R+W+2`$. Use a cyclic band of $`2b+1`$ rows around each height, with residues deduplicated. Also retain the rows with ordinary indices below $b$ or at least $`t-b`$ in **every** band. Each enlarged band has at most $`4b+1`$ rows. When the centres are listed from zero to $`t-1`$, the bands containing a given row form one interval. This is automatic for the permanently retained rows and otherwise follows from ordinary distance to the centre. The probability laws of consecutive enlarged bands agree on their intersection.

Glue **only the letter rows**. Start with the first band, and at each next band use its conditional law given the shared rows. The shared rows include every previously encountered row in this next band by the interval property. Only positive conditioning values are needed, since the law of the preceding band is preserved. Induction realizes all these band laws in one honest distribution on letter arrays. This is the usual consistent-marginal argument on a path, compare [Wainwright and Jordan, Theorem 1 and its proof](https://people.eecs.berkeley.edu/~jordan/papers/671.pdf#page=8). The path of sets is available here only **after** reconstructing the grid, and it carries letters without names.

Every complete local rule occurs in some band. All its letters and equalities of the prescribed walks agree with the original check, since the inferred coordinates give precisely the modular neighbours. Thus each positive array satisfies every rule. In particular the blank row, exact same indexed instruction across each active row, legal moves, copied symbols, incoming head bits and final stop describe an accepting history at time $`s-1`$. No update crosses the last cut. For $`s=1`$ the initial and last checks coincide. Equivalently one can now apply the [square theorem](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) directly.

Build the port graph of each array with its sole corner shortened by one and add the isolate. It has size $`2cs^2=n`$ and exactly $`cs^2`$ wins by the [one-isolate construction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md). Label the isolate by one and the other winners by the remaining prescribed winning names. Label the other positions bijectively by the other names. The construction does not reuse arbitrary names from a forgotten row.

## What the gluing preserves about the inventory

Fix a type $T$. For each coordinate and slot in its cell consider the probability that the observed name at that position has type $T$, using the row experiment and a query at the slot. The shortened tail is already determined by the two flags. The same probability is obtained by reading the type in the graph built from the glued array. Indeed the row band contains every cell within $`R+1`$ grid steps of the anchor cell in question. All the named checked cells there have the stated geometric incidences, distinct names for distinct slots, and the prescribed joins wherever used. To verify this on a positive transcript one can check any alleged discrepancy by a bounded number of coordinate comparisons plus first-tail witnesses. In a graph extension every path of length at most $R$ stays within the grid patch, since each graph edge crosses at most one grid step. All internal edges, even between boundary vertices, are fixed there too. Thus the underlying unlabelled ball is a function of these letters. Its law is preserved by band gluing.

Sum these probabilities over positions. To see that this counts exactly the original conditional type mass at nonisolated names, double count one coordinate, slot and name at a time. At a given name $y$ other than one, query its owner root and position and read the two distances there. Such an owner exists with certainty by zero uncovered mass. On the joint experiment with the corresponding row traversal, the owner is precisely the root found there at those coordinates, and the slot names agree. Conversely a row traversal listing $y$ there forces the owner experiment to give those data. The resulting equality of probabilities can be summed without a joint law on the entire square. Adding the isolated name gives

```math
 \mathbb E_{\mathrm{glued}}\,[\#\text{ centres of type }T]
 =\sum_y\Pr[T_y=T\mid\text{fixed corner answer}]
 =h_T .
```

Thus $h$ lies in the convex hull of actual balanced inventories at the **same** size. In particular every zero coordinate of $h$ is zero in every supported rebuilt graph. Convex-hull membership needs a separate argument to imply attainment of the individual integer vector.

## Cost and scope

Even two complete enlarged bands use at most $`2(4b+1)(2s+1)`$ name queries. Allow the corner, a slot and owner query, and $`100(s+1)`$ extra names for short paths, comparisons and local certificates. This is below $`Cs`$ for the stated $C$. At a level truncated to $n$ the full-outcome proof applies directly. Conversely a single balanced graph can be relabelled and gives point laws with its own inventory by the compiler, so the level is sufficient and necessary for **existence**, with inventory existentially chosen. For the general even-size version feasibility itself forced $`n=2cs^2`$.

This is finite feasibility and a bound on the number of names simultaneously queried. It gives no polynomial bound on the description of the whole family of laws or on deciding its feasibility. The name sets alone include $`\binom{n}{k}`$ choices at one level, and no time bound is imposed on the number of path comparisons.
