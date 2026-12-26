# A single layer already bounds the endpoints of the choices

Use [the labelled HC model and fixed set of choices](implicit.md). A circuit is decomposable on $N$ if it is an AND/OR DAG in which each AND has disjoint syntactic supports **on $N$** at its two inputs. Outside $N$ the supports can overlap arbitrarily. For this lower bound allow leaves of either sign on $N$, and even arbitrary predicates on all other inputs as leaves. The wiring and scopes are fixed before the input. Count binary gates and leaves, treating an outside predicate as one leaf. This is a relative version of decomposable negation normal form (DNNF).

**Claim.** If such a circuit of size $s$ agrees with native HC at just one weight $`n/3\le w\le 2n/3`$, and $h$ vertices are incident to $N$, then

```math
h=O(1+\log s).
```

In particular this is independent of the ordinary size assumption and any monotone matching lower bound.

## Why it applies to the implicit computation

In [the bag construction (2)](implicit.md#a-positive-dag-with-exact-cardinalities), each table gate mentions only the chosen labels owned in its subtree. In each term of a join the two child regions and the parent payment have disjoint owners. Test outputs on $p$ touch none of these labels. The outside thresholds in (3) touch none either. No restriction is needed on positive fan-out. Thus the positive answer is decomposable on $N$. Counting extra leaves costs at most a linear factor in the gate count plus the inputs, after omitting unused wires. A polynomial OR of different fixed trees with the **same** choice labels, or even with a common subset $N$, remains decomposable on that subset. Consequently (4) at polynomial size forces $`h=O(\log n)`$.

The distinction between width on choices and arbitrary sharing on those edges is essential. In particular, this conclusion does not apply with $N$ set to every negative label in a syntax if some of those labels are read without restriction by outside predicates in the implementation.

## Keep a common set of links and vary their pairing

Take $`r=\min(\lfloor h/4\rfloor,\lfloor v/100\rfloor)`$. It suffices to treat large $r$ since $`r\ge h/100-1`$. On the graph of $N$ take a spanning forest, with no isolated vertices among the $h$ endpoints. One side of its bipartition has at least $`h/2`$ vertices. Take $`2r`$ of them as leaves, each with a designated link in $N$ to a chosen neighbor on the other side. Centers can be shared. This uses [NATIVE's forest selection](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/support.md). Call the set of designated links $U$. It stays fixed throughout.

Complete the centers to a core of $`k-r`$ vertices disjoint from the leaves. Pair the leaves by **any** perfect pairing $`\pi`$. Make the core complete. Join each leaf to the whole core except that its designated link is variable. Join two leaves unless they are paired. Make all remaining vertices independent spares, adjacent only to arbitrary fixed subsets of the core. A clique meeting a spare has at most $`k-r+1\lt k`$ vertices. Other cliques contain at most one leaf of each pair. Thus the graph reaches $k$ exactly if at least one link of each pair is on.

At link weight $r$ the total weight before spare links is at most $`\binom{k+r}2\lt n/3`$ for all large $v$. There are $`(v-k-r)(k-r)\gt 2n/3-\binom{k-r}2`$ available spare links, since the left side is at least $`(0.49v-1)^2`$ and the right side is at most $`v^2/3-\binom{\lfloor0.49v\rfloor}2`$. Set enough high to attain $w$ exactly. Now all $`2^r`$ choices of one link per pair are true. Every other weight-$r$ choice is false. Only inputs outside $U$ were fixed. In particular the circuit's non-$U$ leaves can change value with the pairing.

## Fixed splits before the pairing is known

Use the balanced rectangle argument for DNNFs of [Bova, Capelli, Mengel and Slivovsky, Theorems 1 and 6](https://florent.capelli.me/publi/kc_meets_cc.pdf#page=4). Here we need the splits fixed on a designated subset even as other inputs vary, so the short argument follows.

Measure each gate by its syntactic support on $U$. Keep all gates even when their value becomes constant after the restriction. Smooth the circuit on $U$ by adjoining to each OR child the missing tautologies $`x_e\lor\neg x_e`$ for the support of the OR, using an AND chain. Do the same above the output for missing members of $U$. Children at every OR now have the same support. Added ANDs preserve decomposability. The new size $`s'`$ is $`O(r(s+1))`$, and the circuit and its gate supports were chosen independently of $`\pi`$.

Each true input has an accepting proof, following both children of an AND and one true child of an OR. Follow the larger-support child at AND. Starting at support $`2r`$, the first visited gate of size at most $`4r/3`$ has support at least $`2r/3`$, since an AND partitions its support and an OR preserves it. Charge the proof to such a gate. For fixed outside values and a gate with support $S$, inputs with accepting proofs through it are closed under crossing the $S$ side of one with the other side of another. Indeed in the latter proof, every sibling off the path at an AND avoids $S$. Replace the proof at the gate by the former one. A nonempty-support gate cannot occur twice in a proof, by the same disjointness. This argument needs neither determinism at OR nor a common variable tree.

For a split $S$ let $`c_\pi(S)`$ count pairs crossing it. Within the inputs charged to a gate, group orientations by the number selected on $S$. In one group any cross still has total link weight $r$, hence must select one per pair. Two orientations disagreeing at any crossing pair would give zero or two on that pair after crossing. Thus all crossing choices are fixed in a group. A gate covers at most $`(r+1)2^{r-c_\pi(S)}`$ orientations. The grouping is essential because correctness is promised at only one weight.

## Average against the fixed splits

Choose a uniform pairing solely for the following count. For any fixed balanced $S$ expose $`a=\lfloor r/3\rfloor`$ pairs successively. Take an unmatched member of $S$ by a fixed rule and its uniform remaining partner. This is always possible since fewer than $`2r/3`$ elements have been used before each step. At most one member outside $S$ has been used per earlier step. At least $`r/3`$ candidates outside $S$ remain among at most $`2r`$ choices. Therefore each step crosses with conditional probability at least $`1/6`$. The expected factor multiplying two to the negative number of exposed crossings is at most $`11/12`$ at each step, regardless of earlier outcomes. Any unexposed crossings only reduce that quantity. Thus

```math
\mathbb E_\pi\,2^{-c_\pi(S)}\le (11/12)^{\lfloor r/3\rfloor}.
```

The $`2^r`$ true orientations have to be covered for **every** pairing. Divide the gate bounds by $`2^r`$ and average. The same at most $`s'`$ splits work throughout, so

```math
1\le (r+1)s'(11/12)^{\lfloor r/3\rfloor}. \qquad (5)
```

This proves the claim. Randomness served only to count possibilities. The result applies even if the choice of successful gate, proof or prewired decomposition can depend on the input.

## What remains possible?

There may still be $`\Theta(\log^2 n)`$ choice labels, and the number of explicit masks can be superpolynomial. Many more negative occurrences may be handled if they are removed from the set of choices by a justified positive simplification. Conversely, the present test cannot exploit unrestricted positive fan-out **on** a linearly spread set of masked edges without some further argument.

There is a second consequence for the literal signed interface. If $N$ contains all the negative raw labels of the frozen answer and (4) is polynomial, its endpoints fit among the $`3v`$ spares of [sevenfold padding](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md) at order $`7v`$ for all large $v$. Label the padding accordingly. All those negatives then become constants. So for a growing interval at every large length, this particular structural hypothesis would already suffice by direct restriction of the signed answer at the larger length. It does not imply a positive circuit for the **entire** native function. Only the stated interval would be covered before the paid selector.
