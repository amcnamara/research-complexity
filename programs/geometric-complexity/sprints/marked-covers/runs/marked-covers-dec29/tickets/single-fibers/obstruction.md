# How far the common-meridian obstruction extends

The [single-seed family](construction.md) avoids a constraint on a different construction. Suppose one takes the connected sum of $r$ knots in $S^3$, identifies the based meridians by the standard amalgam, and performs preferred $1/15$ surgery. Use connected five-sheeted covers over the fixed base. The conclusions below persist under any equivariant transfer of those actions preserving the specified evaluations.

* For readings through the summand longitudes, any attainable pattern with $s$ nontrivial longitudes has at least $8^{s-1}$ classes.
* With $r\ge3$ copies of the **same** knot, even the **total** number of classes cannot be a positive power of two. No choice of words can give one class per binary vector and no extras.
* Two equal factors permit unique classes for all lengths after changing the factors and readings. For unequal factors the total-count obstruction can already fail at $r=3$ with all three factors capable of both longitude values.

## Count with stabilizers

Fix a labeled double transposition $m$ for the meridian. This suffices by normal generation, the sign character and the slope as in [the construction](construction.md#which-actions-need-to-be-considered). We use [the longitude and stabilizer calculation](../check-planted/review.md) at `99227fa4c09bfe7ecdf8caad4b58339b8cbc9523`. Here are the inputs to the count.

1. The preferred longitude of each knot has image in $`\{1,m\}`$. For instance the exterior has zero second cohomology with coefficients of order two. A map to $A_5$ therefore lifts through its binary double cover. The lifted peripheral pair commutes. The preimage of the Klein four centralizing $m$ is quaternion of order eight, where only the lifts of $1,m$ commute with a lift of $m$. See also the explicit lift in the cited review.
2. If the longitude is $m$ then the image is perfect since its normally generating meridian belongs to the derived subgroup. It is $A_5$. Indeed an intransitive subgroup is solvable, and a proper transitive subgroup has order dividing $60$ and divisible by five. Orders $30,20,15$ are impossible by simplicity and the coset action of index at most four. Orders five and ten are solvable.
3. Every transitive restriction has trivial centralizer in $S_5$ since a commuting element fixes the unique fixed point of $m$ and hence its entire orbit. A constant restriction has stabilizer of order eight. A nonconstant intransitive restriction has orbits of sizes three and two. A fixed point would put the meridians in one abelian Klein four, making all of them equal. The image on the three letters is transitive with a transposition, hence $S_3$. The two-letter action is its sign, so the stabilizer consists of the identity and the swap of the smaller orbit.

For factor $i$, let $a_{T,i},a_{I,i}$ count nonconstant restriction classes of trivial longitude with transitive and intransitive image respectively. Let $b_i$ count classes of longitude $m$. These are orbits under the centralizer of the fixed meridian, of order eight. The corresponding **labeled** counts for longitude $1,m$ are

```math
             u_i=1+8a_{T,i}+4a_{I,i},\qquad v_i=8b_i.
```

Choose one labeled restriction for each factor at this same meridian. Van Kampen gives a unique map of the amalgam. The product of longitudes satisfies the slope exactly when the set $S$ of nontrivial ones has odd size. Such a tuple is transitive and the diagonal centralizer action is free, since at least one factor surjects. The number of classes of that pattern is therefore

```math
          M_S=8^{\lvert S\rvert-1}
               \prod_{i\in S} b_i \prod_{j\notin S}u_j
               \qquad (\lvert S\rvert\ \text{odd}).
```

This is a single division by eight. Dividing each factor independently would erase real classes. In particular for one extra $T(3,5)$ cap this recovers $1+8a_T+4a_I+b$ from the review. For the [original torus family](../based-plat/result.md) every $u_i=b_i=1$. With one hidden bit the forced odd size is exactly $w$ of the opening claim, and the count remains $8^{w-1}$.

Any readings depending only on the longitude pattern are constant on all $M_S$ classes. Three factors with $b_i\gt0$ already supply one pattern of size three and hence at least $64$ classes in a single fiber. For $n+1$ factors with all $b_i\gt0$ and $n\ge2$, even arbitrary marks cannot achieve exactly $2^n$ classes. There are $2^n$ odd subsets, each has at least one class, and some have more than one.

## Repeating one knot

The total count for arbitrary factors is

```math
            M=\frac{\prod_i(u_i+v_i)-\prod_i(u_i-v_i)}{16}.
```

For $r$ identical factors write $u_i=u$ and $b_i=b$. If $b=0$ then $M=0$. Otherwise $u$ is odd and

```math
         M=\frac{(u+8b)^r-(u-8b)^r}{16},
         \qquad \nu_2(M)=\nu_2(rb).
```

Indeed the bases are odd and congruent modulo four. Raising both to an odd power leaves the valuation of their difference unchanged, by factoring out their difference and summing an odd number of odd terms. Each doubling of the power multiplies the difference by a sum congruent to two modulo four. This proves the formula including for a negative second base. For $r\ge3$ the singleton patterns already contribute $rbu^{r-1}\ge rb$, and the triple terms are positive. Thus $M\gt rb\ge2^{\nu_2(M)}$, as required. This uses only identical pairs $(u_i,b_i)$, so it applies more generally than to equal knot types.

For $r=1$ the count is $b$. For $r=2$ it is $2ub$, a power of two precisely for $u=1$ and $b$ a power of two. This last possibility genuinely occurs at arbitrary length. Take two copies of the **source knot** of [the construction](construction.md) with $n-1$ insertions each, using just the seed if $n=1$. Each has $u=1$ and $b=2^{n-1}$. Exactly one factor is active. Use its location as an additional bit by marking the second factor's preferred longitude. For each remaining bit multiply the two normalized single words (conjugated as in [the mark calculation](construction.md#the-two-letter-marks)), one per factor. All marks are based through the amalgam. The inactive factor contributes identities. The active factor contributes $1$ or $m$, even for the location test. Thus all pair readings work by products with inverses. For each location and payload the unique active class has just one constant extension.

For a literal diagram overlap the last down lane of the first ordinary braid with the first lane of the second, then apply the same plat substitution. A two-point cut through the shared cap and the shared lane between the braids gives the connected sum, as in [the source splitting argument](../based-plat/source.md#diagram-and-return-paths). Closure of the first block's unshared outputs forces its shared output by conservation of the product. Use the normalized local single words at these original down slots, with no further basing paths. With only the second active they all evaluate to powers of its first meridian. With only the first active the location test is trivial and its first meridian serves for the others. The two actual first meridians need not coincide. The local seed word $P^5D^{-15}$ suffices for the longitude reading on these restrictions. This gives linear source size and the same hyperbolic replacement applies.

## Three factors with different counts

Here is a failure of the total-count test with **three** factors, each allowing either longitude. It illustrates why the equality of local count data matters.

Build a third knot $J$ starting with the same three-strand seed. At a step with $p$ old strands, select either the first or the second input, of index $j$, and use the last old input as the other one. Add strand $p+1$ on the right. Before the old word put the following prefix, extending the old word by one idle strand.

1. Move strand $j$ over the intervening strands by $R_j^{-1}\cdots R_{p-2}^{-1}$ (possibly empty), leaving the last old input untouched.
2. Use $G$ of [the block lemma](block.md) on the last three positions, starting at $p-1$.
3. Undo the move in step one with its literal inverse.

This splices the fresh strand into the old last strand's cycle, preserving one component. Closing the fresh strand forces the local return condition since it is idle after $G$. The chosen two labels entered unchanged. All the old labels are restored, and the move and inverse have canceling multipliers on the intervening strands. The last old path gains its own label as multiplier and the writhe increases by one. Thus every old closed tuple extends by exactly the block rule and keeps its preferred longitude image. The new choice becomes the last top input for the **next** prefix. This argument does not require a comparison between unbased classes at intermediate stages.

For an inactive seed this gives just one constant tuple. For the active representative $(D,X,Y)$ put $Z=(15)(24)$ and $h=ZY$. The last label stays in the three-element list $(Y,Z,h)$. Using $X$ as the first input gives a choice between $Y$ and $Z$ from either of them, leaving $h$ alone. Using $D$ gives a choice between $Z$ and $h$ from either, leaving $Y$ alone. This follows from the matching test in the block lemma. In multiplicities the updates are

```math
       X:(a,b,c)\mapsto(a+b,a+b,c),\qquad
       D:(a,b,c)\mapsto(a,b+c,b+c).
```

From $(1,0,0)$ apply $X,D,D,X,X,X,X,D,X$ in this order of **construction**, always prepending the new prefix. The final counts are $(50,50,26)$. The $277$-crossing ordinary word has $u=1$ and $b=126$ in the factor formula, since fixing a representative of the active seed leaves no stabilizer. For two copies of $T(3,5)$ and one $J$ we obtain

```math
         M=1+1+126+64\cdot126=8192=2^{13}.
```

All summand longitudes together still identify $8064$ classes in the all-active pattern. Thus a power-of-two total and singleton fibers for these longitude readings are different conditions.

## What arbitrary words could change

For any one such filled group with $M\ge2$ connected classes, choose a representative map to $A_5$ per class. All are onto by perfectness. Their kernels are distinct. Indeed $\mathrm{Aut}(A_5)=S_5$ acting by conjugation. To recall the order bound, automorphisms permute the five Klein fours (one per fixed letter), and this action is faithful. An automorphism fixing all five induces the same permutation for each element and its image under the faithful conjugation action on those five subgroups. Conjugations by $S_5$ already give $120$ automorphisms.

Every pair of the chosen maps surjects jointly onto $A_5^2$. Otherwise the image of the first kernel under the second map, being normal, must be trivial, making the second map factor through the first and the kernels equal. Thus a signed word of length at most $60^2-1$ in any common generating list can realize any desired values at two representatives, by a simple path in the finite product Cayley graph.

This elementary interpolation argument quantifies the [word-map comparison](../based-plat/short.md#replay-and-attribution) for the boundary example. For any one representative prescribe a double transposition there and identity at all others. Take one leaf per other representative, padding by duplication to a power of two. At a leaf prescribe the desired element there on the chosen representative and identity on the one other representative. Use a balanced commutator tree with $[a,b]=aba^{-1}b^{-1}$. The desired root value can be built recursively from three-cycles using conjugates of

```math
      [(234),(132)]=(12)(34),\qquad
      [(234),(152)]=(123).
```

Thus the leaves' required values at the chosen representative can be assigned from the root down. Each other representative sees an identity somewhere below the root and hence at the root. The length is at most $3599\cdot4^{\lceil\log_2(M-1)\rceil}$ per isolated value. Multiplying at most $M$ such words per single reading assigns arbitrary bits, using the same double transposition for every set bit on a given representative. Pair products with inverses then work simultaneously. This gives a finite $O(M^3)$ length bound per single given the representatives. For $M=8192$ it explains what can be realized with unrelated words. It has exponential dependence on $\log M$. The [uniform two-letter family](construction.md) uses no such interpolation.

[boundary.py](boundary.py) checks the numerical examples, signed physical traversal of the conditional chain, commutators and sample valuations. The all-size arguments above are independent of the sampling.
