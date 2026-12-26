# One extra literal is sufficient and sometimes necessary

**Sharper candidate.** In the [two-switch result](guard.md) at `6a9daa7b5e29d9ffd791c66f6cf7daa9588540e0` a constant number of extra literals suffices. The new construction attains **one** for each use of an input violation in the binary identity, with the same obstruction against **every** competing unary identity. This holds simultaneously with short Resolution and unary Sherali–Adams proofs. It uses the bare left sides of the [simultaneous family](../ge-synth-simultaneous/product.md) at `0678f4e969e162e882d25e0ae2932376702c2740`. The two-switch transfer also works for proofs already using arbitrary extra literals.

In particular, for any fixed integer $`K\ge15`$ there are minimally unsatisfiable CNFs on $`N=\Theta_K(n^3)`$ bits with $`\Theta_K(n^3)`$ clauses on **exactly** $K$ distinct variables each, for $`n\ge32`$.

* Resolution takes $`O_K(n^3)`$ steps at width at most $K$.
* Binary integer Nullstellensatz takes $`O_K(n^3)`$ terms and $`O_K(n^4)`$ bits at degree $K+1$. Even over the reals degree $K$ is impossible.
* Unary Sherali–Adams takes $`O_K(n^3)`$ units at degree at most $K+1$, including slack.
* At arbitrary degree the minimum integer Nullstellensatz mass is $`2^{\Theta(n)}`$. Every real identity still satisfies (1) of [guard.md](guard.md).

All terms may test literals of either polarity. The degree counts the complete violation and any extras. The one-literal bound applies to multipliers of input violations. Formal Boolean and complement side equations are charged separately at the same degree. All auxiliary variables below belong to the input. The upper constructions are uniform for fixed $K$. No regularity of occurrences is claimed.

## Transformation

Let a list of $m$ nonempty violations $`R_i`$ on distinct positions within each word have maximum width $w$. It may have duplicates, overlaps or disjoint contradictory components. For the binary proof assume bare weights $`c_i`$ summing pointwise against these violations to one. For the second proof allow a different set of weights giving $1+J$, where $J$ is a nonnegative sum of cubes. The CNF transformation itself needs neither list.

Use four control bits $`b_j`$ indexed by $j=(u,v)$ with $`u,v\in\{+1,-1\}`$. Write $`x^{+1}=x`$, $`x^{-1}=\bar x`$ for bits and let

```math
Z=\prod_j\bar b_j,\quad A_j=\prod_{k\ne j}\bar b_k,\quad B_j=A_j b_j.
```

Take fresh bits $`p_1,\ldots,p_m`$, $t$ and $`y_1,\ldots,y_{m+1}`$. For each $j$ use the same internal bits and the following walk and patterns.

```math
x_0=t^v,\quad x_i=y_i\ (1\le i\le m+1),\quad x_{m+2}=\overline{t^v},
\qquad P_i=p_i^u R_i\quad(1\le i\le m).
```

Let $`D_i^e=x_i^e x_{i+1}^{-e}`$ for $`e=\pm1`$. The signed jump at step $i$ is

```math
s_i=(2x_0-1)(x_i-x_{i+1})=(2x_0-1)(D_i^{+1}-D_i^{-1}).
\qquad (4)
```

It sums over $`0\le i\le m+1`$ to one. At either end step $`s_i`$ is the ordinary indicator of a jump. At every interior step the two choices of $v$ give opposite weights for every value of the bits.

Forbid the following cubes.

1. For each possible pair of first two ones in a fixed order of the controls, forbid its prefix through the second one. This partitions words of weight at least two.
2. For every $j$ forbid $`B_j D_i^e`$ at the two end steps for both signs $e$.
3. For every $j$ and internal step $i$ forbid two main cubes $`A_j x_0^f P_i`$, for $`f=\pm1`$. Here $`x_0^f`$ means the indicated literal of the initial bit $`x_0`$. The bit $`b_j`$ itself is free.
4. For every $j$, internal step and sign $e$ forbid $`B_j D_i^e M`$ for each first mismatch $M$ of $`P_i`$. Use the listed order starting with $`p_i^u`$. A mismatch fixes all earlier literals correctly and negates the current literal.

The new bits number $2m+6$. There are $`22+8m+8\sum_i(1+|R_i|)`$ clauses of width at most $w+7$, where $`|R_i|`$ counts literals. In a singleton control setting a jump is inevitable. An internal jump either meets $`P_i`$ and triggers a main or triggers its first mismatch. A jump at an end is forbidden directly. At the all-zero controls, exactly one of the two $u$ values at each $i$ matches $`p_i`$. Each violated $`R_i`$ now triggers **two** mains, one per $v$. This proves unsatisfiability for unsatisfiable input and gives a literal restriction to that input, with duplicates, by also fixing $`p_i,t,y_i`$ to one. Any answer to the restricted search input directly identifies an old violation. Each arbitrary proof term projects to zero or one old legal term, even if it examines every new bit.

**Minimality.** Each first-two prefix can be isolated by using just its two controls. For every remaining source use its singleton $`B_j`$. Put a unique jump at the specified step by using a constant prefix and its opposite suffix, choosing $t$ for either sign. For an end jump disable every $`P_i`$ via $`p_i`$. For an internal jump disable all patterns except possibly the designated one in the same fashion. Set the designated pattern correctly to isolate the main with the chosen first sign, or set the designated first mismatch to isolate that source. The availability of the private $`p_i`$ bits removes any assumption on the compatibility of different raw patterns. The many overlaps at all-zero controls disallow any bare identity by the private-witness argument in [guard.md](guard.md).

## Coefficients

Use one for each prefix and end violation. For each mismatch violation use $`e(2x_0-1)`$, represented by the two signed literals $`e x_0`$ and $`-e\bar x_0`$. For the main $`A_j x_0^f P_i`$ use the following sum of single-literal multipliers, with the last summand present only for positive $v$.

```math
 f y_i-f y_{i+1}+\mathbf{1}_{v=+1} c_i\bar b_j. \qquad (5)
```

At a singleton $`B_j`$, only that mode contributes and the last summand vanishes. The mains give $`s_i P_i`$ and the mismatches give $`s_i(1-P_i)`$. The end contributions complete (4) to one, also when the walk changes direction repeatedly. At two or more ones exactly one prefix contributes. At $Z=1$ only mains contribute. For fixed $u,i$, summing the first two summands of (5) over the two orientations cancels them exactly. The remaining contribution is $`c_i p_i^u R_i`$. Summing both $u$ gives $`c_i R_i`$. Thus the complete list gives $1+ZJ$, including the exact identity when $J=0$. For the second proof gate the old slack by $Z$ and pay for it. Moving negative terms to slack if required preserves the unit count.

Each old coefficient is used four times, two choices of $u$ and two of $f$ with positive $v$. All other left terms are units numbering $`O(m+\sum_i |R_i|)`$. Include the old slack once. The left degree is at most $w+8$ and gating adds four to the old slack degree. For the polynomial binary proof retain the signed coefficients with $O(n)$ bits each as in the simultaneous input. For the unary Sherali–Adams proof that input has $`O(n^2)`$ units and slack degree two. These proofs have distinct weights on the very same list of input violations. The unrestricted lower bound follows solely from the restriction, without requiring any competing proof to use (5).

## Resolution and uniform width

Branch on the four controls. At default, resolve the two starting signs of the mains to get the prohibition of $`P_i`$. Resolve the two choices of $u$ to recover the original clause. Use the old refutation. At a singleton get the same prohibition of its $`P_i`$ and weaken it by the negation of a fixed jump. Resolve backwards against its first-mismatch prohibitions to forbid the jump, eliminating the last pattern bit first. The two end steps are already covered. Propagating each value of $`x_0`$ through the jump-free chain contradicts the opposite endpoint. Other control settings have an immediate contradiction. Including the four branch literals gives width at most $`\max(W+4,w+7)`$ for old width $W$, at linear overhead for bounded $w$. As in [guard.md](guard.md) one can discard weakenings.

For the simultaneous seed $`w\le8`$ and $`W\le6`$. To obtain uniform width $`K\ge15`$, give each shorter clause its own fresh pad bits. Forbid its violation together with every pattern on its pads, one clause per pattern. Each pattern has its own private witness by extending the old witness. Fixing all pads restores the prior projection. Split every upper term on the pads of its source, adding no other multiplier literals. Resolve each pad family to get back its unpadded clause. Each cost increases by a factor bounded in terms of $K$ alone, and literal names require $`O_K(\log n)`$ bits. Formal twin expansion as in [guard.md](guard.md) costs at most a factor $`2^{K+1}`$ at that upper degree. The two or more simultaneous main failures at default survive padding. At degree $K$ every nonzero term must be a bare violation after Boolean normalization. This contradicts the overlap on a minimal formula. The integer upper degree $K+1$ is therefore optimal on these inputs.

## Checks

[Pair.lean](Pair.lean) verifies the arbitrary walk identity, the two pieces at an interior step, cancellation of the paired orientations with both private signs for arbitrary integer weight, and the first-mismatch partition. The dependencies printed are `propext` and `Quot.sound` for `walk` and `cancel`, none for `pieces` and `propext` for `partition`. [pair.py](pair.py) tests source containment and the one-extra limit before collection, private assignments, projection, equality by multilinear expansion and both upper proofs by exhaustive evaluation on small formulas. Among 65,536 assignments on a four-source instance, 19,456 have multiple failures. A separate signed example uses duplicate sources and an eight-literal violation, reaching degree 16. The general construction, degree optimality, padding, Resolution and use of the seed lower bound are hand proofs.

```sh
python3 -B pair.py
file="$PWD/Pair.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

This distinguishes two restrictions in [Filmus et al., v2, §2.2](https://arxiv.org/pdf/2302.06241v2#page=12). Requiring disjoint violations of the input and requiring a partition by weakened clauses are different. Signed integer weights with only a one-literal weakening already permit the separation on minimal inputs. Any Hitting refutation by arbitrary weakenings still gives a unit-weight partition and inherits the exponential lower bound. The [signed and weighted comparison](https://arxiv.org/pdf/2612.37676v1#page=13) concerns polynomial simulations. It does not supply the one-literal restriction in this argument. The least uniform width admitting this precise threshold remains open here.
