# The cut test survives the separation condition

Here is a stronger charge than [the cut test (15)](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/avoid.md#choice-of-tests) for the particular maps used here. It uses the [reviewed rank restriction](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-ranks/review.md), which concerns the finite rank lemma only. There is no need for a lower bound on wire distances.

Keep any fixed positive density of whole copies, $M$ sites in total, $`M=\Theta(h)`$. Fix every other copy to a permitted assignment. Use the same

```math
m=\lfloor hJ^3/D_0\rfloor,\qquad
L=\lceil C_0 J\rceil,\qquad
D_0=\log_2 b,\qquad J=\log_2 D_0
```

and the same sufficiently large length constant as [before](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md#proof). Take **any** forbidden graph $E$ with $`O_\delta(hD_0^6)`$ pairs on the retained sites. Only the two endpoints of an individual path have to avoid an edge of $E$. Keep the [separated systems](sound.md#claim) of $m$ paths. For the first map one may keep **all** allowed systems.

For each system choose one ordinary word on which the designated physical edge realizes the conjunction of its endpoint disjunctions on the **whole** retained site cube. Both constructions provide such words in their respective domains. Permit any positive realization of the same slot functions on these words and any cut with independent bits substituted on outgoing wires. Let $`q_E`$ count one common binary positive circuit on sites for all nonconstant remaining slot sections on these words and **all** independent bit settings. Let $`r_E`$ be the [worst minimum number of satisfying pair pins](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/pairs.md#a-smaller-cost-that-still-works-for-the-matching-identity) needed to hold the actual cut vector constant, allowing arbitrary nonendpoint assignments. Then eventually

```math
q_E\le MJ/64\quad\Longrightarrow\quad r_E=m.
\qquad (10)
```

Thus $`q_E=o(hJ)`$ forces full cost even if no exceptional remaining functions are charged. The number of distinct remaining functions with more than $`\lceil D_0^2\rceil`$ nonconstant sections is immaterial. It would suffice that **one fixed slot** has the required values. Neither the number of cut levels nor the number of independent bits is restricted.

## Selecting the systems after the restriction

By [the rank lemma](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/ranks.md), leave at least $`M/p`$ sites free, where

```math
p=2^{2+\lceil8q_E/M\rceil}\le 8D_0^{1/8}.
```

Every remaining section is a constant or a wire on this one restriction. We show that even an arbitrarily situated set of this many free sites contains the endpoints of a separated allowed system. No candidate physical locations enter this step.

Start uniformly on all $M$ sites and take $L$ lazy unit steps within the starting copy. Use the [same symmetric walk](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/assembly.md#finding-a-pair-even-after-earlier-regions-have-been-used) as in the sparse proof, without deleting any vertices. Its mean-zero norm on each copy is bounded by a constant $`\lambda\lt1`$ with $`\lambda^L\le D_0^{-8}`$. Thus the probability that both ends are free is at least $`1/p^2-D_0^{-8}`$, by centering the free indicator within each copy and averaging the squares of the densities. The transition probability to any given vertex is at most $`1/n+D_0^{-8}`$, by centering singletons. Exclude the following events.

* Coincident or forbidden endpoints cost at most $`(1+2|E|/M)(1/n+D_0^{-8})=O_\delta(D_0^{-2})`$.
* After choosing fewer than $m$ earlier paths, the probability of visiting any box touched by those paths is at most $`m(L+1)^2\lceil J\rceil^2/M=O_\delta(J^7/D_0)`$ by stationarity. This counts interior vertices as well.
* We also exclude a start if **any** two distinct sites reachable within $L$ steps from that start lie in one box. The following estimate includes short cycles.

In one torus look at all integer affine maps corresponding to words of length at most $L$ in the eight unit moves, including the empty word. There are fewer than $`8^{L+1}`$ and their homogeneous entries have absolute value at most $`3^L`$. For two maps whose **linear** parts differ, two images in one box imply a nonzero linear scalar equation modulo $r$ with one of at most $`2\lceil J\rceil+1`$ offsets for the coordinate difference. A nonzero coefficient has magnitude at most $`2\cdot3^L\lt r`$. Fix the other coordinate. There are at most $`2\cdot3^L`$ solutions for each offset, by the gcd bound. Thus such starts have fraction at most

```math
8^{2L+2}(2\lceil J\rceil+1)2\cdot3^L/r.
\qquad (11)
```

Two-step translations show why this argument needs the scaled boxes of [the checker](sound.md). Pairs with equal linear parts and different translations have no nonzero variable coefficient to use in (11).

## Boxes with no short translations

In each coordinate, instead of grouping consecutive entries, group the values **after multiplication by a unit** $d$ modulo $r$. Choose it with $`d`$ and $`r/d`$ both larger than $`10\cdot 3^L\lceil J\rceil`$. Such a unit exists for every sufficiently large $r$. For example, a prime between $`r^{1/4}`$ and $`r^{1/3}`$ not dividing $r$ exists by taking four successive disjoint doubled intervals starting at $`\lceil r^{1/4}\rceil+1`$, using Bertrand's postulate. Four distinct such prime divisors would have product exceeding $r$. The unit is fixed before the circuit and before any experiments.

The logical moves in these coordinates are still signed additions of rows with an offset, now possibly $`\pm d`$ instead of one. An offset of any size preserves the constant-degree bound for box transitions. For a nonzero translation difference with absolute value at most $`2\cdot3^L`$ in some coordinate, the cyclic absolute distance after multiplication exceeds $`\lceil J\rceil`$. The two images cannot share a box. For distinct linear parts the scalar count (11) is unchanged since multiplication by a unit preserves the gcd. Identical affine maps do not give different sites.

All three costs are $`o(1/p^2)`$ since $`3^L,8^L`$ are fixed powers of $D_0$ up to constant factors and $`n=r^2=\Theta(b)`$. Therefore some walk avoids all events. Erase loops and stays preserving endpoints. The resulting simple path occupies different boxes and avoids earlier boxes. Repeat to obtain exactly $m$ paths.

## Reading the same slot

Take the prescribed ordinary word for this system. Keep the common pins and fix all other nonendpoints arbitrarily. If fewer than $m$ pairs could be pinned to satisfying values to freeze the actual cut vector, fix those pins and substitute the resulting vector as independent bits. On the entire remaining cube the substituted slot is its actual value, by topological substitution. Fix all but one free pair high. Its two-variable OR is neither constant nor a single wire. This contradicts the rank restriction. This proves (10), including for positive redesigns on just the prescribed cubes.

The quantifier over words in (10) is limited to words on which this slot is correct. It does not extend to arbitrary logical realizations on which the map has no correctness guarantee.
