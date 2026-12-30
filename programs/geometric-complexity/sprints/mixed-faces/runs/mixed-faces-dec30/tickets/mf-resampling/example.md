# A simultaneous example with indispensable paired rows

**INTERSECT · boundary of the rank test.** Compare [the common-cut theorem](independent.md) at `09bbdfb8f9f561d14afcb47abbfc5470b8b8ec5c` and [the shared change rank](stack.md) at `6dcea096a1397e6628a98cf8232fa0f312066e82`. The [earlier equal-space example](../mf-common-kernel/orders.md) at `9dae1d80b1a5f21de2e80d5090e3b414667c238a` allowed the decoder to ignore the added boxes. Here **every** joint decoder must use the pairs for the actual mixed outputs, even on the one-selector columns alone.

## Scope and cost

Take $`m=p=q^2`$ with $q$ a growing power of two, $`d=m^2`$ and $`n=pm^{3/2}=qd`$. We give a single fixed section satisfying the exact relation requirement at every test. There is a set of $`O(n)`$ physical inequalities containing the support of **all** residuals. On these positions alone one can observe (24), (6) and (10) with genuine support-minimal decoders. In particular even the stack using **every** test, partial cut and choice of decoder on the entire residual sum factors through this one set of $`O(n)`$ positions. The lower order of the joint change rank in (10) is attained.

The complete lift costs $`\Theta(pm^2)`$. The expensive remaining part supplies separately affine contributions at ordinary labels. All those inequalities have identically zero residuals there and everywhere else. This example obstructs adding the change ranks as separate physical costs. It does **not** realize the whole experiment for $`O(n)`$, establish the small projection costs in (1) for the complete lift, or preserve full faces.

## Values and distinguished atoms

Use the [value-only body](../mf-intersect/rank.md) at `4e552f9a5d5b21cef1b8d9a4a370cd471b6cae7a`, with its independent mixed box $`[-1,2]`$, fixed atom section and $`O(d)`$ inequalities. Its nonmixed slacks on any label are affine in the two words. Both mixed box slacks are unavailable. Install each additional nonnegative row below by a separate box $`[0,3]`$, using values at most two for the lower slack on every atom. All upper slacks are unavailable. Include $`O(d)`$ lower rows for the constant and displayed coordinates restricted to atoms with other than one selector. They are always available and suffice on those atoms. All further rows are zero there.

Partition the labels into $q$ groups of $q$. In each group designate one special label, leaving $`q-1`$ ordinary labels. Put $`u=m/2`$ and use the following $`h=u^2=d/4`$ distinguished atoms at the special label, called tags. Their words are

```math
              x_{ab}=(e_a,e_b),\qquad y_{ab}=(e_b,e_a),
                    \qquad 1\le a,b\le u .                              \qquad (13)
```

At most one tag wins. The mixed output columns on the remaining tags are independent. For a fixed left word $z$, a relation on $`(x_{ab}-z)y_{ab}^\top`$ implies, looking at each of the first $u$ columns,

```math
                \sum_a c_{ab}x_{ab}=\left(\sum_a c_{ab}\right)z .
```

If the sum of coefficients vanishes all coefficients vanish by the first half of $`x_{ab}`$. Otherwise $z$ has second half $`e_b`$ and a binary first half summing to one. The only possibly nonzero coefficient is at the winning tag. Exchanging banks gives the other case.

For every label include the four indicators of the joint state of each bit pair, restricted to that label. At a special label set all of them to zero on its tags. These rows supply the mixed entries at every nontag one-selector atom. When fixing the left word use the indicator of the left bit differing from its prescription and the right bit being one, with sign chosen according to the prescription. This indicator vanishes throughout the winners. Reverse the sides when needed. On ordinary labels all these functions are affine separately in the banks. Only the $`O(qd)`$ special-label indicators can have residuals.

## The pairs

Use $`K=16q`$ buckets on each bank after excluding zero and all unit words. Distribute remaining words as evenly as possible. There are $`K^2`$ cells. Use $`q^2`$ positions for each cell, $`N=K^2 q^2=256d`$ positions per group. Define $`N`$ nonnegative functions $`f_i`$ on ordinary labels, the same in the whole group. A function is positive exactly on its cell. There use values one and two so that the $`q^2`$ rows there are independent. For example realize the columns of the all-ones matrix plus the identity on distinct word pairs within the cell, and use ones on all other pairs there. This is possible for all sufficiently large $q$. Every ordinary choice of a side and word makes at most $`N/K`$ positions unavailable. Each position has both projection densities $`(1+o(1))/K`$ at every ordinary label there.

For each position install two lower rows $`F_i,G_i`$. On each ordinary label of this group both equal $`f_i`$. On its special tags $`F_i=0`$ and $`G_i`$ is row $i$ of an $`N\times h`$ matrix $M$. Both vanish on all other atoms. Use a matrix with the following properties.

* Identify the tags with the binary vectors of length $`\log_2 h`$. For support sets of rows use all affine Boolean functions on those vectors, with arithmetic modulo two, each repeated equally often. There are $`2h`$ functions, dividing $N$. For distinct tags, exactly $`N/4`$ rows are positive at the first and zero at the second. This follows by prescribing two independent values of a linear functional on the augmented vectors with first coordinate one. Exactly half are positive at any one tag.
* At positive entries choose numbers in $`(1,2)`$ so every square minor admitting a full matching is nonzero. In each such determinant a matching gives a distinct monomial in independent entries. Their finite product is nonzero somewhere in the open box, also at a rational point.

At any test the ordinary winners together erase at most $`qN/K=N/16`$ positions. Delete also the rows positive at the winning tag if there is one. Each remaining tag still has at least $`3N/16\ge h`$ available neighbors for which **both** lower rows are available. Assign different neighbors one tag at a time. The resulting square submatrix is nonsingular. Hence the differences $`G_i-F_i`$ there recover all required tag outputs and are zero on the ordinary labels. This verifies the exact relation condition on all atoms with a single joint decoder per test. Every section value was specified before the test.

## What no decoder can discard

Write $`W_g`$ for the physical space with entries $`(w_i,w_i)`$ on the lower pairs of group $g$, entries $`(-w_i,-w_i)`$ on their uppers, and zero elsewhere, with $`w\in\mathbb R^N`$. For **each** ordinary label there, $`K_j=W_g`$. Indeed the only nonzero residuals are these pairs. The values of $`f_i`$ vanish on all interpolation words in either bank, and the attained columns span the whole cell space. In particular all ordinary labels in the group have exactly the same physical space in both orientations.

Every decoder kills $`W_g`$. Thus the two decoder vectors on each lower pair are opposites, including when one of the rows is unavailable. Denote the vector on $`G_i`$ by $`v_i^t`$. The other rows on the tags are either zero, unavailable or from nonmixed affine functions. The latter give a matrix of rank at most $`2m+1`$ there. By (13),

```math
             \dim\mathrm{span}\{v_i^t: i\text{ in group }g\}
                    \ \ge\ h-1-(2m+1)\ \ge\ d/8                          \qquad (14)
```

for large $m$. This also applies to minimum-cardinality joint decoders, with no restriction on their coefficients. The canonical cut $A$ consisting of all lower $`G_i`$ thus gives high rank on every ordinary label at **every** test. A generic $r$-plane $`E_g\le W_g`$ with $`r=\lfloor\rho d\rfloor`$, $`0\lt\rho\lt1/8`$, retains rank $r$ simultaneously for all minimal decoders by finiteness. Use the same plane and basis for all ordinary labels in that group. A common generic postcomposition $D$ and a basis change per group give (24) at any anchor. The ordinary labels have fraction $`1-1/q`$, with one disjoint representative per group. The lower pairs used at any test have $`q-1`$ ordinary owners each. In particular no comparison uses a different physical copy for the second owner.

We give two further simultaneous checks using this **same canonical cut**. Take $`\rho`$ small enough depending on the fixed number $k$ of completions. Each of the additional generic rank conditions below can be imposed on the original planes and $D$ at once, by multiplying one nonzero minor per condition. No support need be predicted.

### Independent completions

Fix one ordinary label and its choice. One may even freeze all special labels and one ordinary representative in every group, taking that label as its group's representative. For a fixed position the other $`q-2`$ ordinary choices of that group have total hit probability sum bounded above and below by positive constants. A choice hits at most $`N/K=16m^{3/2}`$ positions. Hence (8) applies with absolute constants directly to positions in each group, using no screen. Take $`\lfloor d/8\rfloor`$ independent vectors from (14) at every test and group.

The [pool selection argument](independent.md) now applies with no cheap-test deletion. For an exponential pool of size $`\exp(\Omega(q))`$ and **any** simultaneous minimal choices, there is a subfamily still of that order in which every tuple of at most $k$ tests has $`\delta d`$ private independent positions per member in each group, for some fixed $`\delta\gt0`$. The count of possible lists per group is at most $`2^N`$. As there, private means that other tests have zero decoder vectors on those positions. We can include the anchor by first keeping the private positions of the fresh tests against one another and then those of the anchor against them.

For the fresh tuple fix a group and choose $r$ private positions per member so that the collected output vectors are all independent, taking $`kr\le\delta d`$. At each member quotient by the span chosen so far. To witness one nonzero horizontal minor for the **same input map**, let its column number $a$ be the sum in $`W_g`$ of the unit vectors at position number $a$ chosen for each member. Every member reads just its own choice. To include the anchor when the fresh positions need not be private against it, first choose anchor positions independent modulo the collected fresh outputs. Add the corresponding unit vectors to these same input columns with a common scalar. This leaves all fresh readings unchanged. The coefficient of degree $r$ in a suitable concatenated minor is nonzero by the anchor choices. This proves (6) here on generic fixed inputs, using a cut which even precedes the choice of supports.

### Many independent changes

Fix one ordinary representative per group and all special choices. Refresh the other ordinary labels **one whole group at a time**. At each group a constant fraction of the independent positions in (14) can be erased by its fresh choices. This follows already by expectation from the constant lower bound on the probability of a hit. Choose the changes successively for any given decoder rule on all tests. Every erased position stays unavailable thereafter. For sufficiently small fixed $`\rho`$, select $r$ erased independent positions in each group.

In this case $`H_0=\bigoplus_g E_g`$ using one fixed representative and one changing owner in each group. One may exclude an additional fixed ordinary label from both presentations by freezing it as well, using the remaining $`q-3`$ ordinary labels in its group for erasures. To see a nonzero minor for (10), specialize the basis in each group to the selected unit positions of $`W_g`$. Choose one $D$ keeping the $r$ vectors in each step independent. The stack is block upper triangular with invertible diagonal blocks. This gives rank $`qr=\Theta(n)`$ on generic fixed planes. All conditions involve a finite set of paths, choices and tuples at each size. A basis change at the anchor preserves these ranks. The contrast between two block endpoints is the sum of the contrasts of the intervening single-label changes, so the longer path also works.

## Correlated changes and the choice of the initial directions

Keep all special choices fixed. On the tags, after omitting a winner, put the eligible rows in index order and take the first basis by successive linear independence. Use that basis for the tag differences, and a minimal subset of the other indicated rows for the nontag columns. This is an **inclusion-minimal** joint decoder. The chosen other rows vanish on the tags. No pair in the basis can be removed since the tag outputs are independent, and using only half of a pair is impossible by the residual identity. No smaller subset of the chosen other rows suffices, since pairs cancel on all ordinary labels and vanish on the remaining nontags. This argument does not assert minimum cardinality.

In a group, start with a common choice among the changing ordinary labels. Give them all the **same** new uniform bank and word. One fixed representative can keep its own choice. At most $`2N/K`$ positions change eligibility, although the marginal new choice at each changing label is uniform. Two ordered bases before and after a change of $z$ eligible rows differ in at most $z$ replacements. Indeed pass through the union of the lists. Adding a row can only keep or remove an old selected row, since the span of all earlier rows grows. There is at most one replacement per addition when full rank already holds. Reverse the additions from the other list.

The coefficient matrix expressing the fixed tag outputs in the chosen rows changes by rank at most $z$. To see this, view both sets of coefficients as rows indexed by output coordinates, extending them by zeros on the union of the two bases. Every difference belongs to the left kernel of the union's tag matrix, of dimension at most $z$. The pairing with the lower $`F_i`$ copies, a common cut of the physical positions, and restriction to any fixed input space cannot increase the rank. On $`W_g`$ all other terms vanish. Thus the change on **every common cut** of that group has rank $`O(m^{3/2})=o(d)`$ for this coordinated rule. The same estimate holds for changing a single ordinary label. A fresh independent completion gives a constant fraction of erased positions with failure probability $`\exp(-\Omega(q))`$ by (8). In that case the change has rank $`\Omega(d)`$ on $`W_g`$ on the canonical cut for any fresh decoder, since it retains those old independent columns. A generic fixed $`E_g`$ of sufficiently small proportional dimension retains the corresponding full rank for minimal choices.

Finally, the existential choice of the original directions is substantive. Fix any anchor and minimal decoder. At each group select $r$ independent old positions which can be erased together by changing only the nonrepresentative ordinary labels, as above. Use just those unit inputs of $`W_g`$ for **all** ordinary labels of the group. They satisfy (24) on the canonical cut with one common projection and basis adjustments. Make these erasures simultaneously. On those very inputs the new partial outputs are now **zero for every cut, every new decoder and every postcomposition**. Both lower rows are unavailable and both uppers are always unavailable. This does not contradict the generic choice in (3). It distinguishes an arbitrary previously certified set of directions from a choice made to survive many tests.

The example uses the special labels to make the pairs indispensable. A test confined to the ordinary columns alone could discard them. The conclusion concerns the joint model of all labels. Charging a further cost from resampling would have to constrain the remaining, separately affine, part of the recovery or otherwise use a condition that the example fails.
