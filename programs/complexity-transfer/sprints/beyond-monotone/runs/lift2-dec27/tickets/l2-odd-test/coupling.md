# One adverse law for erasures, affine constraints and short scans

**SUPPORT · circuit · hand obstruction and positive control.** This addresses a possible extension of [the residue test](residues.md) using general signed predictions. For every sufficiently large order one fixed complementary matrix has one law with the following properties.

1. For **every** partition into $`g\le b\le P^{1/6}`$ blocks, even arbitrary predictors using the entire complement of each erasure of $g$ blocks give $`\Gamma\le P^{-\Omega(g)}`$ in [equation (1)](residues.md#a-law-dependent-criterion-without-linearity-assumptions). There is no gate restriction on those predictors. The partition and predictions may depend on the law.
2. The [short scan obstruction](passes.md#the-restricted-class) holds simultaneously, including arbitrary affine constraints. Moreover the entire affine family of genuine expressions from $`o(P)`$ chosen samples has exponentially small containment advantage.
3. Every set of positions fails the positive summed margin in [the clipped-layer test](readout.md#a-computable-sufficient-condition).
4. With high probability $`O(\lg P)`$ independent witnesses expose enough bits for an $`O(P^2)`$ shared monotone circuit of advantage one.

The first item limits a **sufficient guarantee**. A monotone circuit built using the residue construction might reject in a profile even if a particular prediction made with clean signs accepts. The item gives no upper bound on the advantage of such a circuit using those additional rejections. The last item uses the **same** law. Thus no universal upper bound on shared gate advantage can be inferred from either failure.

## Constructing the law before the partition

Use the ordinary and complemented orientations of [the bilinear law](passes.md#two-restrictions-at-the-same-weight), now with $`m=\lfloor P/32\rfloor`$ and its matrix $C$ satisfying the same rank and nonzero column conditions. Keep the same $`2m+2`$ pairs as logical positions, including the anchor and filler. Use its $t$, $`\theta`$ and the $g$ dummy directions $`f_j`$, with $`F=\{t+\theta,f_1,\ldots,f_g\}`$. Write $A,B$ for the two independent uniform $m$-bit words, $`z=A^{\mathsf T}CB`$ and $`W_{\rm data}`$ for the indicated one-choice-per-pair word.

Replace the variable copies of the dummies by the following positions. Put $`r=\lfloor g/2\rfloor`$, $`k=\lfloor P^{1/3}\rfloor`$ and $`L=2rk`$. First describe $L$ roles organized as $r$ pairs of lists of length $k$. For each $i$,

* The first list uses $`k-1`$ private unit vectors and then their sum plus $`f_{2i-1}`$. Every choice of $`k-1`$ entries is a basis modulo the dummy directions. The sum of the list is $`f_{2i-1}`$.
* The second list consists of $k$ copies of $`f_{2i}`$.

If $g$ is odd include one more role for the last dummy. Write $`l=L+g-2r`$ for the number of roles. Their permutation and the following local permutations are independent of the data.

* For $`1\le j\le l`$ use five physical slots. They receive the two data labels for row bit $`A_j`$, the two labels for column bit $`B_j`$ and one reserve label. Use an independent uniform permutation of these five places in each group. Reserve labels are assigned by a uniform permutation $`\pi`$ of the $L$ list roles on the first $L$ reserve places. The leftover dummy, if present, goes in the last reserve place.
* For $`l\lt j\le m`$, give each data pair two slots and permute that pair uniformly and independently.
* Keep the fixed anchor pair and fixed filler pair unchanged.

For each of the $`T=4m+l`$ slots use a new unit $`e_s`$. Supply one ordinary variable at that slot with label $`e_s`$, and one helper variable labelled $`e_s+c`$ per possible assigned label $c$. For simplicity supply all $`4+l`$ options in a five-slot group even for a reserve role never assigned there, counting repeated labels separately. At a two-slot group supply the two options per slot. Enable just the helper of the assigned label in both words. These helpers are independent pivots. Modulo them, the ordinary slot variables have exactly the assigned labels. The data word takes the ordinary slots carrying its chosen signs. The permutations change the input bits, never the matrix.

Use $`p=P-2m-2-T-r(k-1)`$ more filler units, supplied once and enabled in both words. Pad with zero positions always disabled. This is possible since $`l\le m`$, $`p\ge0`$ and the number of variables before padding is

```math
 4+T+5l(4+l)+8(m-l)+p
 =P+6m+2+12l+5l^2-r(k-1)\le 2P+g
```

eventually. The original full matrix has rank $`P+d`$, and $`F,t`$ are independent. For example the ordinary slots recover all the helper offsets by addition, and the designated columns together with the data and fillers supply all remaining directions.

For a given data word and permutation, use the following two words with the data and common choices above.

* $W$ uses all but one slot in each first list, with the missing index uniform independently for each list. It takes no second-list slot and no odd leftover dummy.
* $Y$ uses every first-list slot, one independent uniform slot from each second list, and the leftover dummy when present.

Then $`W\subseteq Y`$ at fixed data regardless of the chosen indices. At $`z=0`$, $W$ is an independent positive endpoint of size $P$ containing an expression of $t$ using the selected data labels, their helpers and the first anchor. At $`z=1`$, $Y$ is independent of size $`P+g`$ and spans the hyperplane through $F$ missing $t$. Indeed after contraction the added roles supply all the private directions and, in the second case only, every dummy. In the quotient the normal in the second case is the data normal extended by zero on the private directions. Before contraction, its value on each slot unit equals its value on the assigned label, as it must vanish on the corresponding enabled helper.

Use [orthogonal augmentation](exposure.md#an-admissible-law-with-scattered-relevant-positions) once on this fixed list. Take the equal mixture of $`E(W)`$ conditional on zero parity and $`\overline{E(Y)}`$ conditional on one parity. All permutations and index choices have the stipulated independent laws given either orientation.

## Matching the two distributions after the partition is chosen

Fix any permitted partition. Couple a draw $X$ of the law to a draw $N$ of its complemented law. We will show that except with probability $`P^{-\Omega(g)}`$ they differ only within at most $g$ blocks. This coupling is used for expectations and can change which positive is paired with which negative.

First couple $`E(W)`$ at parity zero to $`E(Y)`$ at parity one. The two data words can have equal $A$ and differ at exactly one $B$ bit except with probability $`2\delta/(1+\delta)`$, where $`\delta=2^{-\mathrm{rank}(C)}`$. Indeed at odd parity $A$ is uniform outside $`\ker C^{\mathsf T}`$. At even parity its conditional law outside the kernel is identical, and the exceptional mass is exactly the stated quantity. When the rows agree and are outside, flip the first bit at which $`C^{\mathsf T}A`$ is nonzero. This bijects the two conditional classes of $B$. The data discrepancy is then confined to two physical positions.

Use the same permutations on both sides. Fix all local permutations first. Among the $L$ ordinary positions now allocated to the permuted reserve lists the distribution of block labels is some fixed probability vector $u$ on $b$ blocks, possibly with zeros. For each of the $`2r`$ lists the empirical distribution of its $k$ block labels is within total variation $`\epsilon=P^{-1/24}`$ of $u$, simultaneously, except with probability at most

```math
 4r\,2^b\exp(-2k\epsilon^2)=\exp(-\Omega(P^{1/4})) .
```

For each subset of blocks apply the [sampling without replacement inequality](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf#page=16) to its indicator and take a union bound. Here $`k\epsilon^2`$ has order $`P^{1/4}`$ and $`b\le P^{1/6}`$. No joint independence among the lists is assumed.

Condition on a good permutation. In pair $i$ couple the uniform missing first-list slot on the ordinary side with the uniform chosen second-list slot on the other side. Match their block labels with probability at least $`1-2\epsilon`$ by taking the common mass of the two empirical distributions first, then pair the remaining masses arbitrarily. Given each label choose a uniform slot bearing it on that side. These couplings are independent across pairs conditional on the permutation, so they preserve each required product marginal. The probability of fewer than two matches is at most $`(r+1)(2\epsilon)^{r-1}=P^{-\Omega(g)}`$. On bad permutations one can use independent index choices.

The ordinary slot differences, together with the possible extra dummy, total exactly $g$ positions, plus the two data positions. Two matches already reduce the total number of affected **blocks** to at most $g$. Helpers, fillers and the augmentation constants agree. The exceptional probabilities together are $`P^{-\Omega(g)}`$. For the other orientation complement both coupled words and exchange their roles, preserving the set of differences. Mixing the two couplings gives exactly the desired marginals.

If all predictions pass on $X$, on a successful coupling choose $J$ containing all affected blocks. The same $`Q_J`$ must pass on $N$ because its entire observation is identical. This proves item 1 by taking expectations. In fact the coupling directly bounds the difference between the all-erasure success event and the any-erasure acceptance event for **any** such family of predictors. It also applies with larger sets covering all $g$-block erasures.

## The same positions and gates

For item 2, in the proof of [the scan bound](passes.md#why-the-bound-holds) fix all auxiliary randomness first, independently of $A,B$. At the same data, the inclusion $`W\subseteq Y`$ still gives the two $H$-word restrictions. On each, every nondatum is constant. The same correlation bound holds conditionally whenever the restricted tests have the stated descriptions for each such fixing. In particular this applies to simultaneous equations with a shared count band. Averaging gives the same unconditional estimate. Also the first-orientation expression identifies $A$ from the chosen row signs. The second identifies $B$ from the opposite column signs since the normal is one on $`\theta`$. Either conditional string has atom mass at most $`2^{1-m}/(1-\delta)`$. Thus affine banks from $s$ chosen witnesses have advantage at most $`2^{s-m}/(1-\delta)`$ by the [complete expression argument](readout.md#the-two-failures).

For item 3, use the [fractional assignment criterion](readout.md#what-would-defeat-the-summed-criterion). All helpers, padding positions, augmentation constants, fixed pairs and further fillers have inclusion probability one half after mixing orientations. The ungrouped two-slot pairs also have that probability by their local permutations. In each of the first $L$ five-slot groups, two ordinary slots are selected for data, and the reserve position is selected with probability $`(k-1)/(2k)`$ on $W$ and $`(k+1)/(2k)`$ on $Y$. After permutation and mixing, each ordinary slot there has deficit $`1/(5k)`$. In the leftover five-slot group if present the deficit is $`1/5`$. To allocate each sample's mass, choose a uniform group among the first $L$. At even parity use the ordinary slot with the selected **row** sign there. At odd parity use the slot with the **opposite column** sign. These always belong to the true expression by the pivot and normal calculations, respectively. By local permutation the load per ordinary slot is $`1/(5L)\le1/(5k)`$. This proves the failure of the summed criterion for every set.

Finally recover the labelled signs using only the sampled union. In the first orientation each data sign belongs to the unpermuted expression with probability at least $`1/32`$ including the mixture weight, by [the original exposure calculation](passes.md#joint-computation-on-the-same-law). Independently it goes to each of its candidate slots with probability at least $`1/5`$. Whenever used there, the corresponding helper and the ordinary slot are **both** in the expression, since that private unit has to cancel. At most $`20m`$ such slot and sign combinations are needed, plus the two unchanged anchors exposed in their respective orientations. Thus $`\lceil320\ln(20m+2)\rceil`$ samples suffice except with probability at most $`1/(20m+2)`$.

For the ordinary orientation recover one logical sign by an OR over its at most five slots of the AND of the slot bit and the helper assigning that sign. In the complemented orientation an AND of the corresponding ORs gives the complemented logical sign, since all helpers except the assigned one are now high. This costs at most nine gates per sign per orientation. Feed the result to [the two-sign bilinear circuit](passes.md#joint-computation-on-the-same-law), swapping signs in the complemented orientation. Charge at most $`16m^2+72m+3`$ gates for the whole joint readout. No circuit for recovering the rest of the permutation is required. Every comparison is on the same law.