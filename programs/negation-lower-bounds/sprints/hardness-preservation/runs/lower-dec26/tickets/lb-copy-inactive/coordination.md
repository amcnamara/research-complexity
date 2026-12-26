# How many other copies have to be consulted?

This comparison isolates the cost of choosing **one realization** on the separated family. Its conclusion is about forcing [the smaller product (18)](selection.md) by monotonicity. The linear gate budget for the original identity remains a separate issue.

A tester fixes a rule giving each retained copy its ordinary flags. Each copy knows its own local path system. It may inspect the local systems of at most $d$ other copies, including their retained or discarded status. The rule may depend on the copy index, $h$, and the fixed forbidden graph. It may choose which copy to inspect next based on earlier replies. It has no further input about the experiment. In particular it cannot read the whole retained set for free. This measures information in the **test selection**, with no charge on computation by the tester. The answer $G$ sees the original logical input alone.

Assume every retained set of size $k$ is available, and discarded inputs may be arbitrary accepting words. Say a rule forces recovery if every increasing answer passing the selected tests contains by wires and constants a product with $`T=\Theta_\delta(h/b)`$ factors of the same sequence on side $`\ell=\Theta(b)`$. Then the least inspection order sufficient for recovery is

```math
\begin{array}{ll}
\Theta(J^2/\log_2 J) & \text{for no forbidden pairs},\\[0pt]
\Theta(J^2) & \text{in the worst case over the allowed sparse exclusions}.
\end{array}
\qquad (22)
```

The upper bounds below use a fixed list of auxiliary copies. In both regimes they need arbitrary accepting fills at just one positive test and all-high discarded values at the negatives. The lower bounds allow adaptive choices, even with broader correctness requirements on the positives as in [the clause comparison](limits.md#too-few-local-negative-words). The different constants implicit in the smaller side and the number of factors can affect constants in the inspection bound.

## Upper bounds on information per reply

There are $`O(n/J^2)`$ boxes per copy, so the total number of vertices in a local separated system is at most this many. With $s$ paths, describe the oriented starts by a subset of size $s$ of the $n$ points, sorted in fixed order, and list the step sequences with terminators using a constant alphabet. This costs

```math
O\!\left(n/J^2+\log_2\binom ns+\log n\right)
=O(n\log_2 J/J^2)
```

bits, including the retained status. Empty systems are allowed. In the worst-case comparison take $E$ to include every pair of sites within unit distance $`\lfloor J\rfloor`$ or less in the same copy, where distance counts unit moves. This costs $`O(tn\,8^{J+1})=O_\delta(hD_0^3)`$ pairs. Now $`s=O(n/J^3)`$, so the same description costs $`O(n/J^2)`$ bits.

If the reply length is $B$ including padding, the local choices of one word are bounded by $`2^{(d+1)B}`$, since the rule determines the next index from the previous replies. Its own system counts once. By [equations (20) and (21)](limits.md#too-few-local-negative-words), $`(d+1)B=\Omega(b)`$ is necessary for recovery. This gives both lower bounds in (22), since $`n=\Theta(b)`$.

## Many equally sized systems per auxiliary copy

We need many different endpoint sets that can be reached by **raising** a common assignment on the auxiliaries. First count sets of a fixed number $q$ of separated paths in an individual good copy, in the sense of [the single-copy estimate](selection.md#availability-in-individual-copies).

**No forbidden pairs.** Take $`q=\lfloor c_2 n/J^2\rfloor`$ for a sufficiently small positive constant $`c_2`$. Use just the move $`(x,y)\mapsto(x+y,y)`$. Except for an $`O(J/r)`$ fraction of points the end is in a different box, since the scaled residue of $y$ must otherwise have cyclic distance at most $`\lceil J\rceil`$ from zero. Each earlier pair occupies at most $`2\lceil J\rceil^2`$ sites in its two boxes. Forbid both ends from visiting them. Since the move is a permutation this removes at most $`4q\lceil J\rceil^2`$ starts. Thus at every step there are at least $`n/4`$ choices of an unordered pair eventually. Fix a direction for each if needed. This supplies at least

```math
(n/4)^q/q!\ \ge\ 2^{\Omega(n\log_2 J/J^2)}
```

different sets of pairs.

**Any permitted exclusions.** Take $`q=\lfloor c_3 n/J^3\rfloor`$ with sufficiently small fixed $`c_3\gt0`$. Delete **all** vertices of boxes used by the earlier paths before taking the next walk. At most $`q(L+1)\lceil J\rceil^2\le\alpha n/1024`$ sites are then deleted. Prune afresh and use [the branching estimate for (19)](local.md#many-local-systems-avoiding-the-forbidden-pairs). Also exclude any start that can reach two distinct vertices of one box in the original graph within $L$ steps. This costs $`o(1)`$ even on the pruned graph by [(11) and the dilation](separation.md#boxes-with-no-short-translations), since the remaining order is at least $`7n/8`$. The walk only uses original moves and stays. Thus each next path can avoid all used boxes and be separated internally after loop erasure. There are still $`\Omega(nD_0^8)`$ endpoint choices per step. Choose the path deterministically given the earlier pairs and this pair. Dividing the ordered count by $`q!`$ gives at least

```math
(c_4 nD_0^8)^q/q!\ \ge\ 2^{\Omega(n/J^2)}
```

different sets for some $`c_4\gt0`$. In both counts all selected endpoints avoid $E$ within their own pair.

## Encoding the one failed copy and its maximal negative

Let $d$ be a sufficiently large constant times the claimed order in (22), rounded up. Choose $d$ good auxiliary copies and $k$ other good dummies. The other good copies will hold variable inputs. In the auxiliary copies use the preceding families of exactly $q$ paths. Their Cartesian product has enough distinct tuples to encode the index $i$ of any variable copy together with any maximal negative $z$ of the smaller graph. Indeed $`\log_2 t+3b'=O(b)=O(n)`$, while the constant in $d$ can be chosen arbitrarily large. Fix an injection and representatives in advance. The information being requested is in the actual endpoint sets. The tester supplies no extra flags for the choice of indices.

The positive system is on the $k$ dummies. Give one of them one path and $d$ others $q$ paths each from the same type of families. Spread the remaining $`m-1-dq`$ paths on the remaining dummies using [the per-copy bound](selection.md#availability-in-individual-copies). This is possible since $`d=o(k)`$ and $`dq=o(m)`$. The negative system for $`(i,z)`$ exchanges precisely those first $`d+1`$ dummies for the auxiliaries carrying its tuple and copy $i$ carrying a single fixed repair path.

Here are the rules, defined also outside these systems.

* Each dummy uses ordinary regional pins. Each auxiliary uses [the construction with individually compulsory sites](local.md#a-common-lower-assignment-in-a-variable-copy) on **all** its sites, with no smaller graph and no repair pair. With all sites high and no loops at the $R$ labels this common lower assignment accepts. Given the local paths the auxiliary can raise ordinary flags to produce their endpoint product. These choices are local.
* Every variable copy has one fixed allowed repair path. If its own system consists of that path, it reads the $d$ auxiliary systems. If their tuple specifies this variable copy $i$ and a maximal negative $z$, it gives its repair embedding at $z$. Its site function is just the prescribed OR by (13). All other cases can use ordinary regional pins. Decoding the index $i$ ensures that even on system choices outside the comparison at most one variable copy uses an expensive embedding. Copies outside these roles can also use regional pins.

The restriction puts dummies at their positive words with all sites high and auxiliaries at their common lower assignment with all sites high. Place the variable copies at the embeddings with their repair sites low and all others high, as in [the single exchange](selection.md#the-missing-path-specifies-a-maximal-negative). Any remaining copies are high. If every variable copy accepts, the positive dummy test lies below the restricted input. If some $`y_i`$ rejects, increase it to $z$, raise the auxiliary words to that tuple and all discarded copies to high. This gives the negative test above the input with only the repair pair low. Thus (18) follows with $`T\ge t-k-d-o(t)`$. The controls on retained copies still cost only $`O(mJ+(d+1)b)=O(mJ)`$ changes from the loops baseline.

This proves (22). The auxiliary copies matter because a tester selecting a word from a short local description has too few different negative tests of one copy. The [local construction without the box requirement](local.md) fits the full description in one copy instead.
