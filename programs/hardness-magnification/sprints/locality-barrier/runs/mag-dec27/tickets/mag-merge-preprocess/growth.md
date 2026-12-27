# Growing the support of a repeated word

**MERGE · Candidate hand proof.** Use [the decision model](matching.md) with ordinary preprocessing, $`\ell=\log_2 s`$ and $`Q=O(L)`$. Let $`U_i`$ contain the positions of block $i$ with **no** preliminary reader, and let $`a_i`$ count queries with at least one direct raw pin there. We may count all queries reading that block. Each query is counted at most once.

For $`1\le q\le n/\ell^{27}`$, fewer than $`L/s^4`$ blocks can satisfy both
```math
 a_i\le q,\qquad |U_i|/B\ge q\ell^{26}/s . \qquad (5)
```
The proof uses the ability to change the background table between tests. In particular, the [fixed common bit argument](patch.md#invisible-positions) for interleaved gates does not give (5) with all of its leaves.

Here and below all claims are for sufficiently large $n$. The large log powers keep the estimates simple. The point is to make the number of direct answers **per pair** control the size of a single selector shared by many pairs.

## Put many pairs on one translation

The following choice also works outside the range of (5). Suppose at least $`L/s^4`$ blocks have $`a_i\le q`$ and at least a fraction $`\rho\ge1/s`$ usable. Fix all but $`h=\lceil16\ell\rceil`$ of the prefix coordinates, so at least $`2^h/s^4`$ of the remaining blocks are of this kind by averaging. A common nonzero index shift (bitwise XOR) pairs at least $`s^6`$ unordered pairs of these blocks. Indeed, with $t$ such blocks, the average over nonzero shifts is $`\binom t2/(2^h-1)`$.

Also shift the suffixes by a common word. For each retained pair the expected number of usable position pairs over this uniform shift is at least $`\rho^2B`$. Since no pair contributes more than $B$, one shift leaves at least $`s^6\rho^2/2`$ block pairs with at least $`\rho^2 B/2`$ usable position pairs each. The resulting single translation $`\tau`$ flips an orientation bit, any changed prefix bit. In each pair take the block with orientation zero as left. A position pair is indexed by its left block and left suffix. All coordinates that vary in this construction lie in the $`h+m`$ unfixed address bits. In particular we can later change the orientation of any point using $`O(\ell)`$ gates once we know the desired orientation.

For (5) take $`\rho=q\ell^{26}/s`$. Put
```math
 r_0=\lceil q\ell^{14}\rceil,\quad J=\lceil8\log_2\ell\rceil,\quad
 b_j=2^j r_0,\quad G=b_J,\quad d=\lceil\ell^4\rceil,\quad
 K=\left\lfloor\frac{s}{\ell^2 r_0d}\right\rfloor .
```
Use $K$ block pairs. The floor tends to infinity uniformly. In each pair choose $G$ cells of $d$ usable position pairs each. Give them common names across all $K$ pairs as follows. Hash the **left suffix** by one affine permutation followed by keeping $`\lceil\log_2 G\rceil`$ coordinates, retaining the first $G$ names. For each block pair each bin has mean at least $`\rho^2 B/(4G)\gg d`$ and variance at most the mean. The chance of any bad bin in a particular block pair is $`O(G^2/(\rho^2 B))=o(1)`$. Start with $`2K`$ pairs, then fix a map and keep $K$ good pairs by averaging. Select exactly $d$ positions per cell, with **no** implementation requirement on this selection. All other positions in the aligned region have value zero. A later selector will act on whole hash bins and therefore need no such selection circuitry.

## A supply of gates for changing the orientation

The truth tables varied inside a single test are supported on the cells, except for fixed backgrounds. We need the following small gate-elimination observation.

Take $w$ to be $R\ge3$ address bits. At **every** value of $w$ except one prescribed string, require the table to equal the parity of $w$ for all other addresses. On the prescribed slice let it equal an arbitrary function of the other address bits. From a minimum circuit, restriction to this slice and propagation of constants remove at least $`(4R-2)/3`$ gates if the result is nonconstant.

* Put the gates in a fixed total topological order. Suppose a guard bit has just one reader, a binary gate with other operand $v$. If some other guard bit is first read strictly later, fix that other bit away from its prescription. The operand $v$ does not depend on the fixed bit. The output must flip whenever the sole-read bit flips, so $v$ is neutral identically. This contradicts minimality by bypassing the gate. Two tied last bits cannot supply such an exception at a common gate, by setting a third bit away and forcing the gate.
* Thus at most one guard bit can have a sole binary reader. Let $D$ count all direct readers of the guard, $E$ those with two guard pins, and $A$ the sole NOT readers. Simplify repeated pins. Counting raw pins gives $`2R\le D+E+A+1`$. Each of the $`E+A`$ gates becomes constant and has a successor by reachability and the nonconstant restriction. A successor can itself be a direct reader. At most $`D-E-A`$ pins on direct readers can serve, plus at most $`2F`$ pins on $F$ additional successors. Thus $`2(E+A)\le D+2F`$, implying $`4R\le3(D+F)+2`$. All these $`D+F`$ gates can be removed or bypassed for this basis.

Reserve $J$ disjoint groups of $`R=\lceil\ell(G\ell+\ell^2)\rceil`$ bits among the fixed prefix coordinates. They fit since $`JR=o(n)`$. At stage $j$ the table has the following form.

1. Outside the prescriptions on already spent groups $`1,\ldots,j`$ return zero.
2. Otherwise, find the first unspent group missing its prescription and return the parity of that group. If all groups agree, test the remaining fixed prefix coordinates and return zero on a mismatch.
3. In the selected region both orientations have the same word on the cells, zero elsewhere. All $K$ block pairs can have different words.

A table with at most $`Kr_0d`$ ones in one orientation there can be written at stage zero using two minterms per one on the $`h+m`$ changing address bits, the fixed prefix test and the priority checks. The cost $`O(Kr_0d\ell+n)=o(s)`$ includes all negations and constants.

An accepted cross of stage $j$ has minimum size at most $s$, even if its orientations differ. In the selected region we want to **replace both orientations** by a common word taking the left entry on a subset of cell names and the right entry on the others. The subset can be chosen after the cross.

Restrict the $`jR`$ spent bits to their prescribed values. Each is essential while the result is nonconstant, since flipping it from a nonzero output forces zero. Each fixing removes at least one reader. In the restricted function use a minimum circuit and apply the parity observation to the next group. We now have at least $`jR+(4R-2)/3`$ gates available. If the resulting core is constant use one constant directly.

Change just the $`h+m`$ address inputs to this core. From the orientation bit compute the left suffix by undoing the common shift if necessary. Compute its cell name and test the chosen subset, with arbitrary behavior on unused names. When the desired orientation differs from the current one, add $`\tau`$ to the address. This costs $`O(G\ell+\ell^2)`$ gates by direct minterms and the affine map. Feed the changed address to the core once. Both members of each orbit now refer to the same point, and all other orbits in the selected region stay zero. The remaining fixed coordinate tests and parity backgrounds are unchanged. Finally impose agreement on the $`(j+1)R`$ spent bits by grouping positive literals into one AND and negative literals into one negated OR. This costs at most $`(j+1)R+1`$ gates including masking the output. The spare $`R/3-O(1)`$ gates cover the address change. This proves stage $`j+1`$ membership without assuming free changes of coordinates.

## Choose a common mask for many local supports

A selector with one independent entry for every **block and cell** would be too expensive. Only the cell name will enter the selector.

Put $`r_{j+1}=\lfloor3r_j/2\rfloor`$. For **every** tuple of sets $`V_i\subseteq [G]`$ of $`b_j`$ names, one per block pair $`1\le i\le K`$, we claim there exist supports $`S_i\subseteq V_i`$ of size $`r_j`$ and an ensemble of positive stage $j$ words. Only the $d$ bits per cell in those supports vary in the ensemble. Its log cardinality is at least
```math
 K(r_j d-e_j),\qquad e_0=0. \qquad (6)
```
Values on the other selected cells are fixed within the ensemble and may depend on the tuple. The initial claim follows from the minterm construction, allowing every labeling and zero elsewhere.

Suppose the claim holds at stage $j$. Abbreviate $`r=r_j`$, $`b=b_j`$. Fix a parent tuple $`V_i`$ of size $`2b`$ per pair. Consider all tuples $`U_i\subseteq V_i`$ of size $b$ per pair and choose one child ensemble for each tuple.

Record every query answer whose gate reads the selected blocks directly. The number recorded is at most $`2qK`$. For each child keep one most frequent record and the words giving it. Let $`P_i`$ be the projection of this retained class to the full local word in pair $i$ in one orientation. Put $`c_i=\lceil rd-\log_2|P_i|\rceil`$. Since the product of the projection sizes dominates the size retained,
```math
 \sum_i c_i\le K(e_j+2q+1).
```
Color the tuple by this record and the vector of $`c_i`$. There are at most $`2^{K(2q+\log_2(rd+1))}`$ colors. Fix a largest color class. Write $`\mathcal P_i`$ for its projection to the choices of $`U_i`$ and let $`\alpha_i=|\mathcal P_i|/\binom{2b}b`$. Then
```math
 \sum_i\log_2(1/\alpha_i)\le K(2q+\log_2(rd+1)). \qquad (7)
```
Only the deficits and record are common. A support for one projected choice can depend on its full witness tuple.

Take a subset $A$ of the $G$ names by independent fair coins. For each $i$ let $`\delta_i^+`$ be the Hamming distance of $`A\cap V_i`$ to $`\mathcal P_i`$. Define $`\delta_i^-`$ similarly for the complement. Each distance changes by at most one on changing one of $`2b`$ relevant coins. The probability of zero is at least $`\alpha_i/(2b+1)`$ by the central binomial coefficient. Consequently
```math
 \mathbb E\delta_i^\pm\le \sqrt{b\ln((2b+1)/\alpha_i)} .
```
Indeed the martingale exposing these fair coins has conditionally symmetric increments of magnitude at most $`1/2`$. The bound $`\cosh(u)\le e^{u^2/2}`$ on each increment and exponential Markov give lower tail $`\exp(-t^2/b)`$ at deviation $t$ below the mean. Use the mean as the deviation. By (7), Cauchy–Schwarz and $`\log_2(Gd)=O(\ell)`$, some **one** $A$ has
```math
 \sum_i(\delta_i^++\delta_i^-)\le C_0 K\sqrt{b(q+\ell)} . \qquad (8)
```
The $`V_i`$ need not coincide. Independence across $i$ was never used.

For each $i$ choose a child tuple in the color class realizing a nearest half-set on the plus side, and independently choose another on the minus side. Use the first tuple's retained projection on the left block and the second tuple's on the right. **Any combination of these projected words is accepted.** Each block can take its own representative with the same recorded answers. The entire preliminary vector is fixed since the variable positions have no preliminary readers. Induction over all queries gives the common run. Unrecorded gates see only earlier answers, the preliminary vector and fixed raw pins. Recorded gates use the representative for their own single raw block. All nonselected blocks and all backgrounds agree across tuples.

Apply the paid orientation change with the common $A$ to each such cross. In pair $i$ retain cells of the plus support inside $A$ and cells of the minus support outside $A$. These disjoint parts have combined size at least $`2r-\delta_i^+-\delta_i^-`$, since the supports are inside their respective half-sets. Truncate to $`r_{j+1}`$ cells if necessary, or enlarge with fixed cells of $`V_i`$ when short. Deleting a variable cell loses at most $d$ bits of log cardinality. If its values still occur in the output, retain a largest fiber over the deleted values, at the same cost per cell. Thus the resulting number of words in this pair has log at least
```math
 r_{j+1}d-2c_i-d(\delta_i^++\delta_i^-).
```
This does not assume independent bits within a child projection. We have full independence across the chosen projections by the record argument. The next stage satisfies (6) with
```math
 e_{j+1}=2e_j+4q+2+C_0d\sqrt{b_j(q+\ell)}.
```

## Entropy contradiction

The geometric sum gives
```math
 e_J=O\!\left(2^J(q+d\sqrt{r_0(q+\ell)})\right),\qquad
 r_J\ge (3/2)^J(r_0-2).
```
Consequently $`e_J/(r_Jd)=o(1)`$ since $`(4/3)^J=O(\ell^{3.33})`$ and $`r_0\ge q\ell^{14}`$. On the other hand
```math
 Kr_Jd=\Omega\!\left(\frac{s}{\ell^2}(3/2)^J\right)\gg s\ell .
```
Distinct words give distinct tables on the selected cells. This contradicts $`\log_2|Y|\le H+O(s)`$ by [the reachable-gate count](https://github.com/amcnamara/research-complexity/blob/584f270cc5aa0108cfe9d90b2cfc9d8d01c32570/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-mixing/lower.md#a-shared-word-on-any-large-set-of-suffixes), proving (5).

Each new test starts from tables with a paid witness. The product of local choices is accepted only inside a common record. The next step uses a restriction of a minimum circuit for each such accepted table. There is no need to find that circuit.

## High reader counts

For $`n/\ell^{27}\le q\le s`$, any collection of at least $`L/s^4`$ blocks satisfying $`a_i\le q`$ and $`|U_i|\ge\rho B`$ must satisfy
```math
 \rho=O\!\left(s^{-1/2}q^{1/4}\ell^{3/4}\right). \qquad (9)
```
Here it suffices to use the [single crossing argument](patch.md#shared-lookup-on-the-quotient), with an index of reduced length. We detail the adjustment to avoid charging for all the blocks in the region used to find pairs.

We may suppose $`\rho\ge s^{-1/2}`$. Take $`K=2^{\lfloor\log_2(s/q)\rfloor}`$ of the translated block pairs as above. Both orientations together have at most $`2Kq\le2s`$ readers. On the $h$ short prefix bits convert the two block names of pair $i$ to its $`\log_2 K`$ bit index. Use all $`2K`$ equality indicators, ORs for binary digits and a validity flag. Correct the suffix by the known shift in the right orientation. This costs $`O(n+K\ell)=o(s/\ell)`$ including the fixed prefix test. All other blocks are set to zero. The position pairs are thus labeled by $`m+\log_2 K`$ bits, with at least $`K\rho^2 B/2`$ usable labels. No additional queries are needed in this proof.

Use $`a=\lceil\ell\rceil`$ row bits and $`g=m+\log_2 K-a+1=2\ell-\log_2 q+\log_2\ell+O(1)`$ output bits, including enable. Repeat the lookup in [the patch estimate (4)](patch.md#shared-lookup-on-the-quotient) replacing the output count $m$ by $g$ throughout, including the choice of $M$. The row mean satisfies $`\mu\ge K\rho^2B/2^{a+1}=\Omega(K\ell)`$, and $`g=\Theta(\ell)`$. Bad rows thus cost at most $`O(s)`$ bits of entropy even at $`K=1`$. All earlier costs fit with a uniform choice of the slack constant. Crossing now gives
```math
 \log_2(\rho^2 B/q)
 \le \frac{g(\ell+O(1))}{2(u-C)}+O(1)
 \le \ell-\tfrac12\log_2 q+\tfrac52\log_2\ell+O(1),
```
where $`u=\lfloor\ell-2\log_2\ell\rfloor`$. This proves (9). Here unselected blocks in the region can have many readers. They have no variable raw positions.

## Total deficit

Group the blocks by $`q/2\lt a_i\le q`$ for dyadic $q$, including $`a_i=0`$ in the first group $`q=1`$. The groups with $`q\gt s`$ contain $`O(L/s)`$ blocks by summation. Among the others discard fewer than $`L/s^4`$ densest blocks per group, using integer rounding as necessary. The remaining densities satisfy (5) or (9) as upper bounds, in the first case strictly below the forbidden threshold. The sum of the group upper endpoints over individual blocks is at most $`2Q+L`$. For $`q\ge n/\ell^{27}`$,
```math
 s^{-1/2}q^{1/4}\ell^{3/4}
 \le q\,s^{-7/8}\ell^{21}.
```
Counting the discarded blocks at full size, and using $`\sum_i |U_i|\ge N-2S`$ in the preliminary model, gives
```math
 (N/2-S)_+=O\!\left(Ns^{-7/8}\ell^{21}\right). \qquad (10)
```
The low reader contribution $`O(N\ell^{26}/s)`$ is smaller eventually. Controlling reader counts by $`n/\ell^{27}`$ everywhere would give that smaller bound directly. In the general model the first open range for improving the exponent consists of blocks with about $`\sqrt{s}`$ direct readers up to subpolynomial factors. The guard variables available for the selector are limited by the number of address inputs.

## Checks

[Grow.lean](Grow.lean) checks neutrality, the erased pin inequality, the multiple-representative induction **after** filling deterministic answers, the common orientation substitution on orbits, and the loss inequality assuming the projection counts. Lean 4.19.0 reports no axioms for `neutral` and `reset`, and `propext` and `Quot.sound` for `savings`, `splice` and `update`. The gate classification, reduction to these inputs, probability, asymptotic and full induction arguments remain hand proofs.

[grow.py](grow.py) checks every nonempty family of half-sets on two and four points (66 cases), 864 child ensembles, 1,536 common masks, 3,072 support tests, 51,936 mixed rows in toy networks with feedback and 36,704 guard flips. The small parameters test the inequalities, without a positive asymptotic margin at that scale.

```sh
P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-preprocess
python3 -B "$P/grow.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$P/Grow.lean")
```
