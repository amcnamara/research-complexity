# An exponential rank bound with missing sites

**Candidate.** The following estimate needs neither independent physical sites nor a surviving path from a prescribed apex. It is uniform over all fields. It applies to the [full input model](placement.md) with a public random set $T$ of XOR sites. A site outside $T$ may be set to either constant by a pair of fixed private bits. This is the only property required of the other gadget in this lower bound.

There is an absolute $`\eta>0`$ such that if for every set $A$ of physical sites

```math
\Pr[A\cap T=\varnothing]\le \eta^{|A|}, \qquad (1)
```

then except with probability $`\exp(-\Omega(n))`$ the same placement satisfies $`\chi_K(T)\ge 2^{\Omega(n)}`$ for every $K$. This already gives a fixed probability strictly below one in the independent case. The supercritical case will use (1) on a coarser graph.

## From disagreement words to disjoint sets of physical sites

Use the [earlier fixed layout](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/words.md#fitting-the-wires-into-the-original-triangle) with $`M=256`$ symbols for Alice and the same symbols plus a spare for Bob, represented by $`d=9`$ bits. In the notation of that construction put

```math
D=2d^2 2^{2d}+2,\qquad F=8(D+1),\qquad C=32D^2(4F+2),\qquad B=8(C+1)(D+1).
```

Use a word triangle of side $`m=\lfloor(n-1)/C\rfloor`$. We need only large $m$. Stop the layout at its last raw word frame, setting any later physical sites to zero. With extra rows, a one in the last frame gives a site violation through its two blank children.

Here is the particular feature needed from the construction, including the assignment of every interface. A word frame contains a raw copy of each bit disagreement at separate positions. Within a site, split a parent discrepancy on bit $p$ into discrepancies of the guarded bits $`p\land[X=t]`$, one for each possible word $t$ of the two children. The split uses OR on each private side. At the marked step the successor is the discrepancy of $`[X=t]`$, with a blank other child. A failure requires the two child strings equal to $t$ and the parent bits different. Splitting the guards by AND and ordering the literal copies by XOR exchanges yields raw outgoing wires for the two child words. All this reasoning works with different private words on both sides. The [bit and spare checks](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/result.md) use ordinary Boolean operations, independent of the field used to weight the terms.

Partition the used positions among word sites as follows, using the full fixed schedule including padding and keeping unused positions blank.

* In a transfer from one level to the next, carry the raw outgoing bits to **distinct** arrival slots at each child. Assign the paths up to but excluding those slots to the respective senders. The sender thus owns its comparison, sorting, and outgoing transfers. A raw bit on the last incoming step equals the bit at its arrival slot.
* Starting at the arrival slots give all positions sorting and merging these duplicates into one word to the recipient. At an extreme site there is only one incoming copy. Include the new word frame and the subsequent sender work as above. No position need be assigned to two sites. The initialization before the first word frame will be replaced by a fixed path.
* This division can use the full layout without altering its dimensions. Each level takes at most $C$ physical steps. There are at most $D$ slots per site at a frame, and at most two paths per slot during interpolation. Each site uses parts of at most two successive levels, so its set has size at most $B$. In particular the bound does not include a wire extending to the physical bottom. The [interpolation proof](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/words.md#fitting-the-wires-into-the-original-triangle) separates all simultaneous paths. It depends only on positions.

Call a word site present if its entire assigned set lies in $T$, and write $R$ for the present sites. With $`q=1/256`$, take $`\eta=q/B`$. For any set $A$ of word sites, absence of every member requires one missing position in each of the disjoint assigned sets. A union over at most $`B^{|A|}`$ choices in (1) gives

```math
\Pr[A\cap R=\varnothing]\le q^{|A|}. \qquad (2)
```

## Restriction to any surviving root

Choose a present word site $o$ in a middle row with a path of present sites to the last word row. Keep the triangle below it, including $o$. In this triangle set the root words to fixed different symbols, say zero and the spare. At every absent site set the two words equal to zero. Leave every other present site's word inputs free. The word false bit is disagreement.

Run the construction from the raw frame of $o$, with a fixed physical path of ones from the apex to its known differing bit. The path can use any sites, since both constants are available everywhere. Every prefix one strictly above the root frame has a successor one. Other sites at the root frame are zero except for the prescribed discrepancies. Use zero for all positions outside the retained computation.

Erase all positions assigned to absent sites. This cannot cause an extra failure. At the boundary into an erased recipient the transmitted raw discrepancies are all zero, because both words there are equal. At a present recipient with an erased sender, start the appropriate raw copies at the receiving slots anyway. A one may begin without a preceding one. This also applies to a missing incoming copy at the edge of the retained triangle. The only obligations run from a one **toward** its successors. These two interface checks are needed because a guarded computation at a site whose own words agree need not be identically zero.

The only possible physical failures are now marked steps reporting true word-site violations or final discrepancies reporting true word-bottom violations. Each has one fixed label, regardless of the input. Every signal on $T$ is realized by separate private maps. Thus a physical identity pulls back to a word identity of no greater cost. This does not require a common route for different inputs.

## Conditional rank for one fixed pattern of holes

Suppose the retained triangle has $`s\ge2`$ rows. Let $I$ consist of its present sites other than $o$. For $`S\subseteq I`$, write $`E(S)`$ for the bottom sites reached from $o$ in $`S\cup\{o\}`$. By assumption $`E(I)\ne\varnothing`$. Use the test

```math
P(w)=\sum_{S\subseteq I:E(S)\ne\varnothing}(-1)^{|I|-|S|}\prod_{i\in S}w_i.
```

The full coefficient is one. As in the [column-difference proof](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/Spare.lean), in each coordinate subtract Bob's column for an Alice symbol from his spare column, and tensor these differences. Only the full monomial contributes and the resulting columns are the point indicators on Alice words. Hence the rank is $`M^{|I|}`$, including in characteristic two.

If the root site fails, no monomial can survive. At any other internal failure the two children have value zero, including permanently absent children. In a surviving support, toggling the site cannot change reachability of the bottom. The two terms cancel. At a bottom failure at $j$ the surviving monomials on putting $`w_j=1`$ have supports $`S\setminus\{j\}`$ with $`E(S)=\{j\}`$. Adding a bottom site can only add that endpoint.

Sample $`D_0\subseteq I`$ independently with retention $`1-1/M`$, after fixing $R$. Set

```math
b_o(R)=\Pr_{D_0}\big[\exists S,\ D_0\subseteq S\subseteq I,\ |E(S)|=1\big]. \qquad (3)
```

For each remaining support $U$, its columns are functions of Alice's inputs in $U$. Expand in the tensor basis consisting of the constant and $`M-1`$ point indicators per coordinate. The subspace for one set $`D_0`$ of nonconstant factors has dimension $`(M-1)^{|D_0|}`$ and can occur only when $`D_0\subseteq U`$. Thus the rank at **any** bottom rectangle is at most $`M^{|I|}b_o(R)`$. Dropping the requirement that $`D_0`$ omit $j$ in (3) is safe. Multiplying $P$ entrywise by one term just scales the rows and columns of its supported submatrix. Rank subadditivity therefore forces at least $`1/b_o(R)`$ terms.

## Two boundary estimates

Use square cells indexed by $`(i,j-i)`$ for position $i$ in row $j$. A step goes east or south. For sites reached from the apex take their clockwise cell edges and cancel shared sides. By balance there is a simple directed cycle through the top edge of the apex cell. It encloses that center by the upward ray test, and every reached center by edge connectivity, since segments between such centers do not cross surviving boundary edges. Exactly half the edges of a cycle of length $a$ face east or south. All such edges not at the last row face cells that must be absent. A missing cell accounts for at most two edges. The cycle alone specifies these required absences. There are at most $`3^a`$ cycles from the fixed edge. This is the [path contour](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/words.md#the-word-relation-and-its-rank) with the following two uses.

**Finding a root.** Take $`b=\lfloor m/2\rfloor`$ and declare every site of the first $b$ rows present for this calculation only. Reach further rows using $R$. If the last row is not reached, a cycle as above has length at least $`4b`$ by the two spans of the filled triangle. It requires at least $`a/4`$ missing sites, all outside the filled region. Thus by (2) failure has probability at most

```math
\sum_{a\ge4b}(3q^{1/4})^a=4(3/4)^{4b}.
```

A successful path provides an actual present starting site in row $b$ with a path of present sites to the last row. No filled site is needed in the word restriction.

**Charging all possible roots before choosing one.** For each possible $o$ in row $b$ put $`b_o=0`$ if it is not viable. Generate the second sample on all sites other than $o$ independently, intersecting it with $R$ to obtain $`D_0`$ in the triangle. For any set $A$ there, disjoint from $o$, the probability of missing it in $`D_0`$ is at most $`(q+1/M)^{|A|}`$. Indeed each site is absent in $R$ or removed by the second sample. Expand the union over the subset absent in $R$ and use (2). No conditional independence of the original sites is required.

If (3) occurs, apply the cycle argument to its completing set $S$ with $o$ added. The retained side is $`s=m-b`$. The cycle has length at least $`2(s+1)`$ by the spans from the root to a reached bottom cell. At most two east or south edges go outside the triangle because there is only one reached endpoint. At least $`a/4-1`$ specified cells must therefore be absent in $`D_0`$. With $`u=q+1/M=1/128`$ and $`\beta=3u^{1/4}\lt1`$ this gives the unconditional estimate

```math
\mathbb E_R b_o(R)\le u^{-1}\frac{\beta^{2(s+1)}}{1-\beta}.
```

By Markov's inequality and the union bound the probability that **any** of the $`b+1`$ choices has $`b_o(R)>\beta^s`$ is at most $`(b+1)u^{-1}\beta^{s+2}/(1-\beta)`$. Outside the two exceptional events there is a viable $o$ and every viable choice forces at least $`\beta^{-s}`$ terms. This proves the claim since $`s=\Theta(n)`$ with absolute constants. The event is independent of the field. The bound pays a large fixed dilation and makes no assertion about its optimal value.

## Verification

[Lean](Holes.lean) proves the product expansion, a dependent absence bound after independent thinning, and the finite Markov step. [Replay](holes.py) checks cancellation and 180 ranks over prime fields of orders two, three and five through side three with arbitrary holes. It also tests the two boundary claims through side five and 256 thinnings of a correlated example. The layout restriction, rank transfer, cycle arguments and asymptotic conclusions are written proofs using the earlier full-layout construction. Independent review and priority remain open.
