# One partial graph that resists every short repair

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · necessary condition at a failed record**
[Internal accounting](internal.md) at `ab0afd75df93e8a63ed03f87f74486982b46e725` · [Simplex test](simplex.md) at `26ce98870916f9e00859390e4da3a1092de5822c`

A separate failure for every proposed ordering could depend on that ordering. There is a stronger test. At the record, **one common partial graph** must resist every additional block, even if the block recombines earlier observations or uses completely different comparison functions. Conversely it suffices to find a favorable block wherever this test could stop. No prediction about the number of strict slots in the block is needed.

## 1. Fix the space and budget

Use [internal (1)–(5)](internal.md#2-sum-the-errors-before-requesting-any-signals) for one graph, one spanning list and one sublist. Let $L$ be the raw price span with any common preprocessing of cost $`b_0`$ included. Choose $W$ to contain $L$ and $`h_n`$. The cheap choice is $`W=V+\mathrm{span}\{h_n\}`$ with $V$ spanned over $L$ by the proposed surviving hinges. It has

```math
 t=\dim(W/L)\le P-Q+1.
```

Alternatively include all the transmitted demands (2) there, giving $`t=d+\rho`$. The proof works for any fixed such space. Assume $`t\gt0`$ since otherwise the scalar is already supplied. Choose an integer $`B\ge0`$ with

```math
 b_0+t+B\ \le\ M-\Delta,\qquad
 \Delta=M\left(1-\frac{f(n)}{f(m)}\right).                       \qquad (6)
```

Here $M$ is the true starting size, including when the working representation costs $`P\ne M`$. For fixed fractional deletion use $`\Delta=\delta M`$ directly.

Call a space $U$ generated if it starts at $L$ and grows by adjoining $`H(a)`$ for $`a\in U`$ a finite number of times. Define

```math
 i(U)=\dim((U\cap W)/L),\qquad e(U)=\dim((U+W)/W).
```

It costs exactly $`i(U)+e(U)`$ comparisons to generate this space after the common preprocessing. This is the dimension lemma, with arbitrary gaps available as linear combinations of earlier readings. It applies to actual functions on the entire price space. The space $U$ can omit arbitrarily many of the proposed readings.

## 2. A simultaneous inequality

Consider every generated $U$ satisfying

```math
 t e(U)\le B i(U).                                               \qquad (7)
```

These graphs cost at most $`t+B`$ after preprocessing. Either a child meeting (6) exists or there is **one** such $U$, missing the scalar, with the following property. For **every** strict generated enlargement $`U'\supsetneq U`$, write $`\Delta i=i(U')-i(U)`$ and $`\Delta e=e(U')-e(U)`$. Then

```math
 t\Delta e\gt B\Delta i,\qquad
 \Delta e\gt\frac{B}{t+B}\dim(U'/U).                            \qquad (8)
```

**Proof.** Choose a maximum dimension among (7). The raw space qualifies, and the dimensions over $L$ are bounded integers. If this maximum-dimensional space supplies the scalar, use its linear output and (6). Otherwise every strict enlargement violates (7). Subtract the inequality at $U$ to get the first bound in (8). Use $`\Delta i+\Delta e=\dim(U'/U)`$ for the second. This works even with an infinite family of real coefficient choices. In particular the conclusion applies to $`U'=U+Z`$ with $Z$ generated independently, and to any finite sum of such extensions. Append the witnessing lists of comparisons, skipping dependent readings. Only the dimensions actually added to this one computation enter the estimate.

Consequently if $`a\in U`$ and $`H(a)\in U+W`$ then $`H(a)\in U`$. Even one new hinge of that kind would violate (8). This includes every change of gap on the inactive region that still produces the desired value. For a proposed list in (3) the first missing hinge must therefore have an unavailable input, even after such shifts. If every proposed hinge is present and the scalar is absent, the remaining scalar demand is unavailable.

## 3. A sufficient local rule

At each generated space satisfying (7) without the scalar, find one block using only earlier signals and new comparisons such that it either finishes within (6), or adds at least one dimension and satisfies $`t\Delta e\le B\Delta i`$. No other alternatives need agree with that block. Append the block, remove dependent comparisons, and repeat. The latter inequality preserves (7), so the number of strict enlargements is at most $`t+B`$. This produces one exact child at the stated price. It is enough to do this along one successful path. To derive (8) on failure we allowed all paths.

For instance, suppose $`B\ge1`$. A block with one new dimension outside $`U+W`$ and at least $`\lceil t/B\rceil`$ independent readings of $W$ modulo $U$ suffices. It may start with one helper followed by many comparison inputs of the form (3). Count newly available linear combinations too. Verify each actual hinge after its predecessors, and allow each available reading any number of uses. Alternatively a block can add a single new reading wholly within the joint space. This gives an intermediate objective on shared inputs without requiring the entire correction to use one helper.

For $`P=M`$, $`b_0=0`$ and the cheap choice of $W$, take $`B=\lfloor Q/2\rfloor`$ when $`\Delta\le Q/2-1`$. At putative near-cubic record lows tending to zero, $`Q=\Omega(m^2/\log m)`$ and $`\Delta\le3kM/m=o(Q)`$. Thus the threshold per outside dimension is at most $`O(1+M/Q)=o(m/\log m)`$. If every such incomplete state admits a block producing at least $`c m/\log m`$ independent new desired readings per outside dimension for a fixed $`c\gt0`$, or an in-space improvement or affordable finish, this contradicts the record. The actual threshold can be much smaller. At cubic records with $`Q=\Omega(m^2)`$ it is $`o(m)`$. At records for every fixed $`A\ge4`$ with $`Q=\Omega(M/\log m)`$ the threshold is $`O(\log m)`$ and $`AkM/m=o(Q)`$. For $`Q=\Omega(M)`$ at every large minimum a fixed threshold suffices for deleting $`Q/4`$ when $Q$ is large. These are conditional tests. Neither the higher coverage nor the required favorable blocks follow from (8).

## 4. Testing the short block on a real supplied graph

In [the simplex example](simplex.md#5-a-lower-bound-even-when-the-scalar-is-the-only-requirement) take $`U_0`$ generated by the surviving ordinary inputs and comparisons **before** the last hinge, including the common preprocessing. All are available without the missing tree. Drop the final hinge from the proposal and put $`W_0=U_0+\mathrm{span}\{h_n\}`$. This is an allowed choice of the cheap space. Its last dimension is new by the local simplex test, and $`U_0`$ satisfies (7) with zero outside cost.

Every extension of $`U_0`$ by **fewer** than $R$ dimensions has $`\Delta i=0`$ for $`W_0`$. Otherwise a nonzero scalar coefficient modulo $`U_0`$ would already give the child, contradicting [simplex (1)](simplex.md#1-quantifiers) since $`U_0\subseteq V`$ there. This excludes every single-helper block with positive progress and fewer than $R$ total new readings at that state. In fact a one-outside-dimension block cannot finish there for $`R\gt2`$, since $`\Delta i\le1`$. The example only tests the local implication. It does not guarantee (6) on the supplied graph against the original minimum. One can choose other spaces, use the local identity first or discard the wrapper as in the exact price comparison.

[Progress.lean](Progress.lean) checks the simultaneous alternative for arbitrary valid states with bounded inside dimension and a zero state, including the budget and strict incremental comparison. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. The dimension interpretation, child construction and rates are by hand.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-internal
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Progress.lean")
node graph/github_math.cjs "$d/progress.md"
```
