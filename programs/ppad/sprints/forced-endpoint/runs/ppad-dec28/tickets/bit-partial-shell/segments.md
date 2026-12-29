# Charging a scan even with truthful copies

Use [the two tests and the common suffix](realize.md). We prove that if the selected bits miss a difference, there are six-local instances on which every exact deterministic fixed scan satisfies

```math
D+\log_2 w=\Omega(m).
\qquad (2)
```

Here $D$ counts distinct repeated **physical** names among all charged positions. Width $w$ bounds the number of states per step, with the decision included at the end. Adding a final bit instead changes (2) by at most one. The sequence may have arbitrary finite length. The sequence and transitions are chosen for the entire description, with arbitrary preprocessing. In particular (2) implies linear distinct repeats at polynomial width and exponential width at zero repeats.

The default claim uses raw names with no supplied absolute coordinates. More generally, first fix all three constants below.

* Allow at most $q$ additional true absolute coordinate fields for the selected sites, horizontal or vertical, at fixed offsets.
* Allow any bijection on the full word fixing zero and the first bit. Require each forward output to depend on at most $a$ raw positions and each raw position to feed at most $b$ forward outputs, where $`a,b\ge1`$. This second parameter bounds **occurrences** in the forward map. An inverse row cap alone does not imply it.

Then choose the graph family. Bound (2) holds for *every* such map and scan. The constants can depend on $`q,a,b`$. Permutations are included. There is no inverse hypothesis needed for this lower bound. The usual bare upper bound after a bounded inverse concerns a different direction. The [one-bit exchange](exchange.md) separately supplies an example that survives all bounded two-way changes even without bounding occurrences.

## Choosing the graph before the order

Put $`\lambda=(2+q)b`$, $`p=2^{-\lambda}`$, $`\rho=p/2`$. We need simple graphs $G$ with constant maximum degree $`\Delta`$ in which any two disjoint sets of size at least $`\rho n/2`$ have an edge between them.

An elementary existence proof takes the undirected union of $k$ independent uniform permutations on $n$ indices, ignoring loops and repetitions. For fixed sets, one permutation avoids mapping the first into the second with probability at most $`(1-\rho/2)^{\rho n/2}`$ by sampling without replacement. A union bound over at most $`4^n`$ pairs works for fixed $`k\gt 4\ln(4)/\rho^2`$. This gives degree at most $`2k`$. No external graph result is required for existence.

For explicit polynomial-time printing at square sizes $`n=s^2`$ one can use the established [Margulis and Gabber–Galil construction, Hoory, Linial and Wigderson, 2006, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). Only this implementation uses the spectral theorem. The eight neighbours on the square torus modulo $s$ are the two shears adding twice the other coordinate, their variants also adding one, and all four inverse moves. The nontrivial adjacency spectrum is bounded above by $`5\sqrt2`$ at degree eight. Lazify by averaging the transition operator with identity. Its norm on the orthogonal complement of constants is at most $`\theta=(1+5\sqrt2/8)/2\lt1`$, since all the resulting eigenvalues are nonnegative. Take a fixed power $l$ with $`\theta^l\lt\rho/2`$. For sets $I,J$ the transition sum from $I$ into $J$ differs from $`|I||J|/n`$ by at most $`\theta^l\sqrt{|I||J|}`$, by decomposing both indicators along the constant vector and its orthogonal complement. The sum is positive for the required pairs. Use the simple support of these walks with loops deleted. Enumerating them uses $`O_l(n)`$ indexed operations up to arithmetic and duplicate removal. The degree may be large, but is fixed before constructing the instance. In both versions $`f=O(n)`$ and $`m=5+2n+2f=\Theta(n)`$.

## Cutting a common sequence

In the extension with fixed selected bits, every input slot is a constant or a copy of an individual bit of $U$ or $V$. The flag words in both address coordinates are fixed even when the **actual** selected labels at those coordinates could differ from the extension. Each data variable appears in the supports of at most $`\lambda`$ distinct encoded slots. Each slot depends on at most $a$ variables.

If $`aD\ge n/8`$ then (2) already holds. Otherwise fix to zero every data variable feeding a repeated physical name. This removes fewer than $`n/8`$ variables in total. Every repeated read is now constant. Append ignored reads of skipped slots. Count incidences of surviving variables with their physical slots, at most $`2\lambda n`$ incidences in the resulting sequence. The computation can be run with every assignment of the survivors.

Set $`\delta=p^2/(128\lambda)`$. End a segment whenever its incidence count first reaches $`\delta n`$. Allow one last segment for the remainder. There are at most $`B=\lceil2\lambda/\delta\rceil+1`$ segments with at most $`\delta n+a`$ incidences each. Assign each segment an independent fair red or blue tag **in the proof only**. A variable belongs to a side if every segment containing one of its incidences has that tag. Every survivor occurs somewhere since a bijection distinguishes the extension inputs. Each variable has probability at least $p$ of belonging to either specified side.

For each group and side the count has expectation at least $`7pn/8`$ and variance at most $`n\lambda(\delta n+a)`$. Indeed two indicators are independent for disjoint segment lists, and an indicator can share a segment with at most $`\lambda(\delta n+a)`$ indicators including itself. For sufficiently large $n$ the probability that any of the four counts is below $`\rho n`$ is at most

```math
4\,\frac{2\lambda\delta n^2}{(3pn/8)^2}=\frac49\lt1.
```

Choose a successful tagging. No selected red variable and selected blue variable can enter the same read. In each group take a matching between the two sides, deleting both endpoints and **all** their neighbours after each choice. Until $`h=\lfloor\rho n/(4(\Delta+1))\rfloor`$ choices have been made, each side has at least $`\rho n/2`$ indices left. Thus edges exist at every step. The resulting matching is induced, even for edges within one side. Fix all variables other than its endpoints in each group to zero. We have two induced matchings of size $`h=\Omega(n)`$ and a constant number of segments, each of which now depends on data of only one side.

## Two simultaneous tests with unrestricted double-pass answers

Write $`x=(x_1,x_2)`$ and $`y=(y_1,y_2)`$ with each component in $`\{0,1\}^h`$. In matching $i$ put $x_i$ on the red endpoints and the bitwise complement of $y_i$ on the paired blue endpoints. Its independence test now passes exactly for $`x_i\subseteq y_i`$ in the coordinatewise order. Consequently passing in **both** directions is equality.

Run the scan on the extended word at each of the $`2^{2h}`$ choices $`(x,x)`$. Both tests pass. We prescribe no output on these words. Group by the sequence of states immediately after each segment, including the last. If $x$ and $y$ have the same record, then running on $`(x,y)`$ or $`(y,x)`$ gives the same record and decision. This follows by induction over the segments, since the entering state agrees and each segment sees an unchanged input from one of the two runs.

* For a record that accepts, the second component $x_2$ determines the whole pair $x$. Otherwise, given the same second component and two different first components, one direction of crossing fails the first test and passes the second. That is a **true no** word of the fixed graph.
* For a record that rejects, the first component determines the pair. A difference only in the second yields a direction with first test passing and second failing, a **true yes** word.

Thus a record holds at most $`2^h`$ pairs. Equivalently, append the second component to accepting records and the first component to rejecting records to obtain an injection. We have $`2^{2h}\le w^B 2^h`$, proving (2). [Cross.lean](Cross.lean) verifies the two-direction comparison, the replay of whole segments and this cardinality bound with a finite type of records. The grouping, graph, geometric realization and asymptotic estimates are hand arguments.

## Directions of transfer

Together with [the raw test](windows.md#one-pass-in-raw-names), this proves the full worst-case placement criterion. For each bad fixed mask there is a sequence of printed descriptions, with polynomial-width cost $`\Theta(m)`$ in both distinct and total extra reads. This lower order is $`\Omega(L/\log L)`$ for the usual fixed-slot description length $`L=\Theta(m\log(m+1))`$. A free choice of constant locality for the proposals suffices, and locality six already witnesses necessity. There is no assertion of necessity for every smaller proposal locality.

For an example of a simultaneous change on both sides of the criterion, keep $X$ and replace $Y$ by its bitwise XOR with $X$, fixing all other fields. This is a whole-cube involution preserving the literal half and zero with row sizes and forward occurrences at most two. The raw equality test inspects corresponding coordinate pairs together and can recover them in that order. Thus all good masks retain zero repeats. Use $`a=b=2`$ in the lower bound for every bad mask.

The fixed-copy quantifier is essential. One chooses the graph **after fixing** the number of coordinate copies. The [paired family](exchange.md#the-paired-family-alone) can lose its lower bound to just one copy. Here a prescribed constant number of copies does not improve the worst case, even when the complete proposed address is aligned on every input used in the contradiction. The graph degree in this proof depends on the fixed copy and occurrence bounds. No single degree is claimed to defeat unboundedly many true copies.

One can even fix **one family across the masks and radii** at a higher locality. The 150 witnesses use just 38 distinct recipes in [the replay](switches.py). Insert a six-bit field immediately after $g$ choosing the recipe, copy it in both maps and repeat any recipe on unused codes. All blocks are separate. The source rules on $`g=0`$ are common, and each answer is still blue. On the slice with the selected recipe fixed, the three local indices and every flag displacement stay in that block. The proof of (2) goes through unchanged since the extra field is constant on that slice and the same $G$ works for all recipes. This costs six more vertex bits and at most twelve inputs per row in total. The six-local statement uses an instance family chosen separately for each failed test.
