# Reassign the products before computing the carry

**Countertest at linear length.** Fix the [moving-pair experiment](../l3-moving-groups/switches.md) of `5572afc5622c307dbfaf41ac55563b3a6502f38a`. Retain every layout, choice of active products, paired positions, order, direction and label setting there. Do not require recovery of the named slots. There is a **single** replacement bank whose individual cuts have just one possible record, even as a tuple over all those cuts, on this whole union of positive and negative supports. No zero-probability exceptions or choices of placements after seeing a word are needed. The cut for a bit is on its own cone. Count tables and the signed final decision have no small-record promise.

The [earlier moving correction](../l3-moving-groups/switches.md#install-the-adverse-sequence-on-the-graph) needed many records for one specified intermediate function. With arbitrary partners the earlier [carry](../l3-moving-groups/carry.md#arbitrarily-moving-partners) either used longer lists, permitted a growing count record or required power sparsity for constant records. Here even a full list of $`\Theta(P/\ell)`$ changing products can be accommodated. The key is to fix the **cut of every gate** first but let the circuit decide which product is sent to which slot. A slot leaves some sites unconstrained. This permits a matching which keeps both rails local at every use.

## Conditions and price

Keep the [ordered comparison](../l3-moving-groups/conflicts.md), including $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$ and the fixed ordered split Lift2 graph with its first-core singleton charge. Use the same positive band flags, positive all-mark evaluator $F$, legal paired labels and unmarked processing as in [the full-band construction](../l3-moving-groups/redesign.md#what-the-construction-needs). In particular on that band the unmarked input $u$ determines the pairs and products with both polarities available to the positive computation. There are $`n=\Theta(P)`$ marked bits. The legal answer is the XOR of products of literals and a possible unmarked bit. Assume the following.

* Total literal incidence is $`O(P)`$. The band and parsing cost $`O(P^4)`$, including $F$ correct on promised inputs of the band even with illegal marks. All constants, including the one in the incidence bound, are fixed.
* Fix any bounded-degree graph on the marks before the input. It can be empty. In each product all but at most $`C\ell`$ distinct label pairs are edges of this graph, for any fixed $C$. Those exceptions may be **any** pairs. A product may have arbitrary length. Each marked position occurs in exceptional pairs in at most $`P^\gamma`$ products for fixed $`0\le\gamma\lt1/2`$. The physical forests use $`\gamma=0`$. Repeated literals within a product do not create extra exceptions.
* Only the two signs of the residual decision are required. Use any old ordered bank of length $T$, interval packing $R$ and **joint** positive size $s$. An old bank can have arbitrary shared gates, locations and leakage.

Then the new bank satisfies

```math
 T'=2T+O(P/\ell),\qquad R'\le 2R+O(P/\ell),\qquad
 s'\le 2s+O(P^5).                                                     \qquad (1)
```

Each positive output has a fixed cut with both sides containing at least $`\eta n`$ marks, for some constant $`\eta\gt0`$ depending on the stated class. This claim does not prescribe near-bisection. Even choosing **different** legal settings and histories at different output cuts gives just one joint tuple of crossing records. The values of local outputs can vary. The physical decisions below still compute the entire answer on both full closures.

## A fixed family of eligible slots

First reserve the short products of at most $`\lfloor\ell/8\rfloor`$ factors. The [kernel construction](../l3-moving-groups/redesign.md#reproducing-a-bit-without-knowing-its-interactions) gives their combined parity with $`K_0=O(P^{1/4})`$ positive local bits, allowing mobile pairs. Briefly, color all marks evenly in binary dimension $`2\lfloor\ell/8\rfloor+1`$. Keep labels with both endpoints annihilated by a nonzero functional, setting the others to zero in the short evaluator. Each binary monomial in logical labels has an odd number of retaining functionals because its endpoints have smaller rank than the dimension. This works also for reversed literals by expanding in logical labels. Each computation uses only the retained pairs, all of $u$ and constants. Include the unmarked flip here.

Pad the remaining list to at most $`m=\lceil c_0P/\ell\rceil`$ long terms with a sufficient fixed $`c_0`$. Take $`b=\lceil\sqrt{2m}\rceil`$ and use **all** $`b^2`$ slots $`i=(i_1,i_2)\in[b]^2`$. Reserve a fixed independent set of linearly many marks in the bounded-degree graph by greedy deletion. Split this set into two equal parts up to rounding, called rows one and two. At a mark $z$ of row $r$, for each letter $`a\in[b]`$, draw a demand $`d(z,a)`$ independently. Give each of zero and one probability $`\tau/2`$, and give a star probability $`1-\tau`$. Use star everywhere outside these rows. A star imposes no condition. The demand of slot $i$ at $z$ is the entry for $`i_r`$ on its row.

A slot is eligible for a term when no label pair in it has opposite nonstar demands. For an eligible slot assign each literal to the demanded partial if either endpoint makes a demand, and to partial zero if neither does. In particular a reversed literal causes no difficulty. A bounded-degree edge cannot cause a clash. For $`s_0\le C\ell`$ other distinct pairs the chance of eligibility at a specified slot is at least

```math
            (1-\tau^2/2)^{s_0}\ \ge\ P^{-\alpha}
            \quad\text{with}\quad 0\lt\alpha\lt 1/2-\gamma .          \qquad (2)
```

Indeed the distinct logical pairs are disjoint and the demands independent at their endpoints. Choose the constant $`\tau\gt0`$ small enough for (2), before fixing the array. This is a nonuniform existence argument with zero error after fixing it.

**Every allowed family can be assigned simultaneously.** Consider a proposed violation of Hall's condition on $h$ terms with $`1\le h\le m`$. Name a set of $h-1$ slots containing all their choices. Outside it at least half the grid remains. Greedily choose slots with both first letters distinct and second letters distinct, deleting at most $2b$ cells per choice. This gives at least $`b/4`$ slots. Within one term their eligibility tests are independent, since they use distinct letters on either row.

Among the $h$ terms greedily keep a subfamily with disjoint exceptional endpoint sets. Its size is at least $`h/(1+2C\ell P^\gamma)`$ since taking a term excludes at most that denominator many, itself included. Only exceptional pairs matter. Across this subfamily all the retained tests are independent. Consequently the probability of this obstruction is at most

```math
         \exp\left(-\frac{h\, b P^{-\alpha}}{4(1+2C\ell P^\gamma)}\right).
```

For each $h$ there are at most $`2^{O(h\ell^2)}`$ proposals, specifying only the exceptional pairs per term and the forbidden list of slots. No factor for all bounded-degree edges, signs, names or unmarked programs occurs. The coefficient of $h$ in the negative exponent grows faster than $`\ell^2`$. The sum over all $h$ tends to zero. This proves the Hall condition at once for **all** admissible families. Empty requests and identical harmless terms are included.

**All placements have room.** For each row and distinct letters $`a,a'`$ every specified two nonstar values occur on a common set of at least $`\eta n`$ positions, simultaneously. Each position in the row realizes the two demands with probability $`\tau^2/4`$. The variance of the count is at most its mean, so failure to reach half its mean costs $O(1/n)$ per test. There are $`O(b^2)=O(P/\ell)`$ tests. With probability tending to one this and Hall hold together. Fix one such array permanently. One-letter demands have at least the same supply. Use a fixed subset of the indicated positions of size $`\lceil\eta n\rceil`$ for each remote side, decreasing $`\eta`$ if needed.

## One physical matching and one carry

Compute the eligibility table on the band from $u$ and this fixed array. For example enumerate the possible term, slot and two endpoints, taking an OR of the forbidden pair occurrences. This costs $`O(P^4)`$ gates. Run deterministic augmentations to assign the active terms injectively. In the graph of eligible edges, direct unmatched edges toward slots and matched edges toward terms. Start at the next unassigned term. If no free slot is reachable, every neighbor of the reached terms is reached and matched to a reached term other than the start, violating Hall. Flip an alternating path to a free slot. Ties can always use the first choice in a fixed order.

For a size bound, one search on $O(P)$ vertices uses $O(P)$ rounds of extending reachability one step, fixing the first predecessor at first discovery. Use prefix ORs and the two polarities of reachability in each round. The predecessor array and backtracking the path from one free endpoint also fit $`O(P^3)`$ gates per augmentation. There are $O(P)$ augmentations. This includes padding, edge updates and all tie breaking. Positive simulation with both polarities on the band costs $`O(P^4)`$. All these gates can be shared across every cut since all of $u$ is local in each. This assignment is independent of the label values and of every subsequent history. No oracle for a matching is supplied to any gate.

Compute the ANDs $`x_{i0},x_{i1}`$ of the literals given to each partial, with empty AND one. For a vacant slot use two zeros. Each AND and its opposite on legal inputs use only the local true and false rails. For the cut of a partial $`x_{i\alpha}`$, omit a fixed set demanding $`1-\alpha`$ in the first row for its first letter. For a mixed product from slots $`i\lt j`$ take their first differing digit $r$, letters $`a=i_r\lt a'=j_r`$ and selected partials $`\alpha,\beta`$. Group by these five data. All partials, **including their false rails**, in this group omit the common set in row $r$ demanding $`1-\alpha,1-\beta`$ at $`a,a'`$. Compute the parity $`c_g`$ of the group's mixed products by dual-rail gates. There are at most $`4b(b-1)`$ groups.

The assignments are computed by multiplexing from unmarked indicators. For a given partial physically omit **every** input with an incompatible demand, even if a gate masking it would be zero on the band. This guarantees that a single copy of each partial with its opposite can also serve all its group gates. For a group gate every predecessor cone then uses only marks outside its remote set. There are no varying crossings hidden by the multiplexing. For instance even materializing per-slot and endpoint indicators by disjoining over terms costs $`O(P^4)`$ and the mixed pairs themselves cost $`O(P^2)`$. Allowing the earlier mask evaluators and full-band checks, $`O(P^5)`$ is sufficient.

Let $`p_0`$ be the count of short bits and $`N=\sum_{i,\alpha}x_{i\alpha}`$. The [same binary carry identity](../l3-moving-groups/carry.md#the-second-digit) now reads

```math
 p=N+2\left(p_0+\sum_g c_g\right),\qquad
 \left\lfloor p/2\right\rfloor\bmod2
       =\left(p_0+\sum_i x_{i0}x_{i1}\right)\bmod2.                  \qquad (3)
```

Indeed the parity of the unordered pairs among $N$ ones gives its second bit. Every mixed pair occurs once more in the correction sum. The surviving within-slot products give precisely the original products, in whatever order was found. This needs $`K=O(P/\ell)`$ slots with repetitions. There is no promise on which term wins, which partial first fails, or which corrections of the **old** grid agree with the new ones.

## Leaving both full closures intact

Use [the positive mask and digit calculation](../l3-moving-groups/redesign.md#illegal-permissions-without-a-multiplication-of-lengths) with $p$ in (3) and this $K$. To recall why no off-support failure occurs, split marks into four equal classes up to rounding. Assign each pair or unused site to one of the six two-class unions containing it. In each union test the lower condition of at least one mark per assigned pair, and the upper violation of a double or any assigned unused mark. Write $`l,w`$ for the respective numbers of true tests. Use a copy of $F$ OR-masked by each lower condition and one AND-masked by each upper violation. Apply the operation to every raw input of the copy and again to its output. Their sum $t$ satisfies

```math
                   t=l+(6-l+w)F.
```

Use the diagonal integer $`D=(K+1)(13(7l+w)+t)+p`$. Its digits recover $`l,w,t`$. At $`l=6,w=0`$ use (3), otherwise $t$ determines $F$. On legal inputs each union check is constant and every remote raw input is masked before crossing back. In particular the remote computation can receive a check, but the actual return as well as the check is included. Every masked copy has constant record there.

Let the unmarked lower and upper flags be $`L_0,U_0`$ with $`U_0\le L_0`$. On the band they equal one and zero. Use the same outer masking at inputs and outputs of the entire old shared bank, once by OR with $`L_0`$, once by AND with $`U_0`$. Gate the $`M=O(K+1)`$ diagonal slots by $`U_0\lor(L_0\land H)`$ for each bit $H$. Include both flags once on the diagonal. If the old scores were $`a,b'`$, the new ranges are

| Flags | First score | Second score |
|---|---|---|
| Both off | $a$ | $`b'`$ |
| Lower only | $`T+1+D`$ | $`T+1+D`$ |
| Both on | $`T+2+M+a`$ | $`T+2+M+b'`$ |

The ranges are strictly separated. Shift each old hitting set in its own range, hit every increment in the central range and include the first level of each later range. This gives $`R'\le2R+M+2`$ and length $`2T+M+2`$. The original ordered implication holds on the required residual signs throughout. Each pair remains positive with its second bit at most its first on the entire cube. All raw marks are placed just once per cut. In the two old copies use the whole old shared circuit on the local side, with remote raw inputs individually masked before crossing. Both sets of records are fixed on the band, whatever the old computation. This proves (1), including the joint support assertion. It does not assert positive hits on that band.

For the [actual installation](../l3-moving-groups/switches.md#install-the-adverse-sequence-on-the-graph), the fixed graph of allowed short transfers can be the socket edges. There are only two nonlocal exceptions per term. Even treating **all** its pairs as exceptions works. The same proof includes all bounded-block trees of [the earlier law](../l3-moving-groups/law.md#installation) by adding cliques within the fixed bounded blocks. For their union use the same tags distinguishing the two syntaxes and the common unmarked weight, or the union of their syntax predicates when the program already distinguishes them. Validate all instructions including controls on that weight by [the earlier positive simulation](../l3-moving-groups/redesign.md#checking-the-two-installations). The all-mark two-state relation and parity convolution include absent and doubled switches. No change to a split tree, permission, order, matching, requested output or charge is necessary. More abstract admissible lists here do not imply a physical realization of every such list.
