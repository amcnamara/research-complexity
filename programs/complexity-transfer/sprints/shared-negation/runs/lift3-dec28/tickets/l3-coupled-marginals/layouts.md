# Exponentially many hard layouts at one coupled region

**Candidate hand argument.** Use [the circuit with moving components](moving.md) at `3d83b1bf44fffae6a0574ee61e6fc02b9f5e9875`, [the fixed comparison](quotient.md) and all three lower premises specified there. The physical installation, long stem, upper mask, lower stars and first-core charge stay fixed. We now choose the circuit **before** a family of $`2^{\Omega(P)}`$ distinct unions of hard interiors, all meeting one common linear component of the unreleased graph. The new test permits this freedom even with substantial linear hardness still under every reached top. At $X=1$ it rules out any growing prefix gain on these layouts for $`2^j=O(P/\ell)`$.

## Geometry and the cost of keeping a reserve

Write $`t=\lceil C X\ell\rceil`$, $`X\ge1`$, $`G=1+\log_2 X=o(\ell)`$. Use the skeleton of order $`n=\Theta(P)`$, maximum degree $`\Delta`$ and expansion $h$. Pack $`M_0=\lfloor c n/t\rfloor`$ disjoint expanding induced sets of size $t$ as in [the contact argument](giant.md#contacts-at-the-given-order), with small fixed $`c\gt0`$. The complement has a giant on more than half the owners and at least $`hM_0t`$ links from that giant to the packed sets.

Choose another small constant $`\tau\gt0`$. Traverse a spanning tree of the giant both ways and split the walk into at most $`3/\tau`$ consecutive segments of at most $`\lfloor \tau n\rfloor`$ vertices each, eventually. Assign each counted link to the first visit of its giant endpoint. Some segment accounts for at least $`\tau hM_0t/3`$ links. Keep its vertex set $U$, connected, of size at most $`\tau n`$ and at least $`\tau hM_0t/(3\Delta)=\Omega(P)`$. A constant fraction of the packed sets each have at least $`\eta t`$ **distinct owners** adjacent to $U$, for a fixed $`\eta\gt0`$. Indeed the sum of such counts is at least $`\tau h M_0t/(3\Delta)`$ and each term is at most $t$. Take $`\eta=\tau h/(6\Delta)`$.

Select $`M=\Theta(P/t)`$ such sets for trials. This can leave another $M$ disjoint packed sets available for probes. All of $U$ and the packed sets combined occupy at most $`(\tau+c)n`$ owners. Let $`E_*`$ be every logical edge touching their sockets, including internal cycle edges. For the [linear comparison](../l3-row-mass/residual.md#one-row-law-against-any-separator) at `67c65048fed2cfd182a1e30068242c379554c600`, fix $`a=\lfloor a_0P\rfloor`$ sufficiently small that its full-alphabet lower bound exceeds $`2^{8a}`$. Choose $`c,\tau`$ sufficiently small that

```math
 d_*=|E_*|\log_2 q\le a .
```

The constants need only be positive, and are all independent of $X$. This smaller connected $U$ replaces the whole complementary giant in the earlier contact example. In particular charging its edge symbols does not consume the entire hardness budget.

## Movable hard interiors

For each trial set of size $t$, delete any $`d=\lfloor\delta t\rfloor`$ owners for sufficiently small fixed $`\delta\gt0`$. The remaining induced graph has a unique component $W$ larger than $t/2$ by the same summed-cut argument. The other components together have at most $`\Delta d/h`$ vertices. Thus at most $`K_d d`$ owners are lost including the deletion, with $`K_d=1+\Delta/h`$. Any cut of $W$ with both shores at least $`|W|/3`$ crosses at least

```math
 h|W|/3-\Delta d=\Omega(t)
```

internal links, by considering its original smaller shore and subtracting the links to deleted owners. The number of distinct possible $W$ is at least

```math
 \binom td\big/\binom{\lfloor K_d d\rfloor}{d}
 \ \ge\ (1/(K_d\delta))^d
 =2^{\Omega(t)}.
```

Indeed the deleted owners must be missing from $W$. Multiplying the individual ratios of the falling factorials gives the inequality. Take $`K_d\delta\lt\min(1/4,\eta/8)`$.

Use a fixed bag of $`b=\lfloor\ell\rfloor`$ distinct contact owners per trial, reducing $b$ to $`\lfloor\eta t\rfloor`$ if needed. For a uniform bag from the available contacts the expected proportion missing from any one $W$ is at most $`K_d\delta/\eta\lt1/8`$. Therefore some **one** bag meets at least half of the distinct $W$ in at least half its sites. Keep those choices. This reasoning is nonuniform and occurs before input evaluation. Connect the disjoint bags by a path to form the tree in the construction. Their union is $D$. There are still $`2^{\Omega(Mt)}=2^{\Omega(P)}`$ distinct retained unions. In particular no common list of selected trial interiors needs to be decoded.

Each surviving connected $W$ keeps the [full-alphabet middle-cut comparison](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. In detail, let $`l_0`$ be the fixed socket-cycle length. If a middle cut in its socket graph has $z$ crossing edges, at most $z/2$ owner cycles split. Rounding each cycle to one representative puts at least $`|W|/3-z/2`$ owners on either side. At most $`(1+\Delta/2)z`$ skeleton edges of $W$ cross after rounding. Hence

```math
 (1+(\Delta+h)/2)z\ge h|W|/3-\Delta d.
```

Use this bound, rather than assuming that $W$ has the original expansion at every smaller scale. The net catalogue need cover only the original packed set of size $t$. Increase $C$ to give hardness above $`P^{e+20}`$ for the constant $e$ of the old local column tests in [the retained comparison](giant.md#the-strengthened-disagreement-and-hard-comparisons). This uses exactly the original lifting and connected rational degree premises at alphabet $q$.

## One common choice of colors

Use a single color, namely the first digit on links incident to $U$, and color zero on all other coordinates. Use the first-digit socket equations on $U$ with any prescribed local right sides. On the side **outside** $U$ use these rules.

* On $W$ take arbitrary internal tuple permissions. On a link to $U$ pad by symbol zero except at chosen contacts in the bag inside $W$. For each chosen site use one designated link to $U$ and pad its tuples by two fixed symbols according to a binary function of the retained tuple as in [the global equation](giant.md#how-the-trials-enter-the-parity). This function may be chosen separately after the circuit is fixed. Each site is in a different owner. In particular a cycle-label digit can be exposed at each selected site.
* On all other links leaving $W$, repeat each permission over **all** labels at that end. A socket has only one link, so these two padding rules cannot conflict. Nontrial owners outside $U$ have all permissions high subject to using symbol zero at links into $U$. Optional probe pieces below will have the same boundary conventions with no active contacts.

Every coherent row in the trial extends its prescribed contact digits. At other cut ends odd vectors with any requested marginal can be supplied by repetition. Summing supported coefficients over omitted coordinates proves the converse. Thus the one coupled condition is still (4) in [the contact construction](giant.md), with $`S_i`$ now the attainable sum of the chosen contact digits in trial $i$. The trial's internal permissions can force arbitrary dependence among these digits. In particular one cannot replace this sum set by the sum of the separately projected sets.

At a positive input the transfer graph connects all first-digit-one coordinates at links incident to $U$ via the moves on $U$ alone. Their remaining coordinates reach the dummy. On any other link leaving a trial, a permitted internal tuple exists at the cut socket. Two of its repetitions give the elementary change from any specified symbol to zero, holding the cycle coordinates fixed. Thus that link is mobile too. Edges between unused owners are mobile by the same reasoning. Nonmobile components lie inside individual trial sets or are singletons. All nonzero syndrome choices outside $D$ are fixed by the socket parities in $U$ or by the padding rules. This proves conditions 1–3 in [the moving test](moving.md#a-tree-of-possible-sites), with one bag per potential interior irrespective of its shape or actual contacts. It also works if some additional permissions are changed within the pieces, provided those same conditions and the physical guards hold.

The old release test still fails on $U$, including every larger catalogue of subpolynomial maximum set size. Each indicated contact to $U$ also lies in this same unreleased component. Its exterior endpoint uses at most two symbols and the interior endpoint cannot change first-digit parity independently. No conclusion requires all internal edges of a hard trial to be unreleased. This distinguishes the coupling responsible for the decision from a collection of independent internal comparisons.

For the old logarithmic catalogue, feasible trials and the retained columns satisfy $J$ as in [the contact proof](giant.md#the-strengthened-disagreement-and-hard-comparisons). Local witnesses on intersections can also be extended across repeated links. Every such setting with the core template belongs to $Z'$. The full coupled function is sensitive to changing any one designated trial bit if all other trials have fixed row choices. To obtain a **product restriction**, choose one trial to remain at top and give it one contact exposing a free cycle digit. It can absorb either required parity. The other $M-1$ trials then form a positive-wire product of hard comparisons, including every designated completion.

## A counterexample to using only single-site tables

Pick two contacts in one retained $W$, with one selected link each. Join the selected trial sockets by a simple path inside its connected socket graph. At internal sockets allow just pairs with equal digits on the two path edges. At the two endpoints use the path digit for padding the contact. All off-path retained labels are zero. On the path use just symbol zero and a fixed symbol of first digit one. Repeat across the other omitted links as above. Odd coefficients force a common path digit, and either digit works. All other contacts elsewhere can be set to zero.

With total right side one in $U$, this is negative by (4). It is still in $Z'$, since a proper regional check can send the unmatched parity out of $U$. Both contacts separately admit both digits even on the full trial. Along the interior path a nonzero symbol other than the two used is missing at **both** ends, so links of the path have coordinates trapped away from the dummy. In particular the two sites can belong to one nonmobile component. Individual tables allow the false choice $01$. A joint table on the bag using a catalogue set containing the trial sees only $00,11$. When checking this last statement even on a catalogue set that omits $U$, equality on the nonmobile path links is retained and the same conclusion holds. Here the false verdict results directly from discarding the correlation.

## Conditional suppression and baseline

With $r=1$ and disjoint bags the added price of [the full route](moving.md#one-physical-circuit) is $`O(P^{9/2}+k)`$ and two initial NOTs in addition to the larger of the source count $k$ and $`k_0=\ell-L+\log_2 G+O(1)`$. Literal cap slack $`P^5`$ suffices for logarithmic $k$. The score bound holds for **every** path on these positive images after arbitrary choice of the interiors. The branch requires no assumption about the negative witnesses. This is a decision-only implementation at the cap using the reviewed full source, and a conditional implementation preserving $`2^k=o(P)`$ with the stated slack. It suppresses the halfway count at $`G=o(\sqrt\ell)`$ and the endpoint at $`G=o(\ell)`$ for the indicated short depths. On the full promise no universal gain follows.
