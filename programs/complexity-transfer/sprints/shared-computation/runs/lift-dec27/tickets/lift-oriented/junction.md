# Separated groups of seven XOR sites suffice

**Candidate comparison on the same bare graph.** Allow the second direction at a designated set $T$ of sites. Put $`w=a\oplus b`$ there and $`w=ab`$ elsewhere. Both private bits are free everywhere and any violated input clause can be the output. Write $`\chi_K(T)`$ for the exact term count at side $n$. With $`d\ge5`$ and $`s=1+\lfloor(n-1)/d\rfloor`$ there is an explicit $T$ of size

```math
|T|=s(s+1)/2+3s(s-1)
```

whose connected components in the undirected parent-child graph have at most seven sites. For every field,

```math
\chi_K^\oplus(P_s)\le\chi_K(T)\le 4^{2n-1}. \qquad (1)
```

Consequently, using the [earlier bare XOR lower bound](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/result.md), for **every** fixed $d$ the order is $`2^{\Theta(n)}`$. The fraction of two-direction sites tends to $`7/d^2`$, arbitrarily small as a fixed constant. Components are separated by at least $`d-4`$ consecutive fully positive-product rows between successive logical layers. There is a shared covering DAG of order $`n^2`$ throughout, by keeping the current one and reading each child in succession with a constant number of private tests. At least one sink per label is forced by a terminating path.

## The junctions

Let $`r=n-1-d(s-1)`$. Send a logical site at row $t$ and position $i$ to the center at physical row $`r+dt`$ and position $`p=t+(d-2)i`$. Use its original private bits at this XOR site. Above the logical apex put ones on the left boundary in the first $r$ rows. Use positive products with constant factors for all such ones and for all blanks, which are zero. If $`r>0`$, the last boundary one can fail only on a missing logical apex. Otherwise the logical apex is the physical apex.

For each internal center with left and right logical children $`A,B`$, put the following sites in successive rows at offset $j$ below the center. A copy of a child means its exact XOR. For child $C$ let $`l_C=a_C(1-b_C)`$ and $`r_C=(1-a_C)b_C`$. These are legal positive products using separate private maps.

| Offset | Positions carrying $A$ | Positions carrying $B$ |
|---|---|---|
| $`1,2`$ | copy at $p$ | copy at $`p+j`$ |
| $`3\le j\le d-2`$ | $`l_A,r_A`$ at $`p,p+1`$ | $`r_B,l_B`$ at $`p+j-1,p+j`$ |
| $`d-1`$ | copy at $`p+1`$ | copy at $`p+d-2`$ |
| $d$ | child center at $`p+1`$ | child center at $`p+d-1`$ |

At offset one the two children of the center have the required XOR values, giving exactly the logical violation test. At offset two each copy has its two directed products as children. Either one suffices. They travel by increments zero on the left and one on the right until the last product row. There both reach the copy in the following row, which reaches its child center. Thus no intervening one can fail. The bottom centers are on the actual bottom row.

The spacing between neighboring parents is $`d-2`$. In the last product row only, the rightmost position of a group coincides with the leftmost of the next. Both prescribe **the same** $l$ of their common child, by the reversed order on the right. The shared lane can reach both receivers. Their entries at offset $d$ agree as well. All displayed positions lie in their physical rows and there are no other conflicts. The two possible receivers just above a center, that center and its four outgoing copies form the asserted groups. Distinct groups within a layer have no edges between them since $`d-2\ge3`$ and incoming and outgoing copies connect only to their own group. The count adds six XOR copies per internal site to the centers.

Every nonzero pulled-back term therefore has one fixed valid logical label. Pullback preserves rank one or kills the term. This proves the first inequality in (1). The second uses an unshared descent with at most $`2n-1`$ reads and at most four branches per read.

## Two letters in the generation function

The [CSLib generation construction](https://github.com/cslib-community/cslib-frontier/blob/ecb640a3bf8e210e62b3006eada19b56d81df349/CslibFrontier/Computability/Circuit/Monotone/Generation.lean) has one copy per letter at each vertex, one input rule per output letter and tuple of predecessor letters, and one exit bit per target letter. The [span program theorem at that revision](https://github.com/cslib-community/cslib-frontier/blob/ecb640a3bf8e210e62b3006eada19b56d81df349/CslibFrontier/Computability/Circuit/Monotone/GenerationSpan.lean), `two_pow_le_six_mul_spanProgramSize_generationFn_of_card_le`, assumes an alphabet of size at least sixteen. Here is a two-letter comparison on this fixed graph with a precise promise. The graph is directed from the children toward the apex for generation.

At each site generate letter $c$ if a rule enabled for $c$ uses a generated letter at each child. Accept if the apex generates a letter with an enabled exit. Use the following promise.

* At each site of $T$ exactly one letter is generated.
* Elsewhere zero is always generated, by fixing every output-zero rule to one. The other rules and exits are upward closed in every argument at a site outside $T$, ordering the letters zero then one. There is no order restriction on an argument from $T$.

The exact monotone span program size on this promise equals $`\chi_K(T)`$. Binary circuit gate counts and internal DAG counts also agree by the [same rectangle argument](fork.md#a-fixed-coordinate-on-every-whole-rectangle). To see the input maps, let $`A_v`$ be the singleton $`\{a_v\}`$ on $T$, and the letters at most $`a_v`$ elsewhere. Let $`B_v`$ be the singleton $`\{b_v\}`$ on $T$, and the letters at most $`1-b_v`$ elsewhere.

* Alice enables a variable rule exactly for output $`a_v`$ with every child argument equal to its $`a_u`$ on $T$ or at least $`a_u`$ otherwise. Apply the same argument test at the exit. With the fixed rules this generates exactly $`A_v`$ and accepts.
* Bob disables a rule exactly for output outside $`B_v`$ and arguments all belonging to the respective $`B_u`$. Disable the exits for $`B_o`$ at the apex. This generates precisely $`B_v`$ and rejects, since all child sets are nonempty.

A separating rule forces the designated site to disagree in the indicated game. Every child letter in the rule is both acceptable to Alice's argument test and in Bob's set, forcing no child disagreement. The same argument at an exit gives an apex-condition violation. Conversely a product-game rectangle admits one common choice of such letters. At a site of $T$ either mandated equality or mandated inequality fixes both private bits throughout the rectangle. At each remaining child with product zero choose letter zero if Alice is always zero, and one otherwise since Bob must then be always zero. The same choice works at an exit. A prescribed positive product forces both bits to one.

Finally, from any promised positive input choose $`a_v`$ to be its largest generated letter at each site. Alice's constructed input is coordinatewise below the given one by upward closure on the arguments with two available letters. For any promised negative input choose $`b_v`$ to encode its generated set as $`B_v`$. Bob's input is coordinatewise above it because no enabled rule from available arguments can give an unavailable output. Thus the oriented differences survive on all promised pairs as in the exact game proof. These two maps preserve every legal whole rectangle without any input-dependent relabelling.

At $`T=\varnothing`$ this is exactly [the upward game](fork.md). At $T$ all sites the lower bound holds even under the unique-letter promise, hence also for the total two-letter function. For the separated $T$ it holds even with zero copies always available outside those small groups. This is a consequence of (1) and the earlier XOR argument on a pyramid. It does not change the hypotheses of the cited general theorem.

## What is lost at the last junctions

Fixing Alice's bits on $T$ gives $`2^{|T|}`$ row classes. Inside each class one can simulate the XOR sites by the positive product with Alice one and Bob the XOR with the fixed bit. Padding the resulting identities by zeros on other rows shows $`\chi_K(T)\le 2^{|T|}\chi_K(\varnothing)`$. For this construction $`|T|`$ is quadratic in $s$. This loss consumes the entire lower bound. The [permuted-lane obstruction](alternation.md) rules out replacing all junctions by a polynomial enlargement that maintains local comparison cuts and its two path conditions. The unrestricted positive count stays open.

[Lean](Junction.lean) checks the two orientations, horizontal coordinates including the shared position, and local output implications. [The replay](junction.py) checks 4,368 local rule tuples, every possible answer on 337,284 pairs across source sides one through three, spacings five through thirteen and all offsets, and the geometry at side 24 for five spacings. The construction, global transfer, component bound and generation comparison are written proofs. Independent verification and priority remain open.
