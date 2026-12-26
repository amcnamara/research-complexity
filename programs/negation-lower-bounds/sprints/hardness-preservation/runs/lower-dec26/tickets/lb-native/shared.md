# One verifier for large blocks in native HALF-CLIQUE

**Candidate extension of the [panel audit](panels.md).** For exact, deterministic, single-output Boolean DAGs, keep the sparse matching premise (3) there. Let $`n=\binom v2`$, $`k=\lceil v/2\rceil`$ and take binary logs. There is a common integer cutoff $`M_v=v/2^{O(\log v/\log\log v)}`$ given below such that for every sufficiently large $v$, every NOT count $`q\ge0`$ and every such HC circuit of total size $s$,

```math
\log(s+2)=\Omega\!\left(\max\left\{\log n,\min\left\{M_v,\frac n{2^q}\right\}\right\}\right).
\qquad (4)
```

In particular, at $`q=\lfloor\gamma\log n\rfloor`$ with fixed $`1/2\lt\gamma\lt1`$ the size exponent is at least of order $`n^{1-\gamma}`$. At or below half the input logarithm it is at least $`v^{1-o(1)}`$. This concerns the **size** forced further down the same budget scale. The all-polynomial comparison at the top remains (2).

Here is the geometric claim independent of (3). Let $`g_m`$ be increasing with an existential Boolean verifier with $m$ input bits, fan-in at most two and size $`O(m(1+\log m)^C)`$ for fixed $C$, including its witness length. For every $`1\le m\le M_v`$, a restriction of HC is the OR of at least $`n/(256m)`$ independent copies of $`g_m`$. Each bit occupies a distinct edge. We can change the restriction with $m$ while HC stays fixed. The key is to describe a matching by its **sum vector and a color**, then use one array of slots to check whichever matching the clique claims. Repeating a separate $`m`$-wire input interface for every complete chunk would cost $`\Omega(D^2)`$ vertices by the count below, exceeding the available $`v`$.

## 1. An addressable collection of induced matchings

For large $v$ set

```math
d=\left\lceil\frac{8\log v}{\log\log v}\right\rceil,\quad
p=2^{\lfloor(\log v)/d\rfloor-1},\quad D=p^d,\qquad
M_v=\left\lfloor\frac{D}{4\cdot24^d}\right\rfloor .
```

Then $`v/4^d\le D\le v/2^d`$, so $`M_v\ge v/(8\cdot96^d)`$ eventually and $`D(\log v)^b=o(v)`$ for every fixed $b$. Also $`p^4\le(\log v)^{1/2}`$ and eventually $`4p^4\le d`$.

Use the grid $`\{0,\ldots,p-1\}^d`$ on each side. Let $`\rho(x,y)=\sum_i(x_i-y_i)^2`$. Retain pairs with $`a_0\le\rho\le a_0+2d`$, where $`a_0=\lceil\mu-d\rceil`$ and $`\mu=d(p^2-1)/6`$. For independent uniform positions the mean is $`\mu`$ by twice the single-coordinate variance summed over $d$ coordinates. The variance of the sum is at most $`dp^4`$. The band contains every integer within $d$ of $`\mu`$, so Chebyshev leaves at least $`3D^2/4`$ ordered pairs.

Color the left positions so distinct points with squared distance at most $`2d`$ differ in color. At most $`12^d`$ colors suffice greedily. Indeed the number of lattice points within that distance, including the center, is at most

```math
2^{2d}\left(\sum_{z\in\mathbb Z}2^{-z^2}\right)^d\le 4^d\,3^d.
```

The color of each fixed position will be hardwired. Group pairs by $`(\sigma,\chi)=(x+y,\mathrm{color}(x))`$. There are at most $`(2p)^d12^d=D\cdot24^d`$ groups. In one group the mate is $`y=\sigma-x`$, so it is a matching. For two distinct left positions $`x,x'`$ of that matching and their mates $`y,y'`$,

```math
\rho(x,y')=\frac{\rho(x,y)+\rho(x',y')}{2}-\rho(x,x')\lt a_0 .
\qquad (5)
```

This follows by expanding the squares, since $`\rho(x,x')\gt2d`$. Thus even **before** discarding any pairs, no crossed edge lies in the band. There is no need to record an exact radius.

Order each matching by increasing left index in base $p$, starting at zero. Split it into consecutive chunks of $m$ pairs, discarding the final incomplete chunk. At most $`mD\cdot24^d\le D^2/4`$ pairs are lost. Write $J$ for the number of complete chunks. Then $`Jm\ge D^2/2`$. Each chunk remains induced in the entire retained union. A pair determines its sole possible matching, chunk and offset. No consistency across several input labels on one edge is required.

## 2. The control information fits once

Take $`b=\lfloor v/(8D)\rfloor`$ groups on each shore. For each left position use **one** independent part with an inactive option or a group and a bit. For each right position use one independent part with an inactive option or a group. Two active vertices on the same shore must have equal groups. For active vertices on opposite shores, a left bit one and a pair at offset $i$ of chunk $j$ read the flag $`X_{\alpha,\beta,j,i}`$ for their group pair. Every other data pair between distinct parts is allowed unless forbidden above. Inactive vertices read no flags. This accounts for $`3bD+2D`$ vertices and exactly $`b^2Jm`$ distinct variable edges.

A single Boolean verifier checks a proposed display of the activity bits and the left bits. Inactive left bits are zero. It guesses one sum vector, one color and a chunk number $z$. The display and guesses are witness values inside the graph. The following checks use only constants and relations between witness values.

1. Check the coordinate ranges $`0\le\sigma_i\le2p-2`$ and $`0\le z\lt D`$. At each fixed left position $x$ compute whether $`\sigma-x`$ is in the grid and in the distance band with $x$, and whether the fixed color of $x$ equals $`\chi`$. This is membership in the uncut matching. The color needs $`O(d)`$ bits.
2. Count members in increasing order by prefix sums. Require at least $`(z+1)m`$ members. A left position is active exactly if it is a member and its number of earlier members is in $`[zm,(z+1)m)`$. These checks reject missing labels, partial chunks and extra active positions. Use enough bits for $`D^2+D`$ when comparing the products. At each position the coordinate checks, differences, squares, sums and comparisons use $`O((1+\log D)^3)`$ binary gates by ordinary bit arithmetic. Prefix counts need only one addition per position. Depth is unrestricted.
3. Write $`I(x)=\sum_{i=0}^{d-1}x_i p^i`$ using least significant coordinate first, and $`S=\sum_i\sigma_i p^i`$. This gives $`0\le S\le2D-2`$ and $`I(y)=S-I(x)`$ for each selected pair, even when the digits of $`\sigma`$ exceed $`p-1`$. Form a zero-filled array on indices zero through $`2D-2`$, storing the active left mask at indices $`D-1-I(x)`$. Shift right toward higher indices by $S$ with zero fill. At $`D-1+I(y)`$ the result is exactly the required right mask. Require equality everywhere. All selected mates lie in range by step 1. Truncation cannot lose a needed entry, as the successive shifts are nonnegative. One conditional shift by each binary place costs $`O(D\log D)`$ in all. There is no lookup table indexed by both a matching and a position.
4. Pack the active left bits in increasing index order. In a balanced binary tree, each interval returns an active count and an array of its bits compacted to the front with trailing zeroes. At a merge shift the second array by the first count and OR into the first, with both arrays extended to the combined length. The occupied intervals are disjoint. An active zero contributes one to the count. This costs $`O(D(1+\log D)^2)`$ gates over the tree. Run the verifier of $`g_m`$ on the first $m$ bits with its witness.

For matching, a linear verifier suffices. Guess one bit per host edge, require each selected edge present, and exactly one selected edge incident to each vertex. Each incidence test sees at most three bits. This uses no assumption about unrestricted matching algorithms or the complexity of selecting a host.

Convert the display verifier into graph parts. Each wire has a part with options zero and one, restricted at constants and at the accepting output. Each gate has a part with at most four choices, the consistent rows of its truth table including its output. Connect across parts exactly when shared wire values agree, including the display wires at the data parts. Require each row to agree at repeated wires. All remaining pairs across parts are allowed subject to the data rules. A full transversal therefore gives one actual accepting evaluation, and every accepting evaluation supplies the control choices. The extra parts and vertices are $`O(D(1+\log D)^{C+4})=o(v)`$ after taking $`C\ge0`$. Negations in these truth tables impose **constant** compatibility edges. No verifier gate evaluates a native input inside the projected HC circuit.

## 3. Threshold and circuit cost

Let $T$ be the number of parts including data. Then $`T=o(v)`$. The total core vertex count is at most $`3v/8+o(v)`$. Add a clique of $`k-T`$ fillers joined to the core, then isolates to reach $v$. This fits even for odd $v$, because $`v-k=\lfloor v/2\rfloor`$. All filler and isolate pairs are constants. Every $k$-clique must take all fillers and one vertex in **every** part, including those representing inactive positions.

If a block passes, select its group pair and chunk, set the active left bits to that block and supply its witness. The control choices extend this display. The matched pairs with bit one read present flags, all crossed pairs read one by (5), and inactive positions are harmless. Conversely any clique giving a full transversal satisfies all the checks for one descriptor and names one group per active shore. There are exactly $m$ active positions on each side. Its packed left word is coordinatewise below the actual block, because every active left one meets its own active right mate. Monotonicity gives acceptance of that block. These two implications apply to all assignments at once.

Eventually $`b\ge v/(16D)`$, so $`B=b^2J\ge v^2/(512m)\ge n/(256m)`$. For any NOT budget choose

```math
m=\min\left\{M_v,\left\lfloor\frac{n}{256\cdot2^q}\right\rfloor\right\}.
```

Whenever $m$ reaches the seed threshold, $`B\ge2^q`$ and the [shared-gate extraction](panels.md#removing-nots-and-rounding-the-bound) gives $`s\ge M(g_m)\gt2^{\lfloor m/c\rfloor}`$. For all $q$, every native bit is essential by toggling it inside a single planted $k$-set with the remaining vertices isolated. A connected output cone reading $n$ distinct inputs needs at least $`n-1`$ binary gates by counting wires. This also handles small or zero $m$, and proves (4) with constants independent of $q$.

**Scope of the gain.** If one only extracts a single monotone seed from $`2^q`$ equally sized disjoint copies, the seed has at most $`n/2^q`$ bits. Its truth table yields a monotone DNF with logarithmic size $`O(1+n/2^q)`$. In addition HC itself has a monotone DNF of logarithmic size $`O(v)`$ by listing all $k$-sets. Thus (4) reaches the disjoint-copy scale up to constants wherever $`\log n\le n/2^q\le M_v`$. It does not remove the growing margin in the all-polynomial comparison.
