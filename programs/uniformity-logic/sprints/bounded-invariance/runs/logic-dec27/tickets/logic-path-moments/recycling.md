# Reusing bits across a sequence of permutations

A stationary graph occupies $`u^2`$ bits. Sending its name as part of a small state at each cut would defeat the path rank budget. The following form of the Impagliazzo–Nisan–Wigderson recursion lets the initial graph pay for that coordinate once.

## A cut with a uniform point

Let $X$ be a finite set with a uniform initial point independent of all the seeds. For a fixed sequence of letters the point evolves by a prescribed permutation at each position, depending only on the letter and position. A separate deterministic memory with at most $W$ states can read the letter and point before and after the move, consult a fixed table, and update arbitrarily. The memory can also start as a function of the initial point. The final reward is in $`[0,1]`$ and depends only on the final point and memory. In particular **the memory cannot direct the permutations**.

Suppose two consecutive segments are generated from child seeds $`v,w`$ of $s$ bits each. Each segment may have its own deterministic expansion. Compare independent uniform child seeds with a uniform $v$ followed by one transition to $w$. The transition preserves uniformity and has operator norm at most $\lambda$ on centered functions in uniform $`L^2`$. All other letters are independent of the pair and initial point, and we can fix them.

Let $z$ be the point after the left segment. For fixed $`v,w`$ the map from the initial point to $z$ is a permutation. So $z$ is uniform independently of both seeds, even under the correlated law. Given $z$ and $v$ we can reconstruct the initial point by inverting the prefix, and therefore determine the memory at the cut. This reconstruction is only for the proof. For each state $i$ let $`l_{z,i}(v)`$ indicate that memory value. Let $`r_{z,i}(w)`$ be the reward on continuing from $`z,i`$. Conditional on $z$, the reward is

```math
\sum_{i=1}^W l_{z,i}(v)r_{z,i}(w).
```

For each term, replacing the transition by independent sampling changes the mean by at most $\lambda$ by the norm bound, since both functions have norm at most one. Average over $z$. The total error is at most $`W\lambda`$, with **no factor depending on the size of the point set**.

## Finite binary recursion

Pad $n$ positions with identities and unchanged memory to a binary tree of $`2^d`$ leaves, $`d=\lceil\log_2 n\rceil`$. A leaf uses $`s_0`$ bits, ignoring excess high bits if its alphabet needs fewer. Fix $`h\ge1`$. Given child width $`s_i`$, take

```math
b_i=\text{least power of two at least } h+\lfloor\log_2 s_i\rfloor+1,
\qquad s_{i+1}=s_i+2b_i.
```

A uniform parent of $`s_{i+1}`$ bits gives its low $`s_i`$ bits to the left child. Give the right child those same bits translated by XOR with a mask from the high $`2b_i`$ bits. Recurse on the assigned seeds. At each split the two child seeds have the required joint law **when the parent is uniform**.

The mask uses [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3](https://johanhastad.se/almostindep.pdf#page=10). Draw field elements $`a,b`$ from the two halves of the mask index in the binary field of degree $`b_i`$. Output the binary dot products of $b$ with the coordinates of $`a^j`$ for $`0\le j\lt s_i`$. Any nonempty parity averages to zero over $b$ unless its nonzero polynomial vanishes at $a$. The degree is at most $`s_i-1`$. Parity signs diagonalize the average translation, giving $`\lambda\le s_i2^{-b_i}\le2^{-h}`$. The [quadratic tower implementation](../logic-path-fidelity/amplify.py) and [field argument](../logic-path-fidelity/walk.md#a-short-cycle-of-independent-coordinates) at `867341d17871d6552ca64d5765f11ceae3d906cc` give polynomial bit cost.

To compare with independent letters, **split at the root first**. Replace its two children by independent uniform seeds with their own expansions intact. Now split each of the newly independent subtrees the same way. At every replacement the letters outside the subtree are independent of its seeds. The cut argument charges at most $`W2^{-h}`$ per internal node. Thus the overall error on the reward mean is at most

```math
(2^d-1)W2^{-h}.\qquad (5)
```

For $`d,s_0=O(h)`$ the root width is $`O(h^2)`$. For example $`s_{i+1}\le s_i+4(h+1+\log_2 s_i)`$ first gives $`\log_2 s_i=O(h)`$ through $d$ stages by a geometric bound on $`s_i+h+1`$. Substitution gives the quadratic bound. The recursion uses polynomial work in $n$ and $h$. It uses no extra random choices when expanded. In [moments.py](moments.py) the routines are `plan` and `words`.

## Why the hypotheses matter

Uniform marginal points alone are insufficient. Use just one cut, seeds of 21 bits and field degree eight. Allow the first segment to **overwrite** its point with the left seed. XOR in the right seed and accept exactly on the translation support. The overwritten point is marginally uniform. With correlated seeds acceptance is certain. Under independent seeds its probability is at most $`2^{16}/2^{21}=1/32`$. The loss exceeds the one-state prediction $`21/256`$ because the point discloses the entire left seed.

[Impagliazzo, Nisan and Wigderson, STOC 1994, Theorems 1 and 2](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/INW94/proc.pdf#page=3) give the communication and recursive hybrid method. At a cut the uniform crossing point serves as shared randomness, leaving the memory as the only message. [Hoza, Pyne and Vadhan, ITCS 2021, Definition 1.2 and Theorem 1.4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol185-itcs2021/LIPIcs.ITCS.2021.7/LIPIcs.ITCS.2021.7.pdf#page=2) give a width-independent result for permutation programs with a designated accepting vertex. Here the memory updates may merge states and the reward can read any final point. We use the direct communication argument, with a uniform start. No novelty claim is made for the generator.

Run `python3 -B recycling.py`. [The check](recycling.py) enumerates all 8,192 seeds of a two-level toy recursion and all 16 independent four-letter strings. Both child blocks have uniform marginals. A test comparing the initial and final points moves from $`1/2`$ to $`17/32`$, within the computed bound. A three-state counter with merging updates gives $`1/5`$ under both laws. The script also checks the arithmetic of the overwrite obstruction. The small example tests an expectation comparison only. There is no assertion of independent samples or a distributional guarantee on an arbitrary transcript.

## Formal scope

From `lean/` run

```sh
~/.elan/bin/lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-moments/Cut.lean
```

[Cut.lean](Cut.lean) checks the reindexing and one-cut charge in Lean 4.19.0. Model both seed-pair laws by equally long lists with multiplicity. The reward is in integer units from zero to $K$. The prefix for a fixed left seed permutes the list of points and has a supplied inverse. The memory can depend on the initial point and left seed. The continuation can read the point at the cut, memory and right seed. Given an error bound $E$ on sums for an arbitrary left indicator times a bounded right reward, `cut` bounds the difference of joint sums from above by the point count times $WE$. Apply again with reversed laws. Dividing by the common point count, pair count and $K$ cancels the point count entirely. Both `condition` and `cut` use `propext` and `Quot.sound`. The proof assumes the rectangle bound, proved above from the operator norm. It leaves the field, norm calculation, recursion and application to the score to the hand arguments.
