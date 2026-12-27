# Existence has full degree on the same inputs

Let $S$ be existence and $B$ be parity in the [dense grid encoding](language.md). Both functions have the grid state sum $Z$ as the first nonzero homogeneous layer of their multilinear representatives over $`\mathbb F_2`$. They have quite different last layers. For $`d=n^2`$ sites and $N$ input bits,

```math
L_B=Z,\qquad [L_S]_d=Z,\qquad [L_S]_N=\prod_{i=1}^N X_i .
```

The last identity gives an unconditional $`N-1`$ lower bound on binary AND gates for the actual existential language, even with free affine operations and arbitrary fan-out. This is the classical degree bound, of linear size. The [weighted observation argument](weights.md) addresses the distinct question of recovering existence from parity replies.

## Count the accepting inputs

**Odd count.** Take any finite set of sites and a finite list of wires. Each wire has a nonempty finite alphabet and touches a subset of the sites. Each site receives an independent Boolean input bit per tuple of its incident labels, including one bit for the empty tuple. Accept if a single labeling of all the wires selects enabled rows at every site. The number of *inputs* accepted on this entire cube is odd, even when some inputs have many labeling witnesses.

Start without wires. Only the all-one input is accepted. When adding a wire of alphabet size $q$, write the old input as $`(a,b)`$, separating untouched tables from touched ones. The new input is exactly $`(a,b_1,\ldots,b_q)`$ because every touched entry gets one copy per label. If the old predicate was $F$, the new one is

```math
\bigvee_{j=1}^q F(a,b_j).
```

The *same* index is used at every touched site. The old witnesses inside the chosen copy are otherwise unrestricted. For fixed $a$, let $M$ be the number of possible $b$ and $`h(a)`$ the number rejected. The number of accepting extensions changes from $`M-h(a)`$ to $`M^q-h(a)^q`$. Positive powers preserve parity. Sum over $a$ and iterate.

Equivalently, interchange two symbols of one wire simultaneously at all its sites. Nonfixed masks occur in pairs with the same decision. Fixed masks have identical slices for those two symbols. Identifying them preserves existence and gives the entire smaller cube bijectively. This step would fail for witness parity because duplicate accepted slices can cancel.

**Top coefficient.** Sum a multilinear representative over all Boolean inputs in $`\mathbb F_2`$. A monomial missing a bit contributes zero by pairing points differing there. The product of all bits contributes one. The odd count therefore forces its coefficient to be one. Over the integers the corresponding multilinear coefficient is odd by reduction modulo two, so the degree is also full in characteristic zero.

**Other forced coefficients.** Choose any nonempty subset of labels at each edge. Keep the Cartesian product of the permitted labels at every vertex and set all other entries to zero. This is the same model with smaller alphabets. Its full product is a coefficient-one monomial of the original polynomial, since setting variables to zero only deletes terms. The grid has at least $`(2^n-1)^{2n(n-1)}`$ such monomials. Different choices are recovered by projecting either endpoint table to the edge.

At weight below $d$ there is an empty site. At weight $d$ an accepting mask consists of one compatible tuple per site, hence specifies a unique labeling. Thus the degree-$d$ coefficients are exactly the labeling monomials and all lower coefficients vanish. This is the [archived lowest-layer argument](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/tensor.md#a-hard-lowest-layer). That argument also applies to a cheap local consistency test. It cannot by itself give an unrestricted Boolean lower bound.

## What this buys in a Boolean model

**Binary nonlinear gates.** Write each AND output as a new Boolean variable. With XOR, constants and negation free, the final output is affine in these variables and the inputs. Eliminate AND outputs in reverse topological order. Each substitution replaces a variable by the product of two affine forms. Multilinearize after each substitution using idempotence. Every current monomial uses that variable at most once, so each substitution increases degree by at most one, regardless of reuse. With $m$ AND gates the degree is at most $`m+1`$. Every binary truth table is an affine form plus at most one product. Thus even counting only nonlinear binary gates costs at least $`N-1`$ for $S$. For $B$ this degree argument gives only $`d-1`$. Neither estimate counts unbounded fan-in products as binary gates.

**Adaptive observations.** Consider a finite deterministic tree receiving bits, with the next query selected solely by earlier replies. If the Boolean response function at node $v$ has degree at most $`r_v`$ over $`\mathbb F_2`$, each leaf indicator is a product of the responses or their complements along the path. Summing accepting leaves shows some accepting path has $`\sum_v r_v\ge N`$. In particular, arbitrary affine queries on the printed mask require exactly $N$ bits in the worst case. One can always read the whole mask. A query returning parity on a new grid with $`d'`$ sites and entries of degree at most $b$ costs at most $`bd'`$ in this degree accounting. Consequently even adaptively chosen affine substitutions into the original $Z$ need at least $`\lceil N/d\rceil`$ replies if they are the only information provided. These are exact observation bounds. They charge no time for computing a response or decoding it.

**Formal conversion.** A circuit for the exact representative $`L_S`$ of size $m$ would give a circuit for $Z$ with $`O((m+1)(d+1)^2)`$ gates by retaining degrees zero through $d$ at each gate and convolving at products. A Boolean circuit for $S$ still needs a priced conversion to that representative or to its lowest layer. Full degree rules out using an exact output polynomial of degree below $N$ on the entire cube. It gives no superlinear gate bound.

## A stronger multiplicative comparison fails

[Braulov et al., December 14, 2026 preprint, pp. 2–3 and Theorem 1.1](https://arxiv.org/pdf/2612.22834v1#page=2) credit Schnorr for the degree argument. They state a bound $`3m/2-k`$ for a function of $m$ bits whose derivative in every nonzero direction within each affine space of dimension at least $k$ is nonconstant there. Consider using that statement on $`S(Ay+b)`$, allowing arbitrary affine input redesign over $`\mathbb F_2`$ and $`1\le k\le m`$.

If $A$ has a kernel direction, its derivative vanishes everywhere. Otherwise $`m\le N`$. A restriction with no yes point is constant. At a yes point, keep the $d$ entries of one witness equal to one. This cuts out a nonempty affine space of dimension at least $`m-d`$ on which the output is one. Therefore the required parameter satisfies $`k\gt m-d`$. Even granting the preprint, its bound on any eligible restriction is at most

```math
3m/2-k\le m/2+d-1\le N-1
```

since $`2d\le N`$. On the raw grid even $B$ vanishes identically when a corner table is zero. This is a failure of the disperser hypothesis in the useful range. The noncommutative model in [the separate December comparison](https://arxiv.org/abs/2612.06725v2) also requires a different product operation. All products here are scalar and commutative.

## Scope and verification

[OddMasks.lean](OddMasks.lean) defines one slot per site initially. Adding a wire copies the slots owned by its touched sites and accepts if one common copy index works. Induction identifies the slots with the local tuples in the dense encoding, up to permutation. `OddMasks.duplicate` proves the counting step, `Tables.add_preserves` applies it to this input representation, `odd_yes` proves the parity claim and `top` forces the full coefficient for every multilinear representation in this model. The identification with a particular row ordering, the lower layers and the gate and observation accounting above are hand arguments. [boxes.py](boxes.py) checks 1,396,496 masks across 72 cycles of length four with one through four labels per edge and at most 16 input bits. It also checks all 81 subalphabet products and the lowest layer by the binary square's subset transform.

A related fixed-point argument is [Faben and Jerrum, Lemma 3.3](https://arxiv.org/pdf/1309.4033#page=5) ([published version](https://doi.org/10.4086/toc.2015.v011a002)). Their parity is over homomorphisms. Here the paired objects are the printed inputs to an existential predicate. [Ganz, Hexagon 2612.05897v1](https://hexagonmath.org/pdf/2612.05897v1#page=1) studies homomorphism-increasing properties of simple graphs with one common adjacency table. Independent local tables are essential to the copy count here. No external lower bound is needed for the full degree theorem. See the [replay and coverage record](weights.md#verification-and-attribution).
