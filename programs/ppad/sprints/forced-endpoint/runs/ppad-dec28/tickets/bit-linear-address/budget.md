# Parity tested by signed sums of adaptive observations

GEOMETRY · Candidate for [alternative](../../../../../../OBLIGATIONS.md) · 29 December 2026 UTC

## A counting bound

Let $x$ range over all $n$-bit strings. There are $A$ sites. Each contributes a number in $`\{-1,0,1\}`$ after at most $r$ adaptive **binary** questions. At each node the reply as a function of $x$ is computable by a Boolean circuit of depth at most $`d\ge2`$ and at most $G$ AND and OR gates. Allow unrestricted fan-in, arbitrary sharing and signed wires, counting AND and OR levels. Take $`r,n\ge1`$. The queries, circuits and leaf values may depend on the site and preceding replies. There is no other access to $x$, and no uniformity requirement.

Write $F$ for the sum over sites. Suppose $F$ on every odd input exceeds $F$ on every even input by at least one. In particular an integer signed count with any fixed threshold distinguishing the two parities suffices. For fixed $d$ and polynomially bounded $`G,r`$, we obtain

```math
\log_2 A+r\log_2 3\ \ge\ \frac{c_d n}{\big(1+\log_2(1+rG/n)\big)^{d-1}} . \qquad (1)
```

Constants are positive and uniform over sites and query rules for all sufficiently large $n$. Add $`\log_2(1/\delta)`$ on the left if the difference of conditional means is only $`\delta\in(0,1]`$. This version also permits real leaf values in $`[-1,1]`$. Total absolute site weight can replace $A$ when fixed weights multiply the sites. The margin must use the same scaling.

## External result and circuit convention

Use **IMP**, Impagliazzo, Matthews and Paturi, [*A Satisfiability Algorithm for AC0*, SODA 2012, pp. 961–972](https://doi.org/10.1137/1.9781611973099.77), [Theorem 1.3 and Section 2, p. 963](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoMatthewsPaturi_2012_soda.pdf#page=3), [arXiv v1, 15 July 2011, Theorem 1.3 and Section 4](https://arxiv.org/pdf/1107.3127v1#page=14). This is a published external dependency. For an alternating layered Boolean circuit $C$ on $n$ bits with at most $`cn`$ gates per layer, depth $d$ and input negations, the needed bound is

```math
\left|\mathbb E_x(-1)^{C(x)+\sum_i x_i}\right| \le 2^{-\mu n},\qquad \mu\ge\big(C_0(\log_2 c+d\log_2 d)\big)^{-(d-1)}
```

for an absolute constant $`C_0`$, with $`c\ge2`$ and uniform $x$. Complementing an output costs no depth by duality. One can also use their Theorem 1.2 with polynomial loss, since any free dimension of a monochromatic subcube cancels in the parity sum. The dependence on gates **per input** matters. Replacing $c$ by total size would lose the superlinear conclusion in the application.

## Keeping the depth

At a query node make the tested bit a conjunction $J$ of signed values computed at depth at most $`d-1`$. For an AND output take all its inputs. For OR take the conjunction of their negations and exchange the two branches. Respect any final negation by another exchange. Literals and constants are singleton tests. This preserves adaptivity.

If $`f_0,f_1`$ are the continuations, the contribution is

```math
f=f_0-J f_0+J f_1 .
```

Iteration yields at most $`3^r`$ terms with coefficients of absolute value at most one, including multiplicity. Each term is a conjunction of at most $r$ tests. It uses one AND above the combined lists of signed predecessors, hence depth at most $d$ and at most $`1+rG`$ gates before normalization. Its test circuits can differ on different branches. The estimate applies to each term individually.

For IMP compute both polarities by dualizing gates, then flatten consecutive equal connectives. Flattening may enlarge lists but requires no extra gates. Delete duplicates. In the alternating graph from the single root, all paths to any one gate have the same parity. Give each gate its longest distance from the root. Fill skips by alternating unary gates, sharing one chain per value and tapping that chain at each required layer. Signed input literals can similarly supply every needed layer. Pad a shallow circuit at its root if needed. Thus $`O_d(n+1+rG)`$ gates suffice, depth stays at most $d$ and encoding length is polynomial. These auxiliary circuits serve only to apply IMP. No potentially denser wiring is taken for free inside the actual labeller. A bound $W$ on physical predecessor ports also bounds $G$ after constant folding.

For any function $g$ put $`\Delta(g)=\mathbb E[g\mid\text{odd}]-\mathbb E[g\mid\text{even}]`$. For a Boolean indicator $C$ this equals $`\mathbb E_x(-1)^{C(x)+\sum_i x_i}`$. Hence $`|\Delta|\le 2^{-\mu n}`$ per term with $`c=O_d(1+rG/n)`$. The margin and triangle inequality give

```math
1\le\Delta(F)\le A\,3^r\,2^{-\mu n}.
```

Taking logarithms proves (1). A real mean gap uses the same calculation. Uniform inputs only define the test functional.

## Coverage without a signed identity

An $a$-bit supplied string can name one of $`2^a`$ sites. Assume some string gives a report on each input and every report determines parity correctly. Give a site value one when it reports odd and zero otherwise. The sum vanishes on even inputs and is positive on odd inputs. Thus (1) holds with $`\log_2 A=a`$, even if successful strings are selected after seeing the entire input and have uneven frequencies. Applying the calculation to **one** string shows that the fraction of odd inputs on which it reports odd is at most $`3^r 2^{-\mu n}`$. The even case is symmetric. Thus conditional on either parity, every selection rule on uniform inputs needs at least $`\mu n-r\log_2 3`$ bits of min-entropy in the supplied string.

The signed version does not need individual soundness. Wrong contributions, multiple equal votes and exact local cancellation obey the same bound so long as the mean gap survives. A bound only on the fraction of correct thresholds need not imply a mean gap for unbounded sums.

## How sharp is the test?

For abstract parity verification, $`a=\Theta_d(n/(\log\log n)^{d-1})`$ at near-linear wiring and fixed $r$ is attainable. Adapt the small parity blocks in [IMP, Section 4](https://arxiv.org/pdf/1107.3127v1#page=14). Let $`k=\lfloor\log_2\log_2 n\rfloor`$ and take blocks of at most $`k^{d-1}-2`$ input bits for sufficiently large $n$. Supply one bit after each block, the parity of **all** bits up to there. Check even parity on each block together with the preceding and current supplied bits, starting at zero.

An even or odd test on at most $`k^{d-1}`$ bits can use depth $d$ with either top connective and $`2^{O_d(k)}`$ wires. At depth two list the satisfying assignments for OR or exclude the failing ones for AND. At greater depth split into at most $k$ groups. For a top AND exclude each wrong vector of group parities by a disjunction of group tests, each chosen with an OR root and flattened into the disjunction. Dualize for a top OR. Even copying the subcircuits for each vector costs at most $`k 2^k`$ copies per step with that many lists of connections. This proves the wire estimate by induction at fixed $d$.

Merge the top ANDs across blocks and require final supplied bit one to recognize odd. Exactly one string succeeds on odd and none on even. Omitting the final requirement gives an exact two-sided report using the last supplied bit. All inputs occupy fixed literal slots and all uses, including both uses of a shared partial sum, cost $`n\log^{O_d(1)} n`$ wires in total. The layout is polynomial-time uniform by the enumeration above. This control only verifies parity. It does not implement planar labelling for arbitrary endpoint descriptions.

## Verification and comparison

[Budget.lean](Budget.lean) proves the branching identity, the bound with $`3^r`$ for an arbitrary adaptive tree given estimates for the conjunctions, and the aggregate inequality including the integer margin. Match even inputs to odd ones by flipping the first bit. For this list of pairs the unnormalized bound $B$ can be the maximum absolute difference sum of any allowed conjunction, an integer at most $`2^{n-1}2^{-\mu n}`$ by IMP. The formal argument works with any list of pairs, including repeats. It assumes the conjunction bounds. Circuit normalization, IMP, real weights, the entropy corollary and asymptotics remain external or hand arguments.

Lean 4.19.0 at trust zero reports `propext` and `Quot.sound` for `branch`, also `Classical.choice` for `adaptive` and `budget`. Run from the repository root.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-address
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Budget.lean")
node graph/github_math.cjs "$d/budget.md"
```

The correlation method and small parity blocks are prior. The [previous address comparison](../bit-short-address/address.md) at `cf2d545f05fef740e8fcf5f17d7c39a28f301749` used IMP on a different input set and with selected sensitive directions. Here the test operates on all independent digits of simultaneous names. I authored that comparison. I first predicted an obstruction via many possible matchings. Arbitrary repeated names allow the parity test, so no independence of the chosen witness is required. Priority and independent review remain open.
