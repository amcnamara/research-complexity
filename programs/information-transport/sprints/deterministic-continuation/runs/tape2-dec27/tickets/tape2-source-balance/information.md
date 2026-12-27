# What an ordered list of advances can reveal

The [checking readers](balance.md#two-readers-that-check-alternate-slabs) permit two measurements on the **specified planted law**. One measures information per trip, including the cost of physically making it. The other tests [the sufficient condition (4)](conditional.md#input-information) directly on tiles carrying data. No assumed incompressibility of arbitrary crossing sequences is needed.

## Relative counts on a gap edge

Take one complete pair of consecutive slabs used by a checker. Fix one row of the data slab. In each of its chunks at most $`2dQ/a`$ positions use coordinates appearing anywhere else in these two slabs. Indeed, there are $`2U/Q=2Q/a`$ chunks and distinct ones share at most $d$ positions. Call a position of the row private here if its coordinate occurs just once in the two slabs. The number of private positions is at least

```math
(1-2d/a)H\ge 31H/32 .
```

Reveal every seed bit except these private bits. This gives the whole following slab, all other rows here and all nonprivate positions. It does **not** reveal other copies of the private bits outside the pair. The remaining bits are independent and fair. For $e=0$ in [equation (1)](balance.md#two-readers-that-check-alternate-slabs), the sums are the bitwise parity of the rows, recovering the missing row when the other rows are fixed. Consequently the cursor list at just one internal gap edge, even given all this side information, has maximum point probability at most $`2^{-31H/32}`$.

In fact give the start and end of **every** window and the head path. For the read implementation with prescribed displacements these are fixed. The outward cursor in each window can be specified relative to its start, or recovered by adding up the advances since the previous anchored visit. The return adds just one. The lower bound holds for the exact sorted counts as well as absolute positions. Each window has only $`R=2^{\lfloor q/4\rfloor}`$ positions, far shorter than a chunk.

Even granting the crossing states, exposed symbols, flags and $O(n)$ header bits on this edge, there are only $`2^{O(m+n)}`$ such additional labels at a fixed reader. For $p$ constant or $`p\le\sqrt q`$, $`m=\Theta_\mu(pK)=o(H)`$. For any fixed decoder the chance of exact reconstruction using fewer than $H/2$ further bits is at most

```math
2^{O(m+n)+H/2+1-31H/32}=2^{-\Omega(H)} .
```

This counting bound also applies to an adaptive choice among $`2^{O(n)}`$ edge identities, by including the identity. For fixed $g,p$ it requires order $`H/m=\Theta_\mu(n)`$ bits on average per excursion. The literal cost is $O(n)$ each. Each trip costs order $gD$ moves. The disjoint trips in all these pairs cost order $BgpK$ on **one** execution. Even a bound based on amortizing all of them must allow [the subbudget in (2)](balance.md#choosing-parameters-before-the-machines-are-tested). This is a statement about exact local descriptions. A joint code reusing information from other pairs, for instance a seed, faces a different test.

## Failure on tiles that consume data

A gap edge may never consume any input itself. To exclude an explanation based only on idle tiles, take either checking reader at its own fixed index $i$ in [the padded list](conditional.md#observations). Use the growing schedule at $t=Q$ on all large even exponents. The argument also works on each fixed-parameter progression of the cycling schedule. On all inputs the complete read fits before $`P_i`$ moves. Use the selected shift and include the marker work prescribed by the stop.

**Claim.** For each fixed $`0\lt\delta\lt1/4`$, outside mass $`2^{-\Omega_{i,\delta}(H)}`$, at least $`(1/2-\delta)B`$ data advances at this checker occur on tiles with input interval information $`\Omega_{i,\delta}(H)`$ **given the port record**. This forces (4) for each checker. In contrast the separating reader can use the same input schedule on every full-length draw and never satisfies (4).

Here are details accounting for the selection of the shift and of the records.

* Use the implementation with equal consecutive slots of length $`\lambda=\Theta(Kq)`$ for the columns, including scratch, the near buffers and padding. Reserve the same length even for the padded final column. The complete array has length $`J\lambda=\Theta(U)`$. Each data advance for a column occurs inside its slot. For that column's messages, every near advance is inside this same slot and every far advance is beyond the gap. Slot locations are fixed relative to the head at the cut. Marker computations need satisfy no scheduling assumption.
* For a width-$`W_i`$ tile take the consecutive fully contained slots of one array, dropping the padded column. Fix a small constant $`\eta_i\gt0`$ so that $`\eta_i J`$ slots would fit in less than a quarter of the width for all large lengths. We first consider any such intersection with at least $`\eta_i J`$ full slots. We exclude the single terminal array without a following slab.
* Given the tile identity and the list of intervals of its input advances, each window of those slots has exactly one missing position on that tile. Its offset gives the corresponding piece, including at the two extreme offsets. Hence all the zeroth sums for these slots are specified. In one fixed data row their columns include at least $`\eta_i J q-2Q\ge\eta_i H/2`$ positions in whole chunks. The preceding private-bit count therefore gives a constant $`\rho_i\gt0`$ such that for every **fixed** such tile and every proposed interval list the probability it occurs there is at most $`2^{-\rho_i H}`$. We may drop the event selecting the shift for this upper bound. A tile crossing multiple arrays needs just one qualifying intersection.
* If the tile has at most $`\epsilon_i H`$ visits, take $`\epsilon_i\gt0`$ so small that its port record length is at most $`\rho_i H/4`$. This is possible by the $`c(n+ib)`$ bound, even with the observed marker work. For a particular port record $u$ at most $`2^{\rho_i H/4}`$ lists have $`-\log_2 p_u(I)\le\rho_i H/4`$. Union over all these records and lists, using the **unconditional** point bound for each joint occurrence. The chance of any qualifying intersection with few visits and information that small is at most $`2^{1-\rho_i H/2}`$. Identities and shifts were included in the record.
* There are at most $`X_i/(\epsilon_i H)`$ tiles with more than $`\epsilon_i H`$ visits. Each tile sees $`O_i(D)`$ data advances since the arrays have length $`\Theta(D)`$ and are disjoint. A length-$`W_i`$ interval therefore meets only $`O_i(1)`$ arrays of $U$ data advances each. Thus these tiles carry at most $`O_i((B/Q+1)D/H)=o_i(B)`$ data advances.
* For fixed $i$ only $`O_i(1)`$ grid cuts hit a given array. Partial slots and dropped last columns cost $`O_i(Kq)=o_i(U)`$ data advances per array. The intersection of the grid with either end of an array can be short. Choose $`\eta_i`$ small enough, depending also on $\delta$, that losing all intersections with fewer than $`\eta_i J`$ full slots costs at most $`\delta U/2`$ per array for large $n$. Indeed at most $`O_i(1)`$ intersections are involved, each losing at most $`(\eta_i J+3)Kq`$ advances. This choice precedes that of $`\rho_i,\epsilon_i`$. Each checker treats half the slabs as data, with at most one terminal exception of length $`U=o(B)`$. This proves the claim since $`H/Q=s\to\infty`$.

## Scope of the obstruction

The per-trip count shows why anchored offsets can be expensive. The tile calculation shows that their expense survives omission of all idle visits, conditional coding and selection of a low-crossing grid. Finally the [three-reader argument](balance.md#which-transfer-is-tested) rules out bounded-tile independent changes even if the coding method uses arbitrary other data to find the donors. It is the requirement to **preserve the associations between input positions and tiles** that is decisive for this last result.

These readers can intentionally take a long time after the marker. Evidence of high information therefore cannot establish that either verdict can actually be decided cheaply. A proof comparing two actual runs without requiring the negative to realize those associations could escape all three tests.
