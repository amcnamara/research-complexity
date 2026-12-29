# Dense squares can implement every bank at this scale

There is a cheap redesign of **the observations themselves**. Even if the square operands form a good code and all the free coefficients are required to be nonzero, the model can simulate the unrestricted choice of products at the same asymptotic budget.

Use $n$ Boolean parameters with one printed literal each. Fix any constant $`0\lt\varepsilon\lt1/15`$. Take an exact ternary linear circuit of $`O(n)`$ wires and $`O(n)`$ products of two affine outputs, followed by any number of free affine combinations. For sufficiently large $n$ the same complete responses on the whole cube have another circuit with $`O_\varepsilon(n)`$ preprocessing wires and $`O_\varepsilon(n)`$ squares, no other products, with the following properties.

* The square operands are homogeneous linear forms. They are pairwise nonproportional. In each form the relative frequency of **each** of the three coefficients lies within $`\varepsilon`$ of $`1/3`$.
* Evaluate the forms on any nonzero ternary input, even off the Boolean cube. The relative frequency of each symbol in that word also lies within $`\varepsilon`$ of $`1/3`$. Thus the map to the operands is a positive-rate linear code with relative distance greater than $`3/5`$.
* Every response can be obtained from **all** these squares with coefficients in $`\{1,-1\}`$ and a possible constant. There is no direct linear input needed for the final combinations on the Boolean cube.
* The same conclusion holds on each prefix of an adaptive computation of $`t=o(n)`$ trits with the stated physical bounds along each history. A causal implementation can add new forms and squares as the history grows. Each complete answer uses all squares then available. No square needs an operand that depends on a later answer. If the original budget was only for a separate circuit on each frozen path, the result is correspondingly pathwise.

Consequently the doubled graph of the redesigned encoder can have [full capacity](control.md#a-circuit-whose-shared-linear-signals-suffice-for-capacity) for all pairs of disjoint equally large sets, even for a constant list of responses. This applies to the [joint example](joint.md) as well. Every history, every permissible tree there, and the rank problem with every freedom on unreached entries are unchanged. This says nothing about implementing the promised bit with low bond in the first place.

## Make each coefficient nonzero

Work in $`\mathbb F_3`$. Strip constant terms from the two factors of a product and collect its affine part. For the linear parts $u,v$ use

```math
uv=(u+v)^2-(u-v)^2 .
```

Keep each resulting nonzero linear form $x$ as a separate request for a square and omit zero forms. For an offset form $m$ construct three square operands $`m,m+x,m-x`$. Their squares sum to

```math
T(x,m)=m^2+(m+x)^2+(m-x)^2=-x^2.
```

Use **two** such triples per request with separate offsets. For any desired trit coefficient $c$ choose $`a,b\in\{1,-1\}`$ with $`-(a+b)=c`$. In fact take $`a=b=c`$ if $`c\ne0`$ and opposite signs otherwise. Thus $`a T(x,m)+b T(x,m')=c x^2`$. This uses each square once per answer regardless of cancellations. [Sim.lean](Sim.lean) verifies both identities and the nonzero coefficient choice.

At the start also request $K$ copies of each raw coordinate form, for a constant $`K=K(\varepsilon)`$. These pairs of triples supply any linear terms by $`x_i^2=x_i`$ on the cube. Give unused copies coefficient zero by the opposite-sign rule. Every prefix now has at least $`2Kn`$ triples and at most $`O_\varepsilon(n)`$ of them. For an adaptive program retain the triples introduced earlier. At each response choose its coefficients independently of what will be requested later. The original controller sees precisely its old history by induction. Deleting constants and propagating the homogeneous parts of the linear gates costs no extra copy per use. There are at most two new requests per old product. The free coefficients of $t$ trits can be listed or evaluated directly in $`O_\varepsilon(nt)`$ trits or operations along a path.

## Simultaneous choice of offsets

Use the [shared ternary encoder](rectangles.md#shared-encoder) with output forms $`C_i`$ and relative distance above $`3/5`$. Build it once. Choose one uniform ternary linear form $A$ on all $n$ coordinates to be shared by every triple. First consider independent draws for the remaining parts of the offsets. For each triple take

```math
m=A+\sum_{j=1}^{L}\sigma_j C_{I_j}+\sum_{i\in S} e_i
```

where the $`I_j`$ are uniform independent code positions, the signs are independent and uniform, $S$ is an independent uniform four-element set of coordinate indices and $`e_i`$ is the corresponding coordinate form. All draws here are for existence. We will fix every coefficient before evaluating the controller. There is no runtime randomness.

For any particular nonzero ternary word $y$, set $p$ equal to its fraction of nonzero code symbols. In the signed sum each step contributes zero with probability $`1-p`$ and each other trit with probability $`p/2`$. For any chosen symbol the deviation of its probability from $`1/3`$ is multiplied by $`1-3p/2`$ at each step. Its absolute value therefore ends at most $`(2/3)2^{-L}`$ since $`3/5\lt p\le1`$. Choose $L$ constant to make this less than $`\varepsilon/2`$. This works conditional on $A,S$ and after any fixed translation, in particular adding or subtracting the value of $x$.

For a fixed prefix of $s$ triples and symbol, take the fraction of that symbol in each triple evaluated on $y$. Conditional on $A$ these variables are independent in the first experiment, range from zero to one and have expectations within $`\varepsilon/2`$ of $`1/3`$. The chance that the overall fraction deviates by more than $`\varepsilon`$ is at most $`2\exp(-s\varepsilon^2/2)`$ by Hoeffding's inequality. This counts triples, without treating the three operands within a triple as independent.

Also, viewed as a coefficient vector, each single operand before conditioning on $A$ is uniform on $`\mathbb F_3^n`$ by that common shift. The probability of deviating by more than $`\varepsilon`$ in the frequency of any given coefficient is at most $`2\exp(-2n\varepsilon^2)`$ per operand. This step takes the requests on the prefix as fixed. They are determined by the original program and the named trit history, independently of the offset choices.

### Avoid repeats without a union bound over collisions on the whole tree

Modify the draws in order along each branch. Reject and redraw the random part of the current offset if it is in the span of $x$, or if any new operand is proportional to an earlier one on this history. Use the same $A$ throughout. Avoiding the span makes the three new operands nonzero and pairwise nonproportional since $x$ is nonzero. For fixed prior choices, $A$, indices and signs there are only $`O_\varepsilon(n)`$ forbidden offset vectors. The four-coordinate tag is uniform on $`\binom n4`$ distinct vectors. The rejection probability is therefore at most $`O_\varepsilon(n^{-3})`$ at **each** draw, uniformly over the past.

For any fixed prefix, the probability of any event under the modified experiment is at most twice its probability under the original one for large $n$. Indeed along that prefix each accepted draw multiplies the probability density by at most $`(1-O_\varepsilon(n^{-3}))^{-1}`$, with only $`O_\varepsilon(n)`$ draws. All branches can share the actual choices of their common ancestors, drawing independently past a split conditional on the past. The fixed-prefix comparison is unaffected.

There are at most $`3^{t+1}=\exp(o(n))`$ prefixes for the adaptive claim. For a single fixed circuit use just one list regardless of its output count. Union bound the word estimates over the prefixes, three symbols and fewer than $`3^n`$ nonzero words. Since $`s\ge 2Kn`$, it suffices to take $`K\varepsilon^2\gt 2+\ln 3`$. The operand estimates use only the prefixes, three symbols and $`O_\varepsilon(n)`$ operands per prefix. Both failure probabilities tend to zero even with the factor two. This proves the simultaneous claim.

The code and $A$ cost linear wires. Each new offset and its additional two forms use a constant number of receiving wires, with another two per square. At bounded fan-in this adds at most logarithmic depth to the original preprocessing. The construction is nonuniform and grants the original free mixing and history-dependent control. It does not turn an exponentially unrolled controller into a linear-size object.

## What could still matter

For comparison, [Jeronimo, APPROX/RANDOM 2023, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol275-approx-random2023/LIPIcs.APPROX-RANDOM.2023.60/LIPIcs.APPROX-RANDOM.2023.60.pdf#page=3) gives explicit balanced codes over prime fields with quantitative rate and decoding guarantees. Here the question is whether one can prescribe an arbitrary family of quadratic observations while obtaining balance in both directions, distinct operands and full use of the squares at linear wire cost. The argument above needs no decoding property. It allows the rate constant to depend on the old wire budget and $`\varepsilon`$.

There is also a different normalization. Polarize the original products, keep direct affine terms free and retain each square only if its coefficients on distinct pairs of Boolean variables are independent of the earlier retained vectors. Each discarded square is a combination of earlier ones up to an affine function on the cube. This follows by expanding and replacing diagonal squares by their coordinate bits. The corresponding coefficient replacements are free even online, using just the earlier retained list. This can only decrease the number of squares. The balance and dense-use properties need not survive. Thus a necessary condition for low bond must survive exact cancellations and such a change of presentation. In particular, the high-distance square subcase alone would already face the general question at arbitrary linear constants.

The algebraic checks in Lean use only `propext`, `Classical.choice` and `Quot.sound`. The balance, noncollision, scheduling, wire counts and normalization arguments are by hand. Replay with [the pinned toolchain](rectangles.md#formal-scope).

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-bank
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Sim.lean")
```
