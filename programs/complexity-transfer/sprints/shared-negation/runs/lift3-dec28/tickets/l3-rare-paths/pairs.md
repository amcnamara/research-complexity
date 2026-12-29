# One observer for all series and parallel reductions

Use the [assigned comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The ordered split graph, link trees, requests, matching, constants and singleton first-core charge are fixed first. Write $`P=16v`$, $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. A positive contains a coherent global address row and a negative is covered by common two-entry edge tables meeting the local charges. Decide both full closures with zero error. Other answers are free. Count physical binary AND and OR and unary NOT once each, including input complements. The circuits are nonuniform with free wires, fan-out, depth, inputs and constants. An observation is a single monotone circuit followed by a decoder seeing only its report. Height counts strict changes of the entire report on a physical chain.

The [parent](../l3-dependent-switches/result.md) at `ffaa5b465627671d3302e976da40e021897242e5` gives the data $B$, omitted vertices $T$ and affine projection $Q$. To recall the interface, the local monotone [detector](../l3-dependent-switches/laws.md#no-height-from-the-original-extreme-laws-at-a-common-baseline) of linear cost and length specifies all raw lists off $T$, with its two signs available at matched data weight. $Q$ projects the coherent assignments using the affine hulls off $T$ and no restrictions at $T$. A positive requires a point of $Q$ meeting the raw lists at $T$. Such a point excludes a negative, since every local covering equation is affine and summing them would give the odd total charge with each incidence term canceled. On the installed one-bit switches the detector omits precisely the permissions and stays fixed along every opening path.

Here is a single $`O(P^5)`$ monotone observation sufficient on the full promise. On every nonempty installed projection it has at most $`1+r_*`$ changes at fixed data, where $`r_*`$ is the number of ambiguous positions of its reduced lists at the last word, counted as zero if the final guard or nonemptiness test fails. At an independently open last set,

```math
 r_* \le n_*-\dim K_* .
```

Here $`K_*`$ is the irreducible space of directions under the operations below and $`n_*`$ its length. If $`r_*=0`$ there are **zero** changes on a chain of one required sign. In particular a space reducing to nothing has this guarantee simultaneously on all orders, all translations and all parameters. There is no condition on the frequency of the order. The $`O(P/\ell)`$ bound applies whenever the remaining corank is $`O(P/\ell)`$. The first example has [exponential overflow after local consistency](transversal.md) even at the last independently chosen prefix.

## What the circuit reduces

Empty projection gives a constant negative answer on this data slice. For each vertex of $T$ with at most two possible tuples in $Q$, use as zero the tuple of one common projected point, computed by elimination. Represent the other tuple by one if it exists. A constant position is zero throughout. This convention yields a binary subspace $K$ of coordinate values. Use the corresponding raw tuple flags for the two lists, with a missing label always disabled. These flags are positive in the raw input given both signs of $B$. They completely specify which points of $Q$ are permitted. If a projection has more than two values at a vertex, supply the full raw record on the slice and use the full signed affine-hull decision instead. All these cases are selected from $B$.

Given lists $A_i$ of binary values, start an acceptance guard at one. Use a fixed priority among the following available operations on $K$, independent of the lists. All maps act as identity on untouched positions.

| Condition | New space | List or guard |
|---|---|---|
| Every $`z\in K`$ has $`z_i=0`$ | Delete $i$ | Require $`0\in A_i`$ |
| $`e_i\in K`$ | Delete $i$ | Require $`A_i\ne\varnothing`$ |
| Every $`z\in K`$ has $`z_i=z_j`$ for distinct positions | Identify the two positions | $`A_i\cap A_j`$ |
| $`e_i+e_j\in K`$ for distinct positions | Replace the two entries by their sum | $`A_i+A_j=\{a+b:a\in A_i,b\in A_j\}`$ |

Use binary addition in the last row. AND the requirements into the guard. The new space is always the image under the indicated map. The first and third maps lose no information about a possible choice. The second and fourth have respectively the unit and the two-position vector as kernel generator within $K$. Every allowed projected value extends to the desired local assignment by adding this generator if necessary. Thus at every step feasibility is exactly guard and feasibility in the new system. The sum list uses two ORs of two ANDs. In particular the choice to combine two positions does not require knowing that some raw list has become a singleton.

The pair operations are the usual two-element circuit and cocircuit reductions of a binary matroid. They need no externally given graph or recognition of a particular hidden layout. Stop at $`K_*`$ when no rule applies.

### Why the choice of reductions is harmless

The terminal state is independent of order up to renaming, keeping the lists and the guard as functions. To see this, compare two first steps. On disjoint coordinates the two operations remain available and commute. Equality or constancy persists upon taking the other image, and a supported direction stays supported with the same values. Two overlapping equalities combine by a three-way intersection. Two overlapping sums combine by a three-way sum, since either other pair direction projects to the new pair direction. A fixed coordinate in an equality forces its mate fixed. Deleting both by fixed tests agrees with intersecting first. A free unit in a sum pair forces its mate free and the two nonemptiness tests agree with the nonempty sum test. A fixed coordinate cannot support a sum direction, nor can a free one participate in an equality.

An equality and a sum sharing just one coordinate are incompatible by evaluating the equality on the sum direction. When both hold on the same pair, identification leaves a free bit and summation leaves a fixed zero. Both tests give exactly nonempty intersection, and the other coordinates are the same projection. This exhausts the cases. Every fork thus joins and length decreases strictly, so induction on the length gives the same terminal result. When a previous guard has failed, later lists are irrelevant to feasibility.

### Independence survives

A set $S$ is independent if no nonzero direction lies entirely on $S$. Assume that the raw two-choice set has this property and that the guard and remaining lists are live at the end. A previously empty list could only give a subsequent empty list or a failed guard, so all intermediate lists are live. Replacing raw addresses by their allowed labels only shrinks the ambiguous set.

At a deletion or identification, a direction on the new ambiguous positions lifts to one on the old ones. In an identification a surviving ambiguous coordinate requires both old positions ambiguous. For a sum, at most one of the two positions could be ambiguous because their pair is a direction. An ambiguous sum has exactly one such position. Given a direction supported on the new ambiguous set, lift with a zero in the other position by adding the pair direction. If the sum was fixed, lift zero on both. In all cases a nonzero image has a nonzero lift. Thus the remaining ambiguous set is independent. Deleting those coordinates must preserve the dimension of $`K_*`$, proving the stated corank bound. This uses only the **actual last mask**. For a failed guard or empty final list the report below rejects throughout and no corank estimate is needed.

## What is reported and charged

Let $N$ be the guard AND nonemptiness of all reduced lists. Let $M$ be $N$ AND occurrence of a pair. On live lists compute both signs of the candidate value per position by the two list flags. On singleton lists these are exact, so positive dual-rail gates for membership in $`K_*`$ give the exact decision there. Let $V$ be this membership bit AND $N$. Give

```math
 M,\qquad M\lor V,\qquad M\land [a\in A_i^*]
```

for the final lists, plus $B$. Use the parent [weight clips](../l3-dependent-switches/laws.md#implementation-and-scope) at every data weight, obtaining the opposite sign of each data bit at equality by counting all other data bits. If $M$ is zero the second signal decides. Otherwise the decoder sees all remaining lists and can rebuild $`K_*`$ from the data, then check consistency with all singleton constraints. All operations preserve the promise by the affine argument above. The decoder has no auxiliary measurements.

At fixed $B$ the lists and guard increase with the raw inputs. Before $M$ rises, $V$ can change at most once. At entry all lists are live with at least one already ambiguous. At most $`r_*-1`$ additional changes can occur after entry. This proves the bound, with the stated constant-sign refinement. If $N$ fails at the last word all signals are zero throughout.

For each of $`O(P)`$ data weights compute a basis and orthogonal equations by row reduction at $`O(P^3)`$ cost, with both signs of every data computation. In each of $`O(P)`$ steps all pair tests cost $`O(P^3)`$ by comparing columns of the basis and of the orthogonal equations. Use a prefix scan over the tests for the chosen action, and a no-action state after termination. Determine each selected index in one-hot form. Sum, copy or clear the corresponding columns of the basis using these index flags, without compacting the other positions. Keep a live-position bitmap. Recompute bases by elimination within the same cubic allowance. The column update can even route one source per destination and row by a scan of the source indices. Lists follow the chosen operation with the same data flags. This gives the claimed fifth power including data thresholds and clips. Two binary searches on data weight and the weight of the chosen list or raw record, followed by dual-rail elimination, give a signed decoder within the same gate order with at most $`2\ell+O(1)`$ NOTs. A separate signed construction is needed for a growing NOT saving.
