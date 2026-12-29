# The locality cost of renaming vertices

**SYMMETRY · candidate for [structure](../../../../../../OBLIGATIONS.md).** Under the [forced-bit conventions](../../../../../../CONTROL.md), the only universal changes of names that keep the same nonsaturated locality cap are coordinate permutations fixing the colour position. There is a jump in the cap needed for anything else. This is a worst-case theorem about writing both conjugated proposals exactly. All lower witnesses below have a single mutual edge. A replacement pair describing the same edges can be much cheaper.

## What is preserved

Use $`m\ge 1`$ bits, colour $`c(x)=x_1`$, source $`z=0^m`$ and $`1\le K\le m`$ (truncate larger caps). Define $`\ell(F)`$ as the maximum number of essential inputs of a row of $F$. An input is essential if some flip of it changes the output. This counts the fewest names per row needed in explicit truth tables, since any two strings agreeing on the essential coordinates are connected by flips of inessential ones.

Fix a bijection $h$ on the cube, put $`g=h^{-1}`$, and replace each of $`F=S,P`$ by $`F'=hFg`$. The two proposals use the **same** change of names. The following are equivalent.

1. Every promised pair of locality at most $K$ remains source-valid and on the same promised side, ignoring the new locality.
2. $`h(z)=z`$ and $`c(hx)=c(x)`$ for every $x$.

Indeed $`F'(hx)=h(Fx)`$, so mutual edges, loops, isolated points, the two endpoint tests and the three source conditions at the transported source correspond exactly. The two stated equalities therefore suffice in both directions, including preservation of mixed instances. Conversely take $`S\equiv v`$ and $`P\equiv z`$ for any $`v\ne z`$. The sole mutual edge is $`z\to v`$. The new predecessor is constant $`h(z)`$, forcing $`h(z)=z`$. The remaining endpoint forces $`c(hv)=c(v)`$. For a single pair with fixed origin it suffices to check colour on its other endpoints.

Two separate failures use three-bit integers, with unspecified proposals set to self.

* Flipping the low bit preserves colour but sends the constant predecessor above to the constant one, violating the source convention.
* On $`0\to4`$ and $`5\to6`$, toggle colour by the low bit. This involution fixes zero and the entire distinguished path. The second edge becomes $`1\to6`$, turning a promised red pair into a mixed pair.

## A sharp jump

Assume the two equalities above. Let $`L_K(h)`$ be the maximum of $`\max(\ell(S'),\ell(P'))`$ over all source-valid promised pairs with cap $K$. For coordinate permutations this equals $K$ by renaming the inputs and the output positions. Equality is witnessed by a row depending on all $K$ names with value one at zero against $`P\equiv z`$.

For $`m\ge2`$ the minimum over **all other** such bijections is

```math
\min_{h\ \mathrm{noncoordinate}} L_K(h)=\begin{cases}2 & K=1,\\[0pt]
\min(m,2K+1) & K\ge 2 .\end{cases}
```

For $`K=1`$ the minimizers among noncoordinate maps are precisely the inverses of maps whose rows are the colour bit and the XOR of each other bit with the colour bit, in any payload order. For $`m=1`$ there is only the identity.

**Legal probes.** We may test a $K$-local vector map $F$ as successor if $`F(z)\ne z`$, taking $`P\equiv z`$. When $`F(z)=F(v)=z`$ for some $`v\ne z`$, use $`P=F`$ and $`S\equiv v`$. In either case there is exactly one edge, from zero to the constant or proposed nonzero target. In particular every map ignoring even one input globally is testable. A two-valued successor encoding an arbitrary single $K$-junta on two distinct words, the value at zero nonzero, shows that every such junta precomposed with $g$ appears up to complement in a conjugated row. Hence $`\ell(g)\le L_K(h)`$.

**Face argument.** For $`1\le r\lt m`$, a bijection taking every codimension-$r$ coordinate face to one of the same kind must permute coordinates if it fixes zero. Indeed it permutes that finite set of faces. Points at Hamming distance $d$ share $`\binom{m-d}{r}`$ such faces, maximized strictly at distance one among distinct points. Thus it preserves adjacency and hence distances. The unit vectors are permuted, and distances to them and zero determine each bit. Also a Boolean function of at most $r$ inputs with exactly $`2^{m-r}`$ ones is the indicator of such a face, by counting completions. Applying the junta probes to these indicators with $`r=K\lt m`$ already proves rigidity at unchanged cap.

**Nonlinear case.** If $h$ is nonlinear over $`\mathbb F_2`$, some row restricted to two free inputs is exceptional at just one of their four patterns. Otherwise every binary face has even XOR, so each first difference is independent of all other bits and every row is affine. Write $`r=\min(m,2K)`$. For any prescribed pattern on $r$ inputs, split them into two nonempty blocks of size at most $K$. Feed the two free slots of that row the exceptional bits on a block match and their complements otherwise, fixing the other slots as in the restriction. The resulting row of $`hF`$ indicates the specified face up to complement.

If $`r\lt m`$, every such $F$ is testable. A cap of $r$ after conjugation would take every one of these faces to a face, impossible by the face argument. If $`r=m`$, one singleton suffices. Choose the all-zero pattern when the full exceptional word is nonzero, and a nonzero pattern otherwise. In both cases $`F(z)\ne z`$. Its singleton image requires all $m$ inputs.

**Linear case.** Since $h$ fixes zero, the remaining possibility is linear. Some row adds at least two slots over $`\mathbb F_2`$. For $`K\ge 2`$ set $`r=\min(m,2K)`$. Select $r$ rows of the matrix of $g$ whose union of supports has size at least $`\min(m,r+1)`$. To see this, match all rows to distinct supported columns by a nonzero term in the determinant. When $`r\lt m`$, include a row with an extra entry and omit the row matched to that entry. When $`r=m`$ use all rows.

Partition the selected indices into two nonempty blocks of size at most $K$, at least one of size two or more when $`m\ge 3`$. For $`m=2`$ instead put the indicator of the all-zero pattern in one slot and zero elsewhere, which gives the full cap. For larger $m$, feed the two slots of the linear row the indicators that the respective input blocks are all zero, setting all other slots to zero. This successor is nonzero at zero. After substitution the row is the XOR of two block indicators on the selected outputs of $g$. It depends on **every** column in the union. Flipping such a column translates the selected output vector by a nonzero vector. In a block of size at least two, a nonzero translation changes the singleton indicator at exactly two points and leaves others unchanged. Its difference is nonconstant, so cannot cancel a function on the other block. A translation confined to a singleton block changes the answer everywhere. The selected rows are independent, so every detecting pattern occurs.

For $`K=1`$, suppose the cap is two. Each row of $g$ has weight at most two by the probes. So does the sum of any two rows, by feeding the corresponding literals into the two slots above, complementing one to ensure a legal successor. The colour row is the first unit vector. Every weight-two row must therefore contain its position. A second unit row would force every weight-two row to be the sum of those unit rows, contradicting independence. This proves the stated classification since some weight-two row exists. Conversely those star-shaped rows and their pairwise sums have weight at most two, and the inverse map also has rows of weight at most two. Substituting literals or constants gives the claimed cap.

**Attainment for larger caps.** Toggle just the second coordinate by the colour bit. This involution combines at most two proposal rows, whose at most $`2K`$ input names acquire at most one additional name on substitution. This gives the upper bound, completing the proof.

## Allowing another fixed cap

For any sequence of zero- and colour-fixing bijections and any fixed positive $K$, bounded $`L_K(h)`$ as the dimension grows is equivalent to bounded locality of **both** $h$ and $g$. This holds even when testing only the forward conjugation on promised pairs. It does not demand that descriptions of the bijections can be found uniformly.

Sufficiency follows by substitution. For $`a=\ell(h)`$ and $`b=\ell(g)`$,

```math
L_K(h)\le \min(m,aKb).
```

For necessity suppose the cap is $L$ and $`m\ge 12L^3`$. Then $`K\le L`$ by the jump above, and $`b\le L`$ by the probes. We show $`aK\le L`$.

1. Pin to zero the inputs used by more than $`2L`$ rows of $g$. At most half the inputs were pinned by counting incidences. At least $`m/2`$ rows remain nonconstant, since $g$ is injective on the surviving cube. Greedily keep rows with disjoint remaining supports. Each choice removes at most $`2L^2`$ rows including itself, so at least $`m/(4L^2)`$ can be kept. These nonconstant rows can be set independently on the restricted cube.
2. Put $`q=\lfloor L/K\rfloor`$. If a row of $h$ has more than $q$ essential inputs, restrict it while retaining more than $q$, minimizing the number $t$ still essential. Splitting on one essential input gives two restrictions with at most $q$ each. All other essential inputs occur in their union. Thus $`q\lt t\le 2q+1`$.
3. Feed these $t$ slots disjoint groups of $K$ inputs each by parity, with one parity complemented to ensure $`S(z)\ne z`$. Fix all other slots as in the restriction. Choose the $`Kt\le 3L`$ input indices from the kept rows. In $`hSg`$ on the pinned cube every group parity is essential and every constituent row can be varied independently. For each constituent, hold all others at a pattern witnessing sensitivity of its slot and vary that constituent alone. Some input in its disjoint support must be essential. This forces $`Kt\gt L`$ essential inputs, a contradiction.

**Two boundary tests.** On $`m-1`$ payload bits with a separate untouched colour, take adjacent differences (first bit copied, each later bit XOR its predecessor). The inverse takes prefix parities. With constant red output colour and only the last payload bit copied into the last slot, the conjugated successor has a row depending on the entire payload. Reversing the relabelling, retain in the successor every other payload coordinate starting at the last, setting omitted bits to zero. The last prefix parity of these retained differences again uses every input payload bit. Both use $`P\equiv z`$.

The product bound can be attained for any $`a,b\ge2`$ given space. Take a prefix-parity block of length $a$ and $`aK`$ disjoint adjacent-difference blocks of length $b$ in $h$, besides the untouched colour. In the first block let each successor row sum the last bits from its own $K$ distinct difference blocks. Set colour to red and other rows and predecessor to zero. The final prefix row after conjugation sums $`aKb`$ distinct bits. Cancellations can lower the cost for particular pairs.

## Cost of printing and checking

Supply both renamings as local tables or charge their uniform generation separately. They are assumed mutually inverse. A row of the rewrite reads the union of the inverse supports of the names in the selected proposal rows. Enumerate assignments to this union and evaluate the three layers to print its table. With $`w=\lceil\log_2(m+1)\rceil`$ and cap $`D=\min(m,aKb)`$, one fixed-slot format uses $D$ names of $w$ bits each (zero denotes padding) and $`2^D`$ bits per row, repeating entries on unused slots. The pair costs $`2m(Dw+2^D)`$ bits plus a self-delimiting dimension header and a fixed cap convention. Charge the two auxiliary maps separately by $`m((a+b)w+2^a+2^b)`$ plus headers. Use the supplied caps in these bounds if larger than the essential sizes. The reverse substitution interchanges $a,b$ and uses the same product rule on its input cap. Exact functions round trip even when padding changes.

For fixed caps this is $`O(m\log(m+1))`$ bits including names, and the same order of bit operations with indexed word access costed at $`O(w)`$ per access or a polynomial number with sequential scans. A coordinate permutation just moves rows and rewrites each name once, preserving lengths in this format. A composed relabelling multiplies the respective directional caps, so an unbounded chain needs a fresh bound. No helpers, approximation, shared table pointers or free renaming advice enter these estimates.

## Checks and attribution

[Lean transport](Transport.lean) checks the semantic equivalence, including necessity from constant probes, and both legal one-edge placements. [Finite replay](probes.py) checks all five baseline graphs with an isolated vertex under all 144 admissible three-bit renamings, both failures, and the maximum over legal one-edge probes on that cube. At cap one the maxima one, two and three have multiplicities 2, 2 and 140. At cap two the maxima two and three have multiplicities 2 and 142. It also checks both difference-chain directions through nine bits and single-shear saturation for $`K=2,3,4`$. The general locality and cost proofs are on paper.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-conjugacy
python3 -B "$p/probes.py"
(cd lean && "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$p/Transport.lean")
```

Lean 4.19.0 reports `propext` for edge and side transport, no axioms for the two placements, and `propext`, `Classical.choice` and `Quot.sound` for necessity.

[Picard Marchetto and Richard, v1, Theorem 1](https://arxiv.org/pdf/2105.01914v1#page=2) give a dense representative under arbitrary state conjugation of one Boolean network. Here one fixed renaming must work on every promised pair. [Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) supply the source and exact endpoint comparison for general search. The present bounds are direct deductions about descriptions. Priority remains open. They impose no lower bound on deciding the common colour.
