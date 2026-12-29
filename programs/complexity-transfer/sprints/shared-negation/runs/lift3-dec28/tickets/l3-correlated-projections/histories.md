# How many histories one joint projection needs

**PRIOR · compare · candidate.** There is an obstruction even if there is no interface assumption whatsoever on negatives. Nor do we need to test a module at unrealized incoming values. On the [short-path promise](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#a-supplier-on-the-fixed-host) put $`k=w-1`$, $`b=\lfloor\ell/2\rfloor`$, $`n=kb`$ for $`2\le w\le C\ell`$ with arbitrary fixed $C$. Longer intervals contain the same tests. For two overlapping systems projecting onto the same $n$-bit sum, a polynomial-size monotone decision needs at least $`\Omega(w)`$ **different actual message histories for the same pair of positive projections**, for all but an exponentially small fraction of the tested projections. Either side has unrestricted private workspace in this bound. A decision whose messages depend only on the two projected relations has just one history per pair. All these classes can send membership in a whole correlated relation and handle the earlier [independent systems](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/blocks.md) by nonemptiness.

## Physical meaning

Use the [fixed installation](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/regions.md#fixed-installation), singleton charge and physical cost throughout. Partition the varying raw ports into left, right and public ones as specified below. In a topological order each of $s$ bits, including the decision, can read one private side, public ports and all earlier bits. Each such module is monotone, as obtained by leaving its internal AND/OR gates local. Include any forwarded private input in the messages if used across sides. Fan-out is free. A circuit of $S$ physical gates always admits such a description with $`s\le P+S+2`$ by sending the raw ports and using the gates themselves. Other descriptions can hide arbitrarily much local computation. The conclusion applies separately to **any** such description, counting only its exposed bits in a history. No bound on the number of answers or possible proofs of a local test is assumed.

Let $`E=\mathbb F_2^n`$ and $I$ be all nonconstant affine functions $`f:E\to\mathbb F_2`$, including both offsets, so $`|I|=2(2^n-1)`$. Shared words $u,v$ give $`x=u+v`$. A private row $f$ on the left imposes $`f(x)=0`$ and a row $g$ on the right imposes $`g(x)=1`$. The projections are the sets of **coherently** feasible pairs $`(u,v)`$ on the separate sides under the public settings. These sets need not be the projections of the odd relaxation for nonaffine local lists.

* In the positive $`Y(z,f,g)`$, $`f(z)=0`$ and $`g(z)=1`$. On each side public data force $`x=z`$. The projected relations both equal $`C(\{z\})`$ as in [the first test](interface.md#first-challenge). Each projects onto each entire word separately.
* In the negative $`N(f)`$ the two private rows are both $f$, the public restrictions on $x$ are released, and the two projections are the opposite fibers of $f$ on $`u+v`$. There is no common lift. On the public and left inputs $`Y(z,f,g)\le N(f)`$. On the public and right inputs $`Y(z,f,g)\le N(g)`$.

Here and below the two comparisons concern those ports alone. A negative need not globally dominate a positive.

### Realizing the comparisons

Divide $x$ into $k$ consecutive blocks of $b$ bits. For each block and each potential value $h$ give a binary variable $`r_h`$ a public leaf always allowing zero. The permission for one is the marker. With copies on each side, use two-input lists at every digit $i$ of that block allowing precisely

```math
 r_h=1\quad\text{or}\quad x_i=h_i .
```

In a positive remove just the marker of the desired value in each block. All other markers can be set to one. In a negative all are present. The same public permission controls all occurrences on both sides.

Compute $`x_i=u_i+v_i`$, copying the controls as needed. A binary list accepts $`(x_i,\alpha_i x_i)`$ for both choices of input bit at the private coefficient $`\alpha_i`$. A chain of ternary parity relations started at zero accumulates these contributions. Pin its final bit to the required parity by one tuple at a private leaf. The two possible coefficients have equally many tuples, as do the two possible final pins. All varying private permissions belong to their respective sides. The only data varying with $z$ at fixed rows are the public markers. Use fixed signs, equality trees, a long final wire on each row, and [the same embedding and repair](https://github.com/amcnamara/research-complexity/blob/36751891f574b3a1105d8fa7845ef87d5d76321b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/paths.md#encoding-the-left-side-of-1). All nonaffine tests have arity two. The guest size is $`O(k2^b b+n+\ell)=o(P/\ell^2)`$, so this fits the elementary routing and uses $`o(P)`$ sockets.

A positive has the stipulated short runs by taking the indicated controls and markers and extending by zeros. In a negative even an odd direct solution would give a binary solution on the affine subsystem of control copies, parity, coefficient lists and pins. Indeed take the label-one marginals, which satisfy these affine relations by oddness and agree across wires. This contradicts the opposite row requirements regardless of all implications at the markers. Thus it is a physical negative. To pass each regional test, take the all-zero system, set all markers to one and move each pin discrepancy to a site missed on its long wire. This works simultaneously for the two pins for that test. Both word types are in $Z$ by the anchor and free-boundary arguments.

Enable unused zero tuples and fix extra permissions there once so the positive weight is $a$. Counts are independent of all row values. The negative weighs $`a+k`$ under the identical padding. The fixed linear margins suffice. No constraint on permissible additions in the actual supplier has been introduced.

## First drops separate all opposite pairs

Write $`T(z,f,g)`$ for the positive history and $`D(f)`$ for the history on $`N(f)`$. For any positive history $T$ and negative history $D$, take the first index with $`T_i=1`$ and $`D_i=0`$. Such an index exists by the last bit. All earlier bits on the negative dominate the positive ones. For $`T=T(z,f,g)`$ the first drop against $`D(f)`$ must use the **right** side, since the left and public inputs only increased. Against $`D(g)`$ it must use the **left**. This uses actual histories throughout. A purely public bit cannot be the first drop on either comparison.

Let $`X_K`$ be the points $z$ having at most $K$ distinct histories over the entire product of compatible row choices. For each such point list its histories in any order up to $K$, repeating one if necessary. Write $`T^j(z)`$ for entry $j$. Then

```math
 |X_K|\cdot 2(2^n-1)\ \le\ 2^n s^{2K} .\qquad (1)
```

Indeed on the rectangle $`X_K\times I`$, the first drop for list entry $j$ is the first hit of the $s$ ordered rectangles

```math
 \{z:T^j_i(z)=1\}\times\{f:D_i(f)=0\},\quad 1\le i\le s .
```

Use the [rectangle decision list product argument, Lemma 10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol079-ccc2017/LIPIcs.CCC.2017.12/LIPIcs.CCC.2017.12.pdf#page=5). On any current nonempty rectangle one can fix the first hit while retaining at least $`1/s`$ of each side. Scan in order. If the intersection has both required side sizes, keep it. Otherwise delete its small side, losing strictly less than the corresponding fraction of the original side in this scan. Failing all $s$ steps would leave an uncovered pair. Iterate on all $K$ entries to retain $`A\times B`$ of area at least $`|X_K|\cdot|I|/s^{2K}`$. An empty starting set is trivial.

At each $`z\in A`$ all $`f\in B`$ agree on $z$. Otherwise take $`f(z)=0`$, $`g(z)=1`$ in $B$. The slot for their actual history must have different first drops on those columns. For affine dimension $d$ of $A$, $`|A|\le 2^d`$. Differences from one fixed member of $B$ vanish on $A$, giving $`|B|\le 2^{n-d}`$ by specifying a linear part killing the direction space and the unique offset. This proves (1).

In particular, if the history is a function only of the two coherent projections on **these positive tests**, then $`s^2\ge 2(2^n-1)`$. More generally, for $`s\le P^D`$ at any fixed $D\ge 1$, all but at most a $`2^{-n/2}`$ fraction of points require more than $`\lfloor n/(4D\ell)\rfloor`$ histories. This obstructs even $`o(w)`$ histories on a positive fraction of points at every diverging width up to $`C\ell`$. There is no assumption about how often an orientation has a high NOT word. At larger widths use the subinterval conclusion. We make no unrestricted lower claim on physical size from (1).

## A stronger scale with a second invariance

If the negative histories also depend just on their pair of coherent projections, take $`n=\lfloor cP/\ell^2\rfloor`$ for sufficiently small fixed $`c\gt0`$, even at width two. Replace all the markers by a single public bit with zero always allowed. On each side give each coordinate its own private list imposing $`r=1`$ or $`x_i=z_i`$, of size three for either hidden bit. In the positive forbid one at the public leaf. In the negative allow it, using the same hidden $z$ on each side for the comparison in question. Any choices of these hidden strings in the negative give the same pair of coherent projections after release, so by hypothesis there is one common $`D(f)`$ per row. Guest size is $`O(n+\ell)`$, every repair works as before, and the two weights are $a$ and $`a+1`$. The proof of (1) now goes through at the larger $n$. It suffices that the actual negative history be invariant under changes of the hidden strings for the specified negative row.

This second version makes the assumption on reached inputs alone. [The affine version](feedback.md) has a different advantage. Its projected relations are correct even for odd solutions, while the implication lists here may cease to force a singleton under odd sums. The two versions should be kept separate.
