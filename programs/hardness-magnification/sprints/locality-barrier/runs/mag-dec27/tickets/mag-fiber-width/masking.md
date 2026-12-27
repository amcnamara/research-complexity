# Raw coordinates versus two-bit combinations

**Density · adverse test for (28).** The [distributional criterion](variation.md) can succeed after recombining two bits where **every** choice of raw coordinates fails its premises. We give a valid one-sided map of width $`4\binom m2`$ with these properties.

- At every seed, allow any adaptive affine prefix of depth $`h\le m^{1-\zeta}`$ for fixed $`\zeta\gt0`$. Based on the prefix choose any subset of the raw output coordinates and any center for that subset. If it has the truncated moment (24) on uniform distinct lists, the prefix and selected bits have vanishing distinguishing advantage between those lists and uniform lists with exactly one collision.
- At a positive fraction of seeds, one XOR per two bits gives bounded exponential moment on distinct inputs and perfect separation between the same two laws.

The point of the first statement is that it assumes **no width bound on the selection**. The second uses the same underlying encodings. A power saving for the unrestricted model remains open.

## Put a shared random-looking bit on the other branch

Take the [two-direction control](upper.md) with $`m=2^w`$, $`Q=m^2`$, $`P=\binom m2`$, $`r=2w-1`$. Index its $`M=2P`$ projection flags by $i$. Write $`e_i`$ for the pair, $`d_i`$ for its word difference, and $`F_i=\mathbf1[d_i\in\{0,h_i\}]`$ for its flag. Choose a nonzero linear form $`\ell_i`$ annihilating $`h_i`$ and use it as the first of the $r$ defining equations. Set $`a=2w-2\lceil\log_2 w\rceil`$. As in [the distance argument](essential.md), choose $M$ blocks $`T_i`$ of $a$ dense binary rows such that every nonempty sum from at most $`m/64`$ blocks has support on more than $`15m/16`$ words. The union bound is at most $`(m/64)2^{4wm/64+m-2wm/16}=o(1)`$.

For independent uniform $a$-bit biases $`z_i`$ let $`R_i=\mathbf1[T_i x=z_i]`$. Output

```math
c_i=\ell_i(d_i)R_i,\qquad b_i=c_i\oplus F_i.
```

Both trees start with $`\ell_i(d_i)`$. On zero, give $`(0,F_i)`$ using the remaining $`r-1`$ equations. On one, give $`(R_i,R_i)`$ using at most $`a\le r-1`$ additional tests. Thus the width is at most $`2M`$. In fact it equals $`2M`$ at every seed. With $`p=2^{-a}`$, the uniform means are $`p/2`$ and $`p/2+2/Q`$, excluding affine bits and complements for large $w$. For different indices, fix the words of the two pairs with the first form of one index equal to one. Vary its block while keeping the other block fixed. This is possible by the distance property and distinguishes any two coordinates belonging to different indices. Within an index the outputs differ on equality.

Recover the $`F_i`$ by XOR. Keep both rejection rules of the two-direction control and also reject if at least $`t_0=\lfloor w^3/8\rfloor`$ of the $`c_i`$ are one. The additional count is bounded by the number of $`R_i`$ hits, binomial with mean $`Mp\le4w^2`$ over the biases for every fixed input. By the same tail calculation as in [the padding test](padding.md), this and the original $`1/(4w)!`$ tail sum to at most $`m^{-3}`$ for large $w$. There is no false acceptance. At most $`(M+1)^{4w+t_0}\le2^{w^4}`$ correctly accepted images occur per seed, by listing the set positions of the recovered flags and the $`c_i`$. The recovered flags alone distinguish perfectly by double hits, ignoring both cutoffs. Their $`2^S`$ moment on uniform distinct inputs is at most $`2e`$ for at least half the seeds by averaging the binomial bound. This proves the second statement.

## Simultaneous exposure of words and blocks

Fix the seed and the prefix. Write $U$ for the uniform list law, $D$ for distinctness and $`D^{(1)}`$ for exactly one collision. Set $`L=w^3`$, $`K=10L`$. Regard each word and each vector $`T_i x`$ as one group of linear forms. Any collection of at most $`m/64`$ groups is independent. A nonempty combination of the block rows cannot be canceled by that few word groups, and the word rows alone are independent.

On each prefix leaf remove at most $`3Kh`$ groups as follows. Seek a nonzero combination from at most $K$ remaining groups belonging to the sum of the prefix row space and the rows of previously removed groups. Remove the groups used and also both endpoint words of every block just removed, if still present. Continue until none exist.

There are at most $h$ steps. Otherwise in each of the first $`h+1`$ steps subtract the combination on previously removed groups to get a vector in the prefix row space. These vectors are independent, since each has a nonzero coefficient in new groups and all $`3K(h+1)\le m/64`$ participating groups are independent for large $w$. This contradicts the prefix rank. Fix all removed groups to their values, refining the partition. On each cell $C$ the remaining groups are $K$-wise uniform independent under $`u_C`$. The number of removed groups is $`o(m)`$. In particular any removed block has its two words fixed as well.

## A sparse selection must have small length

Fix $`\gamma\gt0`$. On a cell selecting at least $`\gamma m^2`$ raw coordinates, remove those touching exceptional groups. This discards $`o(m^2)`$ coordinates since one word meets at most $`4(m-1)`$ and each block contributes two. Keep one selected coordinate per remaining pair. There are at least $`\gamma m^2/8`$ of them eventually. They are pairwise independent under $`u_C`$. The differences of two different pairs of independent words are themselves independent, even with a shared endpoint, and their two dense blocks remain independent of these words.

Each retained bit has probability between $`p/2`$ and $`p/2+2/Q`$ of being one. Its probability of disagreeing with any given center is at least $`p/2`$. The number of disagreements on this subcollection has mean at least $`\gamma w^2/16`$ and variance at most its mean. Thus on such cells the chance of fewer than $`\gamma w^2/32`$ disagreements is $`O(1/(\gamma w^2))`$ under $`u_C`$. After averaging, this joint small-count probability remains $`o(1)`$ conditional on $D$. On the other hand (24) implies that the probability of that many disagreements is $`o(1)`$ on $D$, by the term of degree $k$ of $`A_{2k}`$ with $`k\to\infty`$, $`k=o(w)`$. Thus the probability of selecting at least $`\gamma m^2`$ coordinates vanishes on $D$. By (28) for the prefix alone with zero observed bits, it also vanishes on $`D^{(1)}`$.

## The whole noise vector is uninformative

We claim that the prefix and **all** $`c_i`$ together have total variation $`o(1)`$ between $D$ and $`D^{(1)}`$. Use the global weighting in [the proof of (28)](variation.md) for the preceding partition, with residual positions $I_C$. It suffices to compare on each cell with distinct fixed words. We can charge $`o(1)`$ for a planted pair not wholly inside $I_C$. Inside the cell, first reveal the pattern of $`R_i`$ on the remaining blocks. Its weight exceeds $L$ with probability $`o(1)`$ by Markov, even after conditioning on any residual pair equality by $K$-wise independence.

For each specified pattern of weight at most $L$, under $`u_C`$ conditional on it, the marginal of **any** at most $`4L`$ remaining words is within a factor $`1\pm\xi`$ of uniform on each atom, for $`\xi=\exp(-\Omega(w^3\log w))`$. Indeed under any fixing of those words the required hits have probability exactly $`p^j`$ for pattern weight $j$. For the remaining $n$ blocks the probability of avoiding all hits differs from $`(1-p)^n`$ by at most $`\binom nL p^L`$, using inclusion-exclusion to orders $`L-1,L`$. These calculations use at most $`6L`$ groups. As in the [indispensability proof](essential.md), the error is exponentially small relative to $`(1-p)^n\ge e^{-8w^2}`$. This holds with or without the fixing, giving the claim by division.

Further reveal the at most $`2L`$ remaining endpoint words of these hits. All $`c_i`$ are now determined. Call these revealed words and the words already fixed on $C$ the fixed labels. Consider a residual pair $e$ with neither endpoint newly revealed. The pair is uniform to relative error $`O(\xi)`$ after both revelations. Thus the two revelations have probabilities agreeing to relative error $`O(\xi)`$ before and after planting $e$, by Bayes' rule. For each pattern the fraction of pairs touching a revealed endpoint is $`O(L/m)`$. Their **planted** mass over all light patterns is also $`O(L/m)`$, since the first revelation alone preserves the probability of every residual pair equality to relative error $`O(\xi)`$.

With $e$ away from all fixed labels, any repetition among those labels precludes both $D$ and $`D_e`$. Otherwise repeat the product comparison (19) with $`J=10w`$. The unfixed words are uniform to relative error $`O(\xi)`$ on any $`2J`$ of them, even after conditioning on equality on $e$ and identifying its two endpoints. Indeed $`2L+2J+2\le4L`$ for large $w$, so this follows by summing the atom estimates and taking conditional ratios. Each expectation of a nonnegative elementary symmetric term of order $j$ in (19) therefore changes by at most $`O(\xi)(1/2)^j/j!`$. The total product error is $`O(\xi+2^{-J})`$. Consequently the conditional probabilities of exactly the planted collision and of distinctness agree up to the factor $`\rho=(1-(m-1)/Q)^{-1}`$ and an additive $`o(1)`$ uniformly. Multiplying by the revelation probabilities, integrating and using the global normalization proves the claim.

## Selected true flags are too rare

Truncate the selection to the empty set on prefix leaves choosing more than $`\gamma m^2`$ coordinates. This changes either law by $`o(1)`$ for fixed $`\gamma`$. Unless some selected coordinate has $`F_i=1`$, all the selected raw bits can now be read off from the prefix and the noise vector.

We bound this exception under the original independent law $U$ even for prefix-dependent selections. Write $J_i$ for the event that at least one of the two coordinates from index $i$ was selected. For either difference value $`v\in\{0,h_i\}`$, the total variation of the prefix law conditional on $`d_i=v`$ from its law under $U$ is at most the marked probability under $U$ for the pair $`e_i`$ in [the path proof](paths.md). The unmarked rows preserve rank on the translated equality space as well. Summing the marked probabilities over **indices** costs at most $`2\binom{h+1}2`$ as each pair occurs twice. Hence

```math
\sum_i U(J_i\cap\{F_i=1\})
\le\frac2Q\left(\gamma m^2+2\binom{h+1}2\right)
=O(\gamma)+o(1).
```

Both $`U(D)`$ and $`U(D^{(1)})`$ are bounded below by constants, the latter being $`(P/Q)\prod_{j=0}^{m-2}(1-j/Q)`$. Thus the selection has total variation at most $`O(\gamma)+o(1)`$ between the two laws, by the noise comparison. Letting $`\gamma`$ decrease proves the first statement.

This tests a proposed step in a general proof. Perfectly detectable collisions can be hidden from all sparse selections of raw coordinates in this sense. Taking short functions of the outputs restores a sparse informative family here. There is no proof that it always does.
