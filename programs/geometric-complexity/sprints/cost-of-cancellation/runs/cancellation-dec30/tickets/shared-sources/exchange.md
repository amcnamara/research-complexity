# Moving both price indices for the cost of the array

The inputs to this lemma are two colorings of $`n`$ positions with the same counts of each of a fixed number of colors. Fix a positive scale $`s`$. Every color flag is either $`0`$ or $`s`$ and there is no assumed separation between two payloads. One set of decisions permutes positions from the first coloring to the second. The permutation depends solely on the flags. No ordering within a color is prescribed.

**Cost.** The control takes $`O(n^2)`$ binary maxima. Applying the permutation to any one real vector with entries of magnitude at most $`3s`$ takes a further $`O(n)`$ maxima. Every comparison is strict on these inputs and its choice is fixed for given colors, including when some payloads are zero. The maps extend continuously and homogeneously as signed graphs to all inputs. The permutation assertion is only for the specified data.

The underlying compaction idea is classical. In particular [Asharov, Lin and Shi, v2, Theorem 4.13 and Algorithm 5.2](https://arxiv.org/pdf/2010.09884v2#page=20) use a partial exchange, gather the remaining colors, exchange recursively and reverse the routing. This proof includes the needed variant because the resources here are strict signed maxima with arbitrary real data and shared control. It allows quadratic control work, makes no depth claim and needs no asymptotic sorting theorem.

## Arithmetic with a common scale

For an integer multiple $`z`$ of $`s`$ and integer $`j`$, the bit for $`z\ge js`$ in units of $`s`$ can be written

```math
          \min\{s,\, [\,2(z-(j-3/4)s)\,]_+\}.                            \qquad (8)
```

Both comparisons are strict. This suffices for counting flags by free sums, thresholding, conjunction and negation. For a flag $`b\in\{0,s\}`$ and $`|x|\le 3s`$, use

```math
           [x+4(2b-s)]_+-[4(2b-s)]_+.                                    \qquad (9)
```

The result is $`x`$ for $`b=s`$ and zero otherwise with strict comparisons. Select the two alternatives separately and add. This avoids requiring a bound of $`3s`$ on the *difference* of payloads. Conditional on the colors, every output is exactly the routed input, with no residual dependence on the scale or tests.

## Two fixed sparse graphs

The proof uses nonuniform graphs at each size $`N`$. For some sufficiently small absolute $`\epsilon\gt0`$ the following hold.

1. A graph on the positions has $`O(N)`$ edges and meets every pair of disjoint sets of sizes at least $`\epsilon N/2`$ by an edge between them. Indeed take $`\lceil cN\rceil`$ independent random ordered pairs, ignore orientation and discard loops and repeats. For fixed sets the miss probability is at most $`\exp(-cN\epsilon^2/4)`$. Union bound over at most $`4^N`$ choices with $`c`$ sufficiently large.
2. For $`N`$ sufficiently large there is a bipartite graph from these positions to $`b=\lfloor N/4\rfloor`$ slots, with eight distinct neighbors per input. Every nonempty $`H`$ of size at most $`\epsilon N`$ has a slot adjacent to just one member of $`H`$. To see this, choose neighbors independently across inputs, without replacement within an input. If $`h=|H|`$ and all occupied slots have at least two members, at most $`4h`$ slots are occupied. The probability of any such failure for this size is bounded by

```math
 \binom Nh\binom b{4h}(4h/b)^{8h}
 \le \left[\mathrm e^5 (N/h)(4h/b)^4\right]^h
 \le \left[C(h/N)^3\right]^h .                                         \qquad (10)
```

Use $`b\ge N/5`$ and $`\epsilon`$ so small that $`4\epsilon N\le b`$ and $`C\epsilon^3\lt1/3`$. Summing over $`h\ge1`$ proves existence. For small sizes take just the complete first graph and finish there. Randomness is used only for existence of the fixed wiring.

## Two colors

Mark a mismatch from one to zero red and a mismatch from zero to one blue. There are equally many. Visit each edge of the first graph in a fixed order, pairing its ends if they are still marked with opposite colors and unmarking both if so. This is a fixed list of $`O(N)`$ Boolean tests with updates of just two flags per color. Each chosen edge swaps two entries using (9). No remaining opposite pair is adjacent, since it would also have been available when its edge was visited. Thus fewer than $`\epsilon N`$ marked positions in total remain. Each unmarked position has its final value for this stage.

Use the second graph to assign the remaining set $`H`$ injectively to the slots. At each step take a slot with a unique current neighbor in $`H`$, assign the corresponding edge and remove that input from $`H`$. Previously used slots have no remaining neighbors. This rule works down to the empty set. It costs $`O(N^2)`$ for a fixed circuit. Unroll $`N`$ steps, giving empty steps no effect. In a step sum current incoming bits at each slot. Detect equality to one by (8) and choose the first such slot by testing prefix sums. Test the incident edges against the remaining marks, save the chosen edge and update the marks. There are $`O(N)`$ edges and slots per step. For each edge sum its selection bits over steps. These are again bits. No payload has been moved during this assignment.

Send the remaining colors to the slots through the selected edges, leaving other slots blank. To move real payloads, gather through the same $`O(N)`$ edges with (9), use zero elsewhere, do the two-color exchange recursively on the slots, then send back through the same edges in reverse. Use the returned value only at a remaining marked position. All the real sums used as payloads have at most one nonzero summand. The recursion exchanges opposite colors and fixes unmarked positions, so induction gives a product of disjoint swaps of the original misplacements. Each input's correct destination is determined independently of its value. The control and additional work for one real vector satisfy

```math
 C(N)\le C(\lfloor N/4\rfloor)+O(N^2),\qquad
 V(N)\le V(\lfloor N/4\rfloor)+O(N).
```

In particular there is no iteration of the real data transfer during the quadratic assignment of the flags.

## More colors and pair coordinates

Align one color at a time, permuting the other flags as payloads. An already aligned color is never at a mismatched position, so each later exchange fixes it. There are only a constant number of stages. The decisions throughout depend on the initial colors and target sets, with arbitrary deterministic conventions fixed in advance. The resulting order inside a color can vary with the partition. Stability would be an additional constraint.

For an array of singles and unordered pairs, form a symmetric $`n`$ by $`n`$ matrix with the singles on its diagonal and pairs off the diagonal. Apply the same sequence of choices to every column and then every row. If $`P`$ is the permutation matrix the result is $`P W P^\top`$. Both occurrences of a given pair go to the corresponding pair. Intermediate payloads stay bounded. The cost is $`C(n)+2nV(n)=O(n^2)`$, counting every real switch and using the Boolean decisions once. Since the comparisons on such a realization are strict, this is also its exact linear action on all ambient increments in a neighborhood.

## Verification

[Exchange.lean](Exchange.lean) checks strictness and the exact values in (8)–(9) in `bit` and `wire`, and records the same permutation on both indices of an arbitrary increment in `bothIndices`. [exchange.py](exchange.py) checks all 12,870 pairs of binary masks of equal weight on eight positions. In 2,192 cases the first stage leaves two marked positions to be routed recursively. The returned maps fix all agreements and are involutions. One 32-position case sends eight remaining marks to the buffer and checks both indices on a symmetric array. These finite fixtures use complete graphs with disjoint bipartite holes and nested neighborhoods inside each hole. They test the exchange logic. The size estimate for the asymptotic networks and (10) are hand proofs.
