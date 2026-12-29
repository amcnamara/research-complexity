# Passing the wiring and rank tests at linear cost

On the [selectable-path prints](../bit-shared-transcripts/routing.md#activating-arbitrary-opposite-sets) at `7a930354fed7352b06bd7f8dafb15929da95c900`, the following probes have a single preprocessing circuit of linear wire count and a linear number of squares. They show how a test of a proposed transfer can succeed even though the selected representation of the bit is expensive. All statements concern actual trit responses with no projected label requirements on a separator.

* The charged graph meets the [previous capacity test](../bit-shared-transcripts/routing.md#a-capacity-test-for-arbitrary-shared-wiring) at full value $k$ on every two disjoint sets of $k$ data sites.
* For every two such sets of size $`k\ge400`$, the [rank-distance and directional estimates](price.md#rank-distance-from-an-arbitrary-centre) (2) and (3) allow $`D=1`$, even optimizing the common centre, the number of directional terms and their possibly nonlinear coefficients. This statement concerns those numerical upper bounds on the cost of the filters. It does not apply to the more general inequality (1) with unrestricted weights and exact ranks.
* There are only $`O(\log r)`$ trits, so **every** completion on a suitable cut of the all-zero-input leaf still needs superpolynomial binary rank. This last assertion is a lower bound on the scalar itself.
* One can **add** the [rectangle construction](rectangles.md) for a total of $`O(r/\log\log r)`$ trits while retaining the first two properties. Now no fully reached rectangle across any cut has both sides larger than $`r^{o(1)}`$. The proof of the third property for the shorter list gives no such rank conclusion after adding these probes.

## A circuit whose shared linear signals suffice for capacity

Use the [encoder](rectangles.md#shared-encoder) on all $`n=\Theta(r)`$ parameters. Denote its matrix by $`C\in\mathbb F_3^{M\times n}`$, with $`M=\Theta(n)`$. Square each output once. Include one trit summing all the squares so that every output feeds a probe. The remaining probes will be other linear combinations of the same squares. All are sums of pair tables on raw records by expansion. The direct coefficient list and final linear evaluation cost $`O(Mt)`$ trits and operations for $t$ probes, free in the given price. The charged part takes $`O(n)`$ wires including both input occurrences at each square. Its depth is $`O(\log n)`$. Every linear signal has unlimited physical fan-out. No gate is replicated once per path.

First give each encoder vertex unit capacity for exposing its output or for a turn between the two copies of the circuit. This undercounts any positive integer charge for the corresponding operation. Use linear gates with nonzero functions, omitting gates identically zero on their immediate argument alphabet. For the test it suffices to look at the encoder alone. In its doubled graph a path may go forward from one input, turn at a common receiver and go backward to another input. Internal signal arcs in the copies and the turn arcs have capacity one. Actual bit lengths and split protocol costs for communication to both parties are at least one. Wires are connecting arcs of unlimited capacity, as in the earlier test. Treat each raw parameter bit as one source.

If a cut of capacity below $k$ existed, collect the original vertices with a cut turn or either internal arc cut. There are fewer than $k$ vertices. On the left $k$ chosen input coordinates take a nonzero ternary vector $u$ making all collected signals zero. Each gives at most one homogeneous linear equation. Take a nonzero vector $v$ similarly on the right set. Both are formal input directions, with no assumption that they are legal printed inputs. If a coordinate of $Cu$ is nonzero, one can trace a path of nonzero values from a left input to it by linearity. No vertex on that path was collected. The same holds for $Cv$ from the right. The two codewords have intersecting supports since each has more than $`3M/5`$ nonzeros. This gives a path around the cut, a contradiction.

Thus this circuit supports capacity $k$ simultaneously for all choices of the terminal sets, in the sense that each separate demand is feasible on the same graph. There are quadratically many possible input pairs but only linearly many physical wires. The proof needs no direct wire for each pair. This is a test of the actual code circuit, independent of which order the tree uses.

## Two frequencies for each large block

For a free vector of coefficients $w$ take the trit $`\sum_i w_i (Cz)_i^2`$ on the parameter word $z$. For disjoint lists $A,B$ of $k$ sites the mixed block is

```math
L(w)=2C_A^\top\mathrm{diag}(w)C_B ,
```

where subscripts select columns. Reordering the lists or pairing the sites differently preserves rank. Fix any nonzero $`v\in\mathbb F_3^k`$ and take $w$ uniform. Then $`L(w)v`$ is uniform on $`\mathbb F_3^k`$. Indeed on the support of $`C_B v`$ the scaled coordinates of $w$ are uniform independent trits, and $`C_A`$ restricted to these rows has full column rank. Otherwise some nonzero codeword would be disjoint in support from $`C_B v`$.

The expected number of nonzero kernel vectors is $`(3^k-1)3^{-k}\lt1`$. Hence the probability of rank below $`0.99k`$ is at most $`1/(3^{0.01k}-1)`$. Take two independent coefficient vectors. For each of the four projective directions of their coefficient plane the combination is uniform. The probability that some nonzero direction has rank below $`0.99k`$ is at most

```math
4/(3^{0.01k}-1)\le 3^{-0.005k}\qquad(k\ge400).
```

Choose $`\lceil1000\log_3 n\rceil`$ independent pairs. The probability that any two disjoint sets of common size $`k\ge400`$ have no good pair is bounded by $`\sum_{k\ge400}n^{2k}n^{-5k}\lt1`$. Fix a successful choice. The observations are now determined, with two trits per pair plus the initial one. Only the witnessing pair may depend on the cut. Each relevant block has a two-dimensional plane of frequencies on which every nonzero direction has rank at least $`0.99k`$.

## Every decomposition in the price passes

Fix such a block and plane. Write $`B_\lambda`$ for the mixed matrix at each of the nine frequencies in the plane. Suppose

```math
B_\lambda-Z = R_\lambda+\sum_{i=1}^a \alpha_i(\lambda)u_i v_i^\top .
```

This is precisely the centred residual and the directional part from (3), with $`R_\lambda=M_\lambda-Z`$. The $`\alpha_i`$ may be **arbitrary** ternary functions of the frequency. Then

```math
\max_\lambda\mathrm{rank}_3 R_\lambda \ge 0.66k-a/2 .
\qquad (4)
```

To prove this, first observe that for any ternary matrices $P,A$ of the same shape,

```math
\mathrm{rank}(P)+\mathrm{rank}(P+A)+\mathrm{rank}(P-A)\ge2\,\mathrm{rank}(A).
```

Restrict their domain to a complement of the kernel of $A$, so $A$ is injective and the domain has dimension $`\mathrm{rank}(A)`$. The three kernels now have direct sum inside that domain. Indeed, if $x,y,z$ are respectively in the three kernels and $`x+y+z=0`$, applying $P$ shows $`Ay=Az`$, whence $`y=z`$. In characteristic three $`x=y`$ as well, and then $`Ay=0`$. Rank-nullity proves the bound. [Line.lean](Line.lean) verifies the injective case in `linePrice`.

On any affine line in the plane, the three original matrices are a common shift plus $`0,A,-A`$ with $`\mathrm{rank}(A)\ge0.99k`$. For each directional term charge the number of distinct values of its coefficient on that line minus one.

1. A constant coefficient can be absorbed into the common shift.
2. For two values absorb the repeated one. Changing one remaining matrix by rank at most one reduces the sum of the three ranks by at most one.
3. Three distinct values are an affine progression over the ternary field. Absorb the constant part and change the direction matrix by rank at most one. This can reduce twice its rank by at most two.

Thus the sum of the three residual ranks is at least $`1.98k`$ minus the total line charge. Among the twelve lines some line has charge at most $`3a/2`$. To see this, a coefficient's charge on a triple is at most two thirds of the number of unequal unordered pairs in the triple. Each pair of points belongs to exactly one line. For three values with frequencies $`n_1,n_2,n_3`$ on the nine points, there are $`(81-\sum_j n_j^2)/2\le27`$ unequal pairs. The mean charge is at most $`(2/3)27/12=3/2`$. This proves (4).

Consequently even using just one term in the sum over all frequencies in (3), the base-two logarithm of its right side at $`D=1`$ is at least

```math
a H_2(1/3)+(\log_2 3)(0.66k-a/2)
\ge (0.66\log_2 3) k \gt k.
```

Here $`H_2(1/3)>(\log_2 3)/2`$. The same comparison at $`a=0`$ covers (2). These estimates cannot force a nontrivial bond on this block by optimizing centre or decomposition. For smaller blocks the term $`4\ell`$ already exceeds $k$ at large lengths. If inactive positions are removed first, use their remaining equally sized subsets and apply the same simultaneous guarantee. This establishes an evasion of the stated tests even with cancellation, without computing a cheap completion.

## What the bit still costs

For the shorter observation list $`\ell=O(\log r)`$, take the post-tree linkage with $`k=\lfloor r/3\rfloor`$ and the maximum-mask restriction in [the price proof](price.md#what-the-print-permits-us-to-pin). The [earlier Boolean square argument](../bit-ternary-tests/proof.md#doubling-a-square-while-changing-its-base) at `a34a57f52c2a23aeea7aa1a7c23c9fe5da57fadd` applies to these unrestricted quadratic trits. Here is the short bound it gives.

There are at least $`k-4\ell`$ active sites and a reached diagonal base. After $j$ doubling steps there are at most $`4j\ell`$ affine constraints on each word plus fixed sites and a feasible diagonal base $x$. Vary the other word $y$ on a fresh set of $`12\ell+8j\ell+1`$ sites. Demand the affine constraints and the three vector equalities for reaching on $`(x,y),(y,x),(y,y)`$. The nonzero ternary indicator on this set has degree at most $`12\ell+8j\ell`$, so some $`y\ne x`$ succeeds. Pin the differing sites to $x$. Each probe's first differences for adding $`y-x`$ on either side are affine in the two words. Require both linear parts in each of the two first differences to vanish on further word changes relative to $x$. These four constraints per trit suffice even for adding on both sides, by the four known corners at $x,y$. Reversing the step then doubles a fully reached square of diagonal labels, with the two copies disjoint by the pins.

Summing the fresh set sizes permits $`\Omega(\sqrt{r/\log r})`$ steps. Each completed bit matrix therefore has $`\log_2 D=\Omega(\sqrt{r/\log r})`$ or larger at the chosen cut, for this shorter list. No redesign of the leaf, arbitrary completion or different tree defeats that price.

Adding the longer list of trits from [the rectangle construction](rectangles.md) keeps the same good planes by taking the additional frequency coordinates zero. The capacity proof still uses just the shared encoder. In contrast, that list rules out the large square used for the shorter list. A low-bond redesign would have to succeed on its actual reached entries. The construction supplies no such redesign.

The line-kernel proof and rank sum for an injective direction are formalized. All use of distance, graph cuts, probability, affine lines, matrix perturbations and the mask and square arguments above is by hand. The Lean report contains only `propext`, `Classical.choice` and `Quot.sound`. Run with [the pinned toolchain](rectangles.md#formal-scope).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-bank
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Line.lean")
```
