# A limit on charges obtained by testing available wires

The [product degree calculation](degree.md) has an obstruction that survives replacing degree by **any** scalar score, provided the rule for combining wires stays the same. [Substitution.lean](Substitution.lean) checks the abstract equivalence and the local and global bounds. This concerns proof methods that allow an unrestricted test of the selected wires at a cost equal to the number selected.

## Exact comparison

On a finite nonempty domain $X$, a state $S$ is a collection of Boolean signals. Write $`m_S(f)`$ for the fewest signals from $S$ that determine one Boolean answer $f$. They must be chosen before the input is seen. Determination means equal readings imply equal answers. For the following numerical formula suppose each state separates points, for instance by retaining all raw inputs. For any nonnegative integer score $v$ on Boolean answers put

```math
U_v(S)=\max_f\big(v(f)-m_S(f)\big).
```

Equivalently, consider every list of available signals and every Boolean test of that list. Subtract the list length from the score of the resulting function. For real multilinear degree on the full cube, this gives exactly $D$ in (1). Every product is such a test. Conversely, expand any test in products. Its degree is at most the largest degree of a participating product, each of which uses at most the list length.

For two states $S,T$ we have

```math
\max_v\big(U_v(T)-U_v(S)\big)=
\max_f\big(m_S(f)-m_T(f)\big).
\qquad (4)
```

Use an answer attaining the maximum for $T$ in the definition of $`U_v`$ and compare that same answer at $S$. For equality take $`v=m_S`$, simultaneously for every $T$. The optimizing score need not be easy to evaluate. The claim only bounds what is possible even with free choice of score.

On the full cube with $N$ raw input coordinates $I$, $`m_I(f)`$ counts essential variables. Each essential variable has to be read, and changing inessential coordinates one at a time preserves the answer. Hence (4) from $I$ to any state retaining the inputs costs at most $`\max(0,N-1)`$. For $`T=I\cup\{f\}`$ the optimum is exactly $`\max(0,m_I(f)-1)`$. Replace any uses of $f$ by its essential inputs for the upper bound, and use $f$ itself for the lower bound when nonconstant.

This ceiling also holds for a supremum of normalized scores $`U_v(T)-U_v(I)`$ or any convex combination. A sum without normalization requires its own proof of a one-unit ordinary gate increment. Equation (4) does not cap a different potential with such a proof.

## Local substitution and formal scope

When any number of new signals are determined by one list of $r$ old pins, a test using any of them can discard **all** its new signals and include the pin list once. Its length rises by at most $`\max(0,r-1)`$. Tests using none remain unchanged. This is valid for arbitrary correlations and shared uses. The bound composes by replacing determining lists successively in reverse order. It gives a unit increment for every binary ordinary gate, and zero for unary and constant gates. This general estimate for a particular operation can be weaker than the degree-specific $`D(G)`$. For instance, the map $`(xy,zt)`$ costs two in (1), while counting all pins and subtracting one allows three.

The Lean statements are valid even on a promise domain and with unavailable tests. `Bound v S k` says every answer determined by any available list has score at most its length plus $k$. `Transfer S T r` says every such list at $T$ can be replaced for **that answer** by one at $S$ at additive cost at most $r$.

* `transfer_iff` proves that transfer is equivalent to preserving every bound with that additive loss. If replacement fails, use a score supported only on the failed answer, one above the claimed length allowance. No separation assumption is needed for this formulation.
* `batch` proves the local rule, `Transfer.trans` proves composition, and `all_states` proves the global ceiling from a separating list. The code uses natural subtraction truncated at zero.
* These are structural theorems. The real polynomial argument, symmetry application, MCSP semantics and numerical gate and wire accounting are hand proofs. No imported formal statement about MCSP is required by the file.

Run from the repository root with the pinned toolchain available via elan.

```sh
(cd lean && ~/.elan/bin/lean ../programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle/Substitution.lean)
```

Lean 4.19.0 checked all four declarations. `#print axioms` reported only `propext` and `Quot.sound` for composition, and those two plus `Classical.choice` for the others. The sole explicit import is `Std`. There is no independent review or priority determination here.
