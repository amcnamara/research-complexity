# Averaging only the negative faces

**COVER · additional deduction prompted by [Conditional faces](../../reports/2026-12-30-164502-conditional-faces.md) at `af7643b6ff74f6ffe21714772d6a9b1c12266dac`.** That report keeps the entire positive face over each outside word. The target then contributes a hinge in each row. Here use only the negative face and any **fixed** anchor per primary. This removes those hinges completely. We obtain a weaker precision scale. The counterexample below shows how far an affine restriction on actual witnesses can overshoot.

## 1. A finite family of bounded prices

Take the model, array and cylinders in [Switches, Sections 1–3](switches.md). For each cell $e$ and each of the $`2^{tL}`$ possible bank values $v$ in that cell choose once **any** primary $`a_{ev}`$ permitted by the corresponding cylinder. Include all outside pair coordinates, and allow ties on the remaining bits. Let $`p_{ev}`$ be any one target word fixed per choice. It may be the same word for all choices and need not win there. Write $`\pi`$ for projection to the crossing coordinates alone. Use the Minkowski average

```math
K=\lambda\sum_{e,v}\pi\big(p_{ev}+F_Q(a_{ev})\big),\qquad \lambda=1/(N\,2^{tL}). \qquad (1)
```

Changing all anchors merely translates this set. The underlying identity and the one common positive budget $b$ are still required on the **full** coordinates. No negative lift is supplied.

Take $`t\gt k_*`$ and $`\rho`$ as in [Absolute lengths](lengths.md). Suppose a polytope $T$ containing $K$ has a real lift of width $`B\ge1`$. If

```math
2B\lt N(t-k_*)L, \qquad (2)
```

then at one of the finitely many prices $`\widehat z_A=z_A/2^L`$ of maximum norm at most one,

```math
h_T(\widehat z_A)-h_K(\widehat z_A) \gt \frac{\lambda\rho}{128 B^3P\,2^{2L}}. \qquad (3)
```

For exact agreement on those prices the necessary bound is $`B\ge N(t-k)L`$, with the qualitative dimension loss $k$ and $`t\gt k`$. In the balanced long-bank regime below, the latter conclusion also follows in order of magnitude from the benchmark argument of [Outside words, Section 3](../../reports/2026-12-30-112327-outside-words.md), since a positive Minkowski average refines every participating face. The quantitative statement concerns an outer approximation with possible new vertices.

**Proof.** Fix an array $A$. Exactly one bank value $`A_e`$ is designated per cell. In each corresponding summand use the conditional negative face at $`z_A`$ and refine as in (6) of [Switches](switches.md). This works for every chosen primary by the zero group coefficient. We obtain $N$ subspaces of dimensions at least $`t-k_*`$, with disjoint slots in the array. Put them in direct sum. For any $`\xi`$ in its unit maximum-norm ball choose two optimizing endpoints in each of the $N$ faces realizing the changes $`\rho\xi_e`$. Keep identical maximizing choices in all remaining summands of (1). The two averages $`x,x'`$ both win on $K$ at $`\widehat z_A`$. By the selector readings,

```math
-(\widehat z_{A'}-\widehat z_A)\cdot(x-x') =\lambda\rho\,2^{-L}(A'-A)\cdot\xi . \qquad (4)
```

This step uses simultaneous choices in the two Minkowski sums. The per-cell weights already appear in $`\lambda`$.

Use preimages in the lift of $T$ and write $`Z_T(x)`$ for their slack columns. If the excess never exceeded the right side of (3), then $`u=(2^L/(\lambda\rho))(Z_T(x)-Z_T(x'))`$ would realize the crossed identity in [the payment lemma, Section 2](payment.md), with absolute payment at most $`1/(64 B^3 P\,2^L)`$. Indeed each of the two columns pays just the excess. That lemma with width $B$ bounds the fraction of arrays admitting such changes by $`2^{2B-N(t-k_*)L}\lt1`$. All arrays were used, a contradiction. For zero excess take any positive realization scales, equalizing them within this finite test by shrinking differences. The zero version of the lemma gives the stated exact bound.

**Scale.** For balanced sizes, $`b\le n^3`$, $`t=2(k_*+1)`$, $`g=\lfloor f/t\rfloor`$, $`r=\lfloor s/3\rfloor`$ and $`L=\lfloor s/(3t)\rfloor`$, the threshold on $B$ in (2) is $`\Omega(D^{3/2}/\log^2 D)`$ and (3) guarantees at least $`2^{-O(n)}`$ excess below that threshold. With $`B=O(D\log D)`$ instead take $`L=\lceil K_0\log_2 n\rceil`$ for a sufficiently large constant $`K_0`$. Then (2) holds and the guarantee is at least $`2^{-O(\log^3 n)}`$. The earlier positive average yields inverse polynomial excess in that regime from the target hinges. We do not claim the same tolerance for (1).

## 2. What one lift can retain

In a supplied lift of the original $R$ take any choices of preimages covering $`p_{ev}+F_Q(a_{ev})`$ for each summand in (1). Average the lifted points with the weights in (1). Impose **any** affine equations on a single copy which keep all those averages. One can even use additional variables and $`k_0`$ inequalities if each designated average still has an extension. The projected feasible set $T$ contains (1) and lies in $`\pi R`$, hence is a polytope. Apply (2)–(3) with $`B=b+k_0`$. The same applies to the lift obtained from one exact table by its facet equations, taking the designated columns as preimages. This argument is uniform over choices of preimages.

In particular an exact extraction by such means needs $`b+k_0\ge N(t-k)L`$ on the qualitative parameters. There is **no requirement in the original identity** to extract this average. Inequalities added to enforce it have their own cost.

## 3. A single redesign with large excess in every direction

Use instead the full identity $`C_n+Q'=R'`$ in [Absorption](absorption.md) at `b4d932672f885d6db5b0f07ee54acb76b80cb62c`. Use the design there with $`C\gt0`$, $`M\gt2E`$. Choose the all-zero target word as anchor in (1). Every cylinder has a nonzero selector, so all sums pass the separation test with the code specified there. More generally take **any** finite list of outside primaries, strictly positive weights of sum one and anchors separated from their respective intervals. Even a singleton works. Write $`K'`$ for the resulting average as in (1), now using $`Q'`$.

Take the particular preimage choices of Section 4 of Absorption. Imposing even **all** affine equations valid on these designated averages leaves an excess of at least

```math
(M-2E)\|z\|_1 \qquad (5)
```

at **every** crossing price $z$. One can use all remaining coordinates in place of the crossings here. The same assertion holds for the common table of Section 6 of Absorption with its facet equations.

**Proof.** In the geometric lift each designated preimage has box room at least $M-2E$ by the swap. In the table lift the initial radius is reduced by $E$, but bounding the unshifted remaining output costs at most $E$, so the same room follows from the gain of at least $M$. At fixed outside value the variation map simply increments the remaining output by $`\delta`$, and in the table changes the two box blocks by $`(-\delta,\delta)`$. All other slots are fixed. This preserves the facet equations by the explicit row identity.

These variations belong to the direction space of the affine hull of the designated averages. Indeed at any one primary, take equal outside copies in its maximizing outside face. A box of radius $`2CM\gt0`$ remains available **inside the old negative optimum**. Vary each coordinate there while fixing all other summands. The outside total stays fixed, and by the canonical choice the designated preimages vary by precisely the stated map. The positive averaging weight suffices for the span. Thus every affine equation valid on those averages preserves the same variations at every designated average.

Take a designated average maximizing the requested price. Its box room is at least $M-2E$ by convexity. Move each priced coordinate by that much with the sign of its price. The result is still feasible with all the equations, and gains (5).

In fact adding $`k_0`$ inequalities with arbitrary auxiliary variables and equations, while preserving the designated averages, leaves at least $`q-k_0`$ independent such directions on the $q$ remaining coordinates. To see this lift the direction space just described linearly through the new equations, using differences of extensions of the designated averages on a basis. Intersect with the kernels of the new inequality rows, losing at most $`k_0`$ dimensions. On this subspace every displacement of maximum norm at most $M-2E$ remains possible at every designated average. For projection onto crossings alone start with just the crossing directions and use their number in place of $q$.

This last example concerns **one** assigned preimage rule and separated anchors. It does not assert (5) for arbitrary rules or for the whole matching positive faces in the supervisor's test. It shows why an argument requiring good recovery from every cheap presentation would need a further constraint.

## 4. Verification

[crossings.py](crossings.py) checks [the main crossing identity](switches.md) in all 78 coordinates on 12 labels. There are two groups, two selectors, two digits per bank and one tied outside bit. The all-positive test with that remaining bit left tied gives 16,384 exact outside comparisons. With arbitrary common background prices, changing outside pair prices and large integer scales the replay checks 1,280 full group ties at the original crossing centers, 7,680 crossed differences and 40 signed mixtures. It uses fixed data and a fixed seed. It tests coordinate arithmetic without asserting a nonvacuous small-instance dimension bound.

[margins.py](margins.py) uses the four-bit example of [Absorption, Section 8](absorption.md). The seven coordinate directions are realized in designated columns. On seven strict or tied primaries avoiding the anchor, 56 rows with nonzero remaining prices give the predicted gain in the averaged table. This checks the displayed variations directly.

[Averages.lean](Averages.lean) proves five local statements on crossing subtraction, summing normalized readings, the numerical excess budget, preservation of a common margin by averaging and constancy of an affine equation on a line. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. Neither the general dimension bound nor the affine lift construction is formalized.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/outside-switches
python3 -B "$t/crossings.py"
python3 -B "$t/margins.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Averages.lean")
```
